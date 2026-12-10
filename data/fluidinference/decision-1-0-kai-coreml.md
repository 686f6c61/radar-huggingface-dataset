# FluidInference/decision-1.0-kai-coreml

## Resumen

Decision-1.0-Kai CoreML es una conversión a Core ML en FP16 del modelo nativo `llm-semantic-router/Decision-1.0-Kai-0.6B`, publicada por FluidInference. No es un modelo generativo de propósito general: es un modelo de decisión que implementa tres rutas entrenadas (choice, noul y score) para resolver tareas de selección y puntuación sobre candidatos, pensado para ejecutarse en dispositivo (on-device) en el ecosistema Apple mediante Core ML.

El modelo nativo cuenta con 571.909.635 parámetros únicos y está construido sobre una arquitectura de tipo encoder (la model card menciona modernbert en las etiquetas y un encoder estimado de 307,8M parámetros en el tracker). La conversión se distribuye como tres paquetes Core ML independientes, cada uno de 643,8 MB en FP16, que en conjunto suman 1931,4 MB, ya que cada grafo incluye su propia copia de los embeddings.

Su relevancia actual radica en que permite ejecutar un modelo de decisión semántica completamente local en hardware Apple, sin depender de servicios en la nube, con formas fijas y validación de paridad frente al modelo nativo. La limitación principal es que se trata de una release inicial de forma fija: solo admite 128 tokens de entrada y un número cerrado de slots de candidatos, por lo que las peticiones más largas deben rechazarse o servirse con una variante posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (modernbert segun etiquetas); tres rutas de decision (choice, noul, score) |
| Parametros totales | 571.909.635 parametros unicos en el modelo nativo; encoder estimado de 307,8M segun el tracker |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens por peticion en esta release Core ML; presupuesto publico de entrada del modelo fuente: 1024 tokens |
| Tipos de cuantizacion | FP16 (por defecto); variante opcional W8 con solo el embedding de tokens en int8 por canal y encoder/cabezas en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para las contribuciones de Decision, con terminos adicionales heredados del tokenizer de origen Gemma (apache-2.0-plus-inherited-tokenizer-terms) |
| Formato de pesos | Paquetes Core ML (`choice.mlpackage`, `noul.mlpackage`, `score.mlpackage`) |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo nativo, un encoder de tipo transformer con tres cabezas o rutas entrenadas que implementan decisiones distintas: `choice` (selección entre candidatos), `noul` (variante con dos slots de candidatos) y `score` (puntuación de candidatos). Cada paquete Core ML contiene una copia completa de los embeddings, lo que explica que los tres paquetes sumen 1931,4 MB frente a los 571,9M parámetros únicos del modelo nativo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La conversión incluye el renderizador fijado de System One, el tokenizer, las máscaras de candidatos, la softmax y el mapeo de salida en `conversion/run_coreml.py`. La validación de paridad se realizó comparando cada paquete contra el modelo nativo fijado (revisión `7185f514f54b8f93c55998b1e8f9c5cc67f0d029`) sobre ejemplos reales de decisión y de System One, con errores máximos de probabilidad entre 0,00048 y 0,00322 en FP16.

## Capacidades

- Toma de decisiones por selección: elige entre un conjunto acotado de candidatos (3 slots en `choice` y `score`, 2 slots en `noul`).
- Puntuación de candidatos: la ruta `score` asigna probabilidades a las opciones presentadas.
- Ejecución on-device en Apple Silicon mediante Core ML, con placement en ANE verificado en la variante W8 (926 de 938 operaciones ejecutables en ANE).
- Inferencia de forma fija: entradas de hasta 128 tokens y un número limitado de candidatos por petición.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento semántico local en aplicaciones macOS/iOS: usar las rutas `choice` para decidir qué categoría o intención corresponde a una consulta corta, sin enviar datos a la nube.
- Clasificación de intenciones en asistentes de voz: el modelo puntúa candidatos predefinidos y devuelve la opción más probable, con latencia propia de inferencia en ANE.
- Filtrado de consultas en pipelines de recuperación: seleccionar entre un conjunto pequeño de rutas o índices antes de invocar un modelo mayor.
- Moderación o triaje de contenido breve: la ruta `score` permite ordenar candidatos de decisión sobre textos de hasta 128 tokens.
- Automatización de flujos en apps de escritorio: integrar los paquetes Core ML en una app Swift para decidir la siguiente acción de un flujo guiado.
- Prototipado de sistemas de decisión privados: al ejecutarse en dispositivo, es adecuado para entornos con requisitos de privacidad donde no se permite el envío de datos a servidores externos.
- Validación de paridad en CI: usar los fixtures y reportes incluidos en `conversion/` y `reports/` para comprobar que una nueva compilación Core ML mantiene el comportamiento del modelo nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta errores máximos de probabilidad frente al modelo nativo en pruebas de paridad:

| Ruta | Tokens | Slots de candidatos | Tamano FP16 (MB) | Error maximo de probabilidad vs nativo |
|---|---:|---:|---:|---:|
| choice | 128 | 3 | 643,8 | 0,00114638 |
| noul | 128 | 2 | 643,8 | 0,00321746 |
| score | 128 | 3 | 643,8 | 0,000484943 |

| Ruta (W8 embedding) | Tamano (MB) | Error maximo de probabilidad vs nativo |
|---|---:|---:|
| choice | 448,0 | 0,00886644 |
| noul | 448,0 | 0,00470246 |
| score | 448,0 | 0,000385016 |

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU discreta; el modelo está pensado para memoria unificada de Apple Silicon. Los tres paquetes FP16 suman 1931,4 MB, y la variante W8 reduce cada paquete a 448,0 MB.
- GPU recomendadas: hardware Apple con soporte Core ML y Neural Engine; no se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para cargar los paquetes compilados; el tamaño de paquete no incluye la compilación Core ML.
- Opciones de despliegue: Core ML nativo; el repositorio incluye `conversion/run_coreml.py` con `uv` para reproducir la conversión y la validación.
- Latencia y throughput: no disponibles; la model card solo confirma el placement de operaciones en ANE (926/938 en la ruta W8 perfilada), que no equivale a un porcentaje de tiempo de ejecución.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión semántica on-device) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- Release inicial de forma fija: solo admite 128 tokens y un número cerrado de slots de candidatos; truncar silenciosamente las peticiones cambia el comportamiento del modelo, por lo que deben rechazarse o servirse con otra variante.
- Llamar únicamente a `choice.mlpackage` no equivale al modelo nativo completo: las tres rutas son necesarias para cubrir los caminos entrenados.
- Los tres paquetes duplican los embeddings, de modo que el tamaño total en disco supera el payload de parámetros únicos del modelo nativo.
- La validación de paridad se realizó sobre un conjunto pequeño de peticiones reales fijadas; no constituye una evaluación amplia de calidad ni una puntuación oficial del Decision Index.
- El adaptador de servicio histórico exacto no está verificado públicamente, por lo que la puntuación del tracker no se atribuye a esta build Core ML.
- Licencia mixta: las contribuciones de Decision son Apache 2.0, pero el tokenizer heredado incluye términos adicionales de origen Gemma; es necesario revisar `LICENSE`, `NOTICE`, `LICENSING_STATUS.md`, `DISTRIBUTION_TERMS.md` y `LICENSES/` antes de un uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación o cobertura idiomática.
- El tamaño de los paquetes no incluye el coste de compilación Core ML, que debe considerarse en el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/decision-1.0-kai-coreml
- Modelo base: https://huggingface.co/llm-semantic-router/Decision-1.0-Kai-0.6B
- Términos de distribución: https://huggingface.co/FluidInference/decision-1.0-kai-coreml/blob/main/DISTRIBUTION_TERMS.md

# FluidInference/decision-1.0-lex-coreml

## Resumen

decision-1.0-lex-coreml es una conversión a Core ML en FP16 del modelo llm-semantic-router/Decision-1.0-Lex-0.6B, publicada por FluidInference. No se trata de un modelo generativo de propósito general, sino de un modelo de decisión basado en arquitectura ModernBERT que implementa tres rutas de decisión entrenadas (choice, noul y score) para resolver tareas de enrutamiento semántico y selección entre candidatos. Su relevancia radica en que permite ejecutar esta lógica de decisión íntegramente en dispositivo (on-device) sobre hardware Apple, sin depender de una API remota.

El modelo nativo cuenta con 571.909.635 parámetros únicos y un presupuesto de entrada público de 1.024 tokens. La conversión Core ML es de forma fija: cada ruta acepta exactamente 128 tokens y un número limitado de slots de candidatos (3 para choice, 2 para noul, 3 para score). Las peticiones más largas o con más candidatos deben rechazarse, ya que truncarlas silenciosamente altera el comportamiento del modelo.

Los tres paquetes instalados suman 1.931,4 MB, aunque cada grafo incluye una copia de los embeddings, por lo que el tamaño total supera el payload de parámetros nativos únicos. Existen además variantes opcionales W8 que cuantizan solo el embedding a int8 por canal, manteniendo el encoder y las cabezas en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), convertido a Core ML |
| Parametros totales | 571.909.635 únicos (modelo nativo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de presupuesto de entrada en el modelo fuente; 128 tokens fijos por paquete Core ML |
| Tipos de cuantizacion | FP16 (principal); W8 int8 por canal solo en embedding (paquetes opcionales noul y score) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-plus-inherited-tokenizer-terms (contribuciones de decisión Apache 2.0; tokenizador heredado con términos adicionales de origen Gemma) |
| Formato de pesos | mlpackage (Core ML) |
| Slots de candidatos | 3 (choice), 2 (noul), 3 (score) |
| Tamano de paquetes FP16 | 643,8 MB por ruta; 1.931,4 MB en total |
| Tamano de paquetes W8 | 448,0 MB por ruta (noul, score) |
| Revision del modelo base | ee8e74d912fca8328a353c11d174b44da3f91781 |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder ModernBERT de aproximadamente 572 millones de parámetros con tres rutas de decisión entrenadas que se implementan conjuntamente mediante los paquetes choice.mlpackage, noul.mlpackage y score.mlpackage. La model card advierte explícitamente que invocar solo la ruta Choice no equivale al modelo nativo completo. La conversión a Core ML preserva el renderizador System One fijado, el tokenizador, las máscaras de candidatos, el softmax y el mapeo de salida mediante el script conversion/run_coreml.py.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El tokenizador y el runtime de origen no fueron reentrenados ni modificados durante la conversión. La validación de paridad se realizó comparando cada paquete contra el modelo nativo fijado sobre los ejemplos reales de decisión y System One del repositorio fuente, con errores máximos de probabilidad entre 0,00046593 y 0,00113606 según la ruta. Esta comprobación de paridad es limitada y no constituye una evaluación amplia de calidad ni una puntuación oficial del Decision Index.

## Capacidades

- Toma de decisiones y enrutamiento semántico mediante tres rutas especializadas: choice (selección entre candidatos), noul (ruta sin selección) y score (puntuación de candidatos).
- Selección entre conjuntos reducidos de candidatos: hasta 3 slots en choice y score, hasta 2 en noul.
- Ejecución on-device en hardware Apple con aceleración por Neural Engine: en la ruta W8 perfilada, 926 de 938 operaciones ejecutables se colocaron en ANE, con fronteras int32 en CPU.
- Inferencia de forma fija con latencia predecible, adecuada para entornos sin conectividad.
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, código, matemáticas, visión, audio, tool calling ni function calling.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas en asistentes locales: el paquete choice permite decidir, entre un conjunto acotado de hasta tres intenciones o destinos, cuál corresponde a una consulta de hasta 128 tokens, ejecutándose íntegramente en el dispositivo sin enviar datos a un servidor.
- Clasificación de intención en aplicaciones iOS y macOS: integrado como mlpackage en una app nativa, el modelo puede puntuar candidatos de intención con la ruta score y evitar llamadas de red en flujos sensibles a la privacidad.
- Filtrado previo en pipelines de recuperación: la ruta noul permite descartar o aceptar una consulta frente a dos alternativas antes de invocar un modelo mayor, reduciendo coste y latencia en arquitecturas de router semántico.
- Moderación o triaje de contenido en el borde: con entradas de hasta 128 tokens y salidas de probabilidad calibradas (error máximo frente al nativo del orden de 10^-3), el modelo puede clasificar casos simples localmente y escalar solo los ambiguos.
- Automatización de decisiones en dispositivos sin conectividad: en entornos industriales o de campo con hardware Apple, la inferencia local con Core ML elimina la dependencia de red y garantiza un comportamiento determinista sobre formas de entrada fijas.
- Prototipado de sistemas de decisión multi-ruta: los tres paquetes permiten reproducir localmente el comportamiento del modelo nativo para validar lógicas de enrutamiento antes de desplegar la versión completa en servidor.
- Evaluación comparativa de conversiones Core ML: los informes de paridad incluidos en reports/ sirven como referencia para equipos que convierten encoders pequeños a Core ML y necesitan medir la desviación respecto al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta comprobaciones de paridad frente al modelo nativo:

| Ruta | Peticiones validadas | Error máximo de probabilidad vs nativo (FP16) | Error máximo vs nativo (W8 embedding) |
|---|---:|---:|---:|
| choice | 2 | 0,000516415 | no disponible (W8 no validado: altera una decisión fijada) |
| noul | 2 | 0,00113606 | 0,00323045 |
| score | 2 | 0,00046593 | 0,00101513 |

Estos datos reflejan únicamente el comportamiento de la conversión sobre un conjunto reducido de entradas reales fijadas, no una evaluación de calidad general.

## Requisitos de hardware

- VRAM/espacio: 643,8 MB por paquete FP16; 1.931,4 MB con las tres rutas instaladas; 448,0 MB por paquete en la variante W8 de embedding (noul y score).
- Hardware objetivo: dispositivos Apple con Neural Engine (iPhone, iPad, Mac con chip de la serie M). La ruta W8 perfilada colocó 926 de 938 operaciones ejecutables en ANE.
- GPU NVIDIA: no aplicable; el formato es Core ML y no se distribuyen pesos GGUF ni safetensors en este repositorio.
- Despliegue: Core ML (mlpackage) con compilación previa; el tamaño de paquete no incluye la compilación de Core ML. El flujo de conversión y validación se ejecuta con uv mediante conversion/run_coreml.py.
- Latencia y throughput: no disponibles. La model card indica explícitamente que los paquetes W8 no suponen una mejora de velocidad medida, solo una opción de tamaño.
- Formas de entrada fijas: 128 tokens y los slots de candidatos indicados; no se admite truncado silencioso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decision-1.0-lex-coreml (este) | 571,9 M únicos | 128 tokens fijos por paquete (1.024 en el fuente) | Core ML mlpackage | Apache 2.0 + términos heredados del tokenizador | Hugging Face, 21 descargas |
| llm-semantic-router/Decision-1.0-Lex-0.6B | 571,9 M únicos | 1.024 tokens | Pesos nativos del modelo fuente | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de enrutamiento semántico de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: implementa únicamente rutas de decisión y no debe emplearse para generación de texto, razonamiento abierto ni tareas de código.
- Formas de entrada fijas: 128 tokens y un máximo de 3 candidatos (choice, score) o 2 (noul). Las peticiones más largas deben rechazarse; truncarlas cambia el resultado del modelo.
- La validación de paridad se apoya en solo dos peticiones reales por ruta; no constituye una evaluación amplia de calidad ni una puntuación oficial del Decision Index.
- La puntuación del tracker (estimación de 307,8 M de parámetros de encoder) no se atribuye a esta conversión Core ML, cuyo adaptador de servicio histórico no está verificado públicamente.
- La cuantización W8 del embedding no es válida para la ruta Choice: tanto la variante simétrica como la asimétrica alteran una decisión real fijada, por lo que Choice permanece en FP16.
- Licencia mixta: las contribuciones de decisión son Apache 2.0, pero el tokenizador heredado incorpora términos adicionales de origen Gemma; es necesario revisar LICENSE, NOTICE, LICENSING_STATUS.md, DISTRIBUTION_TERMS.md y LICENSES/ antes de un uso comercial.
- Idiomas soportados no documentados; el comportamiento fuera del dominio de entrenamiento no está caracterizado.
- No se han publicado datos sobre sesgos, tasa de alucinación (concepto poco aplicable a un clasificador) ni robustez ante entradas adversarias.
- El tamaño de los paquetes no incluye la compilación de Core ML, que debe realizarse en el dispositivo o en el pipeline de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/decision-1.0-lex-coreml
- Modelo base: https://huggingface.co/llm-semantic-router/Decision-1.0-Lex-0.6B
- Términos de distribución: https://huggingface.co/FluidInference/decision-1.0-lex-coreml/blob/main/DISTRIBUTION_TERMS.md
- Repositorio del modelo (mismo enlace que Hugging Face): https://huggingface.co/FluidInference/decision-1.0-lex-coreml

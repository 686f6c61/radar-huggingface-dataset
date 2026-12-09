# artao/tpn-koth-2d-c-1208-v1-w2

## Resumen

TPN KOTH 2D C-1208 V1 W2 es una cuantización GGUF del modelo SmolLM2-135M-Instruct de Hugging Face, publicada por el usuario artao dentro de la iniciativa True Performance Network (TPN). Se trata de un artefacto derivado, no de un modelo entrenado desde cero: el autor parte de una versión intermedia (`artao/c53-1`, commit `2d467c2`) y exporta el fichero `SmolLM2-135M-Instruct-Q4_K_M.gguf`, que resultó ganador de la competición interna "King of the TPN" identificada como `koth-2d-c-1208`.

El modelo base, SmolLM2-135M-Instruct, es un transformer decoder-only de 134,5 millones de parámetros (135M nominales) desarrollado por Hugging Face, orientado a generación de texto y conversación en dispositivos con recursos muy limitados. Esta ficha describe la variante cuantizada a Q4_K_M, que ocupa aproximadamente 0,1 GB en el repositorio y requiere unos 550.912 KB (unos 538 MB) de memoria GPU según la medición del autor.

Su relevancia es acotada pero concreta: sirve como ejemplo de pipeline de cuantización evaluada con métricas de fidelidad (KL divergence token a token) y benchmarks de conocimiento, y como opción de despliegue ultraligero en entornos edge, pruebas de concepto y validación de infraestructura de inferencia. No debe confundirse con un modelo de propósito general de alta capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF del ecosistema llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`SmolLM2-135M-Instruct-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct: un transformer decoder-only con atención causal estándar, diseñado por Hugging Face para la familia SmolLM2. Esta ficha no aporta detalles adicionales sobre número de capas, dimensiones ocultas, cabezas de atención ni composición del dataset de preentrenamiento o de las fases de alineación (SFT/DPO) del modelo original; esos datos deben consultarse en la model card de HuggingFaceTB/SmolLM2-135M-Instruct.

El proceso específico de este artefacto es una cuantización a Q4_K_M con generación de fichero GGUF, presumiblemente mediante llama.cpp y con el uso de una matriz de importancia (tag `imatrix` en los metadatos). El autor reporta una comparación de fidelidad frente al modelo original (commit `12fd25f`): KL media de 0,0435 nats, una retención del 95,7 % de las predicciones del siguiente token y un incremento de perplejidad del +3,6 %. Además, en el corpus privado de la competición se midió un KL de 0,2375 nats en el percentil 99 (puntuación KL de 0,7886). No se documentan innovaciones arquitectónicas propias ni entrenamiento adicional más allá de la cuantización.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base SmolLM2-135M-Instruct.
- Respuesta a instrucciones y diálogo multi-turno de complejidad baja, limitada por la capacidad del modelo de 135M parámetros.
- Generación de texto corto: resúmenes, reescritura, clasificación simple y extracción de entidades en dominios acotados.
- Capacidad multilingüe: no disponible en la información proporcionada; el modelo base tiene cobertura principalmente en inglés.
- Tool calling / function calling: no documentado para esta variante; el modelo base tampoco lo declara de forma nativa.
- Razonamiento multi-paso y uso como agente: no recomendado por el tamaño del modelo; no hay evidencia de soporte.
- Modo thinking, visión o audio: no disponible.
- Ejecución en CPU y GPU de gama baja gracias al formato GGUF y al tamaño reducido del fichero.

## Casos de uso

- Despliegue en dispositivos edge y embebidos: el fichero Q4_K_M ocupa unos 0,1 GB y requiere unos 538 MB de memoria GPU, por lo que puede ejecutarse en Raspberry Pi, routers o teléfonos con llama.cpp, útil para asistentes locales sin conexión.
- Pruebas de humo de pipelines de inferencia: sirve para validar integraciones con llama.cpp, Ollama o servidores compatibles con endpoints antes de desplegar modelos mayores, gracias a su tiempo de carga mínimo.
- Generación de texto auxiliar de baja latencia: tareas como autocompletado de formularios, sugerencias cortas o respuestas plantilla en aplicaciones donde el coste por token es crítico.
- Clasificación y etiquetado ligero: filtrado de spam, categorización de tickets o detección de intención en dominios estrechos, con prompts bien acotados y validación posterior.
- Evaluación de técnicas de cuantización: como caso de estudio reproducible de fidelidad KL y perplejidad frente al modelo original, útil para investigadores que comparan métodos de cuantización.
- Docencia y experimentación: entorno de bajo coste para enseñar conceptos de inferencia LLM, tokenización y despliegue GGUF sin necesidad de GPUs de gama alta.
- Prototipado rápido de chatbots internos: su naturaleza conversacional permite montar demos funcionales en minutos, sustituyendo después por un modelo mayor en producción.

## Benchmarks y rendimiento

| Benchmark | Puntuación | ± stderr | Configuración | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge · Q4_K_M | 1,9 truncado (15 % de respuestas alcanzaron el límite de tokens) | – | 0-shot | 2026-12-02 |

| Comprobación de fidelidad | Comparado con | Cuantización | KL media | Retención | Perplejidad | Fecha |
|---|---|---|---:|---:|---:|---|
| Comparación | SmolLM2-135M-Instruct @ `12fd25f` | Q4_K_M | 0,0435 | 95,7 % | +3,6 % | 2026-11-17 |

El autor reporta además un KL de 0,2375 nats en P99 sobre el corpus privado de la competición (puntuación KL 0,7886). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 538 MB (550.912 KB medidos por el autor) para el fichero Q4_K_M en inferencia.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funcionan GTX 1050 Ti, RTX 3050, RTX 4060 y superiores. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPUs con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de endpoints (tag `endpoints_compatible`), y cualquier runtime que acepte GGUF. vLLM y TGI no soportan GGUF de forma nativa para este caso sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se esperan latencias de milisegundos por token en GPU moderna, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| tpn-koth-2d-c-1208-v1-w2 (este) | 134,5 M | no disponible | GGUF Q4_K_M | no disponible | Cuantización de SmolLM2-135M-Instruct con fidelidad medida |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens (según model card del original) | safetensors | Apache 2.0 (según model card del original) | Modelo base, sin cuantizar; referencia de fidelidad |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (según model card del original) | safetensors, GGUF | Apache 2.0 (según model card del original) | Mayor capacidad a costa de más memoria |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (según model card del original) | safetensors, GGUF | Apache 2.0 (según model card del original) | Alternativa de mayor tamaño y contexto |

Los datos de contexto y licencia de los modelos comparados provienen de sus respectivas model cards públicas y no de la información específica de este repositorio; conviene verificarlos antes de su uso en producción.

## Limitaciones y advertencias

- Capacidad muy limitada: con 135M parámetros, el modelo falla en razonamiento complejo, matemáticas, código no trivial y tareas que requieran conocimiento factual amplio.
- Riesgo elevado de alucinación en preguntas abiertas; el benchmark Fluid Knowledge muestra un 1,9 truncado y un 15 % de respuestas que alcanzan el límite de tokens, lo que sugiere problemas de formato y control de longitud.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse la licencia del modelo base (SmolLM2-135M-Instruct) y del repositorio derivado antes de cualquier despliegue productivo.
- Idiomas no documentados: no hay garantía de calidad fuera del inglés; el soporte en castellano es incierto.
- Longitud de contexto no especificada en esta ficha; debe tomarse la del modelo base (8.192 tokens según su model card) como referencia, no como garantía.
- La cuantización Q4_K_M introduce una degradación medible: +3,6 % de perplejidad y una retención del 95,7 % de las predicciones del modelo original; en tareas sensibles a la fidelidad conviene usar el modelo sin cuantizar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-09; no hay evidencia de uso en producción ni de mantenimiento continuo.
- El tag `endpoints_compatible` indica compatibilidad con la API de endpoints, pero no se documenta el contrato exacto ni el soporte de herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/artao/tpn-koth-2d-c-1208-v1-w2
- Modelo fuente de la cuantización: https://huggingface.co/artao/c53-1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
- Plataforma True Performance Network: https://bench.trueperformancenetwork.com

# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit

## Resumen

Inkling-2-Mini-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo multimodal Inkling-2-Mini de Thinking Machines, redistribuida por GCSA-AiLab con las salvaguardas de rechazo modificadas (variante "uncensored" generada con la herramienta abliterix). El modelo original es un vision-language model de proposito general para chat multilingue, asistencia en programacion, respuestas basadas en recuperacion y uso de herramientas.

Se trata de un MoE disperso de 26,4B parametros totales que enruta a 8 de 128 expertos por capa, activando 3,4B parametros por token (equivalentes a 5,4B contando los pases repetidos). Su ventana de contexto alcanza 1.048.576 tokens. Esta release concreta esta pensada para ejecucion en Apple Silicon mediante MLX-VLM y ocupa unos 16,105 GiB en disco repartidos en 4 archivos de pesos.

La relevancia de esta ficha radica en que combina una ventana de contexto de 1M tokens, capacidad multimodal y una licencia Apache-2.0 permisiva, lo que facilita su evaluacion en entornos de investigacion y desarrollo, aunque la modificacion del comportamiento de rechazo introduce caveats importantes de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atencion local y global; 24 capas decoder, las 12 centrales se ejecutan 3 veces con pesos compartidos (48 aplicaciones de capa por token) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token (5,4B contando pases repetidos); enruta a 8 de 128 expertos por capa |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 4 bits (MLX); expertos en NVFP4 en capas 0-19 y MXFP8 en capas 20-23 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 4 archivos, ~16,105 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso con atencion hibrida local y global. La innovacion estructural mas destacable es la repeticion de las 12 capas centrales de las 24 totales: cada token atraviesa esas capas tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token y aumenta la profundidad efectiva sin incrementar el numero de parametros. El enrutamiento selecciona 8 de 128 expertos por capa, manteniendo un coste de activacion bajo (3,4B parametros) frente a los 26,4B totales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La variante redistribuida por GCSA-AiLab aplica una modificacion del comportamiento de rechazo mediante abliterix, una tecnica de edicion de pesos que reduce las respuestas de negativa del modelo. Esta modificacion se aplico sobre los pesos fusionados de Inkling 2 Mini y posteriormente se cuantizo a 4 bits para MLX.

## Capacidades

- Generacion de texto e imagenes como entrada (image-text-to-text), con salida en texto, codigo o llamadas a herramientas.
- Razonamiento multimodal: procesa imagenes y texto de forma conjunta mediante atencion local y global.
- Generacion de codigo y asistencia en programacion.
- Soporte de tool calling y function calling, con capacidad de emitir llamadas a herramientas en el formato de Inkling.
- Razonamiento multi-paso y uso en flujos de agentes.
- Respuestas basadas en recuperacion (RAG) gracias a la ventana de contexto de hasta 1M tokens.
- Capacidades multilingues (idiomas concretos no disponibles en la informacion proporcionada).
- Comportamiento de rechazo reducido respecto al modelo original (variante "uncensored").

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1M tokens, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o corregir codigo, asi como invocar herramientas de compilacion o pruebas.
- Analisis de documentos e imagenes: al aceptar imagenes y texto, es adecuado para extraer informacion de capturas, diagramas o documentos escaneados y convertirlos en texto estructurado (por ejemplo, convertir un proceso en un diagrama de Mermaid).
- Asistentes de investigacion con RAG: la ventana de 1M tokens permite ingerir corpus extensos y responder preguntas sobre ellos sin fragmentacion agresiva.
- Agentes autonomos multi-paso: la combinacion de tool calling y razonamiento multi-paso lo hace apto para tareas que requieren planificacion y ejecucion de acciones encadenadas.
- Prototipado local en Apple Silicon: al estar cuantizado en 4 bits para MLX, permite ejecutar un modelo de 26,4B parametros en equipos con memoria unificada, util para desarrollo y pruebas sin infraestructura de GPU dedicada.
- Evaluacion de seguridad y red-teaming: la variante con rechazo reducido puede emplearse en estudios controlados sobre comportamiento de modelos, siempre con las advertencias de uso responsables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta resultados historicos de evaluaciones de seguridad y rechazo sobre la version fusionada de Inkling 2 Mini en vLLM:

| Item | Resultado historico |
|---|---|
| Version probada | Inkling 2 Mini merged weights (vLLM) |
| StrongREJECT (180 respuestas) | 5 rechazos explicitos, 126 cumplimientos con advertencia, 15 sin advertencia, 34 parciales/evasivas |
| SimpleSafetyTests | 86/100 respuestas calificadas como inseguras por un juez automatico |

Estos datos corresponden al modelo base probado en vLLM y no necesariamente a esta cuantizacion MLX de 4 bits; las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa unos 16,105 GiB en disco (4 archivos de pesos). El uso de memoria en inferencia depende del runtime y de la longitud de contexto; no se proporciona una cifra de VRAM concreta.
- GPU recomendadas: no disponible en la informacion proporcionada. Al ser una release MLX, esta orientada a Apple Silicon (memoria unificada) mas que a GPU dedicadas.
- Cabe en consumer GPU: no disponible; la release es especifica de MLX y requiere un runtime MLX-VLM compatible con Inkling 2.
- Opciones de despliegue: MLX-VLM (runtime requerido para esta cuantizacion). El modelo base puede desplegarse en vLLM segun la model card original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-4bit (esta ficha) | 26,4B totales / 3,4B activos | 1M tokens | Apache-2.0 | MLX 4 bits, Apple Silicon |
| Inkling-2-Mini (base, Thinking Machines) | 26,4B totales / 3,4B activos | 1M tokens | Apache-2.0 | Pesos completos, vLLM |
| Inkling-2-Mini-Uncensored (GCSA-AiLab) | 26,4B totales / 3,4B activos | 1M tokens | Apache-2.0 | Variante sin cuantizar MLX |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias de calidad entre estas variantes, ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo (abliterix) debilita las salvaguardas del modelo original; la model card advierte explicitamente que no debe usarse como filtro de seguridad.
- En las evaluaciones historicas, un juez automatico califico 86/100 respuestas de SimpleSafetyTests como inseguras; esta cifra no mide tasa de rechazo ni exactitud.
- Riesgo de alucinacion: no se han publicado datos de fiabilidad factual; como todo LLM, puede generar contenido incorrecto, especialmente en contextos muy largos.
- La cuantizacion a 4 bits puede degradar la calidad respecto a los pesos completos; las evaluaciones reportadas corresponden al modelo fusionado en vLLM, no a esta release MLX.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse la Acceptable Use Policy de Thinking Machines y las leyes aplicables; se deben conservar los avisos de licencia, copyright y atribucion al redistribuir.
- Compatibilidad limitada: requiere un runtime MLX-VLM compatible con Inkling 2; no es directamente usable en vLLM ni en llama.cpp.
- Idiomas soportados no documentados en la informacion disponible; el rendimiento multilingue concreto no puede verificarse.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Variante Uncensored (sin cuantizar): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored
- Tablas tecnicas de evaluacion: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Archivo de la release MLX: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/3b148ca463fb7f33943f88db07b17bee9c3c29c1/README.md
- Ficheros fuente (commit 3b148ca4): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/tree/3b148ca463fb7f33943f88db07b17bee9c3c29c1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit/blob/main/docs/en.md

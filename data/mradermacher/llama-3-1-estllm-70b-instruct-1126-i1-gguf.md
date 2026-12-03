# mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF

## Resumen

Llama-3.1-EstLLM-70B-Instruct-1126 es un modelo de lenguaje de gran escala desarrollado por tartuNLP (Universidad de Tartu, Estonia) a partir de la arquitectura Llama 3.1 de Meta. Se trata de un ajuste fino especializado en estonio e ingles, orientado a instrucciones y conversacion, con 70.553.706.496 parametros totales. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, que incluye variantes con imatrix (i1) para mejorar la calidad en regimenes de baja precision.

El modelo resuelve la necesidad de un asistente conversacional de alta calidad para estonio, un idioma con recursos limitados en comparacion con lenguas mayoritarias. Al partir de Llama 3.1 70B, hereda una ventana de contexto de 128.000 tokens y capacidades multilingues, aunque el ajuste fino se centra en et y en. Es relevante para desarrolladores que necesitan desplegar un modelo de 70B en hardware de consumo mediante cuantizacion agresiva (hasta IQ2_M, 24,2 GB).

La cuantizacion i1 de mradermacher aplica una matriz de importancia (imatrix) calculada sobre el modelo base para preservar los pesos mas relevantes, lo que permite obtener ficheros GGUF de entre 24,2 GB y 42,6 GB con perdida de calidad controlada. El repositorio ocupa 227,1 GB e incluye 23 variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1; no confirmado en la model card) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | estonio (et), ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (tambien existen safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126 es un ajuste fino de Llama 3.1 70B Instruct, una arquitectura transformer decoder-only densa con 80 capas, atencion por cabezas agrupadas (GQA) y RoPE. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino.

La cuantizacion realizada por mradermacher emplea cuantizacion de tensor de salida (output_tensor_quantised) y version 2 del formato de cuantizacion, con variantes i1 que incorporan una imatrix generada a partir del modelo base. Esta imatrix guia la asignacion de bits por tensor, preservando mejor la perplejidad en cuantizaciones de 2-4 bits. El repositorio incluye el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en estonio e ingles, con ajuste a instrucciones.
- Razonamiento multi-turno y seguimiento de contexto largo (hasta 128.000 tokens segun Llama 3.1).
- Generacion de codigo y matematicas (heredado del modelo base, no verificado especificamente en la model card).
- Soporte de tool calling / function calling (heredado de Llama 3.1 Instruct; no confirmado explicitamente para este ajuste).
- Capacidades multilingues limitadas a et y en segun la model card.
- No se mencionan modos de razonamiento extendido (thinking), vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia conversacional en estonio: el modelo puede gestionar dialogos multi-turno con contexto largo gracias a los 128.000 tokens de ventana, adecuado para chatbots de atencion al ciudadano en Estonia.
- Traduccion et-en y en-et: el ajuste bilingue permite traduccion de documentos tecnicos y administrativos con terminologia especifica.
- Generacion de codigo en produccion: al heredar las capacidades de Llama 3.1 Instruct, puede integrarse en pipelines de CI/CD para autocompletado y revision de codigo, aunque el ajuste no se centro en programacion.
- Procesamiento de documentos legales estonios: la ventana de contexto larga permite analizar contratos y normativa extensa en un solo paso.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_M (24,2 GB) y Q4_K_M (42,6 GB) permiten ejecutar un modelo de 70B en GPUs de 24-48 GB de VRAM mediante llama.cpp.
- Investigacion en PLN de bajo recursos: util como modelo de referencia para experimentos con estonio en tareas de comprension y generacion.
- Resumen y extraccion de informacion: para articulos y documentos en estonio, aprovechando el contexto largo y el ajuste al idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 24,2 GB (IQ2_M) hasta 42,6 GB (Q4_K_M); las variantes Q5 y Q6 superan los 48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB para cuantizaciones altas; RTX 4090 (24 GB) solo para IQ2_M con offloading parcial.
- Cabe en GPU de consumo: RTX 3090/4090 (24 GB) con IQ2_M y offloading a RAM; RTX 6000 Ada (48 GB) para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.1-EstLLM-70B-Instruct-1126 (i1-GGUF) | 70,5B | 128k (heredado) | et, en | llama3.1 | GGUF |
| Llama-3.1-70B-Instruct (Meta) | 70,5B | 128k | multilingue | llama3.1 | safetensors, GGUF |
| Llama-3.1-EstLLM-70B-Instruct-1126 (GGUF estatico) | 70,5B | 128k | et, en | llama3.1 | GGUF |
| Modelos especializados en estonio de menor tamano (p. ej. variantes 7B-13B de tartuNLP) | 7-13B | variable | et, en | variable | safetensors, GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: heredados del corpus de Llama 3.1 y del ajuste fino estonio; no documentados en la model card.
- Riesgo de alucinacion: presente como en cualquier LLM; las cuantizaciones de 2-3 bits pueden incrementarlo.
- Limitaciones de idioma: el ajuste se centra en estonio e ingles; el rendimiento en otros idiomas puede degradarse respecto al Llama 3.1 original.
- Restricciones de licencia: Llama 3.1 Community License permite uso comercial con condiciones (atribucion, limite de 700 millones de usuarios mensuales para productos derivados, etc.).
- Caveat para produccion: las cuantizaciones IQ2 e IQ3 tienen perdida de calidad notable; para produccion se recomienda Q4_K_M o superior.
- La model card no documenta evaluaciones de seguridad ni filtros de contenido especificos.

## Enlaces

- Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF
- Modelo base: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests

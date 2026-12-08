# mradermacher/Qwopus3.5-9B-Coder-Flash-v2-GGUF

## Resumen

Qwopus3.5-9B-Coder-Flash-v2-GGUF es la distribucion en formato GGUF del modelo Jackrong/Qwopus3.5-9B-Coder-Flash-v2, un modelo de 9.197.093.888 parametros (~9,2 mil millones) orientado a generacion de codigo, razonamiento y uso de herramientas. La cuantizacion la realiza mradermacher, un publicador habitual de versiones GGUF de modelos open source, y ofrece un abanico de 12 cuantizaciones estaticas (desde Q2_K hasta f16) mas dos ficheros mmproj para el componente multimodal. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo base deriva de la familia Qwen3.5 (tag `qwen3_5`) y ha sido construido mediante fusion de LoRA (`merged-lora`) sobre un proceso de entrenamiento que incluye RL y MTP (multi-token prediction), segun las etiquetas de la model card. Soporta seis idiomas declarados (ingles, chino, coreano, japones, ruso y castellano) y capacidades multimodales (vision), ademas de tool calling y flujos de agente.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~9B con capacidades de codigo, razonamiento y vision en hardware de consumo, gracias a las cuantizaciones de 4-6 GB que caben en GPUs consumer. El repo completo ocupa 85,6 GB por incluir todas las variantes, pero el usuario descarga solo el fichero GGUF que necesite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (tag `qwen3_5`), con fusion de LoRA y MTP; incluye componente multimodal (vision) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 para vision |
| Idiomas soportados | en, zh, ko, ja, ru, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de ~9,2B parametros etiquetado como `qwen3_5`, es decir, derivado de la familia Qwen3.5. El modelo base se construyo mediante fusion de LoRA (`merged-lora`) sobre un entrenamiento que, segun las etiquetas, incluye refuerzo (RL) y prediccion multi-token (MTP). Incorpora un componente multimodal de vision, evidenciado por los ficheros `mmproj` que acompanan a las cuantizaciones. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el proceso exacto de alineacion (RLHF/DPO), por lo que esos datos deben considerarse no disponibles.

La innovacion destacable es la presencia de MTP, una tecnica de decodificacion especulativa que permite predecir varios tokens por paso y acelerar la inferencia, especialmente util en despliegues locales. La cuantizacion la realiza mradermacher con su pipeline habitual (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), que genera cuantizaciones estaticas y, en un repo separado (`-i1-GGUF`), cuantizaciones ponderadas con imatrix.

## Capacidades

- Generacion de codigo: el tag `code-generation` y el nombre "Coder" indican especializacion en tareas de programacion.
- Razonamiento: soporta modo de razonamiento (`reasoning`), presumiblemente con etiquetas think para separar el razonamiento de la respuesta final.
- Tool calling / function calling: etiqueta `tool-use`, apto para invocar funciones externas.
- Agentes y razonamiento multi-paso: etiqueta `agent`, orientado a flujos autonomos.
- Vision / multimodal: incluye ficheros mmproj, por lo que acepta imagenes como entrada.
- Multilingue: seis idiomas declarados (en, zh, ko, ja, ru, es).
- Inferencia local: optimizado para despliegue en hardware de consumo (`local-inference`).
- Prediccion multi-token (MTP): aceleracion de decodificacion.

## Casos de uso

- Asistente de programacion en local: con cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (6,8 GB) puede ejecutarse en una RTX 4090 o incluso en GPUs de 8 GB con Q3_K_M, ofreciendo autocompletado y generacion de codigo sin enviar datos a la nube.
- Agente de refactorizacion automatizada: gracias al soporte de tool calling y agente, puede integrarse en pipelines que lean repositorios, apliquen cambios y ejecuten tests mediante funciones externas.
- Revision de codigo con contexto visual: el componente de vision permite analizar capturas de pantalla de errores, diagramas de arquitectura o interfaces para sugerir correcciones.
- Atencion al cliente tecnico multilingue: los seis idiomas declarados permiten gestionar conversaciones en castellano, ingles, chino, japones, coreano y ruso con un unico modelo.
- Generacion de tests y documentacion: el modo de razonamiento ayuda a derivar casos limite y a documentar APIs a partir del codigo fuente.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_S (5,6 GB) o IQ4_XS (5,5 GB) permiten inferencia en CPU via llama.cpp con latencia aceptable para tareas por lotes.
- Prototipado de agentes con vision: combinando el GGUF principal con el mmproj-Q8_0 (0,7 GB) se puede construir un agente que interprete capturas y actue sobre ellas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~4,1 GB; Q3_K_M ~4,9 GB; IQ4_XS ~5,5 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB.
- Componente de vision: anadir ~0,7 GB (mmproj-Q8_0) o ~1,0 GB (mmproj-f16) si se usa entrada multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o f16; RTX 3090/4080 (16-24 GB) para Q6_K o Q8_0; RTX 4060 Ti 16 GB para Q6_K; GPUs de 8 GB para Q4_K_M o Q5_K_S; GPUs de 6 GB para Q3_K_M.
- Cabe en GPU consumer: si, desde GPUs de 6-8 GB con cuantizaciones Q3-Q5.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de endpoints (`endpoints_compatible`). Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la presencia de MTP sugiere aceleracion en decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwopus3.5-9B-Coder-Flash-v2-GGUF | ~9,2B | no disponible | Apache 2.0 | GGUF | Vision, tool use, agente, MTP |
| Qwen2.5-Coder-7B-Instruct | ~7,6B | 32K (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Sin vision; referencia en codigo |
| Llama-3.1-8B-Instruct | ~8B | 128K (segun model card oficial) | Llama 3.1 Community | safetensors, GGUF | Sin especializacion en codigo |
| DeepSeek-Coder-V2-Lite | ~16B (MoE, 2,4B activos) | 128K (segun model card oficial) | DeepSeek License | safetensors, GGUF | MoE, mayor contexto |

La comparativa se basa en caracteristicas publicas de esos modelos; los datos de contexto de Qwopus no estan disponibles, por lo que la comparacion en ese eje queda incompleta.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar los sesgos de los corpus de entrenamiento de Qwen3.5.
- Riesgo de alucinacion: inherente a los modelos de ~9B; el modo de razonamiento puede mitigarlo parcialmente pero no lo elimina.
- Longitud de contexto: no declarada; conviene verificarla empiricamente antes de disenar flujos con documentos largos.
- Idiomas: aunque se declaran seis, el soporte real de castellano, coreano y ruso puede ser desigual frente a ingles y chino.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (Jackrong/Qwopus3.5-9B-Coder-Flash-v2) por si anade restricciones.
- Cuantizaciones de baja calidad: Q3_K_M y Q2_K degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Vision: requiere cargar el fichero mmproj junto al GGUF principal; no todos los runtimes lo soportan de forma estable.
- Modelo derivado: al ser una fusion de LoRA sobre Qwen3.5, puede heredar limitaciones del modelo base no documentadas aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-Flash-v2-GGUF
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-Flash-v2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwopus3.5-9B-Coder-Flash-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

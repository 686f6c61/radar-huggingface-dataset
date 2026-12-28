# mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1 es un modelo multimodal (LLM con capacidades de vision y OCR) de 0,8B de parametros obtenido mediante tecnicas de model merging sobre Qwen3.5, un proceso que combina diez especializaciones (razonamiento, codigo, matematicas, OCR, comprension de interfaces graficas y razonamiento espacial entre otras) en un unico checkpoint compacto. Lo publica inclusionAI como modelo base y mradermacher distribuye esta version cuantizada en formato GGUF, pensada para ejecucion en dispositivos de borde y hardware de consumo.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal y multilingue (ingles y chino) con apenas 0,5-0,9 GB en disco segun la cuantizacion, manteniendo la licencia Apache 2.0 heredada del modelo original. Su tamano, inferior a los 773 millones de parametros reales, lo hace apto para entornos con poca VRAM, integracion en aplicaciones de escritorio y pipelines de extraccion de informacion sobre imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, no confirmada como MoE) |
| Parametros totales | 772.845.888 (aproximadamente 0,8B, dato del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, y proyeccion multimodal mmproj en f16 y Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantizacion estatica); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base es `inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1`, un checkpoint derivado de la familia Qwen3.5 de 0,8B combinado mediante tecnicas de model merging (documentadas en el paper arXiv 2612.38977, etiquetas `uni-merge`, `calibflow`, `model-merging`). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Los tags indican que el proceso de merge busca integrar diez competencias distintas (general-10in1): razonamiento, programacion, matematicas, OCR, uso de interfaces graficas, razonamiento espacial y capacidades multimodales. La version GGUF incluye archivos mmproj (`mmproj-f16` de 0,3 GB y `mmproj-Q8_0` de 0,2 GB) que aportan la proyeccion visual a un backbone de lenguaje en formato llama.cpp. mradermacher realizo cuantizacion estatica (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) sin cuantizacion mediantizada; para versiones con imatrix remite a `Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas matematicos (segun la etiqueta `math`).
- Programacion y generacion de codigo (etiqueta `coding`).
- Vision por computador multimodal: descripcion de imagenes, comprension visual (etiqueta `vlm`, `mllm`).
- OCR: extraccion de texto de imagenes (etiqueta `ocr`).
- Comprension de interfaces graficas (etiqueta `gui`).
- Razonamiento espacial (etiqueta `spatial-reasoning`).
- Capacidad conversacional (`conversational` en metadatos).
- Compatibilidad con `endpoints_compatible` del Hub.
- No consta soporte explicito de tool calling ni de modos think en la informacion disponible.

## Casos de uso

- Extraccion de texto en capturas y documentos: usar la proyeccion mmproj junto con el LLM para transcribir y estructurar contenido OCR en facturas, recibos o tickets desde un dispositivo con poca RAM.
- Automatizacion de escritorio y agentes sobre GUI: por su entrenamiento en comprension de interfaces, puede describir capturas de pantalla y asistir en tareas de navegacion o clics asistidos.
- Asistente de programacion ligero local: el modelo cubre generacion de codigo con cuantizacion Q4_K_M en ~0,6 GB, adecuado para autocompletado dentro de IDE sin servidor.
- Tutoria educativa de matematicas: responde problemas paso a paso en ingles o chino, util para aplicaciones sin conexion en tabletas o portatiles.
- Chat multilingue embebido: gestionar conversaciones en ingles y chino dentro de aplicaciones moviles o de escritorio que no pueden enviar datos a la nube.
- Analisis visual de formularios: combinar OCR y razonamiento para validar campos de formularios escaneados en un pipeline local.
- Prototipado rapido de demos multimodales: ejecutar con llama.cpp o Ollama en portatiles modestos para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-0,9 GB para los ficheros de cuantizacion (Q2_K a Q8_0); anadir 0,2-0,3 GB para el mmproj en tareas de vision. En F16 ocupa 1,7 GB.
- GPU recomendadas: cabe en GTX 1650, RTX 3050/3060/4060, RTX 4090 y superiores; tambien en Apple Silicon y CPU con llama.cpp.
- Cabe en consumer GPU de gama baja y muy baja: si, dado que incluso en F16 no llega a 2 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, y cualquier motor compatible GGUF; el modelo original en safetensors es apto para transformers con vLLM o TGI, aunque vLLM no soporta GGUF de forma generalizada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1 (GGUF) | 0,77B | No disponible | Si (mmproj) | Apache 2.0 | HF (mradermacher, inclusionAI) |
| Qwen3.5-0.8B base | ~0,8B | No disponible | No confirmado | Apache 2.0 (heredada) | HF |
| Qwen2.5-0.5B | 0,49B | 32K (serie Qwen2.5) | No | Apache 2.0 | HF |
| SmolVLM-256M | 0,26B | 2K-8K (segun configuracion) | Si | Apache 2.0 | HF |

La comparativa detallada con benchmarks no esta disponible en la informacion proporcionada; los datos de los modelos alternativos reflejan caracteristicas publicas conocidas de sus familias.

## Limitaciones y advertencias

- Tamano muy reducido (0,8B): la calidad en tareas complejas (razonamiento largo, codigo avanzado, matematicas competitivas) sera notablemente inferior a modelos de 7B o mas.
- Alucinacion probable en OCR y vision con imagenes ruidosas, tipografias pequenas o idiomas distintos del ingles y chino.
- Cobertura linguistica limitada a ingles, chino y "multilingue" generico; el soporte real de espanol no esta verificado.
- La longitud de contexto no esta publicada; no se deben asumir ventanas largas.
- Es un modelo derivado de merging: puede presentar degradaciones por interferencia entre las diez especializaciones combinadas y requerir validacion por tarea.
- Las cuantizaciones Q2_K-Q3_K degradan notablemente la calidad en modelos tan pequenos; se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de inclusionAI y conviene revisar sus condiciones adicionales si las hubiera.
- No hay evidencia de soporte de tool calling o function calling; no asumir capacidades agenticas.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-i1-GGUF
- Pagina de ayuda del autor: https://hf.tst.eu/model#Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF
- Paper arXiv citado en etiquetas: https://arxiv.org/abs/2612.38977
- Guia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes sobre solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

# IteraCompute/Qwen3-VL-32B-Instruct-NVFP4

## Resumen

IteraCompute/Qwen3-VL-32B-Instruct-NVFP4 es una cuantizacion de precision mixta en formato NVFP4 (W4A16) del modelo Qwen/Qwen3-VL-32B-Instruct, un modelo denso multimodal de 32.000 millones de parametros desarrollado por Alibaba Qwen para tareas de imagen-texto a texto. La cuantizacion, realizada por IteraCompute, reduce el peso del checkpoint de 62,13 GiB en BF16 a 20,36 GiB (un 67,2% menos), lo que permite desplegar un modelo de 32B en una unica GPU de 24-32 GB como la RTX 5090, la RTX 4090 o una A100 de 40 GB.

La relevancia de esta version radica en que mantiene en BF16 nativo todos los modulos sensibles del modelo: los 351 tensores del codificador de vision y del DeepStack Merger, los 152K tokens de embedding sin atar, la cabeza de salida y las 128 QK-Norms y Layer Norms. Solo se cuantizan las 448 proyecciones lineales 2D con NVFP4 E2M1 (group_size=16), escalas FP8-E4M3 por bloque y una escala global FP32, alcanzando un SQNR medio de 20,464 dB.

El modelo base Qwen3-VL-32B-Instruct esta orientado a comprension visual de alta resolucion, OCR, grounding de interfaces graficas (GUI agent) y comprension de video, con soporte multilingue (ingles, chino y otros idiomas). La licencia Apache-2.0 se mantiene en la version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3VLForConditionalGeneration): 64 capas de texto densas, hidden_size=5120, intermediate_size=25600, codificador de vision con DeepStack Merger |
| Parametros totales | 32B (modelo base); 448 proyecciones lineales cuantizadas + modulos BF16 preservados; el recuento de parametros del repo no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos E2M1 con group_size=16, escalas FP8-E4M3 por bloque y weight_global_scale FP32; modulos sensibles en BF16 nativo |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 5 shards, 1.954 tensores; libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de Qwen con 64 capas de texto (hidden_size=5120, intermediate_size=25600) y un codificador de vision con DeepStack Merger compuesto por 351 tensores. La cuantizacion de IteraCompute se aplico unicamente a las 448 proyecciones lineales 2D (16,35 GiB), dejando 4,01 GiB en BF16 nativo: los 351 tensores del codificador de vision y del merger, los 152K tokens de embed_tokens y lm_head sin atar, y las 128 QK-Norms y Layer Norms. Esta proteccion selectiva busca evitar ruido de cuantizacion en OCR fino, coordenadas espaciales, grounding de GUI y graficos densos.

La cuantizacion utiliza NVFP4 E2M1 con group_size=16, escalas FP8-E4M3 por bloque y una escala global FP32 por peso, con escalas globales co-fusionadas para carga limpia en vLLM en las 64 capas densas. El resultado es un SQNR medio de 20,464 dB (minimo 20,42 dB, RMSE aproximado del 9,48%). El artefacto se construyo desde el commit fijado 0cfaf48183f594c314753d30a4c4974bc75f3ccb mediante cuantizacion en streaming, con preflight estructural (scripts/validate_artifact.py), SHA256SUMS y quantization-run.json. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Comprension visual de alta resolucion y OCR, con el codificador de vision preservado en BF16 para evitar perdida de fidelidad.
- Grounding espacial y coordinacion de elementos en imagenes, orientado a agentes de interfaz grafica (GUI agent).
- Comprension de video y de graficos densos (etiquetas gui-agent, ocr, vision).
- Razonamiento multimodal y conversacion multi-turno (etiqueta conversational).
- Capacidades multilingues en ingles, chino y otros idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio y otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos y OCR de alta fidelidad: el modelo puede extraer texto, tablas y graficos de imagenes de documentos escaneados. Al mantener el codificador de vision en BF16 nativo, evita el ruido de cuantizacion en caracteres pequenos y coordenadas, lo que es critico para facturas, formularios y documentos tecnicos.
- Automatizacion de interfaces graficas (GUI agent): el modelo puede localizar botones, campos y elementos de una captura de pantalla y devolver coordenadas para ejecutar acciones. El grounding espacial preservado en BF16 reduce errores de localizacion, y el despliegue en una unica GPU de 24-32 GB hace viable ejecutarlo en estaciones de trabajo.
- Analisis de graficos y dashboards: la comprension de graficos densos y la lectura de ejes y leyendas se benefician de la preservacion del codificador de vision. Se usa para resumir informes visuales o extraer series de datos de imagenes.
- Comprension de video para revision de contenido: el modelo base soporta video; la cuantizacion permite procesar fotogramas en una GPU consumer o de gama profesional sin necesitar un A100 de 80 GB.
- Asistente multimodal en escritorio: integrable en aplicaciones de escritorio (por ejemplo, el harness IteraBot Desktop mencionado por el autor) para describir imagenes, responder preguntas sobre capturas y asistir en tareas visuales locales con privacidad de datos.
- Servicio de inferencia economico con vLLM: el formato compressed-tensors NVFP4 carga en vLLM sin avisos en las 64 capas densas, lo que permite servir un modelo de 32B multimodal en una RTX 5090 o A100 de 40 GB con un coste de VRAM un 67,2% inferior al BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento proporcionado es la fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de proyecciones lineales | 20,464 dB |
| SQNR minimo | 20,42 dB |
| RMSE aproximado | 9,48% |
| Tamano del checkpoint | 20,36 GiB (21,86 GB) |
| Reduccion frente a BF16 (62,13 GiB) | -67,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 20,36 GiB; con overhead de activaciones y cache KV, el autor indica que cabe en 1x 24-32 GB.
- GPU recomendadas: RTX 5090 (Blackwell, soporte nativo NVFP4), RTX 4090, A100 de 40 GB. El modelo base en BF16 requeria 1x 80 GB A100/H100 o 2x 48 GB.
- Cabe en GPU consumer: si, en RTX 5090 y RTX 4090 (24 GB) segun el autor.
- Opciones de despliegue: vLLM (libreria declarada, con escalas globales co-fusionadas para carga limpia en las 64 capas densas). Otras opciones (llama.cpp, Ollama, TGI) no estan confirmadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-VL-32B-Instruct (BF16) | 32B denso | No disponible | 62,13 GiB | Apache-2.0 | Hugging Face |
| IteraCompute/Qwen3-VL-32B-Instruct-NVFP4 (este) | 32B denso cuantizado | No disponible | 20,36 GiB | Apache-2.0 | Hugging Face, vLLM |
| IteraCompute/Qwen3-VL-32B-Instruct-MXFP4 | 32B denso cuantizado | No disponible | ~19,3 GiB | Apache-2.0 | Hugging Face, vLLM, Marlin, ROCm |

La version NVFP4 ofrece mayor fidelidad (SQNR 20,464 dB con group_size=16 y escalas FP8-E4M3) y esta optimizada para NVIDIA Blackwell (RTX 5090, PRO 6000, B200). La version MXFP4, gemela del mismo autor, prioriza versatilidad entre GPUs (Blackwell, Hopper/Ampere con Marlin y AMD ROCm) con un tamano ligeramente menor. No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas frente a otros modelos multimodales de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; el modelo hereda los sesgos del modelo base Qwen3-VL-32B-Instruct.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo modelo generativo multimodal, puede producir descripciones o transcripciones inexactas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta indicada; los idiomas declarados son ingles, chino y multilingue, sin garantia de cobertura de todos los idiomas.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y sin restricciones copyleft; se mantiene la licencia del modelo base.
- Caveats para produccion: la cuantizacion NVFP4 esta orientada a GPUs NVIDIA Blackwell con soporte nativo; en hardware sin soporte NVFP4 el rendimiento puede degradarse o requerir kernels de emulacion. El recuento de parametros del repo no esta verificado. La cuantizacion introduce un RMSE aproximado del 9,48% en las proyecciones lineales, aunque los modulos sensibles (vision, embeddings, normas) se preservan en BF16. No se han publicado evaluaciones de tareas que confirmen la perdida de calidad frente al BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Qwen3-VL-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Version gemela MXFP4: https://huggingface.co/IteraCompute/Qwen3-VL-32B-Instruct-MXFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/

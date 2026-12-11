# gizai/Qwen3-VL-32B-L50-Gizlang-Q4

## Resumen

Qwen3-VL-32B-L50-Gizlang-Q4 es un paquete preconvertido del modelo multimodal Qwen/Qwen3-VL-32B-Instruct, publicado por el usuario gizai. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del checkpoint original de Qwen a un formato propietario denominado gizlang.llm.2, pensada para servir como codificador de texto e imagen compartido en pipelines de generación de vídeo e imagen. El paquete contiene las primeras 50 capas del transformer en formato k4/k6 más una torre de visión de 356 MB, con un total declarado de 14.747.845.120 parámetros y un tamaño de repositorio de 15 GB, frente a los aproximadamente 66 GB del checkpoint BF16 original.

La relevancia del artefacto reside en su función práctica: permite desplegar un codificador multimodal de gran tamaño sin duplicar el checkpoint completo en cada GPU, sirviendo tanto a modelos de vídeo (MiniMax-H3) como a modelos de imagen y edición multirreferencia (MiniMax-H3-Image) mediante una API compatible con OpenAI en el endpoint de embeddings. El modelo base Qwen3-VL-32B-Instruct aporta arquitectura transformer multimodal con torre de visión, y la conversión de gizai está orientada a la pila de ejecución Gizlang, que prescinde de Python, PyTorch y CUDA toolkit.

La licencia declarada es Apache-2.0, heredada del modelo base. El soporte de idiomas indicado en la model card es inglés, chino, coreano, japonés y multilingüe. La ficha siguiente describe el artefacto tal como está documentado, distinguiendo lo que corresponde al modelo base de lo que es específico de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con torre de visión; conversión parcial de las primeras 50 capas en formato k4/k6 |
| Parametros totales | 14.747.845.120 (según safetensors del paquete convertido) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q4 (denominado k4 en la model card); se menciona también k6 en el formato de las capas |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; paquete propietario gizlang.llm.2 |
| Modelo base | Qwen/Qwen3-VL-32B-Instruct (relación: quantized) |
| Tamaño del repositorio | 15,0 GB |
| Torre de visión | 356 MB |
| Pipeline declarado | feature-extraction |
| Descargas | 46 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-32B-Instruct es un transformer multimodal de la familia Qwen3-VL, con una torre de visión acoplada a un decodificador de lenguaje. La conversión de gizai no reentrena el modelo: toma el checkpoint original y lo transforma a un formato propietario denominado gizlang.llm.2, conservando las primeras 50 capas del transformer en un formato de carriles warp k4/k6 y una torre de visión de 356 MB. El resultado ocupa 14,96 GB, aproximadamente 4,4 veces menos que el checkpoint BF16 de referencia de unos 66 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card del paquete convertido no documenta el proceso de entrenamiento del modelo original, y tampoco describe innovaciones técnicas del propio Qwen3-VL más allá de la mención a la torre de visión y la naturaleza multimodal. La innovación destacable de este artefacto es de despliegue, no de entrenamiento: el formato k4/k6 y el streaming automático de bloques VRAM/RAM de la pila Gizlang permiten ejecutar el codificador en GPUs de 8 GB sin flags de lowvram, y servirlo de forma compartida entre varios modelos de generación mediante el endpoint de embeddings.

## Capacidades

- Extracción de características y embeddings multimodales (texto e imagen) mediante `POST /v1/embeddings` compatible con OpenAI.
- Codificación de texto e imagen para acondicionamiento de pipelines de generación de vídeo e imagen.
- Codificación de imágenes de referencia con caché de embeddings de visión por SHA-256 en RAM del host.
- Soporte multilingüe declarado: inglés, chino, coreano, japonés y multilingüe.
- Servicio compartido entre varios modelos downstream (h3 para vídeo, h3-image para imagen y edición).
- Ejecución sin Python, sin PyTorch, sin ComfyUI y sin CUDA toolkit, mediante la pila Gizlang.
- Streaming automático de bloques VRAM/RAM para ajustar el modelo a GPUs de 8 GB.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking, audio ni generación de texto libre como tales; el pipeline declarado es feature-extraction.

## Casos de uso

- Servidor de acondicionamiento compartido para generación de vídeo: el codificador se sirve en un puerto y los modelos de vídeo (MiniMax-H3) lo consultan para obtener embeddings de texto, evitando cargar un codificador de 66 GB en cada GPU del clúster.
- Generación y edición de imagen multirreferencia: el mismo servidor atiende a MiniMax-H3-Image con hasta 16 imágenes de referencia, usando la caché de embeddings de visión por SHA-256 para no recomputar referencias repetidas.
- Despliegue en GPUs de consumo: con streaming automático de bloques, el codificador funciona en una RTX 4060 Laptop de 8 GB, lo que permite montar pipelines de vídeo e imagen en equipos de gama media sin OOM.
- Evaluación de pipelines de difusión sin Python: investigadores que quieran probar modelos de vídeo e imagen con una sola CLI (`giz video`, `giz image`) pueden usar este paquete como codificador de referencia sin instalar PyTorch ni ComfyUI.
- Extracción de embeddings para búsqueda o recuperación multimodal: al declarar pipeline feature-extraction y exponer un endpoint de embeddings, puede emplearse para indexar texto e imágenes en sistemas de recuperación.
- Prototipado de aplicaciones de edición de imagen con referencias: estudios pequeños pueden servir el codificador en local y encadenar ediciones con referencias sin depender de servicios en la nube ni de telemetría.
- Sustitución de un codificador BF16 en producción: equipos que ya usan Qwen3-VL-32B-Instruct como codificador pueden reducir el espacio en disco y la VRAM necesaria adoptando este paquete preconvertido.

## Benchmarks y rendimiento

La model card incluye mediciones de la pila Gizlang sobre pipelines completos de generación, no benchmarks académicos del codificador. Se reproducen a continuación los datos publicados, que corresponden a los modelos downstream y no al codificador aislado.

| Modelo | Carga | Hardware | Gizlang | Baseline | Nota |
|---|---|---|---|---|---|
| MiniMax-H3 (vídeo + audio) | 832×480, 124 frames, 6 pasos | RTX 4070 Ti SUPER (16 GB) | 31,5 s | WanGP: 85 s | 2,70× más rápido |
| MiniMax-H3 (vídeo + audio) | 832×480, 124 frames, 6 pasos | RTX 4060 Laptop (8 GB) | 113,7 s en caliente (125,2 s en frío) | OOM en baseline | Funciona en 8 GB |
| FastH3 Omni (Ref2VA) | 832×480, 107 frames, 1 referencia | RTX 4090 / RTX 4070 Ti SUPER | 18,9 s / 29,3 s | no disponible | 8 pasos destilados |
| LTX-2.5 Distilled | 832×480, 97 frames | RTX 4070 Ti SUPER / RTX 4060 | 16,9–17,3 s / 43–47 s | no disponible | Streaming en 8 GB |
| FLUX.3 [klein] | 1024×1024, 16 pasos | RTX 4080 SUPER (16 GB) | 0,04 s TE · 1,95 s con caché · 2,33 s INT4 | ComfyUI: 0,19 s TE · 3,31 s | 4,75× más rápido en TE |
| FLUX.3 [klein] edición multirref | 1248×832, 1–2 referencias | RTX 4080 SUPER (16 GB) | 4,25 s / 6,86 s | ComfyUI: 6,63 s / 11,77 s | 1,56× / 1,72× más rápido |
| Z-Image Turbo | 1024×1024, 8 pasos | RTX 4060 Laptop (8 GB) | 9,0–9,5 s en caliente | no disponible | 10,8 s en 16 GB |
| Krea 2 Turbo | 1024×1024, 8 pasos | RTX 4060 Laptop (8 GB) | 15–17 s en caliente | no disponible | Comparte TE Qwen3-VL-4B con FLUX.3 |
| Ming-Image 0.2 Design | 1024×1024, 12 pasos | GPU NVIDIA 8 GB+ | 3 s TE en frío | no disponible | Streaming INT4/INT8 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) del codificador en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 14,96 GB en disco; con streaming automático de bloques VRAM/RAM puede ejecutarse en GPUs de 8 GB. Para mantenerlo íntegro en VRAM se necesitan al menos 16 GB, y con holgura 24 GB o más.
- GPU recomendadas: RTX 4090, RTX 4080 SUPER, RTX 4070 Ti SUPER para ejecución completa; RTX 4060 Laptop (8 GB) funciona con streaming. A100 y H100 son adecuadas para servicio de alta concurrencia, aunque no se documentan cifras concretas para ellas.
- Cabe en GPU de consumo: sí, en RTX 4060 Laptop de 8 GB con streaming; en 16 GB (RTX 4070 Ti SUPER, RTX 4080 SUPER) sin problemas.
- Opciones de despliegue: pila Gizlang mediante `giz serve --text h3=... --text h3-image=... --port 8091`, con endpoint compatible con OpenAI `POST /v1/embeddings`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Instalación: `npm install -g @gizai/cli` o binario directo desde `gizstack.com/install`; descarga del paquete con `hf download`.
- Latencia y throughput: la model card reporta 0,04 s de codificador de texto en FLUX.3 [klein] sobre RTX 4080 SUPER y 3 s de arranque en frío del codificador en Ming-Image 0.2 Design. No se publican cifras de throughput del codificador aislado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-32B-L50-Gizlang-Q4 (este) | 14.747.845.120 en el paquete convertido | no disponible | Apache-2.0 | safetensors / gizlang.llm.2 | 50 capas + torre de visión, 15 GB, orientado a codificador compartido |
| Qwen/Qwen3-VL-32B-Instruct (base) | 32B (según denominación) | no disponible | Apache-2.0 | safetensors BF16 | Checkpoint completo de unos 66 GB, requiere PyTorch |
| Qwen3-VL-4B (usado por Krea 2 Turbo y FLUX.3) | 4B | no disponible | Apache-2.0 | safetensors | Codificador más pequeño, menor calidad potencial, menor huella |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La comparación se limita a parámetros, tamaño, licencia y formato de despliegue.

## Limitaciones y advertencias

- El paquete contiene solo las primeras 50 capas del transformer original; no es un checkpoint completo y no debe esperarse que reproduzca el comportamiento íntegro de Qwen3-VL-32B-Instruct como modelo generativo.
- El pipeline declarado es feature-extraction: está pensado como codificador, no como modelo de chat o generación de texto.
- El formato gizlang.llm.2 es propietario y requiere la pila Gizlang; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers estándar.
- Las herramientas `@giz/llm` y `@giz/ai-media` son binarios cerrados gratuitos, aunque el compilador, runtime y CLI sean Apache-2.0; esto introduce dependencia de un proveedor y de binarios no auditables.
- Los modelos downstream (MiniMax-H3, MiniMax-H3-Image, FLUX.3, etc.) se descargan por separado y están sujetos a sus propias licencias y términos territoriales, que pueden restringir el uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible para este paquete; heredables del modelo base Qwen3-VL-32B-Instruct, pero sin datos concretos publicados aquí.
- Idiomas: la model card declara en, zh, ko, ja y multilingual; no se menciona el español entre los idiomas soportados.
- Longitud de contexto: no disponible; conviene verificar en la documentación del modelo base antes de usarlo con entradas largas.
- Cifras de rendimiento de la model card proceden del autor y no han sido verificadas de forma independiente; tómense como orientativas.
- El repositorio tiene 46 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/gizai/Qwen3-VL-32B-L50-Gizlang-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Repositorio del toolchain Gizlang: https://github.com/gizai/gizlang
- Sitio de Gizlang: https://giz.ai
- Instalador: https://gizstack.com/install
- Paquete relacionado Ming-Image 0.2 Design: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-Gizlang-INT4

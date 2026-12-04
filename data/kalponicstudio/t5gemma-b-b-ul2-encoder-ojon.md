# KalponicStudio/T5Gemma-B-B-UL2-Encoder-Ojon

## Resumen

T5Gemma-B-B-UL2-Encoder-Ojon es un checkpoint de codificador de texto comprimido en INT8, derivado de google/t5gemma-b-b-ul2 y empaquetado con la herramienta Ojon. Lo publica KalponicStudio como artefacto auxiliar para flujos locales de imagen y video en ComfyUI, no como modelo generativo autonomo. El problema que aborda es el coste de almacenamiento y memoria de los codificadores de texto que acompanan a los pipelines de difusion: al eliminar el decodificador y cuantizar a INT8 los pesos del codificador, el artefacto pasa de 567,42 MB en BF16 a 371,83 MB, un 34,5% menos.

El modelo base es T5Gemma-B-B-UL2, una variante encoder-decoder de la familia T5Gemma de Google que combina el preentrenamiento de Gemma con el paradigma de denoising de T5 y el objetivo UL2. De ese modelo se conserva unicamente la torre del codificador con sus bloques transformer; el decodificador se descarta, lo que reduce el paquete completo original de 1,187 GB en un 68,7%.

Es relevante ahora porque permite ejecutar condicionamiento de texto en CPU dentro de ComfyUI con una fidelidad muy alta respecto al codificador BF16 original: el autor reporta similitud coseno de 0,999851 a 0,999947 sobre cuatro prompts. No obstante, es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, y no debe confundirse con un sustituto de UMT5 u otros codificadores de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (torre del codificador de T5Gemma-B-B-UL2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 en las capas del codificador (cuantizacion mixta por capas, no INT8 completo) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos en ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (371.834.247 bytes) |

## Arquitectura y entrenamiento

El checkpoint deriva del codificador de google/t5gemma-b-b-ul2, un modelo encoder-decoder de la familia T5Gemma que aplica el objetivo de denoising de T5 sobre la pila de Gemma y el marco UL2. En este artefacto se retienen los bloques transformer del codificador y se descarta por completo el decodificador, de modo que el resultado es un codificador de texto puro orientado a producir embeddings de condicionamiento.

La modificacion introducida por Ojon es exclusivamente de formato de almacenamiento: cuantiza a INT8 los pesos del codificador y anade metadatos de precision mixta por capa. No hay reentrenamiento, fine-tuning ni cambios en los datos de entrenamiento originales, y el autor lo declara explicitamente: "Ojon modifies the storage format; the original model terms apply". El checkpoint conserva los metadatos de cuantizacion que un loader compatible (tipo CLIP STABLE_AUDIO) propaga al cargar el modelo. Se documentan los hashes SHA-256 de entrada (1e1eba25...) y salida (c9dea4d7...) para trazabilidad.

## Capacidades

- Codificacion de texto para condicionamiento: transforma prompts en embeddings utilizables por pipelines de difusion de imagen y video en ComfyUI.
- Inferencia en CPU: el autor valida el condicionamiento nativo en CPU dentro de ComfyUI.
- Integracion con ComfyUI: se carga desde ComfyUI/models/text_encoders con un loader T5Gemma compatible (tipo CLIP STABLE_AUDIO).
- Integracion en Python: deteccion de cuantizacion por capa mediante comfy.utils.detect_layer_quantization y paso de quantization_metadata en model_options a comfy.sd.load_clip.
- Fidelidad de embeddings: similitud coseno de 0,999851 a 0,999947 frente al codificador BF16 en cuatro prompts de prueba.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni vision: es un codificador, no un modelo generativo.

## Casos de uso

- Condicionamiento de texto en ComfyUI en CPU: cargar el safetensors en ComfyUI/models/text_encoders y usarlo como codificador en grafos de difusion, aprovechando que el autor valido el condicionamiento nativo en CPU con alta similitud frente a BF16.
- Reduccion de huella en disco en despliegues locales: sustituir el codificador BF16 de 567,42 MB por este artefacto de 371,83 MB cuando el espacio o el ancho de banda de carga sean limitados, manteniendo los bloques transformer.
- Pipelines de video con requisitos de memoria ajustados: el autor probo un piloto de 4 segundos con LongCat en una Intel Arc Pro B60 usando una clave de alineacion Porosh V4 separada, tokenizer y condicionamiento cacheado, con aceptacion visual; util como referencia para experimentar con codificadores ligeros en video local.
- Integracion programatica en scripts Python sobre ComfyUI: usar detect_layer_quantization y model_options para cargar el checkpoint en herramientas propias que ya dependan de comfy.sd.load_clip.
- Archivado y distribucion de artefactos de codificador: al incluir hashes SHA-256 de entrada y salida, sirve para verificar la integridad de un codificador comprimido en entornos con control de cadena de suministro.
- Pruebas de paridad de embeddings: comparar la salida de este checkpoint INT8 con el codificador BF16 en tareas de evaluacion de similitud coseno para decidir si la compresion es aceptable en un flujo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una metrica de fidelidad interna: similitud coseno de 0,999851 a 0,999947 entre este checkpoint INT8 y el codificador BF16 sobre cuatro prompts, medida en condicionamiento CPU nativo de ComfyUI. No hay datos de MMLU, HumanEval, GSM8K ni de calidad de generacion, y el autor advierte que el piloto con LongCat no establece paridad amplia de calidad ni paridad de lip-sync en CUDA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto pesa 371,83 MB en disco y el autor valida inferencia en CPU, por lo que la huella en memoria es reducida frente al BF16 de 567,42 MB.
- GPU recomendadas: no disponible; el unico hardware mencionado en la model card es una Intel Arc Pro B60 para el piloto de video, no para el codificador en si.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint, aunque no se documentan requisitos minimos.
- Opciones de despliegue: ComfyUI (loader T5Gemma tipo CLIP STABLE_AUDIO) e integracion Python via comfy.sd.load_clip. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T5Gemma-B-B-UL2-Encoder-Ojon (este) | Codificador INT8 empaquetado | 371,83 MB | no disponible | Gemma | Hugging Face, 0 descargas |
| google/t5gemma-b-b-ul2 (base) | Encoder-decoder completo | no disponible | no disponible | Gemma | Hugging Face (modelo original) |
| Codificador BF16 empaquetado (fuente Comfy-Org/stable-audio-3) | Codificador BF16 | 567,42 MB | no disponible | Gemma | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes mas alla de la similitud coseno reportada. No hay informacion sobre alternativas como UMT5 en la documentacion proporcionada, salvo la advertencia del autor de no sustituir directamente por UMT5.

## Limitaciones y advertencias

- No es un modelo generativo: es un codificador de texto; no produce texto, codigo ni respuestas.
- No es un INT8 completo: se conservan los bloques transformer y la cuantizacion es mixta por capas; el autor lo advierte explicitamente.
- No sustituye a UMT5 ni a otros codificadores: la model card prohibe la sustitucion directa.
- La clave de alineacion LongCat y la conversion del tokenizer son artefactos separados que no se incluyen.
- El piloto con LongCat no demuestra compatibilidad directa con LongCat, paridad amplia de calidad ni paridad de lip-sync en CUDA.
- La validacion de fidelidad se limita a cuatro prompts; no hay evaluacion a gran escala.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Licencia Gemma: el uso comercial queda sujeto a los terminos de Google en ai.google.dev/gemma/terms; los terminos del modelo original aplican.
- Artefacto de nicho con cero descargas y cero likes: sin validacion comunitaria independiente.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de embeddings de baja calidad en dominios no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/KalponicStudio/T5Gemma-B-B-UL2-Encoder-Ojon
- Modelo base: https://huggingface.co/google/t5gemma-b-b-ul2
- Fuente empaquetada exacta: https://huggingface.co/Comfy-Org/stable-audio-3/blob/75aad8836271cb5a5123fb58304fae5d3bb4b0f9/text_encoders/t5gemma_b_b_ul2.safetensors
- Repositorio Ojon: https://github.com/jony100200/Ojon
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms

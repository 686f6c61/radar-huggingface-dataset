# litetune/internvl3-1b-onnx-genai

## Resumen

InternVL3-1B es el modelo de 1.000 millones de parametros de la serie multimodal InternVL3 de OpenGVLab. Combina una torre de vision InternViT con un modelo de lenguaje Qwen2.5 y procesa imagenes, video y texto intercalados para producir respuestas en texto. Esta ficha cubre la conversion y cuantizacion que el proyecto litetune publica en `litetune/internvl3-1b-onnx-genai`, pensada para ejecutar el modelo en dispositivo con ONNX Runtime GenAI.

El repositorio contiene tres carpetas de pesos exportados (`cpu-int8`, `webgpu-fp16` y `webgpu-int8`), cada una con el codificador visual incluido, para CPU y para GPU mediante WebGPU. El objetivo es doble: permitir ejecucion local en portatiles, moviles y navegadores sin pila de PyTorch, y demostrar que la cuantizacion no degrada de forma medible la calidad del modelo original.

Su relevancia ahora es practica: se publica con una verificacion cuantitativa sobre 500 imagenes del conjunto VizWiz y con booleanos de comprobacion (sha256, intervalos de confianza de McNemar), lo que permite auditar la fidelidad de la conversion antes de integrarla en una aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: torre de vision InternViT + modelo de lenguaje Qwen2.5 (Transformer) |
| Parametros totales | ~1.000 millones (modelo de 1B de la familia InternVL3; el desglose vision/lenguaje no se detalla) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 4096 tokens en el ejemplo de uso (`max_length=4096`), que incluye prompt, tokens de imagen y respuesta |
| Tipos de cuantizacion | int8 (carpetas `cpu-int8` y `webgpu-int8`), fp16 (carpeta `webgpu-fp16`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Otra (`license: other`, `license_name: qwen`, con archivo LICENSE en el repositorio) |
| Formato de pesos | ONNX (`model.onnx` y `model.onnx.data`) para ONNX Runtime GenAI 0.20.0 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un ensamblaje multimodal tipico de la serie InternVL3: un codificador de vision InternViT que convierte la imagen en tokens visuales y un decodificador de lenguaje Qwen2.5 que los consume junto a los tokens de texto. La entrada admite imagenes, video y texto intercalados, y la salida es texto. No aparece informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la documentacion disponible.

La aportacion de este repositorio concreto no es el entrenamiento, sino la exportacion: se parte de `OpenGVLab/InternVL3-1B-hf` en la revision `014c0583` y se convierte con litetune 0.13.1 (`litetune convert onnx`) para ONNX Runtime GenAI 0.20.0. Las tres variantes se empaquetan con su codificador visual en la misma carpeta, de modo que el procesador multimodal genera los tokens de imagen en lugar del contenido visual.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline `image-text-to-text`).
- Entrada multimodal intercalada de imagenes, video y texto, con respuesta en texto segun la model card.
- Procesamiento de la imagen dentro del grafo mediante un procesador multimodal que sustituye la imagen por sus tokens.
- Conversacion con plantilla de chat (`apply_chat_template`) y generacion en streaming token a token.
- Ejecucion en dispositivo en CPU y en GPU a traves de WebGPU, sin dependencias de PyTorch.
- Llamada a herramientas (tool calling) y capacidades de agente: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Lectura de imagenes en aplicaciones moviles: el modelo se integra en apps de Android, iOS, web o Flutter con los archivos ya convertidos, sin servidor, y responde preguntas sobre una foto capturada por el usuario.
- Asistente de accesibilidad para personas con discapacidad visual: se pregunta por el contenido de una foto y el modelo devuelve respuestas cortas; es precisamente la tarea del conjunto VizWiz empleado en la verificacion.
- Clasificacion y descripcion rapida de productos en catalogo: dado el requisito de usar un modelo de ~1.000 millones de parametros con int8, cabe en portatil y permite etiquetar imagenes por lotes en local.
- Prototipado de interfaces de vision en el navegador: la variante `webgpu-int8` (2,04 GB) se carga mediante ONNX Runtime GenAI y el proveedor WebGPU, lo que permite demos sin backend.
- Verificacion de pipelines de cuantizacion: el repositorio sirve como referencia para equipos que convierten modelos propios y quieren replicar la metodologia de `litetune verify` sobre VizWiz y McNemar.
- Extraccion de informacion de capturas y documentos con una ventana de 4096 tokens compartida entre imagen y texto: util para QA sobre imagenes de baja complejidad en entornos sin GPU dedicada.

## Benchmarks y rendimiento

La model card publica una prueba de fidelidad sobre 500 fotos del conjunto de validacion de VizWiz, con la pregunta asociada y respuesta esperada de un solo termino o frase corta (o "unanswerable"). La metrica es coincidencia exacta con la respuesta mayoritaria de diez anotadores.

| Modelo | Precision | Cambio frente al original |
|---|---|---|
| Original (`OpenGVLab/InternVL3-1B-hf`, float32) | 24,4 % | — |
| `cpu-int8/` | 25,6 % | +1,2 puntos (sin diferencia clara) |
| `webgpu-fp16/` | 24,6 % | +0,2 puntos (sin diferencia clara) |
| `webgpu-int8/` | 25,2 % | +0,8 puntos (sin diferencia clara) |

Detalle de la verificacion, con intervalos de confianza al 95 % para "original menos archivo" (McNemar):

| Carpeta | Receta | Bytes | sha256 de `model.onnx.data` | Original − archivo, IC 95 % | Diferencia clara | Filas |
|---|---|---|---|---|---|---|
| `cpu-int8/` | int8 | 2.347.978.457 | `147e2722` | −0,0120 ±0,0124 | no | 500 |
| `webgpu-fp16/` | fp16 | 2.503.817.263 | `fe95d71d` | −0,0020 ±0,0088 | no | 500 |
| `webgpu-int8/` | int8 | 2.040.984.193 | `5b71b4b5` | −0,0080 ±0,0111 | no | 500 |

El autor advierte explicitamente de que esta prueba mide si la conversion altera las respuestas, no el rendimiento del modelo: el original sin ajustar obtiene un 24,4 %. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- Las tres carpetas por debajo de 2,5 GB en disco implican que la inferencia en int8 cabe sobradamente en CPU y en GPU de consumo.
- `cpu-int8/`: 2,35 GB en disco; ejecucion probada en un Apple M5 Pro con ONNX Runtime GenAI 0.20.0.
- `webgpu-fp16/`: 2,50 GB en disco; requiere `onnxruntime-ep-webgpu==0.6.0`; probado en la GPU del mismo Apple M5 Pro.
- `webgpu-int8/`: 2,04 GB en disco; requiere el mismo proveedor WebGPU; es la variante mas pequena para GPU.
- Cabe en GPU de consumo con 8 GB o mas de VRAM (por ejemplo RTX 4060/4070 o superiores) en fp16 e int8; para 4 GB de VRAM conviene int8. GPUs de datacenter como A100 o H100 no son necesarias.
- Opciones de despliegue: ONNX Runtime GenAI 0.20.0 en Python y, segun la documentacion de litetune, integracion en aplicaciones Android, iOS, web y Flutter. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litetune/internvl3-1b-onnx-genai` | ~1.000 M | 4096 (ejemplo de uso) | 24,4 % de precision exacta en su prueba VizWiz (original); variantes entre 24,4 % y 25,6 % | Other (Qwen) | Hugging Face, 4,1 GB de repositorio, 0 descargas y 0 likes en el momento del registro |
| `OpenGVLab/InternVL3-1B-hf` | ~1.000 M | No disponible | 24,4 % en la misma prueba VizWiz | No disponible | Hugging Face; estado,
 referencia de la conversion |
| `lfm25-vl-450m` | ~450 M | No disponible | No disponible | No disponible | Mencionado en la pagina de mediciones de litetune |
| `smolvlm2-500m` | ~500 M | No disponible | No disponible | No disponible | Mencionado en la pagina de mediciones de litetune |

Los dos modelos alternativos aparecen citados en la misma pagina de comparativa de litetune, pero no se publican sus resultados en la informacion disponible.

## Limitaciones y advertencias

- La licencia es "other" con nombre "qwen": hay que revisar el archivo LICENSE antes de cualquier uso comercial, porque no equivale a MIT ni Apache 2.0.
- El autor indica que los pesos derivan de Qwen2.5, por lo que probablemente arrastran los sesgos de ese modelo de lenguaje y los del ingles en los datos de vision; no se han documentado sesgos especificos.
- El riesgo de alumbracion no se evalua; la prueba publicada mide coincidencia exacta con respuestas cortas, no verificacion factual.
- Precision baja en la tarea de QA sobre imagenes reales: 24,4 % de coincidencia exacta frente a respuestas de anotadores; es un indicador del techo de calidad de un modelo de 1B en ese escenario.
- La prueba de fidelidad solo cubre respuestas de una palabra o frase corta y no detecta degradaciones en respuestas largas, razonamiento o codigo.
- El contexto util es de 4096 tokens compartidos entre prompt, tokens de imagen y respuesta; en tareas con varias imagenes el margen se reduce rapidamente.
- El ejemplo de generacion usa `max_length=4096` y no un tope de longitud de salida, asi que conviene controlar el presupuesto de tokens en produccion.
- Compatibilidad documentada solo en Apple M5 Pro con ONNX Runtime GenAI 0.20.0 y `onnxruntime-ep-webgpu` 0.6.0; otros hardware y versiones no estan verificados.
- Idiomas soportados: no disponible; hay que validar el rendimiento en castellano antes de usarlo en ese idioma.
- No hay soporte documentado de tool calling ni de agentes, por lo que no se recomienda en flujos que requieran esos patrones sin un framework adicional.
- El repositorio no presenta descargas ni likes registrados en el momento de la consulta, por lo que el ecosistema alrededor de este checkpoint concreto es minimo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/internvl3-1b-onnx-genai
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B-hf
- Ficha en litetune.dev: https://litetune.dev/models/internvl3-1b
- Mediciones de litetune: https://litetune.dev/measurements#three-picture-models-lfm25-vl-450m-smolvlm2-500m-and-internvl3-1b
- Proyecto litetune en GitHub: https://github.com/DenisovAV/litetune
- Uso de los archivos en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Metodologia de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Sitio del proyecto: https://litetune.dev

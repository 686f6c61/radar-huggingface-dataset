# lavidadada/clip-onnx-models

## Resumen

Repositorio de modelos ONNX en FP16 que contiene los codificadores visual y de texto de CLIP ViT-L-14, exportados a partir del modelo base `laion/CLIP-ViT-L-14-laion2B-s32B-b82K` de OpenCLIP. Lo publica el usuario `lavidadada` como componente del proyecto Smart Video Picker, una herramienta de seleccion de video que ejecuta inferencia mediante `onnxruntime-directml` o CPU.

El interes practico del repositorio no es el modelo en si (CLIP ViT-L-14 es un modelo de vision-lenguaje bien conocido, entrenado sobre el dataset LAION-2B), sino el formato: dos grafos ONNX en precision FP16 listos para ejecutarse sin dependencias de PyTorch, con pesos de 608 MB (visual) y 247 MB (texto), lo que facilita el despliegue en entornos de escritorio Windows con DirectML.

Se trata de un artefacto de exportacion, no de un modelo nuevo: no hay entrenamiento adicional, ajuste fino ni datos propios del autor. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L-14 (transformer de vision + transformer de texto) |
| Parametros totales | no disponible (pesos FP16: 608.247.196 bytes visual + 247.604.086 bytes texto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CLIP ViT-L-14 usa 77 tokens de texto en la configuracion estandar de OpenCLIP) |
| Tipos de cuantizacion | FP16 (unico formato publicado) |
| Idiomas soportados | no disponible (el modelo base CLIP esta entrenado principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP16) |

## Arquitectura y entrenamiento

El modelo base es CLIP ViT-L-14 en la variante `laion2b_s32b_b82k` de OpenCLIP: un codificador visual ViT-L/14 (parches de 14x14, 24 capas, dimension de embedding 1024) y un codificador de texto transformer, entrenados de forma contrastiva sobre el dataset LAION-2B con 32 epochs y batch size 82K. Es el mismo esquema de CLIP original de OpenAI, pero con datos de entrenamiento abiertos y a mayor escala.

El repositorio no documenta ningun entrenamiento adicional ni ajuste fino: se limita a la exportacion a ONNX en FP16 de ambos codificadores. Los ficheros incluyen hashes SHA256 para verificacion de integridad. No se mencionan innovaciones tecnicas propias del autor; el valor anadido es la conversion de formato y la compatibilidad con `onnxruntime-directml`.

## Capacidades

- Codificacion de imagenes a embeddings de 1024 dimensiones (codificador visual ViT-L-14).
- Codificacion de texto a embeddings en el mismo espacio compartido (codificador de texto).
- Similitud imagen-texto mediante producto escalar de embeddings normalizados, base para clasificacion zero-shot, busqueda semantica y recuperacion.
- Clasificacion zero-shot de imagenes usando prompts de texto.
- Seleccion y filtrado de contenido visual por descripcion textual (caso de uso declarado: Smart Video Picker).
- Inferencia en CPU o GPU via DirectML sin necesidad de PyTorch.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni razonamiento multi-paso: CLIP es un modelo de representacion, no un modelo generativo de lenguaje.

## Casos de uso

- Seleccion automatica de fotogramas de video: el codificador visual genera embeddings de frames y el de texto del prompt del usuario; se eligen los frames con mayor similitud coseno. Es el proposito declarado del repositorio (Smart Video Picker).
- Busqueda semantica de imagenes en una biblioteca local: indexar embeddings visuales y consultar con texto en lenguaje natural, ejecutando en CPU o DirectML en un equipo de escritorio.
- Clasificacion zero-shot de imagenes sin entrenamiento: definir categorias como prompts de texto y asignar la etiqueta con mayor similitud.
- Moderacion o filtrado de contenido visual: comparar frames o imagenes contra prompts de categorias no deseadas.
- Etiquetado automatico de datasets de imagen: generar descripciones o etiquetas aproximadas para pre-anotar corpus antes de revision humana.
- Deteccion de similitud entre imagenes: comparar embeddings visuales para deduplicacion o agrupacion de contenido.
- Integracion en aplicaciones Windows de escritorio: al distribuirse como ONNX FP16 con DirectML, no requiere instalar CUDA ni PyTorch, lo que simplifica el empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de evaluacion propias ni comparativas de rendimiento con el modelo original en PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para el codificador visual y 0,25 GB para el de texto en FP16 (suma de pesos), mas overhead de activaciones y runtime; en torno a 1-1,5 GB en total segun el tamano de lote.
- GPU recomendadas: cualquier GPU compatible con DirectML (AMD, Intel o NVIDIA en Windows) o con ONNX Runtime; no se especifican modelos concretos.
- Cabe en GPU consumer: si, dado el tamano reducido de los pesos en FP16; tambien es viable en CPU.
- Opciones de despliegue: `onnxruntime-directml` (objetivo declarado), ONNX Runtime en CPU, y cualquier runtime compatible con ONNX (por ejemplo, integraciones de ONNX Runtime en Python o C#).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (CLIP ViT-L-14 ONNX FP16) | no disponible (pesos FP16 ~0,85 GB) | 77 tokens (estandar CLIP) | ONNX FP16 | MIT | Hugging Face |
| `laion/CLIP-ViT-L-14-laion2B-s32B-b82k` (OpenCLIP) | ~428 M (ViT-L-14) | 77 tokens | PyTorch / safetensors | MIT | Hugging Face |
| CLIP ViT-L/14 de OpenAI | ~428 M | 77 tokens | PyTorch | MIT | GitHub / Hugging Face |
| SigLIP ViT-L/14 | no disponible | no disponible | PyTorch / safetensors | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo base y a CLIP de OpenAI es el formato de despliegue (ONNX FP16 frente a PyTorch) y el runtime objetivo (DirectML/CPU); en capacidad y arquitectura son equivalentes al modelo base, del que este repositorio es una exportacion.

## Limitaciones y advertencias

- Es un artefacto de exportacion: cualquier limitacion del modelo base CLIP ViT-L-14 se hereda sin cambios (sesgos del dataset LAION-2B, calidad variable de las anotaciones, sesgos de genero y etnia documentados en CLIP).
- El modelo base esta entrenado principalmente en ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado y suele ser inferior.
- CLIP no genera texto ni razona: no debe usarse para tareas generativas, de dialogo o de agentes.
- Riesgo de alucinacion en el sentido de asignar etiquetas o similitudes erroneas cuando la imagen o el prompt quedan fuera de la distribucion de entrenamiento.
- Ventana de texto limitada (77 tokens en la configuracion estandar de CLIP): los prompts largos se truncan.
- La licencia MIT se declara en el repositorio, pero conviene verificar la licencia del modelo base y del dataset LAION-2B antes de uso comercial, ya que los datos de entrenamiento tienen implicaciones propias.
- El repositorio tiene 0 descargas y 0 likes y fue creado recientemente: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Solo se publica FP16; no hay variantes cuantizadas a INT8 ni versiones en otros formatos (GGUF, etc.).
- No se documenta el pipeline de exportacion ni la version de OpenCLIP utilizada, lo que dificulta reproducir la conversion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lavidadada/clip-onnx-models
- Modelo base: https://huggingface.co/laion/CLIP-ViT-L-14-laion2B-s32B-b82k
- OpenCLIP (repositorio): https://github.com/mlfoundations/open_clip
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- ONNX Runtime DirectML: https://onnxruntime.ai/docs/execution-providers/DirectML-ExecutionProvider.html

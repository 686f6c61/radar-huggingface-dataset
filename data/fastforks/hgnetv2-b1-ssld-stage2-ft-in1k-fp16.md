# fastforks/hgnetv2-b1-ssld-stage2-ft-in1k-fp16

## Resumen

`fastforks/hgnetv2-b1-ssld-stage2-ft-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/hgnetv2_b1.ssld_stage2_ft_in1k`, un modelo de vision por computador de la familia PP-HGNetV2 desarrollada por los autores de PaddleClas y distribuida a traves de la libreria `timm`. El modelo original esta entrenado con el esquema SSLD (Self-Supervised Learning Distillation) en dos etapas y ajustado fino sobre ImageNet-1k, por lo que su tarea principal es la clasificacion de imagenes.

La relevancia de esta variante concreta es de eficiencia de despliegue: el checkpoint pasa de 25,46 MB a 12,71 MB sin reentrenamiento, manteniendo los vectores y los tensores sensibles a la precision en FP32. El autor (fastforks) valido la equivalencia funcional frente al original en una RTX 5060 Ti, obteniendo tensores y salidas golden identicas en los modos portable y kernels.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Es un backbone/classifier CNN para inferencia de vision en CUDA FP16, y su utilidad practica se limita a pipelines de clasificacion de imagenes o como extractor de caracteristicas en arquitecturas mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN PP-HGNetV2 (High-Performance GPU Network v2, PaddleClas) |
| Parametros totales | no disponible (checkpoint de 12,71 MB en FP16; el original pesa 25,46 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles en FP32; el checkpoint original en precision completa esta disponible en `timm` |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere loader compatible con metadatos BatchNorm de FastForks) |

## Arquitectura y entrenamiento

PP-HGNetV2 es una familia de redes convolucionales disenada para maximizar el rendimiento en GPU mediante bloques con separacion de caracteristicas de alta y baja resolucion y un diseno de capas optimizado para paralelismo en hardware NVIDIA. El modelo base `hgnetv2_b1` corresponde al tamano B1 de la familia. El sufijo `ssld_stage2_ft_in1k` indica que el entrenamiento original siguio el esquema SSLD en dos etapas (destilacion auto-supervisada) seguido de ajuste fino sobre ImageNet-1k.

La conversion realizada por fastforks no implica reentrenamiento: se aplica un script (`fp16_autokeep.py`) que pliega 42 capas BatchNorm en las capas adyacentes usando la misma aritmetica que el loader de inferencia, comprueba que los pliegues funcionan en ambos modos CUDA (portable y kernels) y conserva el checkpoint exacto mas pequeno. La reproducibilidad esta documentada con SHA-256 del fichero original (`4a9d49b24bcab4d76136c5468ba9c982962cad85dda3efae4484446592331957`) y del resultado (`7d1b829d01f736253297177dd502f85f4c87f55339fea3d6405b9161b8dbed3f`), verificado dos veces con PyTorch 2.14.1+cu130.

## Capacidades

- Clasificacion de imagenes sobre ImageNet-1k (1000 clases) como tarea principal del checkpoint ajustado.
- Extraccion de caracteristicas visuales para uso como backbone en tareas downstream (deteccion, segmentacion, recuperacion de imagenes).
- Inferencia en CUDA FP16 con precision mixta, manteniendo FP32 en vectores y tensores sensibles.
- Soporte de dos modos de ejecucion validados: `portable` (211 tensores, 1 llamada golden) y `kernels` (224 tensores, 2 llamadas golden).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad generativa.

## Casos de uso

- Clasificacion de imagenes en produccion con requisitos de latencia baja: el modelo B1 es pequeno (12,71 MB en FP16) y puede servirse en GPU consumer con throughput alto para etiquetado automatico de catalogos o moderacion de contenido.
- Extraccion de embeddings para busqueda visual: usar la salida de la penultima capa como vector de caracteristicas en un indice vectorial (FAISS, Milvus) para recuperacion de imagenes similares.
- Backbone en pipelines de deteccion o segmentacion: sustituir el backbone de un detector (por ejemplo, una variante de YOLO o Faster R-CNN) por PP-HGNetV2 B1 cuando se prioriza velocidad en GPU.
- Filtrado previo en pipelines de vision: descartar imagenes irrelevantes (corruptas, fuera de dominio) antes de pasarlas a modelos mas costosos, reduciendo el coste computacional total.
- Clasificacion en el borde con GPU integrada o Jetson: el tamano reducido en FP16 permite desplegar en dispositivos con VRAM limitada, siempre que el loader sea compatible con los metadatos BatchNorm de FastForks.
- Prototipado rapido en investigacion: cargar el checkpoint en `timm` o en el loader de FastForks para experimentos de transfer learning sobre dominios especificos con pocos recursos de computo.
- Benchmarking de eficiencia de inferencia: comparar el checkpoint original frente a la version FP16 en terminos de memoria, latencia y fidelidad de salidas en una GPU concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validacion de equivalencia funcional (tensores y salidas golden identicas entre el checkpoint original y la copia FP16 en RTX 5060 Ti), sin metricas de precision (top-1, top-5) sobre ImageNet-1k.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el checkpoint de 12,71 MB, incluyendo activaciones de un batch pequeno; el original en FP32 ocupa 25,46 MB de pesos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; el autor valido en RTX 5060 Ti.
- Cabe en GPU consumer: si, practicamente en cualquier GPU NVIDIA moderna (RTX 20xx en adelante) e incluso en GPUs integradas con soporte CUDA.
- Opciones de despliegue: loader de FastForks (requerido para esta copia FP16 por los metadatos BatchNorm), o el checkpoint original en `timm` con PyTorch/TorchScript/ONNX. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo confirma equivalencia de salidas, no cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/hgnetv2-b1-ssld-stage2-ft-in1k-fp16 | no disponible (12,71 MB FP16) | no aplica | Clasificacion de imagenes | Apache-2.0 | Hugging Face |
| timm/hgnetv2_b1.ssld_stage2_ft_in1k | no disponible (25,46 MB FP32) | no aplica | Clasificacion de imagenes | Apache-2.0 | Hugging Face |
| Otras variantes PP-HGNetV2 (B0, B2, B3, B4) en `timm` | no disponible | no aplica | Clasificacion de imagenes | Apache-2.0 | Hugging Face |

La comparativa se limita a la familia PP-HGNetV2 porque no se dispone de datos de rendimiento de esta ficha frente a alternativas como ResNet, EfficientNet o ConvNeXt; cualquier comparacion numerica seria especulativa.

## Limitaciones y advertencias

- El fichero FP16 requiere un loader compatible con los metadatos BatchNorm de FastForks; para uso general con `timm`, PyTorch u ONNX debe utilizarse el checkpoint original.
- La conversion pliega 42 capas BatchNorm, lo que modifica la estructura interna del grafo aunque preserve las salidas; no es un simple cast a FP16.
- Al ser un modelo de vision, no tiene capacidades linguisticas, de razonamiento ni de generacion; no debe evaluarse con benchmarks de LLM.
- No se han publicado metricas de precision (top-1/top-5) en la informacion disponible, por lo que no se puede verificar el impacto de la conversion en exactitud mas alla de la equivalencia golden reportada.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de clasificacion erronea en dominios fuera de ImageNet-1k.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio por las atribuciones de PaddleClas y timm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que el fichero puede no estar correctamente subido o indexado; conviene verificar la integridad antes de usarlo en produccion.
- La fecha de creacion (2026-12-17) es posterior a la fecha actual en muchos entornos, lo que puede indicar un artefacto de metadatos; verificar la procedencia del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/hgnetv2-b1-ssld-stage2-ft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/hgnetv2_b1.ssld_stage2_ft_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/hgnetv2_b1.ssld_stage2_ft_in1k/resolve/ec7014d7f1d0dd1ea2bf3012bc51dc95c5919fd2/model.safetensors
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Convertidor FP16 usado: https://github.com/kleinicke/fastforks/blob/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools/fp16_autokeep.py
- Licencia Apache-2.0: https://huggingface.co/fastforks/hgnetv2-b1-ssld-stage2-ft-in1k-fp16/blob/main/LICENSE

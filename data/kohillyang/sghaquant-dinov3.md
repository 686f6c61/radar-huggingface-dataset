# kohillyang/SGHAQuant-DINOv3

## Resumen

SGHAQuant-DINOv3 es un conjunto de artefactos de inferencia cuantizados de DINOv3 ViT-L/16 (preentrenado con LVD-1689M), distribuidos por el autor kohillyang como companion del articulo "Localizing and Fixing the Instability of Hadamard Rotations on 4-bit Vision Transformers" (arXiv:2611.37100). El modelo resuelve un problema concreto: la inestabilidad numerica que introducen las rotaciones de Hadamard al cuantizar Vision Transformers a 4 bits, y ofrece pesos W4A4 (RTN) y W8A8 listos para un motor CUDA nativo propio, SGHAQuant.

No se trata de un checkpoint de Transformers al uso. Los ficheros `.bin` son binarios personalizados que solo interpreta el motor SGHAQuant y no deben pasarse a `torch.load`. La entrada se redimensiona y recorta a 224 pixeles, y la salida incluye el token CLS, cuatro tokens de registro y 196 tokens de parche, por lo que la tarea es extraccion de caracteristicas visuales, no generacion.

Su relevancia es doble: por un lado, demuestra una ruta de cuantizacion agresiva (4 bits en pesos y activaciones) sobre un backbone de vision de referencia; por otro, expone las restricciones reales del despliegue, ya que los kernels INT4 actuales requieren arquitectura Ada (por ejemplo RTX 4090) y no soportan Hopper ni Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-L/16), parche 16, 224 px de entrada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija a 224 px; 196 tokens de parche + CLS + 4 registros) |
| Tipos de cuantizacion | W4A4 (pesos RTN, activaciones 4 bits; bloque 0 fc2 en FP16) y W8A8 |
| Idiomas soportados | ingles (metadatos); la tarea es vision, no texto |
| Licencia | DINOv3 License (etiquetada como `other`); el codigo SGHAQuant es Apache-2.0 |
| Formato de pesos | binarios personalizados `.bin` para el motor SGHAQuant; `reference.pt` con checkpoints SAM2.1 originales donde aplique |

## Arquitectura y entrenamiento

El modelo base es DINOv3 ViT-L/16 preentrenado con el dataset LVD-1689M, un transformer de vision con atencion global y patch embedding de 16x16. Sobre ese backbone, SGHAQuant aplica cuantizacion post-entrenamiento (PTQ) con rotaciones de Hadamard para reducir el rango dinamico de activaciones antes de cuantizar. El articulo se centra en localizar y corregir la inestabilidad que esas rotaciones provocan en ViTs de 4 bits, lo que explica que la ruta W4A4 use pesos RTN y mantenga el `fc2` del bloque 0 en FP16 como ancla de precision.

No hay informacion sobre el numero de tokens de entrenamiento adicionales, composicion del dataset de calibracion ni sobre RLHF/DPO (no aplica a un encoder). La innovacion tecnica destacable es el motor CUDA nativo con kernels INT4 especificos para Ada, junto con la separacion explicita entre operaciones cuantizadas del encoder y el resto del sistema de vision (el propio autor aclara que W4A4 se refiere a las operaciones seleccionadas del encoder, no a todas las del pipeline).

## Capacidades

- Extraccion de caracteristicas visuales densas y globales: salida con token CLS, cuatro tokens de registro y 196 tokens de parche.
- Representaciones utiles para tareas downstream de vision (clasificacion, segmentacion, retrieval) mediante cabezas entrenadas aparte.
- Inferencia cuantizada W4A4 y W8A8 con el motor SGHAQuant en GPU Ada.
- Compatibilidad con el ecosistema SAM2 en el repositorio fuente (el mirror incluye checkpoints de referencia SAM2.1 para el decodificador oficial).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingues: no aplica; el modelo procesa imagenes, no texto.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Benchmarking de cuantizacion en produccion: usar el par W4A4/W8A8 para medir la degradacion de un ViT-L/16 frente al modelo FP16 en tareas de retrieval, con el motor SGHAQuant como referencia reproducible.
- Extraccion de embeddings para busqueda visual: el token CLS y los tokens de parche permiten indexar imagenes en un motor vectorial; la version W8A8 ofrece un compromiso razonable entre precision y memoria.
- Segmentacion asistida con SAM2: los checkpoints de referencia SAM2.1 incluidos permiten conectar el encoder cuantizado con el decodificador oficial para experimentos de segmentacion.
- Investigacion en robustez numerica: reproducir los experimentos del articulo sobre inestabilidad de rotaciones de Hadamard comparando W4A4 con y sin las correcciones propuestas.
- Prototipado en estaciones con RTX 4090: al requerir arquitectura Ada (`--arch 89`), encaja en laboratorios con GPUs consumer de gama alta sin acceso a A100/H100.
- Evaluacion de pipelines de vision en edge con restricciones de memoria: W4A4 reduce la huella de pesos y activaciones, adecuado para medir latencia y throughput en entornos con VRAM limitada.
- Docencia y reproduccion de resultados: el repositorio fija un commit concreto y publica hashes SHA-256, lo que facilita la verificacion de resultados en cursos o replicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 1,2 GB e incluye variantes W4A4 y W8A8, por lo que la huella de pesos es reducida, pero el motor reserva memoria adicional para activaciones y buffers CUDA.
- GPU recomendadas: arquitectura Ada, probada en RTX 4090 (`--arch 89`). Los kernels INT4 nativos actuales no soportan Hopper (H100) ni Blackwell.
- Cabe en GPU consumer: si, en RTX 4090 y otras Ada; no hay datos para GPUs anteriores a Ada.
- Opciones de despliegue: exclusivamente el motor nativo SGHAQuant (build con `python build.py --family dinov3 --arch 89`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Entorno: Linux, Python 3.11, CUDA 12.9, PyTorch 2.9.0 y torchvision 0.24.0 (rueda cu128).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SGHAQuant-DINOv3 (este) | ViT-L/16 (no disponible en cifra) | Imagen 224 px, 196 tokens de parche | W4A4 y W8A8 | DINOv3 License | Hugging Face + GitHub |
| DINOv3 ViT-L/16 original (Meta) | ViT-L/16 | Imagen 224 px | FP16/FP32 | DINOv3 License | Hugging Face |
| SAM2.1 (referencia incluida) | no disponible | Imagen/video | FP16 | Apache-2.0 (codigo) / licencia de pesos | GitHub + Hugging Face |

La comparativa con otros encoders cuantizados (por ejemplo variantes INT8 de CLIP o SigLIP) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los `.bin` son binarios propietarios del motor SGHAQuant: no funcionan con `AutoModel` de Transformers y no deben cargarse con `torch.load`.
- Los kernels INT4 nativos requieren Ada; no hay soporte para Hopper ni Blackwell, lo que limita el despliegue en centros de datos con H100.
- W4A4 usa pesos RTN y deja el `fc2` del bloque 0 en FP16: la cuantizacion no cubre todas las operaciones del sistema de vision.
- Salidas potencialmente inexactas en dominios de imagen no familiares y en prompts ambiguos, segun el propio autor.
- No se ha validado para despliegue en entornos de seguridad critica.
- Licencia DINOv3: los ficheros y derivados conservan la licencia del modelo original, con posibles restricciones para uso comercial; revisar `LICENSE` antes de produccion.
- Idiomas: metadatos en ingles; el modelo no procesa texto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de representaciones erroneas en imagenes fuera de distribucion.
- El mirror fija un commit concreto (`ac7e25e...`) y un commit de SAM2 especifico; cambios aguas arriba pueden romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kohillyang/SGHAQuant-DINOv3
- Paper (arXiv): https://arxiv.org/abs/2611.37100
- Paper en Hugging Face: https://huggingface.co/papers/2611.37100
- Codigo y build: https://github.com/kohillyang/SGHAQuant
- Commit del codigo: https://github.com/kohillyang/SGHAQuant/tree/ac7e25e47a76398e1f4c56586ee6f16e87cb3611
- SAM2 (dependencia): https://github.com/facebookresearch/sam2

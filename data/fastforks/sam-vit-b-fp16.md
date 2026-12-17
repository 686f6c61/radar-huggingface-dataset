# fastforks/sam-vit-b-fp16

## Resumen

`fastforks/sam-vit-b-fp16` es una conversión a FP16 del checkpoint oficial Segment Anything (SAM) ViT-B de Meta AI, publicada por el usuario fastforks dentro del ecosistema de su runtime FastForks. No es un modelo nuevo ni ha sido reentrenado: se trata de los mismos 314 tensores del checkpoint original `sam_vit_b_01ec64.pth`, con parte de los pesos convertidos a precisión media (FP16) para reducir el tamaño del archivo de 374,98 MB a 202,36 MB.

El modelo resuelve el problema de segmentación de imágenes guiada por prompts (puntos, cajas, máscaras o texto en el pipeline original), una tarea central en visión por computador para aplicaciones de edición, anotación automática y análisis de imagen. Su relevancia ahora es práctica: permite ejecutar SAM ViT-B en GPUs con menos memoria y con menor huella en disco, manteniendo resultados de inferencia equivalentes al original según la validación del autor.

La arquitectura es la de SAM ViT-B: un encoder de imagen basado en Vision Transformer (ViT-B), un prompt encoder y un mask decoder. El prompt encoder y el mask decoder se mantienen en FP32 para preservar la precisión, mientras que el encoder de imagen se convierte a FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B) con prompt encoder y mask decoder (SAM) |
| Parametros totales | no disponible (el checkpoint original ocupa 374,98 MB en FP32; 314 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 para el encoder de imagen; FP32 para prompt encoder y mask decoder |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto de forma nativa) |
| Licencia | Apache 2.0 (con la declaración de licencia del publicador original de Meta AI) |
| Formato de pesos | safetensors (checkpoint plano, 202,36 MB) |

## Arquitectura y entrenamiento

SAM (Segment Anything Model) es un modelo de segmentación de imágenes compuesto por tres módulos: un encoder de imagen ViT-B que extrae embeddings de la imagen, un prompt encoder que codifica puntos, cajas o máscaras de entrada, y un mask decoder que genera las máscaras de segmentación. En esta conversión, el encoder de imagen se almacena en FP16 y el prompt encoder y el mask decoder permanecen en FP32 para no degradar la calidad de las máscaras generadas.

No hubo reentrenamiento: la conversión extrae los 314 tensores del checkpoint original de Meta (`sam_vit_b_01ec64.pth`) y redondea selectivamente los pesos a FP16. El autor indica que el SHA-256 esperado del archivo convertido es `6d1b39d147c15ae1282410b6d5009a9fca38323fb11ec0b3efd623a3ee8bdf4d` y que la validación en una NVIDIA RTX 5060 Ti produjo tensores materializados y salidas de referencia idénticos entre el original y la conversión, tanto en modo portable (352 tensores) como en modo kernels (328 tensores). Los scripts de conversión incluidos usan licencia Apache 2.0.

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos, cajas delimitadoras y máscaras.
- Generación de máscaras de segmentación de alta calidad para objetos individuales.
- Segmentación automática de todos los objetos de una imagen (modo "everything") cuando el runtime lo soporta.
- Integración con pipelines de visión por computador para anotación y edición.
- No incluye capacidades de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.
- Soporte multilingüe: no aplica (modelo de visión sin interfaz de texto nativa).

## Casos de uso

- Anotación automática de datasets de visión: el modelo puede generar máscaras de segmentación a partir de puntos o cajas para acelerar el etiquetado de imágenes en proyectos de entrenamiento supervisado, reduciendo el trabajo manual de delineado.
- Edición de imagen y eliminación de fondos: integrado en un pipeline de edición, SAM ViT-B segmenta el objeto indicado por el usuario y permite aplicar recortes, rellenos o reemplazos de fondo con precisión a nivel de píxel.
- Análisis médico y científico asistido: con prompts de caja o punto, el modelo segmenta regiones de interés en imágenes (por ejemplo, lesiones o estructuras) como paso previo a mediciones cuantitativas.
- Automatización de flujos de visión en producción: al ocupar 202,36 MB en disco y usar FP16 en el encoder, puede desplegarse en GPUs de gama media para tareas de segmentación en lotes (control de calidad industrial, inspección de productos).
- Sistemas de robótica y conducción asistida: la segmentación guiada por prompts permite aislar objetos relevantes en la escena para planificación de agarre o detección de obstáculos.
- Herramientas de accesibilidad y análisis de documentos: segmentación de elementos en capturas o escaneos (tablas, figuras, texto manuscrito) como etapa previa a OCR o extracción estructurada.
- Investigación en visión por computador: punto de partida ligero para experimentos de segmentación con menos requisitos de memoria que el checkpoint FP32 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una validación de equivalencia numérica en una NVIDIA RTX 5060 Ti: los modos CUDA FP16 portable (352 tensores) y kernels (328 tensores) produjeron tensores materializados y salidas de referencia idénticos entre el checkpoint original y la conversión FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 202,36 MB en FP16, por lo que la inferencia cabe holgadamente en GPUs consumer con 4-8 GB de VRAM, dependiendo de la resolución de imagen y del runtime.
- GPU recomendadas: el autor validó la conversión en una NVIDIA RTX 5060 Ti; el modelo original SAM ViT-B se ejecuta sin problemas en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para inferencia a resoluciones moderadas.
- Opciones de despliegue: runtime FastForks (requerido para usar esta copia según la model card); el checkpoint original de SAM es compatible con el repositorio oficial de Segment Anything de Meta y con implementaciones derivadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/sam-vit-b-fp16 | ViT-B (314 tensores, 202,36 MB en FP16) | no aplica | Apache 2.0 | safetensors | Hugging Face (fastforks) |
| SAM ViT-B original (Meta) | ViT-B (374,98 MB en FP32) | no aplica | Apache 2.0 | .pth | dl.fbaipublicfiles.com |
| SAM ViT-L / ViT-H (Meta) | ViT-L / ViT-H (mayores) | no aplica | Apache 2.0 | .pth | dl.fbaipublicfiles.com |
| SAM 2 (Meta) | ViT-B/L/H, soporte de vídeo | no aplica | Apache 2.0 (con condiciones) | .pth | GitHub / Hugging Face |

La diferencia principal frente al checkpoint original es el tamaño (202,36 MB frente a 374,98 MB) y el uso de FP16 en el encoder de imagen, con equivalencia de salidas reportada por el autor. Frente a SAM ViT-L y ViT-H, esta variante es más ligera y rápida, a costa de menor calidad de segmentación en casos difíciles. SAM 2 añade segmentación de vídeo, capacidad que esta copia no incluye.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversión de precisión del checkpoint oficial de SAM ViT-B, sin reentrenamiento ni mejoras de calidad.
- La conversión a FP16 puede introducir diferencias numéricas mínimas; el autor mantiene prompt encoder y mask decoder en FP32 precisamente para mitigar este riesgo.
- Requiere un runtime FastForks que liste este archivo en la model card; no es un checkpoint directamente compatible con el repositorio oficial de Meta sin adaptación.
- La licencia Apache 2.0 se acompaña de la declaración de licencia del publicador original (Meta AI); conviene revisar el LICENSE y NOTICE incluidos antes de uso comercial.
- No procesa texto de forma nativa: no es adecuado para tareas de lenguaje, razonamiento o generación.
- Riesgo de alucinación en el sentido de máscaras incorrectas en objetos ambiguos, oclusivos o de bajo contraste; la calidad depende de la calidad del prompt (punto o caja).
- No se incluyen imágenes de entrenamiento ni anotaciones en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/sam-vit-b-fp16
- Checkpoint original de SAM ViT-B: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth
- Repositorio oficial de Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- Licencia original de Segment Anything: https://raw.githubusercontent.com/facebookresearch/segment-anything/dca509fe793f601edb92606367a655c15ac00fdf/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversión fijado: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py

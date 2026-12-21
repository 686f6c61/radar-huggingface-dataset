# bassatbassat/mobileclip2-b-person-text-retrieval

## Resumen

MobileCLIP2-B fine-tuned para recuperación texto-persona es un modelo de visión-lenguaje derivado de `timm/MobileCLIP2-B-OpenCLIP`, ajustado por el autor `bassatbassat` en el marco del benchmark SHAWAF (text-to-person tracklet retrieval). Su propósito es localizar a una persona en vídeo a partir de una descripción textual en lenguaje natural, del estilo "una mujer de pelo largo con vestido rojo que lleva un bolso blanco". Genera embeddings de 512 dimensiones para imagen y texto que se comparan por similitud coseno.

El modelo se apoya en una arquitectura CLIP de dos torres (torre visual y torre de texto) con un vision tower optimizado para eficiencia, propio de la familia MobileCLIP2. El ajuste se realizó con LoRA de rango 16 sobre atención y MLP de ambas torres, fusionado posteriormente en los pesos, y se publica un blend WiSE-FT con α = 0.5 que equilibra la ganancia en dominio con la robustez en vídeo no visto.

Es relevante porque demuestra que un modelo ligero (286 MB en FP16, 512 dimensiones de embedding) puede mejorar de forma sustancial el rendimiento zero-shot de su base en tareas de re-identificación de personas con texto, con incrementos de hasta +35,6 puntos de Rank-1 en TVPReid PRID, manteniendo un coste de inferencia de milisegundos por fotograma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (visión + texto), base MobileCLIP2-B |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantización | FP16 (safetensors), FP32 (ONNX) |
| Idiomas soportados | no disponible (entrenado con datasets en inglés) |
| Licencia | research-only (`license: other`) |
| Formato de pesos | safetensors, ONNX, PyTorch `.pt` |
| Dimensión de embedding | 512 |
| Resolución de entrada | 224×224 (crops con letterbox a cuadrado) |
| Librería | open_clip |

## Arquitectura y entrenamiento

El modelo parte de `timm/MobileCLIP2-B-OpenCLIP`, un CLIP de dos torres con torre visual optimizada para eficiencia computacional. Sobre esa base se aplicó un ajuste fino con LoRA de rango 16 en las capas de atención y MLP de ambas torres, más la cabeza de proyección visual. El entrenamiento empleó una pérdida InfoNCE con conciencia de identidad combinada con pérdida SDM, durante 15 épocas con batch de 128 por GPU en 2× Tesla T4, tasa de aprendizaje 0.0002 y mejor época de validación la 13 (12,3 GPU-horas en total).

Los datos de entrenamiento proceden únicamente de splits de entrenamiento de AVA actions, CUHK-PEDES, HICO-DET, ICFG-PEDES, RSTPReid, SYNTH-PEDES y TVPReid. Nunca se entrenó con Alexandria ni GroOT, que se reservan como conjuntos held-out. Los pesos publicados no son el checkpoint crudo, sino un blend WiSE-FT con α = 0.5 (mitad fine-tuned, mitad base), fijado por el protocolo `shawaf-protocol-1.0` para todas las familias de modelos. En la inferencia, cada tracklet se codifica como ventanas de 8 fotogramas de crops con letterbox, y una consulta se puntúa contra su mejor ventana.

## Capacidades

- Recuperación texto-persona: localiza personas en vídeo o imagen a partir de descripciones textuales de apariencia.
- Clasificación zero-shot de imágenes (pipeline declarado: `zero-shot-image-classification`).
- Generación de embeddings de 512 dimensiones para imagen y texto, comparables por similitud coseno.
- Procesamiento de tracklets de vídeo mediante ventanas de 8 fotogramas y agregación por mejor ventana o promedio.
- Búsqueda eficiente en galerías grandes: búsqueda exacta top-10 sobre 1M de vectores en 7,3 ms en GPU FP16.
- Soporte de despliegue en PyTorch (FP16, con y sin `torch.compile`) y en ONNX Runtime (CUDA y CPU).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda de personas en archivos de vídeo: indexar los embeddings de tracklets de un archivo y consultar con descripciones textuales ("hombre con chaqueta negra y vaqueros azules caminando a la izquierda") para localizar el segmento donde aparece la persona descrita. Adecuado por su embedding compacto de 512 dimensiones y su coste de 2,24 ms por fotograma.
- Análisis forense de grabaciones: filtrar horas de material de vigilancia con consultas en lenguaje natural para reducir el conjunto de candidatos antes de una revisión humana. La búsqueda top-10 sobre 1M de vectores en 7,3 ms permite consultas interactivas.
- Sistemas de re-identificación en entornos controlados: integrar el modelo en pipelines de seguimiento multi-cámara donde se dispone de tracklets y se quiere asociar descripciones textuales a identidades anónimas, siempre con consentimiento y base legal.
- Etiquetado asistido de datasets de vídeo: generar descripciones o etiquetas de apariencia para tracklets existentes y verificar coincidencias con el modelo, acelerando la anotación de conjuntos de re-identificación.
- Evaluación de modelos de visión-lenguaje: usar el modelo como referencia ligera en el protocolo SHAWAF para comparar familias de modelos en recuperación texto-persona.
- Despliegue en dispositivos con recursos limitados: la torre visual en ONNX FP32 o PyTorch FP16 cabe en GPUs consumer y permite inferencia en tiempo real (2,24 ms por fotograma en T4), útil en aplicaciones de borde con vídeo en directo.
- Recuperación de moda o atributos de vestimenta: aunque entrenado para personas, el espacio de embeddings permite consultas sobre atributos de apariencia (color de ropa, accesorios) en imágenes de catálogo.

## Benchmarks y rendimiento

Resultados del protocolo congelado `shawaf-protocol-1.0`, Rank-1 de tracklet en porcentaje:

| Dataset | Zero-shot base | Este modelo | Cambio |
|---|---:|---:|---:|
| Alexandria (vídeo de campus, held out) | 70,5 | 76,7 | +6,2 |
| GroOT-MOT17 combined (held out) | 21,8 | 30,5 | +8,7 |
| GroOT-MOT17 appearance (held out) | 22,1 | 28,8 | +6,7 |
| RSTPReid test | 30,7 | 51,4 | +20,7 |
| ICFG-PEDES test | 22,6 | 41,9 | +19,3 |
| TVPReid PRID | 25,4 | 60,9 | +35,6 |
| TVPReid iLIDS | 15,3 | 34,7 | +19,3 |
| TVPReid Duke | 16,8 | 41,5 | +24,7 |

Coste de despliegue medido en Kaggle Tesla T4:

| Paso | Coste |
|---|---:|
| Torre visual, PyTorch FP16 (batch 32) | 2,24 ms / fotograma |
| Torre visual, PyTorch FP16 + torch.compile | 2,19 ms / fotograma |
| Torre visual, ONNX Runtime CUDA FP32 | 10,23 ms / fotograma |
| Consulta de texto, PyTorch FP16 (batch 1) | 7,3 ms |
| Búsqueda exacta top-10 sobre 1M vectores (GPU FP16) | 7,3 ms |

## Requisitos de hardware

- VRAM estimada: el checkpoint FP16 ocupa 286 MB, por lo que la inferencia cabe en menos de 1 GB de VRAM con batch pequeño; el archivo ONNX FP32 ocupa 330 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA; los datos de rendimiento se midieron en Tesla T4. En GPUs consumer como RTX 3060, RTX 4060 o RTX 4090 el modelo cabe holgadamente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU con ONNX Runtime, aunque con mayor latencia.
- Opciones de despliegue: PyTorch con `open_clip` (FP16 y `torch.compile`), ONNX Runtime (CUDA o CPU). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: 2,24 ms por fotograma en la torre visual (T4, FP16, batch 32); 7,3 ms por consulta de texto; 7,3 ms para búsqueda top-10 sobre 1M de vectores. En el momento de la búsqueda solo se ejecuta el codificador de texto, ya que los vectores de la galería están almacenados.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Contexto / protocolo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MobileCLIP2-B SHAWAF) | CLIP de dos torres fine-tuned | 512 | Tracklets de 8 fotogramas, protocolo SHAWAF | research-only | Hugging Face |
| `timm/MobileCLIP2-B-OpenCLIP` (base) | CLIP de dos torres | 512 | Mismo protocolo, sin fine-tune | según modelo base | Hugging Face |
| Otros dos modelos fine-tuned de SHAWAF | CLIP de dos torres (más pesados) | no disponible | Mismo protocolo | research-only | Repositorio SHAWAF |

El modelo base zero-shot obtiene resultados inferiores en todos los conjuntos evaluados (por ejemplo, 25,4 frente a 60,9 en TVPReid PRID). Los otros dos modelos fine-tuned de SHAWAF son más pesados y con torre visual más lenta según la model card, pero no se proporcionan sus cifras concretas en la información disponible.

## Limitaciones y advertencias

- Licencia research-only: no está permitido el uso comercial sin autorización expresa del autor.
- Uso responsable: la recuperación de personas puede emplearse para vigilancia; debe usarse solo donde las personas estén informadas y la ley lo permita, y no para identificar o rastrear a individuos concretos sin consentimiento.
- Precisión reducida en configuraciones de cámara no vistas y en consultas que describen acciones en lugar de apariencia; el Rank-1 de GroOT en consultas solo de acción se mantiene en un solo dígito.
- Entrenado con datasets públicos de re-identificación y captioning de personas, por lo que puede heredar sesgos demográficos y de apariencia presentes en esos conjuntos.
- No es un modelo generativo: no produce texto ni razonamiento; su uso se limita a embeddings y recuperación.
- Los idiomas soportados no están documentados; los datasets de entrenamiento están en inglés, por lo que las consultas en otros idiomas pueden degradar el rendimiento.
- El blend WiSE-FT α = 0.5 sacrifica parte de la ganancia en dominio a cambio de robustez en vídeo no visto; los pesos crudos (`best.pt`) no son los recomendados para uso general.
- El modelo no se entrenó con Alexandria ni GroOT, por lo que los resultados en esos conjuntos son una estimación honesta de generalización, pero no garantizan el rendimiento en otros dominios de vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/bassatbassat/mobileclip2-b-person-text-retrieval
- Modelo base: https://huggingface.co/timm/MobileCLIP2-B-OpenCLIP
- Repositorio GitHub del benchmark SHAWAF: https://github.com/BASSAT-BASSAT/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-
- Sitio de resultados: https://bassat-bassat.github.io/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-/site/

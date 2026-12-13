# fastforks/bisenet

## Resumen

BiSeNet face parsing es un modelo de segmentación semántica especializado en el análisis de rostros (face parsing), desarrollado originalmente por Yu et al. en 2018 y empaquetado aquí por fastforks como una tarjeta de modelo reproducible. Su tarea consiste en asignar a cada píxel de una imagen de rostro una de las 19 clases faciales de CelebAMask-HQ (piel, cejas, ojos, gafas, orejas, pendientes, nariz, boca, labios, cuello, collar, ropa, pelo, sombrero, entre otras). Es el parser que utilizan pipelines de restauración facial como GFPGAN y CodeFormer a través de la librería facexlib.

Arquitectónicamente es una red BiSeNet con una ruta de contexto basada en ResNet-18, un módulo de refinamiento por atención (ARM) y un módulo de fusión de características (FFM). Trabaja sobre recortes de rostro de 512 x 512 píxeles y produce logits por píxel. El repositorio de fastforks no aloja pesos: descarga los pesos originales del autor y los verifica contra un SHA-256 registrado.

Su relevancia actual es práctica: ofrece una implementación optimizada (backend `portable` y kernels CUDA propios) con paridad numérica verificada frente al código original, aceleraciones de hasta 10,2x en el backend de kernels y huellas de memoria muy reducidas, lo que lo hace útil como componente de preprocesado en pipelines de visión por computador en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiSeNet (ResNet-18 context path + attention refinement module + feature fusion module) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 1, probado hasta 512x512 y 1024x2048) |
| Tipos de cuantizacion | fp32, fp16 (el modelo se ejecuta en fp16 por defecto en GPU) |
| Idiomas soportados | no aplica (modelo de segmentación de imagen) |
| Licencia | MIT (código y pesos); datos de entrenamiento CelebAMask-HQ con restricción de uso solo para investigación no comercial |
| Formato de pesos | `.pth` (PyTorch, checkpoint `parsing_bisenet.pth`); no se alojan en el repo |
| Pipeline | image-segmentation |
| Entrada | una imagen RGB |
| Salida | etiquetas de clase por píxel (logits con `logits=True`) |
| Clases | 19 clases de partes faciales (CelebAMask-HQ) |
| Backends | `portable`, `kernels` |
| Nivel | experimental |

## Arquitectura y entrenamiento

BiSeNet combina dos rutas: una ruta de contexto (context path) basada en ResNet-18, inicializada con pesos de ImageNet-1k (ILSVRC 2012), que captura información semántica global, y una ruta espacial que preserva detalle. Ambas se combinan mediante un módulo de refinamiento por atención (ARM) y un módulo de fusión de características (FFM). El modelo se entrena sobre CelebAMask-HQ, un conjunto de 30 000 rostros de CelebA-HQ con 19 máscaras de partes faciales. La entrada se redimensiona o rellena internamente a 512 x 512.

El empaquetado de fastforks añade dos backends de inferencia: `portable` (implementación en PyTorch portátil) y `kernels` (kernels CUDA optimizados). Se verifica paridad numérica frente al código original en su commit fijado: en CPU con float32 la diferencia máxima absoluta es <= 2,6e-05; en GPU con float16 la diferencia media es <= 0,0042 y el p99 <= 0,02 sobre los logits de salida. También se documentan rutas de compilación con `torch.compile` y TensorRT.

## Capacidades

- Segmentación semántica densa de rostros en 19 clases (piel, cejas, ojos, gafas, orejas, pendientes, nariz, boca, labios, cuello, collar, ropa, pelo, sombrero, etc.).
- Generación de máscaras por píxel a partir de una única imagen RGB.
- Salida de logits por píxel para post-procesado personalizado (argmax, umbrales, etc.).
- Ejecución en dos backends (`portable` y `kernels`) con paridad numérica verificada frente al código original.
- Soporte de `torch.compile` y TensorRT para aceleración en producción.
- Entrada de tamaño flexible (cualquier H x W >= 1, redimensionado o rellenado internamente).
- Integración como componente de parsing en pipelines de restauración facial (GFPGAN, CodeFormer, facexlib).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de segmentación.

## Casos de uso

- Restauración facial en pipelines de GFPGAN o CodeFormer: el modelo genera la máscara de partes faciales que estos pipelines usan para aplicar la restauración solo en las regiones relevantes, evitando artefactos en el fondo.
- Preprocesado en sistemas de reconocimiento facial: la máscara de piel, ojos y cejas permite alinear y normalizar recortes antes de pasarlos a un extractor de embeddings.
- Edición fotográfica selectiva: la segmentación por clases permite aplicar retoques (suavizado de piel, cambio de color de pelo, recoloreado de labios) de forma localizada sin afectar al resto de la imagen.
- Generación de máscaras para modelos generativos condicionados: la máscara de partes faciales sirve como condición espacial en tareas de inpainting o de transferencia de estilo facial.
- Análisis de atributos faciales a escala: la proporción de píxeles por clase (pelo, gafas, sombrero) permite extraer estadísticas agregadas sobre grandes conjuntos de imágenes.
- Componente de bajo coste en servicios de visión en tiempo real: con 2,38 ms por imagen de 1024x2048 en el backend `kernels` sobre una RTX 5060 Ti, es viable procesar vídeo a alta frecuencia de fotogramas.
- Anonimización selectiva: la máscara de piel y ojos permite difuminar solo las regiones identificativas del rostro en lugar de la imagen completa.

## Benchmarks y rendimiento

Precisión sobre LaPa test (2 000 imágenes), con matriz de confusión única por split, ojos izquierdo y derecho compartiendo clase y cejas compartiendo clase:

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels | Nota |
|---|---|---|---|---|---|---|
| `bisenet-face-parsing` | LaPa test (2 000 imágenes), mIoU / aAcc % | 69,11 / 93,52 | 69,11 / 93,52 | 69,12 / 93,52 | 69,11 / 93,52 | — |

Rendimiento de inferencia (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Entrada | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | vs portable | Memoria pico (MiB, allocated / reserved) original | portable | kernels |
|---|---|---|---|---|---|---|---|---|---|---|
| `bisenet-face-parsing` | 1024x2048 | 25,0 | 24,3 | 3,19 | 2,38 | 10,2x | 1,3x | 155 / 202 | 151 / 202 | 162 / 208 |

Arranque y primera llamada:

| Modelo | Carga (s) original | Carga (s) portable | Carga (s) kernels | Primera llamada (s) original | Primera llamada (s) portable | Primera llamada (s) kernels |
|---|---|---|---|---|---|---|
| `bisenet-face-parsing` | 0,16 | 0,20 (512x512) | 0,61 (512x512) | 0,47 | 0,28 (512x512) | 0,08 (512x512) |

`torch.compile` y TensorRT:

| Modelo | Entrada | Portable | Compile | TensorRT (fp16) | Kernels | Preparación compile (primera llamada en frío) | Construcción ONNX + engine | Memoria pico (alloc / reserved) portable | compile | kernels | TensorRT (engine + torch) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `bisenet-face-parsing` | 512x512 | 2,41 ms | 1,34 ms | 0,678 ms | 1,59 ms | 5,79 s | 12,9 s | 51 / 72 | 76 / 110 | 61 / 112 | 85 / 110 |
| `bisenet-face-parsing` | 1024x2048 | 3,19 ms | 2,09 ms | 1,40 ms (engine de logits a resolución completa) | 2,38 ms | 7,28 s | 16,2 s | 151 / 202 | 151 / 190 | 162 / 208 | 269 / 332 |

## Requisitos de hardware

- VRAM estimada: extremadamente baja. En fp16 sobre 512x512 el pico asignado por el allocator de PyTorch es de 51 MiB (portable) y 61 MiB (kernels); en 1024x2048 sube a 151-162 MiB.
- GPU recomendadas: cualquier GPU con soporte CUDA; los benchmarks se realizaron en una NVIDIA RTX 5060 Ti 16 GB (sm_120). También funciona en CPU en float32.
- Cabe holgadamente en cualquier GPU de consumo, incluidas gamas bajas y portátiles.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), `torch.compile`, TensorRT (vía exportación ONNX + engine). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia: 2,38 ms por imagen de 1024x2048 con kernels; 0,678 ms por imagen de 512x512 con TensorRT fp16; 1,34 ms con `torch.compile` en 512x512.
- Throughput estimado: a partir de la latencia de 2,38 ms por imagen en 1024x2048 con kernels, del orden de 400 imágenes por segundo en una sola GPU RTX 5060 Ti, sin tener en cuenta el resto del pipeline.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto / entrada | mIoU (LaPa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BiSeNet face parsing (fastforks) | Face parsing 19 clases | BiSeNet + ResNet-18 | Cualquier H x W; probado 512x512 y 1024x2048 | 69,11 | MIT (código y pesos); datos CelebAMask-HQ solo investigación | Hugging Face (tarjeta), pesos en release de facexlib |
| face-parsing.PyTorch (zllrunning) | Face parsing 19 clases | BiSeNet + ResNet-18 | 512x512 | no disponible en la información | MIT (código) | GitHub |
| facexlib parsing (xinntao) | Face parsing 19 clases | BiSeNet + ResNet-18 | 512x512 | no disponible en la información | MIT (código) | GitHub |

No se dispone en la información proporcionada de resultados de benchmarks de alternativas comparables para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- La precisión se mide sobre 2 000 imágenes de test de LaPa con nueve etiquetas faciales compartidas (incluido el fondo); el rendimiento en dominios distintos (iluminación, oclusión, ángulos extremos) no está documentado.
- El modelo está entrenado sobre CelebAMask-HQ, cuyos términos restringen el uso a investigación no comercial. Aunque el código y los pesos se publican bajo MIT, conviene revisar la licencia de los datos antes de un uso comercial.
- Riesgo de segmentación incorrecta en rostros ocluidos, de perfil, con gafas de sol o con maquillaje intenso; no se documentan métricas específicas para estos casos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- La tarjeta indica nivel "experimental"; el backend `kernels` requiere compilación y tiene un coste de carga mayor (0,61 s frente a 0,16-0,20 s del original y portable).
- El repositorio no aloja pesos: la descarga depende de enlaces externos del autor y de la verificación SHA-256; si esos enlaces cambian, la reproducibilidad puede verse afectada.
- La paridad numérica está verificada frente a un commit concreto del código original; cambios en versiones de PyTorch o CUDA pueden alterar ligeramente los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/bisenet
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Pesos originales (`parsing_bisenet.pth`): https://github.com/xinntao/facexlib/releases/download/v0.2.0/parsing_bisenet.pth
- Código original de facexlib (commit `260620ae9399`): https://github.com/xinntao/facexlib
- Repositorio face-parsing.PyTorch: https://github.com/zllrunning/face-parsing.PyTorch
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/bisenet/card.toml
- Licencia face-parsing.PyTorch: https://github.com/zllrunning/face-parsing.PyTorch/blob/d2e684cf1588b46145635e8fe7bcc29544e5537e/LICENSE
- Licencia facexlib: https://github.com/xinntao/facexlib/blob/260620ae93990a300f4b16448df9bb459f1caba9/LICENSE

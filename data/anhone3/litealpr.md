# anhone3/LiteALPR

## Resumen

LiteALPR es un sistema completo de reconocimiento automático de matrículas (ALPR/ANPR) publicado por el autor independiente anhone3 bajo el identificador `anhone3/LiteALPR`. No se trata de un modelo de lenguaje, sino de un pipeline de visión por computador compuesto por dos redes acopladas: un detector de matrículas basado en YOLOv8n modificado y un reconocedor de texto basado en SVTRv2-Tiny. El paquete asociado, `litealpr` v0.1.10, está pensado para despliegues de alto rendimiento en estaciones de trabajo y para entornos edge con recursos limitados.

La relevancia del proyecto reside en su relación precisión/coste: el detector declara 2,00 M de parámetros y 2,36 GFLOPs a 416x416, y el reconocedor 4,22 M de parámetros, lo que permite alcanzar 66,45 FPS de extremo a extremo en una RTX 3060 y 23,44 FPS en CPU de escritorio, además de 10,74-15,70 FPS en una Jetson Nano de 4 GB con TensorRT.

Los pesos se distribuyen en formato PyTorch y ONNX (y perfiles TensorRT/INT8 para edge), con un vocabulario de 38 tokens limitado a caracteres latinos (`A-Z`, `Đ`, `0-9` y el blank de CTC). La licencia es AGPL-3.0, lo que condiciona seriamente el uso comercial cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLOv8n-Efficient (C3Ghost en backbone P3/P4/P5 y cuello PANet) + reconocedor SVTR26-Tiny con decodificador Efficient RCTC |
| Parametros totales | Detector: 2,00 M; reconocedor: 4,22 M (no se publica el total agregado del pipeline) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada de imagen 416x416 en detección y 4 buckets de aspecto en reconocimiento (64x64, 48x96, 40x112, 32x128) |
| Tipos de cuantizacion | ONNX FP32; TensorRT FP16 (detector) e INT8 con 4 perfiles (reconocedor, 44 MB) |
| Idiomas soportados | No disponible como idioma natural; juego de caracteres latino `A-Z`, `Đ`, `0-9` (38 tokens con blank CTC) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch y ONNX; motores TensorRT para edge |

## Arquitectura y entrenamiento

El detector es una adaptación de YOLOv8n denominada YOLOv8n-Efficient: sustituye los bloques C2f de las etapas P3, P4 y P5 del backbone, así como los del cuello PANet, por bloques C3Ghost compuestos por convoluciones primarias 1x1 y convoluciones depthwise 5x5. El reconocedor es una variante de SVTRv2-Tiny llamada SVTR26-Tiny, con un decodificador Efficient RCTC sin atención que combina un cuello de botella de fusión de canales 1x1 con un average pooling en altura libre de parámetros, y redimensionado en 4 buckets según relación de aspecto.

El entrenamiento se realizó sobre dos corpus multinacionales específicos de tarea: 52.295 imágenes de escena completa para detección (partición 41.836/5.229/5.230) y 52.595 recortes de matrícula para reconocimiento (25.000/2.595/25.000). Las fuentes incluyen RodoSol-ALPR (Brasil, 20.000 escenas y 20.000 recortes), CCPD (China, 20.644 imágenes) y CBLPRD-330k (20.000 recortes, con eliminación de caracteres provinciales chinos en la normalización de etiquetas), además de un dataset público vietnamita, matrículas vietnamitas sintéticas, 1.036 recortes propios anonimizados y un dataset auxiliar europeo. El reconocimiento incorpora aumentación agresiva: desenfoque gaussiano, desenfoque lineal direccional, compresión JPEG, ruido gaussiano aditivo y transformaciones fotométricas/geométricas de estilo PARSeq.

## Capacidades

- Detección de matrículas en imágenes de escena completa con cajas delimitadoras y puntuación de confianza.
- Reconocimiento óptico de caracteres sobre el recorte de matrícula, devolviendo texto y score por instancia.
- Procesamiento por lotes de imágenes en pipelines de alto rendimiento (declara 66,45 FPS en GPU de escritorio).
- Despliegue en dispositivos edge mediante TensorRT, con perfiles INT8 y FP16.
- Manejo de matrículas de una y dos líneas (las de dos líneas se concatenan fila superior y luego inferior).
- Robustez ante degradación óptica simulada: desenfoque, ruido, compresión y variaciones fotométricas.
- Integración como biblioteca Python (`from litealpr import LiteALPR`) con descarga y caché automática de pesos.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidad de audio; no es un modelo generativo de texto.

## Casos de uso

- Control de acceso en parkings y recintos privados: el pipeline devuelve texto y caja por matrícula en una sola llamada, con latencia de milisegundos en GPU, adecuado para validar entradas en tiempo real contra una lista blanca.
- Peajes y control de tráfico: los 66,45 FPS en RTX 3060 permiten procesar varios flujos de vídeo simultáneos por nodo, y los 23,44 FPS en CPU cubren instalaciones sin GPU dedicada.
- Vigilancia perimetral en edge: los 10,74 FPS a 5 W y 15,70 FPS a 10 W en Jetson Nano 4GB con temperatura máxima de 39,0 °C y 44,5 °C respectivamente habilitan cámaras autónomas alimentadas por PoE sin refrigeración activa.
- Digitalización de flotas y logística: lectura por lotes de fotografías de vehículos para conciliar entradas y salidas de depósito, con el modelo operando sobre recortes y escenas completas.
- Auditoría de aparcamiento urbano: procesamiento offline de grandes volúmenes de imágenes almacenadas, donde el rendimiento en CPU (23,44 FPS) reduce el coste de cómputo frente a soluciones que exigen GPU.
- Investigación en visión por computador: el paquete, los manifiestos de partición en Zenodo y el paper en SoftwareX permiten reproducir experimentos y servir de baseline para ALPR multinacional.
- Preprocesado para sistemas de trazabilidad: extracción de matrícula como campo estructurado que alimenta bases de datos o pipelines posteriores de analítica.

## Benchmarks y rendimiento

| Componente | Metrica | Valor |
|---|---|---|
| Detector YOLOv8n-Efficient (416x416, ONNX FP32) | mAP@50 | 99,45 % |
| Detector YOLOv8n-Efficient (416x416, ONNX FP32) | mAP@50-95 | 88,07 % |
| Detector | GFLOPs / parametros | 2,36 / 2,00 M |
| Detector | Latencia GPU (RTX 3060) / CPU (Ryzen 5 4600G) | 9,02 ms / 17,45 ms |
| Reconocedor SVTR26-Tiny (ONNX FP32) | Exactitud de secuencia (25.000 recortes) | 89,14 % |
| Reconocedor | CER | 3,28 % |
| Reconocedor | Exactitud en 22.350 recortes reales (sin sinteticos vietnamitas) | 87,96 % |
| Reconocedor | Exactitud / CER en 20.036 recortes estrictamente no vistos | 89,25 % / 3,08 % |
| Reconocedor | Parametros y latencia | 4,22 M; 5,03 ms GPU / 8,32 ms CPU |
| Pipeline completo (5.230 imagenes holdout, ONNX FP32) | Exact match / CER | 77,55 % / 6,22 % |
| Pipeline completo | Throughput GPU (RTX 3060 12GB) / CPU (Ryzen 5 4600G) | 66,45 FPS / 23,44 FPS |
| Jetson Nano 4GB (TensorRT 8.2.1) | FPS a 5 W / 10 W | 10,74 / 15,70 |
| Jetson Nano 4GB | Temperatura maxima a 5 W / 10 W | 39,0 °C / 44,5 °C |

No se han publicado comparaciones directas con otros modelos ALPR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño (2,00 M y 4,22 M de parámetros) los pesos en FP32 ocupan del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA RTX 3060 12GB (medida de referencia del autor), RTX 4090, A100 o H100 para mayor throughput; Jetson Nano 4GB para edge.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte CUDA y en iGPU/CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime, TensorRT (con perfiles FP16 e INT8), PyTorch nativo a través del paquete `litealpr`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 9,02 ms de detección y 5,03 ms de reconocimiento en RTX 3060; 17,45 ms y 8,32 ms en Ryzen 5 4600G; 66,45 FPS y 23,44 FPS de pipeline completo en GPU y CPU respectivamente; 10,74-15,70 FPS en Jetson Nano.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Contexto/entrada | Notas |
|---|---|---|---|---|---|
| LiteALPR (este) | Detector + reconocedor ALPR | 2,00 M + 4,22 M | AGPL-3.0 | Imagen 416x416; 4 buckets de recorte | 99,45 % mAP@50; 89,14 % exactitud de secuencia; 66,45 FPS en RTX 3060 |
| YOLOv8n estándar | Detector de objetos genérico | 3,2 M (referencia pública) | AGPL-3.0 | Imagen configurable | No incluye reconocimiento de texto; requiere OCR externo |
| SVTRv2-Tiny estándar | Reconocedor de texto | No disponible | No disponible | Recorte de texto | Referencia arquitectónica del reconocedor; sin datos de rendimiento en la información disponible |
| Alternativas comerciales ALPR | Pipeline propietario | No disponible | Propietaria | No disponible | No disponible en la información proporcionada |

No se dispone de comparaciones numéricas publicadas frente a otros sistemas ALPR en la información consultada.

## Limitaciones y advertencias

- Prior geométrico: al prescindir de atención 2D, asume matrículas predominantemente horizontales y rígidas; matrículas muy curvadas, inclinadas u ocluidas pueden degradarse más rápido que con decodificadores con atención 2D.
- Juego de caracteres restringido a latinos (`A-Z`, `Đ`, `0-9`); escrituras no latinas como logogramas provinciales chinos, cirílico o árabe requieren diccionario personalizado y fine-tuning.
- Alcance de dominio limitado: la robustez óptica se evaluó con recortes degradados sintéticamente y en regiones presentes en los datos de entrenamiento, no en transferencia zero-shot a países no vistos ni en benchmarks de campo con degradación natural.
- Riesgo de error en cascada: un fallo de detección implica ausencia de lectura, y la exactitud exact-match del pipeline completo (77,55 %) es notablemente inferior a la del reconocedor aislado (89,14 %).
- Licencia AGPL-3.0: el uso en servicios de red obliga a liberar el código fuente derivado; para productos comerciales cerrados es necesario evaluar licenciamiento alternativo con el autor.
- No se han publicado análisis de sesgo demográfico ni geográfico más allá de la cobertura de los corpus de entrenamiento.
- El repositorio tiene 0 likes y 1.055 descargas, lo que indica una validación comunitaria todavía escasa.
- Las fechas de creación y actualización del repositorio (2026) y la referencia al paper en SoftwareX 2026 deben verificarse antes de citarlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/anhone3/LiteALPR
- Repositorio GitHub: https://github.com/vn-anhnth/LiteALPR/tree/v0.1.10
- Paquete PyPI: https://pypi.org/project/litealpr/0.1.10/
- Documentación: https://vn-anhnth.github.io/LiteALPR/0.1.10/
- Archivo Zenodo y manifiestos de partición: https://doi.org/10.5281/zenodo.24502913
- DOI del paper (SoftwareX): https://doi.org/10.5281/zenodo.22722292
- Dataset RodoSol-ALPR: https://github.com/raysonlaroca/rodosol-alpr-dataset
- Dataset CCPD: https://github.com/detectRecog/CCPD
- Dataset CBLPRD-330k: https://github.com/SunlifeV/CBLPRD-330k
- Dataset vietnamita (Kaggle): https://www.kaggle.com/datasets/duydieunguyen/licenseplates
- Dataset europeo auxiliar (Kaggle): https://www.kaggle.com/datasets/abdelhamidzakaria/european-license-plates-dataset

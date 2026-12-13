# fastforks/film

## Resumen

FILM (Frame Interpolation for Large Motion) es una red neuronal convolucional disenada especificamente para la interpolacion de fotogramas en video, es decir, la generacion del fotograma intermedio entre dos imagenes consecutivas. El modelo fue publicado originalmente por Reda et al. en ECCV 2022 y esta implementacion concreta, alojada en el repositorio `fastforks/film`, actua como model card de referencia para los pesos oficiales de los autores, que se descargan desde enlaces externos y se verifican mediante SHA-256. No contiene pesos propios: es una ficha que documenta variantes, licencias y protocolos de evaluacion.

La relevancia de esta ficha radica en que estandariza el acceso a los pesos `film_net` con los pesos Style (la variante por defecto publicada), portados desde el codigo original de Google Research a traves del port de `dajes/frame-interpolation-pytorch`. El modelo resuelve el problema del movimiento grande entre fotogramas, un escenario donde los metodos clasicos de interpolacion fallan por la gran disparidad entre las dos imagenes de entrada.

Arquitectonicamente es una red de interpolacion multi-escala con piramide de imagenes de 7 niveles, un extractor de caracteristicas convolucional compartido entre niveles y un decodificador tipo U-Net. Esta pensada para inferencia en GPU con soporte de CUDA, PyTorch y backends optimizados (`portable`, `kernels`, TensorRT), y esta liberada bajo licencia Apache-2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN multi-escala con piramide de imagenes de 7 niveles, extractor de caracteristicas compartido, piramide de flujo residual bidireccional y decodificador tipo U-Net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 (por defecto), fp16 (soportado en GPU y TensorRT) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `.pt` (PyTorch, `film_net_fp32.pt`) |

## Arquitectura y entrenamiento

FILM construye una piramide de imagenes de 7 niveles a partir de los dos fotogramas de entrada. Un unico sub-arbol convolucional extrae caracteristicas compartidas por todos los niveles, de modo que los niveles gruesos se benefician de muestras de entrenamiento finas. Sobre esa base, se calcula una piramide de flujo residual en ambas direcciones con un predictor compartido entre los niveles gruesos, y las imagenes y caracteristicas de ambos fotogramas se deforman (warp) al instante temporal objetivo en los 5 niveles mas finos. Un decodificador tipo U-Net reconstruye el fotograma intermedio.

El entrenamiento se realizo sobre el dataset Vimeo-90K, en su configuracion de septuplets/triplets para interpolacion de fotogramas, segun la configuracion `film_net-Style.gin` del repositorio original de Google Research. El modelo esta entrenado especificamente para predecir el fotograma central (timestep 0.5); otros instantes temporales se soportan en la medida en que el codigo upstream lo permita. La implementacion `fastforks` anade kernels optimizados para el backend `kernels`, ademas de un backend `portable` compatible con PyTorch estandar, y verifica la paridad numerica con el codigo original (diferencia maxima de 5e-05 en CPU float32).

## Capacidades

- Interpolacion de fotogramas de video: genera el fotograma intermedio entre dos imagenes RGB consecutivas en un `timestep` configurable (0.5 por defecto, 0 = primer fotograma, 1 = segundo).
- Manejo de movimiento grande entre fotogramas gracias a la piramide multi-escala y al flujo residual bidireccional.
- Entrada de imagenes RGB de cualquier resolucion H x W >= 64, con padding automatico a multiplos de 64.
- Salida en RGB normalizado en el rango [0, 1].
- Soporte de precision fp16 y fp32, con backend `portable`, backend `kernels` y compilacion con TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision de alto nivel, audio ni generacion de texto.

## Casos de uso

- **Conversion de framerate en postproduccion**: el modelo puede duplicar la tasa de fotogramas de un video (por ejemplo, de 30 a 60 fps) interpolando el fotograma intermedio entre cada par consecutivo, con calidad medida de 27.63 dB PSNR en DAVIS 2017 480p.
- **Camaras lentas (slow motion)**: generar fotogramas intermedios para reproducir secuencias a velocidades reducidas sin artefactos de congelado, aprovechando la capacidad de manejar movimiento grande entre fotogramas.
- **Restauracion de video con baja tasa de captura**: interpolar fotogramas perdidos en grabaciones antiguas o de baja cadencia, usando el `timestep` configurable para reconstruir el instante deseado.
- **Pipeline de vision por computador**: aumentar la densidad temporal de datasets de video para tareas de seguimiento, deteccion o segmentacion, donde mas fotogramas mejoran la robustez del entrenamiento.
- **Sintesis de video generativo**: usar el modelo como componente de interpolacion en pipelines de generacion de video por difusion, suavizando transiciones entre fotogramas clave.
- **Prototipado en GPU de consumo**: con 2.4 GiB de memoria pico en 1080x1920 y 328 ms por interpolacion en una RTX 5060 Ti 16 GB, es viable para experimentacion local sin infraestructura de datacenter.
- **Despliegue en produccion con TensorRT**: la compilacion a TensorRT reduce el tiempo de inferencia a 189 ms por fotograma en 1080x1920, adecuado para pipelines de procesamiento por lotes.

## Benchmarks y rendimiento

### Precision en datasets publicos

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | TensorRT |
|---|---|---|---|---|---|---|---|
| `film` | DAVIS 2017 480p, 180 triplets, PSNR / SSIM | 27.63 / 0.8105 | 27.46 / 0.8092 | 27.63 / 0.8105 | 27.63 / 0.8105 | 27.63 / 0.8104 | no disponible |
| `film` | DAVIS 2017, 90 triplets a 1080p, PSNR | no disponible | no disponible | 28.71 | no disponible | no disponible | 28.71 |

### Velocidad y memoria (interpolacion sintetica 1080x1920)

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `film` | 464 | 412 | 328 | 1.4x | 2953 / 3556 | 2397 / 2702 | 2397 / 2942 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Portable (s) | Kernels (s) | Primera llamada original (s) | Portable (s) | Kernels (s) |
|---|---|---|---|---|---|---|
| `film` | 0.29 | 0.43 | 0.65 | 0.95 | 0.42 | 0.33 |

### torch.compile y TensorRT (1080x1920)

| Modelo | Portable | Compile | TensorRT | Kernels | Compilacion (s) | ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `film` | 412 ms | 332 ms | 189 ms | 328 ms | 41.1 | 203 |

## Requisitos de hardware

- **VRAM estimada**: 2.4 GiB de memoria pico asignada en 1080x1920 con backend `portable` o `kernels`; 2.95 GiB con el codigo original. Para resoluciones mayores, la memoria escala: 13.0 GiB pico asignados en 1988x2880 con fp16.
- **GPU recomendadas**: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks), asi como cualquier GPU NVIDIA con soporte CUDA y sm_120 o superior. Para resoluciones 4K, se recomienda al menos 16 GB de VRAM.
- **GPU de consumo**: si, cabe holgadamente en GPUs de consumo con 8 GB o mas para resoluciones 1080p; para 4K se necesita una GPU de 16 GB o superior.
- **Opciones de despliegue**: PyTorch con backend `portable`, backend `kernels` (kernels optimizados en `fastforks/kernels`), compilacion con `torch.compile` y TensorRT. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia**: 328 ms por interpolacion 1080x1920 con backend `kernels`; 189 ms con TensorRT. Primera llamada en 0.33 s con `kernels`, 0.42 s con `portable`.
- **Throughput**: no disponible de forma explicita, pero derivable de la latencia (aproximadamente 3 fotogramas por segundo en 1080x1920 con `kernels`, 5.3 con TensorRT).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Uso comercial | Notas |
|---|---|---|---|---|---|
| FILM (esta ficha) | no disponible | 2 imagenes RGB, H x W >= 64 | Apache-2.0 | si | Movimiento grande, piramide de 7 niveles |
| RIFE | no disponible | 2 imagenes RGB | MIT (segun version) | si | Mas rapido, menor calidad en movimiento grande |
| DAIN | no disponible | 2 imagenes RGB + profundidad | research-only en algunas versiones | limitado | Requiere mapa de profundidad |
| Super SloMo | no disponible | 2 imagenes RGB | research-only | limitado | Enfocado a slow motion |

No se han publicado en la informacion disponible resultados comparativos directos con RIFE, DAIN o Super SloMo; la comparativa se limita a caracteristicas generales conocidas de la categoria.

## Limitaciones y advertencias

- **Alucinacion visual**: como todo modelo generativo de interpolacion, puede inventar contenido inexistente en oclusiones o movimientos complejos, especialmente con objetos que aparecen o desaparecen entre fotogramas.
- **Entrenado para el fotograma central**: el modelo esta optimizado para `timestep` 0.5; otros instantes temporales dependen de lo que permita el codigo upstream y pueden degradar la calidad.
- **Resolucion minima**: requiere H x W >= 64; las imagenes se rellenan (padding) a multiplos de 64, lo que puede introducir artefactos en los bordes si no se recortan despues.
- **Sin capacidades de lenguaje**: no procesa texto, no soporta tool calling ni agentes; no debe usarse para tareas de NLP.
- **Licencia**: Apache-2.0 permite uso comercial, pero la model card advierte que el paquete original es de uso de investigacion y recomienda revisar las cadenas de licencia antes de cualquier otro uso.
- **Pesos no alojados**: el repositorio no contiene pesos; la descarga depende de enlaces externos a GitHub Releases, con verificacion SHA-256 obligatoria.
- **Dependencia de CUDA**: el backend `kernels` requiere GPU NVIDIA compatible; el backend `portable` es la alternativa para CPU o GPUs no soportadas, con mayor latencia.
- **Sesgos**: no se documentan sesgos especificos, pero al entrenarse con Vimeo-90K puede tener peor rendimiento en dominios visuales alejados de ese dataset (animacion, imagenes medicas, vision nocturna).

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/film
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original portado (dajes): https://github.com/dajes/frame-interpolation-pytorch
- Commit de referencia del port: https://github.com/dajes/frame-interpolation-pytorch/tree/33bf477ea2c6
- Pesos oficiales (release v1.0.2): https://github.com/dajes/frame-interpolation-pytorch/releases/tag/v1.0.2
- Repositorio original de Google Research: https://github.com/google-research/frame-interpolation
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/interpolation/models/film/card.toml
- Paper original (Reda et al., ECCV 2022): no disponible en la informacion proporcionada.

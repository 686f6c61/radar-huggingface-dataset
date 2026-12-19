# GRIMCREEPER/nsfw-face-swap

## Resumen

NSFW Face Swap es un pipeline de intercambio de caras (face swap) sin filtro de contenido, distribuido como repositorio de Hugging Face por el usuario GRIMCREEPER. No es un modelo entrenado desde cero, sino una envoltura de un solo archivo sobre el grafo InsightFace + ONNX Runtime que ya utilizan herramientas como Roop, FaceFusion o ReActor, con la particularidad de que elimina cualquier etapa de moderacion previa. El objetivo declarado es procesar imagenes fijas, video y fotogramas de GIF en local, sin subida a servidores ni colas de espera.

El componente central es el modelo de intercambio `inswapper_128.onnx` (unos 529 MB), acompanado del detector y reconocedor `buffalo_l` (SCRFD `det_10g.onnx` y ArcFace, unos 289 MB), ambos descargados de repositorios externos. La resolucion de trabajo del swap es de 128x128 por recorte facial, lo que condiciona fuertemente la calidad en planos de cuerpo completo. El repositorio de Hugging Face tiene un tamano de 0.0 GB porque no aloja los pesos.

Su relevancia es limitada pero concreta: los autores de este tipo de herramientas suelen anadir clasificadores NSFW que rechazan imagenes legitimas (cuerpo completo, ropa de bano, poca luz, fotografia artistica). Esta ficha documenta ese enfoque sin moderacion, sus limitaciones tecnicas y las implicaciones legales y eticas de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision por computador: detector SCRFD (`det_10g.onnx`) + reconocedor ArcFace (`buffalo_l`) + modelo de swap `inswapper_128.onnx` sobre ONNX Runtime |
| Parametros totales | No disponible (pesos ONNX de ~529 MB para el swap y ~289 MB para `buffalo_l`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | Ingles (etiqueta `en`; la CLI y la documentacion estan en ingles) |
| Licencia | MIT para el repositorio; el modelo `inswapper_128.onnx` es de investigacion y uso no comercial segun su host upstream |
| Formato de pesos | ONNX (`inswapper_128.onnx`, `det_10g.onnx`); no se incluyen pesos en el repo |

## Arquitectura y entrenamiento

El pipeline sigue cuatro etapas encadenadas: deteccion facial con SCRFD (`det_10g.onnx`) a una resolucion de entrada configurable (`--det-size`, 640 por defecto, 1024 recomendado para planos de cuerpo completo); extraccion de landmarks y embedding de identidad con ArcFace (`buffalo_l`); intercambio de identidad mediante `inswapper_128.onnx`, que opera sobre un recorte de 128x128; y pegado del recorte de vuelta al fotograma original mediante deformacion inversa con mascara desvanecida.

No hay datos de entrenamiento propios: el autor no entrena ningun modelo, reutiliza los pesos publicos de InsightFace y de `inswapper_128`. Tampoco se documenta RLHF, DPO ni ajuste fino alguno. Las innovaciones que describe la model card son de postprocesado y de configuracion, no de arquitectura: deteccion a mayor resolucion con swap sobre recorte reescalado, paso de restauracion facial (GFPGAN, CodeFormer o GFPGAN-v1.4) sobre el recorte intercambiado, difuminado gaussiano de la mascara de pegado (9-15 px), transferencia de color en espacio LAB sobre los canales L y A, reduccion de ruido con `fastNlMeansDenoisingColored` antes de la deteccion en fuentes con poca luz, y reutilizacion del recorte anterior cuando el delta de pose entre fotogramas no supera unos 5 grados para mitigar el parpadeo temporal.

## Capacidades

- Intercambio de caras en imagenes fijas, con seleccion de la cara origen y de la cara destino por indice de izquierda a derecha.
- Intercambio de caras en video y en fotogramas de GIF, con control de cada N fotogramas (`--every`) y limite de fotogramas procesados (`--max-frames`).
- Intercambio de todas las caras detectadas en un fotograma mediante `--all-faces`.
- Procesado por lotes desde linea de comandos.
- Ejecucion local en CPU (`CPUExecutionProvider`) o GPU NVIDIA (`CUDAExecutionProvider`).
- Flujo de trabajo con extraccion y reconstruccion manual de video mediante ffmpeg, que permite insertar un paso de restauracion entre el swap y el montaje final.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision por lenguaje natural, tool calling, agentes ni modo de pensamiento.
- No tiene capacidades multilingues: la interfaz y la documentacion estan solo en ingles.

## Casos de uso

- Postproduccion audiovisual con control local: extraer los fotogramas con ffmpeg, aplicar el swap con `--det-size 640` y un paso de restauracion GFPGAN o CodeFormer, y reconstruir el video con libx264 a CRF 17. Es adecuado porque todo el proceso ocurre en la maquina del usuario, sin subida de material a terceros.
- Prototipado de efectos de doblaje o sustitucion de actor en cortos independientes: el modo video con `--every` reduce el coste de computo cuando el movimiento es lento y el pipeline reutiliza el recorte entre fotogramas.
- Procesado por lotes de un archivo de fotogramas: la CLI admite `--max-frames` y `--every`, de modo que se puede lanzar sobre directorios de imagenes ya extraidas y reanudar o limitar el trabajo segun la capacidad de la maquina.
- Evaluacion tecnica de limites de calidad en swaps de baja resolucion: el modelo sirve como banco de pruebas para medir cuanto mejora la similitud de identidad (coseno ArcFace de 0.82 a 0.89 segun el autor) al anadir restauracion facial y ajuste de mascara.
- Investigacion sobre deteccion de deepfakes: al ser un pipeline reproducible y de codigo legible en un solo archivo, es util para generar conjuntos de prueba controlados y estudiar los artefactos de borde, el parpadeo temporal y la perdida de detalle de piel.
- Escenarios de baja luz o ruido donde otros detectores descartan caras: la combinacion de reduccion de ruido previa con `fastNlMeansDenoisingColored` y `--det-size 1024` permite recuperar detecciones que fallan con la configuracion por defecto.

## Benchmarks y rendimiento

El autor publica mediciones en un entorno de 2 vCPU y 1.9 GB de RAM con `CPUExecutionProvider`:

| Carga de trabajo | Resultado |
|---|---|
| Imagen fija 960x1696, `det-size 640` | ~27 s (arranque en frio ~50 s incluyendo carga de modelos) |
| RSS pico, imagen fija | ~1.6 GB |
| Video 378x600, `det-size 320` | 4.2 s por fotograma (24 fotogramas, ~100 s) |
| Similitud de identidad resultado frente a origen (coseno ArcFace) | 0.82 - 0.89 |

Regla practica indicada por el autor en CPU: fotogramas x 4 s. En una GPU moderna, cada fotograma se situa por debajo de un segundo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los pesos ONNX suman unos 818 MB entre `buffalo_l` (289 MB) e `inswapper_128.onnx` (529 MB), por lo que caben con holgura en cualquier GPU con 4 GB o mas.
- GPU recomendadas: el autor solo cita `CUDAExecutionProvider` sin modelos concretos; por el tamano de los pesos, cualquier GPU NVIDIA con soporte CUDA y 4 GB de VRAM es suficiente (RTX 3050, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA moderna; en CPU funciona con un pico de ~1.6 GB de RAM.
- Opciones de despliegue: script CLI `swap.py` con ONNX Runtime; el autor recomienda extraer y reconstruir el video con ffmpeg para clips que necesiten un paso de restauracion intermedio. No se documenta integracion con vLLM, TGI, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: ~27 s por imagen fija de 960x1696 en CPU con `det-size 640`; 4.2 s por fotograma de video 378x600 con `det-size 320`; menos de 1 s por fotograma en GPU moderna segun el autor.

## Comparativa con modelos similares

| Herramienta | Enfoque | Resolucion de swap | Moderacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSFW Face Swap (GRIMCREEPER) | Script CLI de un archivo sobre InsightFace + ONNX Runtime | 128x128 por recorte | Sin filtro | MIT en el repo; `inswapper_128` no comercial | Hugging Face, repo de 0.0 GB (sin pesos) |
| Roop | Aplicacion de escritorio con interfaz grafica | 128x128 | Sin filtro en versiones originales | No disponible en la informacion | GitHub |
| FaceFusion | Suite con interfaz y CLI, multiples procesadores | 128x128 y modelos alternativos | Configurable | No disponible en la informacion | GitHub |
| ReActor (ComfyUI) | Nodo para ComfyUI | 128x128 | Configurable | No disponible en la informacion | GitHub |

Los cuatro comparten el mismo nucleo InsightFace + `inswapper_128`, de modo que la calidad base es equivalente; las diferencias estan en la ergonomia (interfaz grafica frente a CLI), en las etapas de restauracion integradas y en el control de moderacion. No se dispone de datos comparativos de rendimiento entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido a mayores de 18 anos segun la propia model card; el contenido generado con este pipeline puede tener implicaciones legales graves en funcion de la jurisdiccion.
- `inswapper_128.onnx` es de investigacion y uso no comercial segun su host upstream, aunque el repositorio declare licencia MIT. La licencia MIT del repo no cubre los pesos descargados de terceros.
- Resolucion de swap fija en 128x128: en planos de cuerpo completo la cara ocupa 50-90 px y el resultado pierde detalle de piel (pecas, lineas de bronceado, sudor, piel de gallina).
- Sin etapa de segmentacion: manos, pelo o ropa que oculten parcialmente la cara son pintados por el swap. El autor sugiere un face-parser BiSeNet para limitar el intercambio a regiones de piel, nariz, ojos y cejas.
- Parpadeo temporal en video: cada fotograma se procesa de forma independiente; la mitigacion propuesta (reutilizar el recorte si el delta de pose es menor de ~5 grados) es heuristica.
- Costuras visibles en el borde del recorte si no se aplica difuminado de mascara (9-15 px) y coincidencia de histograma de color.
- Desplazamiento de color entre cuerpos con balance de blancos o tono de piel distintos; requiere transferencia en espacio LAB.
- En fuentes con poca luz o ruido el detector pierde confianza, los landmarks oscilan y se saltan caras en fotogramas alternos.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de artefactos visuales y de identidades mal emparejadas cuando hay varias caras en el fotograma.
- El repositorio no aloja los pesos, por lo que la reproducibilidad depende de que los enlaces externos de InsightFace y de `inswapper_128.onnx` sigan disponibles.
- El autor advierte explicitamente de leer la seccion de etica y legal antes de instalar; no se incluye ningun medio en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GRIMCREEPER/nsfw-face-swap
- Pesos de `inswapper_128.onnx`: https://huggingface.co/ezioruan/inswapper_128.onnx/resolve/main/inswapper_128.onnx
- Paquete `buffalo_l` de InsightFace: https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip
- Roop: https://github.com/s0md3v/roop
- Roop-Unleashed: https://github.com/C0untFloyd/roop-unleashed
- FaceFusion: https://github.com/facefusion/facefusion
- ReActor para ComfyUI: https://github.com/Gourieff/comfyui-reactor-node

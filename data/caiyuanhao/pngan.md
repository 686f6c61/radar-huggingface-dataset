# CaiYuanhao/PNGAN

## Resumen

PNGAN (Pixel-level Noise-aware GAN) es un modelo generativo adversario disenado para sintetizar ruido de camara realista sobre fotografias limpias en sRGB y para eliminar ruido de imagenes ya capturadas. Lo desarrolla Yuanhao Cai y colaboradores (Universidad de Harvard, Universidad de Tsinghua y Johns Hopkins University) y se presento en NeurIPS 2021 con el titulo "Learning to Generate Realistic Noisy Images via Pixel-level Noise-aware Adversarial Training". El repositorio de Hugging Face publicado por CaiYuanhao contiene los pesos del generador de ruido y tres denoisadores preentrenados (MIRNet sobre SIDD y PolyU, RIDNet sobre Nam) afinados con pares generados por PNGAN.

El modelo resuelve un problema clasico en restauracion de imagen: la falta de pares reales ruido-limpio para entrenar denoisers. En lugar de depender de ruido gaussiano sintetico, PNGAN aprende la distribucion de ruido de sensores concretos a partir del dataset SIDD, condicionando la generacion a la camara y al ISO. El generador es una extension condicionada por camara de SMNet, con un filtro de textura Bayer y un estimador de fuerza de ruido para imagenes sin metadatos EXIF.

La relevancia actual del repositorio radica en que ofrece pesos listos para usar (generador en formato PyTorch `.pt` y denoisers en `.safetensors`) y una demo interactiva en Hugging Face Spaces, algo poco habitual en trabajos academicos de restauracion de imagen de 2021. El tamano del repositorio es de 0,3 GB y la licencia es MIT, lo que facilita su uso comercial y su integracion en pipelines de aumento de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN con generador SMNet condicionado por camara e ISO, discriminador a nivel de pixel y denoiser preentrenado para alineamiento de contenido |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (generador) y `.safetensors` (denoisers MIRNet y RIDNet) |

## Arquitectura y entrenamiento

PNGAN se compone de tres piezas: un generador SMNet condicionado por camara e ISO, un denoiser preentrenado que alinea el contenido de la escena y un discriminador a nivel de pixel que alinea las estadisticas del ruido. El generador recibe una imagen RGB limpia y un campo de ruido aleatorio nuevo, y modela como varia el ruido con el brillo, el color y la posicion dentro del patron Bayer 2x2. Incluye un filtro de textura Bayer y un estimador de fuerza de ruido para imagenes que carecen de metadatos de captura.

El entrenamiento utilizo 7.680 recortes emparejados extraidos de 320 pares de imagenes SIDD Medium sRGB. Los cinco telefonos de origen fueron LG G4, Google Pixel, iPhone 7, Nexus 6 y Galaxy S6 Edge. La model card advierte que el ruido generado para un sensor o pipeline de procesado distinto es una aproximacion. La entrada y la salida son imagenes sRGB renderizadas, no datos RAW.

## Capacidades

- Generacion de ruido de camara realista sobre fotografias limpias en sRGB, con control de fuerza mediante el parametro `--strength` (por ejemplo, 1x y 3x).
- Seleccion automatica de camara e ISO a partir de metadatos EXIF cuando estan disponibles; en su ausencia, estimacion de la fuerza de ruido a partir de la imagen.
- Perfiles de camara explicitos (por ejemplo, `S6-800`) para fijar la configuracion de captura.
- Control de la realizacion del ruido mediante semilla, lo que permite muestrear distintas instancias de ruido para la misma imagen limpia.
- Eliminacion de ruido con tres denoisers preentrenados: MIRNet sobre SIDD, MIRNet sobre PolyU y RIDNet sobre Nam.
- Generacion de pares ruido-limpio sinteticos para aumento de datos en el entrenamiento de otros denoisers.
- Procesamiento de imagenes a resolucion completa mediante CLI; la demo interactiva limita la previsualizacion a 768 pixeles en el lado mayor y 262.144 pixeles en total.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo de imagen.

## Casos de uso

- Aumento de datos para entrenamiento de denoisers: se generan pares ruido-limpio realistas a partir de un dataset limpio, lo que permite entrenar redes de restauracion sin necesidad de capturas reales emparejadas y con control de la camara simulada.
- Evaluacion de robustez de pipelines de vision: se inyecta ruido realista con distintas intensidades y perfiles de camara para medir como degradan tareas posteriores como deteccion, segmentacion o reconocimiento.
- Restauracion de fotografias con ruido de alta ISO: los denoisers MIRNet y RIDNet incluidos permiten limpiar capturas reales; la model card reporta mejoras de PSNR de 19,05 dB a 37,69 dB en SIDD, de 35,58 dB a 36,58 dB en PolyU y de 33,76 dB a 40,58 dB en Nam.
- Simulacion de condiciones de captura en el diseno de camaras: permite explorar como se comportaria una escena bajo distintos ISOs y sensores antes de disponer del hardware.
- Preprocesado en pipelines de fotografia computacional: integracion del denoiser en el revelado para reducir ruido antes de etapas de nitidez o correccion de color.
- Investigacion en modelado de ruido de sensores: el generador condicionado por camara sirve como banco de pruebas para estudiar la relacion entre brillo, color y posicion Bayer en el ruido.
- Docencia y demostraciones: la demo en Hugging Face Spaces y el CLI permiten reproducir experimentos de generacion y eliminacion de ruido con pocos comandos.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks comparativas con otros modelos. Solo incluye resultados de PSNR RGB sobre imagen completa para los denoisers incluidos:

| Ejemplo | Entrada ruidosa | Restaurada |
|---|---:|---:|
| SIDD · `0010-0013.png` | 19,05 dB | 37,69 dB |
| PolyU · `NikonD800_5_125_6400_stair_11_real.png` | 35,58 dB | 36,58 dB |
| Nam · `1024_2560.png` | 33,76 dB | 40,58 dB |

Ademas, la model card reporta el RMS de ruido en escala de 8 bits para el ejemplo de generacion: 7,6 a 1x, 22,9 a 3x y 24,4 en la captura real de referencia, sobre un recorte de 256x256 pixeles. No se han publicado resultados de benchmarks comparativos (PSNR, SSIM frente a otros generadores de ruido) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 0,3 GB, por lo que los pesos caben con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican; por el tamano del repositorio, una GPU consumer como RTX 3060 o superior deberia ser suficiente para inferencia a resolucion completa.
- Cabe en GPU consumer: si, dado el tamano de los pesos; la demo interactiva limita la resolucion a 768 pixeles en el lado mayor.
- Opciones de despliegue: CLI propio (`python inference.py`) y demo local (`python -m demo`); los pesos se descargan de Hugging Face en el primer uso y se cachean. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como alternativas de la misma categoria (generacion de ruido y eliminacion de ruido de imagen) podrian citarse enfoques como el ruido gaussiano sintetico clasico, los modelos de ruido calibrado por sensor o los denoisers supervisados sobre SIDD, pero la model card no incluye comparaciones numericas con ellos, por lo que no es posible establecer una tabla rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PNGAN | no disponible | no aplica | PSNR reportado en la model card (ver seccion anterior) | MIT | Pesos en Hugging Face y codigo en GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El ruido generado para sensores o pipelines de procesado distintos de los cinco telefonos de entrenamiento (LG G4, Google Pixel, iPhone 7, Nexus 6 y Galaxy S6 Edge) es solo una aproximacion.
- La entrada y la salida son imagenes sRGB renderizadas; el modelo no opera sobre datos RAW ni modela el pipeline completo del sensor.
- La seleccion automatica de camara e ISO depende de metadatos EXIF; sin ellos, la estimacion de fuerza de ruido puede ser menos precisa.
- La demo interactiva limita la resolucion a 768 pixeles en el lado mayor y 262.144 pixeles en total; para resolucion completa hay que usar el CLI.
- No se documentan sesgos demograficos ni de contenido, pero al ser un modelo de imagen puede amplificar caracteristicas de las escenas de entrenamiento (SIDD) y no se ha evaluado su comportamiento fuera de ese dominio.
- Riesgo de alucinacion en el sentido de generar texturas o patrones de ruido que no correspondan a la captura real; conviene validar visualmente los pares generados antes de usarlos en produccion.
- No se dispone de informacion sobre cuantizacion ni sobre optimizaciones de inferencia (TensorRT, ONNX), lo que puede limitar el despliegue en entornos con requisitos estrictos de latencia.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el mantenimiento del repositorio depende del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaiYuanhao/PNGAN
- Demo online: https://huggingface.co/spaces/CaiYuanhao/PNGAN
- Repositorio GitHub: https://github.com/caiyuanhao1998/PNGAN
- Paper (arXiv): https://arxiv.org/abs/2204.02844
- Receta de entrenamiento: https://github.com/caiyuanhao1998/PNGAN/blob/main/training/README.md
- Dataset SIDD: https://abdokamel.github.io/sidd/
- Pesos del generador: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/pngan-generator.pt
- Pesos MIRNet SIDD: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/mirnet-sidd.safetensors
- Pesos MIRNet PolyU: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/mirnet-polyu.safetensors
- Pesos RIDNet Nam: https://huggingface.co/CaiYuanhao/PNGAN/resolve/main/ridnet-nam.safetensors

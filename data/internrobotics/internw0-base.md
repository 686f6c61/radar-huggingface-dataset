# InternRobotics/InternW0-Base

## Resumen

InternW0-Base es un modelo de mundo fisico y accion (world-action model) para robotica desarrollado por InternRobotics, orientado a manipulacion robotica. Su propuesta central es una arquitectura asimetrica video-accion: un experto VideoDiT de gran capacidad predice video futuro a mayor horizonte y un experto ActionDiT mas ligero y rapido genera chunks de accion continua, enlazados mediante enrutado K/V condicionado por observacion. El objetivo es "predecir despacio y actuar rapido", desacoplando el coste de la prediccion visual de la frecuencia de control.

El repositorio publica unicamente la inicializacion **InternW0-Base**, derivada del paso 30.000 de preentrenamiento heterogeneo, con checkpoint nativo de PyTorch y los contratos de normalizacion de acciones y procedencia. No es un modelo autonomo de Transformers y no ha recibido postentrenamiento de tareas en este repositorio: esta pensado para postentrenamiento en el dominio objetivo RoboTwin (ALOHA).

La relevancia actual radica en el enfoque de world model acoplado a control continuo con flow matching, que comparte representacion predictiva entre planificacion visual y ejecucion de acciones, reduciendo la latencia del actuador sin renunciar a un planificador de video de 5B con motor Wan2.2-TI2V.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asimetrica video-accion: VideoDiT (planificador, base Wan2.2-TI2V-5B) + ActionDiT (ejecutor) con enrutado K/V condicionado por observacion (OVCR) y flow matching continuo |
| Parametros totales | 7.352.528.643 elementos de tensor (serializados en float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de plan de video de 96 ticks de accion; horizonte de accion 64; chunk de accion 16; stride video/accion 8) |
| Tipos de cuantizacion | no disponible (checkpoint nativo en float32) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | Checkpoint nativo PyTorch (`InternW0-Base.pt`, alias LFS `pytorch_model.bin`), `config.json`, `normalization.json`, `InternW0-Base.transfer.json` |

Detalles adicionales de configuracion:

| Parametro | Valor |
|---|---|
| Capas VideoDiT | 30 |
| Dimensión oculta VideoDiT | 3072 |
| Capas ActionDiT | 30 |
| Dimensión oculta ActionDiT | 1024 |
| Encoder de observacion | DINOv3 ViT-B/16 congelado (entrada 384x320, features de 768-D) |
| VAE y text encoder | Wan2.2 VAE y UMT5 congelados, externos |
| Soft-prompt bank | 8 tokens objetivo por chunk |
| Interfaz accion/propio | 37 dimensiones canonicas, 14 slots validos en RoboTwin ALOHA |
| Tensiones del checkpoint | 1977 |
| Tamano del repo | 29,4 GB |
| Paso de preentrenamiento origen | 30000 (formato `rlh-fastwam-canonical-2`) |

## Arquitectura y entrenamiento

InternW0 separa dos expertos con capacidades muy distintas. El **VideoDiT planner** se construye sobre Wan2.2-TI2V-5B (30 capas, hidden size 3072) y produce contexto predictivo reutilizable a horizonte largo (plan de video de 96 ticks de accion). El **ActionDiT executor** (30 capas, hidden size 1024) genera chunks de accion de tamano 16 con un horizonte total de 64. La conexion entre ambos se realiza mediante **OVCR** (enrutado K/V condicionado por observacion), que adapta el contexto de video cacheado a estados recien observados, de modo que el ejecutor puede reutilizar representaciones del planificador sin recalcular la prediccion visual completa en cada paso de control.

Tanto video como accion se generan con **flow matching continuo**, lo que permite modelar trayectorias de accion multimodales sin discretizacion. La observacion se codifica con un DINOv3 ViT-B/16 congelado (384x320, 768-D), y el condicionamiento textual usa el text encoder UMT5 de Wan2.2 junto con el VAE del mismo modelo. La interfaz de accion y propriocepcion es un vector canonico de 37 dimensiones del que 14 slots son validos en RoboTwin ALOHA.

La distribucion publicada es la **inicializacion Base** del paso 30.000: se copian los pesos compartidos de VideoDiT, ActionDiT, OVCR y proyector, mientras que el banco de dominio RoboTwin (una fila), el encoder/head de accion, el banco de soft-prompts y el encoder de proprio por defecto se inicializan para la interfaz objetivo con semilla 42. La procedencia tensor a tensor esta documentada en `InternW0-Base.transfer.json`. En la informacion disponible no se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de video futuro a horizonte largo mediante el VideoDiT planner (plan de 96 ticks de accion).
- Generacion de acciones roboticas continuas en chunks de 16, con horizonte de accion de 64.
- Control de manipulacion robotica en configuracion RoboTwin ALOHA (14 slots validos de 37 dimensiones de accion/propio).
- Condicionamiento multimodal: observacion visual (DINOv3 ViT-B/16), texto (UMT5) y estado de propriocepcion.
- Reutilizacion de contexto visual cacheado adaptado al estado observado mediante enrutado K/V (OVCR).
- Modelado de trayectorias multimodales mediante flow matching continuo.
- Interfaz de postentrenamiento preparada para transferencia de dominio (`robotwin_wam/aloha`, `new_domain`, seed 42).
- Capacidades de tool calling, agentes, razonamiento textual, matematicas, vision generalista o audio: no disponibles (el modelo no es un LLM generalista).

## Casos de uso

- **Postentrenamiento en RoboTwin para manipulacion bimanual**: el checkpoint Base actua como inicializacion para ajustar el modelo al dominio objetivo `robotwin_wam/aloha` con los scripts del repositorio, gracias a que la interfaz de 37 dimensiones ya contempla los 14 slots validos de ALOHA.
- **Planificacion de video y control acoplado en pick-and-place**: el VideoDiT genera un plan visual a 96 ticks y el ActionDiT consume el contexto via OVCR para emitir chunks de 16 acciones, lo que permite ejecutar tareas de recogida y colocacion con consistencia visual a medio plazo.
- **Control de robot con horizonte predictivo y ejecucion rapida**: la separacion entre planificador lento y ejecutor rapido permite mantener frecuencia de control alta aun con un planner de 5B, adecuado para tareas que exigen reaccion en decenas de milisegundos.
- **Investigacion en world-action models**: el repositorio expone contratos verificables (`normalization.json`, `InternW0-Base.transfer.json` con SHA-256 por fichero) que permiten reproducir conversiones de dominio y medir el efecto del preentrenamiento heterogeneo antes del ajuste especifico.
- **Evaluacion de transferencia de dominio**: la inicializacion con semilla 42 y la separacion explicita de pesos copiados frente a inicializados permiten experimentos controlados sobre cuanto conocimiento visual-accion se transfiere desde el preentrenamiento generico a un dominio robotico concreto.
- **Generacion de datos sinteticos de video para manipulacion**: el plan visual del VideoDiT puede emplearse como fuente de rollouts predictivos para augmentacion de datasets de robotica, siempre tras el ajuste al dominio.
- **Prototipado de pipelines de aprendizaje por imitacion con flow matching**: el uso de flow matching continuo sobre acciones de 37 dimensiones facilita adaptar el modelo a nuevos robots con distinta dimensionalidad redefiniendo los slots validos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint se publica en float32 con 7.352.528.643 elementos, lo que supone aproximadamente 29,4 GB solo en pesos; a esto se anaden el VAE y el text encoder de Wan2.2-TI2V-5B y el encoder DINOv3 ViT-B/16, todos externos y congelados. El requisito total de memoria no esta cuantificado en la informacion disponible.
- **GPU recomendadas**: no disponibles en la informacion. Por volumen de parametros, un despliegue en float32 exige aceleradores de gama alta (A100/H100 80 GB) para cargar pesos y activaciones; no se aporta confirmacion del autor.
- **Consumer GPU**: cabe esperar que no quepa en GPU consumer en float32; no se documentan opciones de cuantizacion ni resultados en RTX 4090 u otras.
- **Opciones de despliegue**: el modelo no es un modelo de Transformers; se usa el codigo de https://github.com/InternRobotics/InternW0 con PyTorch 2.7.1 y torchvision 0.22.1 (indice CUDA 12.8), Python 3.10 en conda, y variables de entorno `W0_WAN_MODEL_DIR` y `W0_DINO_WEIGHTS` para apuntar a los assets congelados. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles, si bien la arquitectura se disena explicitamente para desacoplar la prediccion visual lenta de la generacion rapida de acciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternW0-Base | World-action model (VideoDiT + ActionDiT) | 7,35 B | Plan de video 96 ticks; horizonte de accion 64; chunk 16 | MIT | Hugging Face + GitHub |
| Wan2.2-TI2V-5B | Difusion video-texto-imagen | ~5 B (planner base) | no disponible | no disponible en la informacion | Hugging Face (asset externo requerido) |
| DINOv3 ViT-B/16 | Encoder visual | ViT-B/16 | features 768-D | no disponible en la informacion | Hugging Face (asset externo requerido) |

No se dispone de modelos comparables de la misma categoria (world-action models para manipulacion) en la informacion proporcionada, por lo que no se puede ofrecer una comparativa de rendimiento frente a alternativas directas.

## Limitaciones y advertencias

- **No es un modelo autonomo**: no es un modelo de Transformers y no funciona sin los assets externos congelados (Wan2.2-TI2V-5B completo: modelo de difusion, VAE, tokenizer y text encoder; y DINOv3 ViT-B/16). Cada uno de esos assets tiene su propia licencia, que debe cumplirse por separado de la licencia MIT de este repositorio.
- **Sin postentrenamiento de tareas**: el checkpoint no esta ajustado a ninguna tarea; esta disenado para postentrenamiento en RoboTwin y su informacion de uso se limita a ese dominio objetivo.
- **Dominio restringido a ALOHA**: la interfaz de 37 dimensiones solo tiene 14 slots validos para RoboTwin ALOHA; su uso en otro robot exige redefinir la interfaz y el banco de dominio (inicializado con semilla 42).
- **Idioma**: solo se declara ingles en el condicionamiento textual.
- **Sesgos y alucinacion**: no hay informacion publicada sobre sesgos; al ser un modelo generativo de video y acciones, puede producir predicciones visuales o trayectorias fisicamente invalidas fuera de la distribucion de entrenamiento, especialmente sin ajuste al dominio.
- **Licencia**: MIT para los pesos de este repositorio, pero el uso comercial efectivo queda condicionado por las licencias de Wan2.2 y DINOv3, no detalladas aqui y que el usuario debe verificar.
- **Reproducibilidad**: el repositorio duplica el checkpoint como `pytorch_model.bin` por motivos de metricas de descarga en el Hub; es el mismo objeto LFS con SHA-256 `131d00c241c88fdd1f14cafb3d9fe7c33388f3bff55ff10397105d9fe6e5f3ac`, no una variante distinta.
- **Estado del modelo**: 90 descargas y 3 likes en el momento de la consulta; el repositorio se actualizo el 2026-12-28.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/InternW0-Base
- Paper (arXiv 2609.27656): https://arxiv.org/abs/2609.27656
- Proyecto: https://sage-physicalai.github.io/internw0/
- Codigo: https://github.com/InternRobotics/InternW0
- Asset externo Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Asset externo DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m

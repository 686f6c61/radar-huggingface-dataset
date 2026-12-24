# ANONYMOUS5u439/PMM

## Resumen

PMM ("Physicalizing the Motion Manifold through Supervised Tracking") es un modelo de generacion de movimiento para personajes fisicos, entrenado mediante aprendizaje por refuerzo, que combina un generador de movimiento, una politica de seguimiento y un modelo del mundo aprendido. Lo publica el usuario ANONYMOUS5u439 en Hugging Face con codigo asociado en GitHub y un paper en arXiv (2612.26671). El repositorio ocupa 0,9 GB y contiene los checkpoints de la version de locomocion interactiva y las redes ONNX de una demo web.

El modelo aborda la generacion de movimiento fisicamente plausible para personajes controlados en simulacion: recibe consignas de movimiento y las traduce en acciones que un controlador fisico puede ejecutar sin perder el equilibrio ni atravesar el terreno. Es relevante porque desacopla la generacion de movimiento de la fisica del simulador mediante un modelo del mundo aprendido (`W`), lo que permite entrenar con seguimiento supervisado en lugar de con recompensas manuales por tarea.

La publicacion incluye dos checkpoints principales en PyTorch (`pmm_seed0.pt` y `tracker_ind.pt`) y un conjunto de redes ONNX para cinco modos de la demo web: terreno, voz a gesto, musica a baile, interpolacion ("in-betweening") y natacion. No se declaran idiomas soportados ni longitud de contexto, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de movimiento G + politica de seguimiento π + modelo del mundo aprendido W (entrenamiento por reinforcement learning); no es un transformer de lenguaje |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible; se distribuyen checkpoints PyTorch (`.pt`) y redes ONNX (`.onnx.gz`) sin cuantizacion declarada |
| Idiomas soportados | No disponibles (modelo de movimiento, no de texto; el modulo de voz a gesto usa HuBERT base como extractor de caracteristicas de audio) |
| Licencia | MIT para el modelo y el codigo; excepciones en `demo/` (ver advertencias) |
| Formato de pesos | PyTorch (`.pt`) para los checkpoints de entrenamiento; ONNX comprimido con gzip (`.onnx.gz`) para las redes de la demo web |

## Arquitectura y entrenamiento

PMM se compone de tres piezas entrenadas conjuntamente: un generador de movimiento `G` que produce trayectorias de movimiento, una politica de seguimiento `π` que convierte esas trayectorias en acciones de control fisico, y un modelo del mundo aprendido `W` que aproxima la dinamica del entorno. El entrenamiento se realiza con refuerzo y seguimiento supervisado, con 200.000 iteraciones por checkpoint segun la model card. El checkpoint `pmm_seed0.pt` corresponde al modelo del paper (semilla 0) y `tracker_ind.pt` es una politica de seguimiento independiente entrenada solo con datos de captura de movimiento, usada como juez de evaluacion.

La innovacion declarada es "physicalizar" el manifold de movimiento: en lugar de generar movimiento en el espacio de articulaciones y esperar que el controlador fisico lo reproduzca, el modelo aprende a producir movimiento que sobrevive al seguimiento fisico real. Las redes de la demo web cubren cinco habilidades: locomocion por terreno, gestos a partir de voz (con HuBERT base hasta la capa 9), baile a partir de musica (fine-tuning de la red LDA de "Listen, Denoise, Action!"), interpolacion entre poses clave y natacion. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de movimiento fisicamente plausible para personajes controlados en simulacion.
- Seguimiento de consignas de movimiento mediante una politica de control entrenada por refuerzo.
- Locomocion interactiva sobre terreno (modulo `terrain` de la demo).
- Conversion de voz en gestos, usando HuBERT base como encoder de audio.
- Generacion de baile a partir de musica.
- Interpolacion de movimiento entre poses o claves ("in-betweening").
- Natacion como habilidad motora especifica.
- Evaluacion mediante una politica de seguimiento independiente (`tracker_ind.pt`) como juez.
- Despliegue en navegador gracias a las redes ONNX de la demo web.
- No se declaran capacidades de lenguaje, vision general, tool calling ni agentes conversacionales.

## Casos de uso

- Animacion de personajes en tiempo real para videojuegos: el modelo genera movimiento que la politica de seguimiento puede ejecutar en el simulador fisico sin perder el equilibrio, lo que reduce la necesidad de animaciones pregrabadas por estado.
- Locomocion sobre terreno irregular: el modulo `terrain` de la demo permite controlar un personaje que camina por superficies variables, util para prototipado de controladores en entornos 3D.
- Generacion de gestos a partir de voz para avatares: el pipeline de voz a gesto con HuBERT convierte audio en gestos sincronizados, aplicable a avatares en entornos virtuales o videollamadas.
- Baile a partir de musica para contenido generativo: el modulo de baile produce coreografias condicionadas por la pista de audio, adecuado para demos interactivas en navegador.
- Interpolacion de movimiento para edicion de animacion: el modulo `between` genera transiciones entre poses clave, util en herramientas de autoria de animacion para rellenar huecos entre keyframes.
- Investigacion en reinforcement learning y control fisico: los checkpoints y el modelo del mundo `W` sirven como base para experimentos de seguimiento de movimiento y para evaluar politicas con `tracker_ind.pt` como juez.
- Simulacion de natacion y habilidades motoras especificas: el modulo de natacion demuestra generalizacion del enfoque a dominios con dinamica distinta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,9 GB, por lo que los checkpoints individuales son de tamano reducido.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no se especifica, pero el tamano del repositorio (0,9 GB) sugiere que los checkpoints individuales caben en GPU de consumo; no hay confirmacion en la model card.
- Opciones de despliegue: PyTorch para los checkpoints `.pt`; ONNX para las redes de la demo web, que se ejecutan en navegador; descarga con `bash checkpoints/download.sh` y `python demo/download.py` desde el repositorio de codigo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PMM | Generacion de movimiento fisico + RL | No disponible | No aplica | MIT (con excepciones en `demo/`) | Hugging Face + GitHub + demo web |
| Listen, Denoise, Action! (LDA) | Generacion de baile a partir de musica | No disponible | No aplica | No disponible en esta informacion | GitHub (referenciado por PMM) |
| HuBERT base | Encoder de audio | No disponible en esta informacion | No aplica | Apache-2.0 | Hugging Face (`facebook/hubert-base-ls960`) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; al entrenarse con datos de captura de movimiento, puede heredar sesgos de esos datasets.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero el generador puede producir movimientos no fisicamente ejecutables que la politica de seguimiento no logre reproducir.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje. No se declaran idiomas soportados.
- Restricciones de licencia: el modelo y el codigo son MIT, pero `demo/dance/assets/generator.onnx.gz` esta fine-tuneado de LDA y se incluye solo con permiso de sus autores para uso academico, sin redistribucion; `demo/gesture/assets/hubert.onnx.gz` es HuBERT base (Apache-2.0); las redes de `demo/between/` se entrenaron con datos de Bones Studio y su uso esta sujeto al BONES Motion Capture Dataset License Agreement. Revisar `THIRD_PARTY.md` antes de uso comercial.
- Caveat de produccion: el repositorio no declara requisitos de hardware, latencia ni benchmarks; antes de desplegar en produccion conviene validar el rendimiento en el simulador objetivo y revisar las dependencias de terceros de la demo.
- El modelo no tiene descargas ni likes en Hugging Face en el momento de la consulta (0 y 0), lo que indica una publicacion reciente (creada el 17 de diciembre de 2026) y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/ANONYMOUS5u439/PMM
- Repositorio de codigo: https://github.com/physicalizing/PMM
- Paper: https://arxiv.org/abs/2612.26671
- Homepage del proyecto: https://physicalizing.github.io/
- Demo web: https://anonymous5u439-pmm-demo.static.hf.space/loco/index.html
- Manifest de checkpoints: https://github.com/physicalizing/PMM/blob/main/checkpoints/MANIFEST.md
- Detalles de terceros: https://github.com/physicalizing/PMM/blob/main/demo/THIRD_PARTY.md
- Listen, Denoise, Action!: https://github.com/simonalexanderson/ListenDenoiseAction
- HuBERT base: https://huggingface.co/facebook/hubert-base-ls960

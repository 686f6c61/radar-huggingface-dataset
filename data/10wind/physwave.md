# 10wind/PhysWave

## Resumen

PhysWave es un modelo de difusion latente para la generacion de audio espacial controlable, presentado en el articulo "PhysWave: Physics-Guided Latent Diffusion Models for Controllable Spatial Audio Generation" (EMNLP 2026). Lo desarrolla un equipo academico encabezado por Lingfeng Yao, con autores de varias instituciones, y se distribuye a traves del repositorio de Hugging Face del usuario 10wind. El modelo genera audio espacial de fuente unica a partir de una caption acustica y una serie de waypoints (puntos de trayectoria), o bien a partir de una instruccion en lenguaje natural que se parsea mediante una API externa.

La salida es aproximadamente 10 segundos de audio ambisonico de primer orden a 16 kHz, en orden de canales W, X, Y, Z, lo que permite escuchar la escena con un decodificador ambisonico. La propuesta relevante es el control fisico de la posicion y el movimiento de la fuente sonora dentro del campo espacial, algo que los modelos text-to-audio convencionales no ofrecen de forma nativa. Se publica en dos checkpoints que deben usarse conjuntamente: un modelo de difusion condicionado por texto y waypoints (`physwave.ckpt`) y un VAE de audio de cuatro canales (`vae.ckpt`).

El modelo esta pensado exclusivamente para investigacion: la licencia CC BY-NC 4.0 y las restricciones de los datasets de origen impiden el uso comercial tanto de los pesos como del audio generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente con VAE de audio de cuatro canales (no se detalla el backbone del denoiser) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (salida fija de ~10 s de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY-NC 4.0 (pesos, solo uso no comercial); codigo de inferencia Apache-2.0 |
| Formato de pesos | `.ckpt` (PyTorch), junto con `config.json` |

## Arquitectura y entrenamiento

PhysWave es un modelo de difusion latente: un VAE de audio de cuatro canales comprime la senal ambisonica a un espacio latente y un modelo de difusion genera esos latentes condicionado por la caption acustica y los waypoints de trayectoria. La condicion de posicion y movimiento se integra de forma "guiada por fisica", segun el titulo del articulo, lo que permite controlar la ubicacion y el desplazamiento de la fuente sonora en el campo espacial. El VAE se distribuye como checkpoint independiente, lo que sugiere un entrenamiento en dos fases (VAE y luego difusion) al estilo de los modelos de audio latente tipo Stable Audio, con `stable_audio_tools` empaquetado en el repositorio de codigo.

El modelo se entreno sobre el PhysWave Dataset, un corpus renderizado (es decir, con audio espacial sintetizado a partir de fuentes mono) a partir de AudioCaps, WavCaps (subconjuntos FreeSound, BBC Sound Effects y AudioSet-SL), Clotho, ESC-50 y FSD50K. No se especifican en la informacion disponible el numero de tokens de audio, el tamano del dataset final ni si se emplearon tecnicas de alineacion como RLHF o DPO. La entrada en lenguaje natural no la procesa el propio modelo: se parsea mediante una API externa (Gemini u OpenRouter) configurable en el codigo.

## Capacidades

- Generacion de audio espacial ambisonico de primer orden (canales W, X, Y, Z) de fuente unica, con unos 10 segundos de duracion a 16 kHz.
- Condicionamiento por caption acustica mas waypoints, lo que permite definir la trayectoria y posicion de la fuente sonora.
- Condicionamiento por instruccion en lenguaje natural, mediante un paso previo de parsing con una API de LLM (Gemini/OpenRouter).
- Control espacial explicito: el usuario puede especificar donde esta la fuente y como se mueve, no solo que suena.
- Formato de salida compatible con decodificadores ambisonicos para escucha binaural o multicanal.
- Modelo unicamente en ingles; no se documenta soporte multilingue.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Investigacion en audio espacial: generacion de escenas controladas para estudiar percepcion espacial, localizacion de fuentes y tecnicas de decodificacion ambisonica, con ground truth de trayectoria conocido.
- Prototipado de experiencias de audio inmersivo: crear rapidamente efectos sonoros que se mueven alrededor del oyente para validar ideas en realidad virtual o videojuegos antes de grabar o disenar el audio final.
- Generacion de datasets sinteticos de audio espacial: producir pares de audio ambisonico y trayectoria para entrenar o evaluar modelos de separacion, localizacion o mejora espacial.
- Sonorizacion de prototipos de video 360 y entornos XR: generar efectos puntuales de 10 segundos que se integren en maquetas de experiencias inmersivas.
- Educacion y demostraciones: ilustrar conceptos de ambisonica y percepcion espacial con ejemplos generados bajo demanda a partir de una descripcion textual.
- Pruebas de pipelines de decodificacion: usar la salida W/X/Y/Z como entrada de referencia para validar decodificadores binaurales (HRTF) o sistemas de reproduccion multicanal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 5,5 GB, lo que da una cota inferior del espacio en disco necesario para ambos checkpoints.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es plausible que quepa en GPUs de consumo con 8-16 GB de VRAM, pero no hay dato confirmado.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: inferencia mediante el repositorio de codigo oficial (`python -m physwave`), que usa los dos checkpoints `.ckpt` y `config.json`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Salida espacial | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysWave | Difusion latente text-to-audio | Si, ambisonico de primer orden (W, X, Y, Z) | ~10 s, 16 kHz | CC BY-NC 4.0 | Pesos en Hugging Face |
| Stable Audio Open | Difusion latente text-to-audio | No (estereo/mono) | Variable, 44,1 kHz | Community license | Pesos publicos |
| AudioLDM 2 | Difusion latente text-to-audio | No (mono) | ~10 s, 16 kHz | CC BY-NC-SA | Pesos publicos |
| Tango 2 | Difusion text-to-audio | No (estereo) | ~4-10 s | CC BY-NC 4.0 | Pesos publicos |

La diferencia clave frente a estos modelos es el control espacial explicito mediante waypoints y la salida ambisonica, que ninguno de los alternativos ofrece de forma nativa. No hay datos de benchmarks que permitan comparar calidad objetiva.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial tanto de los pesos como del audio generado. Los datasets de origen (AudioCaps, WavCaps, Clotho, ESC-50, FSD50K) imponen ademas restricciones de investigacion y uso no comercial.
- Solo fuente unica: no genera escenas con multiples fuentes simultaneas.
- Salida limitada a ~10 segundos y 16 kHz, lo que restringe la calidad y la duracion de los clips.
- Solo ingles: las captions e instrucciones deben estar en ingles.
- Riesgo de alucinacion acustica: como todo modelo generativo, puede producir sonidos o trayectorias inconsistentes con la descripcion, especialmente con waypoints ambiguos.
- Dependencia de una API externa (Gemini/OpenRouter) para el flujo de lenguaje natural, lo que anade coste, latencia y dependencia de terceros.
- Requiere un decodificador ambisonico externo para la escucha espacial; la salida W/X/Y/Z no es directamente reproducible en reproductores estereo.
- No hay informacion publica sobre sesgos del dataset, evaluacion de fidelidad espacial ni robustez en produccion; el modelo tiene 72 descargas y 2 likes, lo que indica una adopcion muy temprana.

## Enlaces

- Hugging Face: https://huggingface.co/10wind/PhysWave
- Codigo e instrucciones: https://github.com/lingfengyao/PhysWave
- Articulo: https://arxiv.org/abs/2608.29549
- Demos: https://lingfengyao.github.io/PhysWave/
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/

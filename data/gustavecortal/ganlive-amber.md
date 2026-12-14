# gustavecortal/ganlive-amber

## Resumen

ganlive-amber es un modelo generativo de imagenes basado en FastGAN, entrenado por el desarrollador independiente gustavecortal sobre un corpus de 5.469 fotografias propias de lugares, objetos y texturas. Genera imagenes incondicionales a una resolucion de 1536×1024 (proporcion 3:2) a partir de un espacio latente de 256 dimensiones, y esta disenado especificamente para su reproduccion en tiempo real dentro del ecosistema ganlive, una aplicacion que permite explorar el espacio latente de un GAN de forma interactiva mediante controles manuales, MIDI o entrada de audio (bateria).

El modelo no es un LLM ni un modelo multimodal: es un generador de imagenes incondicional puro, orientado a arte generativo y visuales en directo (VJ). Su relevancia radica en su velocidad de inferencia —150 fps en Edge y 177 fps en la aplicacion de escritorio sobre una GPU Intel Arc A770 de gama media— y en su integracion con WebGPU, lo que permite ejecutarlo en el navegador sin instalacion. El repositorio ocupa aproximadamente 0,2 GB, lo que refleja un modelo compacto y ligero.

La licencia MIT facilita su uso comercial y su reutilizacion. Existe un modelo hermano, ganlive-lichen, entrenado sobre las mismas fotografias pero a resolucion 3072×2048. La fecha de creacion del repositorio (2026-10-06) y su escasa traccion (0 descargas, 1 like en el momento de la consulta) indican que se trata de un proyecto personal de nicho, no de un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastGAN (generador adversarial generativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagenes incondicional) |
| Tipos de cuantizacion | no disponible (pesos en `weights.bin` para el motor ganlive) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | `engine/weights.bin` y `engine/program.json` (generados por `ganlive convert` desde `amber.pt`); checkpoint PyTorch `.pt` original |

## Arquitectura y entrenamiento

ganlive-amber emplea la arquitectura FastGAN, presentada en el paper arXiv:2101.04775, un diseño de GAN orientado a entrenamiento rapido y estable con pocos datos. El modelo utiliza un espacio latente de 256 dimensiones y produce imagenes de 1536×1024 con proporcion 3:2. FastGAN se caracteriza por su generador con conexiones de salto y su discriminador con auto-supervision, lo que permite entrenar con conjuntos de datos reducidos sin colapso de modo.

El entrenamiento se realizo con la herramienta gantrain del mismo autor sobre 5.469 fotografias propias de lugares, objetos y texturas. No se dispone de informacion sobre el numero de iteraciones, el tamano de lote, la composicion exacta del dataset ni sobre el uso de tecnicas de regularizacion adicionales. El modelo es incondicional: no acepta prompts de texto ni etiquetas de clase, y toda la variacion se controla explorando el espacio latente. La innovacion principal no reside en la arquitectura, sino en la cadena de conversion (`ganlive convert`) que transforma el checkpoint en un formato optimizado para WebGPU y para la aplicacion de escritorio, habilitando inferencia en tiempo real.

## Capacidades

- Generacion de imagenes incondicional a 1536×1024 (3:2) a partir de vectores latentes de 256 dimensiones.
- Exploracion interactiva del espacio latente mediante controles manuales, MIDI o entrada de audio (bateria).
- Ejecucion en navegador con WebGPU (Chrome, Edge, Firefox, Safari actuales) sin instalacion.
- Ejecucion en aplicacion de escritorio con soporte de consola, audio y MIDI.
- Inferencia en tiempo real: 150 fps en Edge y 177 fps en escritorio sobre Intel Arc A770.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta texto, vision por comprension, audio como entrada semantica ni capacidades multilingues.
- No acepta prompts: la generacion es puramente incondicional.

## Casos de uso

- Visuales en directo (VJ): el modelo puede generar imagenes a 150-177 fps y reaccionar a entrada MIDI o de bateria, lo que permite sincronizar la generacion con el ritmo de una actuacion musical en tiempo real.
- Arte generativo interactivo: la exploracion manual del espacio latente con diales derivados automaticamente facilita la creacion de composiciones unicas sin necesidad de escribir prompts.
- Instalaciones artisticas en navegador: al ejecutarse con WebGPU y descargarse una sola vez, puede desplegarse en una pagina web para que el publico interactue con el modelo desde su propia GPU.
- Prototipado de texturas: las imagenes de texturas generadas a 1536×1024 pueden servir como material de referencia o base para diseno de materiales en pipelines creativos.
- Demostraciones educativas de GANs: el modelo y su reproductor permiten ilustrar el funcionamiento del espacio latente y la generacion adversarial en talleres o clases.
- Rendering de fondo en aplicaciones de audio reactivo: la baja latencia y el soporte de entrada de audio lo hacen adecuado para generar fondos visuales que respondan a senales de sonido en herramientas de musica.
- Investigacion sobre FastGAN: sirve como checkpoint de referencia entrenado con un dataset fotografico real para estudiar el comportamiento del espacio latente y la calidad de generacion a resoluciones no estandar (3:2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la velocidad de inferencia: 150 fps en Edge y 177 fps en la aplicacion de escritorio sobre una Intel Arc A770.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere un modelo compacto que probablemente cabe en GPUs de consumo, pero no se confirma la VRAM exacta.
- GPU recomendadas: Intel Arc A770 (referencia del autor, ~350 USD). No se especifican otras GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio y la velocidad reportada en una GPU de gama media, aunque no se detalla el minimo.
- Opciones de despliegue: navegador con WebGPU (Chrome, Edge, Firefox, Safari), aplicacion de escritorio ganlive (via `uv run ganlive play`), y descarga mediante `hf download`.
- Latencia y throughput: 150 fps en Edge y 177 fps en escritorio sobre Intel Arc A770.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolucion | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ganlive-amber | FastGAN | 1536×1024 | no disponible | MIT | Hugging Face, navegador, escritorio |
| ganlive-lichen | FastGAN | 3072×2048 | no disponible | no disponible | Hugging Face |
| StyleGAN2 (referencia generica) | StyleGAN2 | variable | variable | variable segun checkpoint | Multiple |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con StyleGAN2 u otras alternativas. La comparacion mas directa es con ganlive-lichen, del mismo autor y entrenado sobre el mismo dataset, pero a mayor resolucion.

## Limitaciones y advertencias

- Modelo incondicional: no acepta prompts de texto ni etiquetas; el control es exclusivamente mediante el espacio latente.
- Entrenado con 5.469 fotografias personales del autor, lo que limita la diversidad y puede introducir sesgos esteticos y de contenido propios del corpus.
- Riesgo de artefactos y colapso de modo inherente a los GANs entrenados con datasets pequenos.
- No es un modelo de lenguaje: no soporta texto, razonamiento, codigo ni tool calling.
- La resolucion de salida es fija (1536×1024); no se documenta soporte para otras resoluciones.
- Requiere WebGPU para la version de navegador; navegadores o equipos sin WebGPU no podran ejecutarlo.
- Aunque la licencia es MIT, el uso comercial de las imagenes generadas puede verse afectado por derechos sobre las fotografias de entrenamiento; no se detalla la procedencia ni los permisos del dataset.
- Proyecto de nicho con escasa validacion externa (0 descargas, 1 like en el momento de la consulta); no se recomienda para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gustavecortal/ganlive-amber
- Reproductor web ganlive: https://gustavecortal.com/ganlive/
- Paper FastGAN: https://arxiv.org/abs/2101.04775
- Repositorio gantrain: https://github.com/gustavecortal/gantrain
- Guia de usuario de ganlive: https://github.com/gustavecortal/ganlive/blob/main/docs/guide.md#quick-start
- Modelo hermano ganlive-lichen: https://huggingface.co/gustavecortal/ganlive-lichen
- Video de demostracion: https://huggingface.co/gustavecortal/ganlive-amber/resolve/main/live.mp4

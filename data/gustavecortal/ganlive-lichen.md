# gustavecortal/ganlive-lichen

## Resumen

ganlive-lichen es un generador de imagenes incondicional basado en FastGAN, desarrollado por el autor independiente gustavecortal y publicado bajo licencia MIT. Genera imagenes a una resolucion de 3072x2048 pixeles (proporcion 3:2) a partir de un vector latente de 256 dimensiones, sin condicionamiento textual ni de otro tipo: la salida depende unicamente del punto del espacio latente que se muestree.

El modelo esta entrenado con 5.469 fotografias del propio autor (lugares, objetos y texturas) y esta pensado para su uso dentro de ganlive, una aplicacion que explora el espacio latente de una GAN en tiempo real mediante controles derivados automaticamente, interpretados a mano, por MIDI o por senal de bateria. La relevancia practica del modelo no esta en tareas de generacion bajo demanda, sino en visuales generativos en vivo: es capaz de renderizar a decenas de fotogramas por segundo en hardware de consumo.

El modelo se distribuye en un formato propio del ecosistema ganlive (`engine/program.json` y `engine/weights.bin`, convertidos desde `lichen.pt`), no en safetensors ni GGUF, y se ejecuta tanto en navegador mediante WebGPU como en la aplicacion de escritorio. Existe un modelo hermano, ganlive-amber, entrenado con las mismas fotografias a 1536x1024, mas ligero y rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastGAN (GAN generativa adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen incondicional; latente de 256 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `engine/weights.bin` y `engine/program.json` (formato propio de ganlive, convertido desde `lichen.pt`); repo de 0,2 GB |
| Resolucion de salida | 3072x2048 (3:2) |
| Dimension del latente | 256 |
| Pipeline | unconditional-image-generation |

## Arquitectura y entrenamiento

FastGAN es una familia de GANs disenada para entrenamiento rapido y estable con pocos datos, descrita en el paper arXiv:2101.04775. Emplea un generador y un discriminador con conexiones skip-layer y un modulo de codificador auto-supervisado que estabiliza el entrenamiento en regimenes de datos limitados. En este caso el generador mapea un latente de 256 dimensiones a una imagen de 3072x2048.

El entrenamiento se realizo con la herramienta gantrain del mismo autor sobre un conjunto de 5.469 fotografias propias de lugares, objetos y texturas. No se especifican en la informacion disponible el numero de iteraciones, el tamano de lote, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion adicionales (R1, path length regularization, etc.). Tampoco hay datos sobre el coste computacional del entrenamiento.

La innovacion destacable no esta en la arquitectura, sino en el pipeline de despliegue: la conversion a un formato binario compacto junto con un fichero de programa que define los controles del espacio latente, lo que permite inferencia en tiempo real en WebGPU y en escritorio sin instalar dependencias pesadas.

## Capacidades

- Generacion de imagenes incondicional a 3072x2048 a partir de un vector latente de 256 dimensiones.
- Exploracion interactiva del espacio latente con controles derivados automaticamente de los ejes principales del mismo.
- Control en tiempo real mediante interfaz manual, mensajes MIDI o senal de audio de bateria.
- Renderizado a alta velocidad: 87 fps en Edge y 104 fps en la aplicacion de escritorio a 1620x1080 sobre una Intel Arc A770.
- Ejecucion en navegador con WebGPU (Chrome, Edge, Firefox y Safari actuales) sin instalacion.
- Ejecucion en aplicacion de escritorio mediante el binario ganlive.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision de entrada, audio de entrada ni capacidades multilingues.

## Casos de uso

- Visuales VJ en directo: el modelo genera fotogramas a decenas de fps y sus controles latentes pueden mapearse a MIDI, de modo que un artista puede modular la imagen en sincronia con la musica durante una sesion.
- Instalaciones artisticas interactivas: la ejecucion en navegador con WebGPU permite desplegar la pieza en un kiosco o proyector sin instalacion de software, respondiendo a sensores o entradas de audio.
- Visuales reactivos a bateria: la integracion con senal de percusion permite que cada golpe module el espacio latente, util en conciertos o sesiones de improvisacion.
- Generacion de fondos y texturas para produccion audiovisual: la resolucion 3072x2048 y el entrenamiento sobre texturas y lugares permiten obtener material de fondo de alta resolucion para video o diseno.
- Prototipado de direccion de arte: la exploracion rapida del espacio latente sirve para iterar sobre paletas, composiciones y motivos antes de encargar renders de mayor calidad.
- Demostraciones tecnicas de inferencia GAN en navegador: el modelo sirve como referencia para evaluar WebGPU como plataforma de inferencia generativa en tiempo real.
- Investigacion sobre control de espacios latentes: los controles derivados automaticamente y el mapeo MIDI ofrecen un banco de pruebas para estudiar navegabilidad y disentanglement del latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de velocidad de inferencia: 87 fps en Edge y 104 fps en la aplicacion de escritorio a 1620x1080 sobre una Intel Arc A770.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 0,2 GB y el modelo esta disenado para ejecutarse en GPU de consumo, incluida una Intel Arc A770 de gama media.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la version de navegador; en escritorio, GPUs de consumo como la Intel Arc A770 citada por el autor.
- Cabe en GPU de consumo: si, segun la model card (Intel Arc A770, aproximadamente 350 USD).
- Opciones de despliegue: navegador con WebGPU mediante el reproductor de ganlive; aplicacion de escritorio ganlive con el comando `ganlive play`; descarga de pesos con `hf download`.
- Latencia y throughput: 87 fps en Edge y 104 fps en escritorio a 1620x1080 sobre Intel Arc A770. No hay datos para otras GPU.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolucion | Latente | Licencia | Ejecucion en navegador | Notas |
|---|---|---|---|---|---|---|
| ganlive-lichen | FastGAN | 3072x2048 | 256 | MIT | Si (WebGPU) | Entrenado con 5.469 fotos del autor |
| ganlive-amber | FastGAN | 1536x1024 | no disponible | MIT | Si (WebGPU) | Mismo dataset, mas ligero y rapido |
| StyleGAN2 (referencia) | StyleGAN2 | variable | 512 tipico | depende del checkpoint | Parcial | Soportado por el reproductor ganlive, pero no es un modelo publicado por este autor |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo incondicional: no acepta prompts de texto ni imagenes de referencia; la salida solo depende del vector latente.
- Entrenado con 5.469 fotografias de una sola persona: el estilo, la paleta y los motivos estan fuertemente sesgados hacia la obra del autor y no representan una distribucion general de imagenes.
- Riesgo de artefactos propios de GAN: patrones repetidos, texturas incoherentes y colapso de modo en regiones del espacio latente poco muestreadas.
- Sin datos publicados sobre diversidad, cobertura o calidad cuantitativa (FID, IS u otras metricas).
- El formato de pesos es propietario del ecosistema ganlive; no es directamente cargable en frameworks estandar sin conversion.
- La ejecucion en navegador depende de WebGPU, cuya disponibilidad y rendimiento varian segun navegador, sistema operativo y controladores.
- Aunque la licencia es MIT, las imagenes generadas pueden reproducir caracteristicas de las fotografias originales del autor; conviene revisar implicaciones de derechos sobre el material de entrenamiento antes de uso comercial.
- No apto para tareas de lenguaje, razonamiento, codigo o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gustavecortal/ganlive-lichen
- Reproductor en navegador: https://gustavecortal.com/ganlive/
- Modelo hermano ganlive-amber: https://huggingface.co/gustavecortal/ganlive-amber
- Repositorio ganlive: https://github.com/gustavecortal/ganlive
- Guia de usuario de ganlive: https://github.com/gustavecortal/ganlive/blob/main/docs/guide.md#quick-start
- Herramienta de entrenamiento gantrain: https://github.com/gustavecortal/gantrain
- Paper de FastGAN: https://arxiv.org/abs/2101.04775
- Video de demostracion: https://huggingface.co/gustavecortal/ganlive-lichen/resolve/main/live.mp4

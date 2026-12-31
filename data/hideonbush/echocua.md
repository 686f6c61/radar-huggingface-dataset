# HideOnBush/EchoCUA

## Resumen

EchoCUA es un conjunto de dos borradores GRU ("drafters") entrenados para acelerar agentes de uso de ordenador mediante decodificacion especulativa sin perdida. Lo desarrolla el usuario HideOnBush y se publica bajo licencia Apache 2.0 en el repositorio `HideOnBush/EchoCUA` de Hugging Face. No es un modelo autonomo: es el componente de especulacion del sistema EchoCUA, descrito en el articulo arXiv:2612.47105, que combina tokens candidatos recuperados de respuestas previas de la misma tarea con tokens propuestos por un GRU pequeno entrenado sobre trayectorias del modelo objetivo.

El repositorio contiene un drafter por cada modelo objetivo soportado: uno para `xlangai/OpenCUA-7B` y otro para `mPLUG/GUI-Owl-7B-Desktop-RL`. Cada drafter es un GRU de dos capas con tamano oculto 512 sobre el vocabulario del modelo objetivo (152 064 tokens), con embeddings de entrada y salida atados y un sesgo de salida, lo que suma 81,2 millones de parametros almacenados en float32. El articulo propone verificar en un unico forward pass del modelo objetivo los candidatos generados por ambas fuentes, de modo que la aceleracion no introduce degradacion en la distribucion de salida.

Su relevancia actual es practica: los agentes de uso de ordenador basados en modelos de vision-lenguaje de 7B emiten secuencias largas con alta redundancia entre pasos (acciones, clics, textos de interfaz repetidos), un escenario donde la especulacion ayuda especialmente. El sistema se despliega con un servidor propio (`echotree.server`) compatible con vLLM, no como un checkpoint estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de dos capas (drafter de decodificacion especulativa), no es un modelo generativo autonomo |
| Parametros totales | 81,2 M por drafter |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible como contexto propio; las ventanas de entrenamiento son de 64 tokens de respuesta del modelo objetivo |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32) |
| Idiomas soportados | no disponibles (heredados del modelo objetivo, no documentados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`gru-drafter.safetensors`), libreria pytorch |

Detalles adicionales por archivo:

| Archivo | Modelo objetivo | SHA-256 |
|---|---|---|
| `opencua-7b/gru-drafter.safetensors` | `xlangai/OpenCUA-7B` | `afdb03c887a8c115baba777d77e41ba224772ba8525f8f9806728ee51ce6fa57` |
| `gui-owl-7b/gru-drafter.safetensors` | `mPLUG/GUI-Owl-7B-Desktop-RL` | `23899b22112b8d46520aea38a0e1312410a1dd3c801e506a1d088eec8291e303` |

## Arquitectura y entrenamiento

Cada drafter es una red recurrente: un GRU de dos capas con dimension oculta 512 cuyo espacio de salida es el vocabulario completo del modelo objetivo (152 064 tokens). Los embeddings de entrada y de salida estan atados y se anade un sesgo de salida. El total es de 81,2 M de parametros por archivo, almacenados en float32, lo que explica que el repositorio ocupe aproximadamente 0,6 GB con dos ficheros. La generacion de candidatos se combina con una fuente sin entrenamiento: la recuperacion de respuestas anteriores de la misma tarea, y ambas propuestas se verifican simultaneamente en un forward pass del modelo objetivo (EchoTree).

El entrenamiento se realizo sobre ventanas de 64 tokens de respuesta extraidas de las propias trayectorias del modelo objetivo en 221 tareas de OSWorld (validacion en 40 tareas adicionales, todas disjuntas de las 100 tareas de evaluacion OSWorld-100). Se entrenaron cuatro epocas con AdamW, tasa maxima de aprendizaje 2e-3, weight decay 0,01, batch de 64, recorte de gradiente 1,0, 200 pasos de calentamiento y decaimiento coseno. El codigo de entrenamiento esta en el repositorio de GitHub del proyecto. No se documentan datos de RLHF, DPO ni otra fase de ajuste.

## Capacidades

- Especificacion lossless de tokens para el modelo objetivo: propone tokens candidatos que se verifican y aceptan o rechazan en un unico forward pass del modelo base, sin alterar la distribucion de salida.
- Aceleracion de la decodificacion autoregresiva de agentes de uso de ordenador en tareas OSWorld, combinando recuperacion de respuestas previas (sin entrenamiento) y propuestas del GRU.
- Emparejamiento exclusivo con dos modelos objetivos concretos (`xlangai/OpenCUA-7B` y `mPLUG/GUI-Owl-7B-Desktop-RL`), con un drafter independiente por modelo.
- Integracion con servidor propio (`echotree.server`) y soporte de despliegue con vLLM segun las etiquetas del repositorio.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision por si mismo: su funcion es unicamente proponer tokens para otro modelo.
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni capacidades multilingues propias.

## Casos de uso

- Aceleracion de agentes de uso de ordenador en evaluacion OSWorld: el drafter propone tokens sobre las trayectorias de `OpenCUA-7B` o `GUI-Owl-7B-Desktop-RL` y el servidor EchoTree los verifica en un unico forward pass, reduciendo pasos de decodificacion en tareas de interaccion con escritorio.
- Reduccion de latencia en automatizacion de escritorio en produccion: los agentes de control de GUI emiten secuencias repetitivas de acciones y cadenas de interfaz; la mezcla de recuperacion de respuestas previas y especulacion del GRU ataca directamente esa redundancia sin cambiar las respuestas finales.
- Reutilizacion de trayectorias en tareas repetitivas: la fuente de recuperacion sin entrenamiento reutiliza respuestas de pasos anteriores de la misma tarea, por lo que flujos de trabajo con patrones repetidos (formularios, menus, listas) obtienen propuestas mas frecuentemente aceptadas.
- Investigacion en decodificacion especulativa: el repositorio permite reproducir el componente de drafter del articulo y comparar su tasa de aceptacion frente a la recuperacion pura o a otros esquemas de especulacion.
- Despliegue de un servidor de inferencia para modelos GUI de 7B: el codigo incluye configuracion YAML del servidor (`configs/server-opencua-7b.yaml`) y un script de descarga de pesos (`scripts/download_weights.py`), util como base para entornos de servido con vLLM.
- Evaluacion de agentes en entornos aislados de investigacion: al verificar los candidatos contra el modelo objetivo, el sistema permite medir el impacto en latencia sin riesgo de degradar la calidad de las acciones, algo relevante en entornos de pantalla donde un clic erroneo tiene consecuencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos no incluyen cifras de MMLU, HumanEval, GSM8K ni tasas de aceptacion de la decodificacion especulativa o de latencia para los drafters.

## Requisitos de hardware

- VRAM del drafter: 81,2 M de parametros en float32 equivalen a unos 325 MB de pesos. Con overhead del runtime, cabe holgadamente en cualquier GPU consumo, incluida una RTX 3060 de 12 GB o una RTX 4090, y tambien en CPU para pruebas.
- El coste real de memoria lo determina el modelo objetivo de 7B al que se acopla (OpenCUA-7B o GUI-Owl-7B-Desktop-RL): en float16/bf16 se situa alrededor de 14-15 GB de pesos, mas cache KV para el vocabulario y las imagenes del agente.
- GPU recomendadas: A100 40/80 GB o H100 para servido con vLLM y concurrencia; RTX 4090 (24 GB) o A6000 (48 GB) para ejecuciones individuales del modelo de 7B con el drafter.
- Opciones de despliegue: servidor EchoTree (`python -m echotree.server --config configs/server-opencua-7b.yaml --port 8000`), con soporte de vLLM segun las etiquetas; el repositorio incluye `scripts/download_weights.py` para obtener los ficheros de drafter.
- Latencia y throughput: no disponibles. No se publican cifras de ganancia en tokens por segundo ni de tasa de aceptacion.

## Comparativa con modelos similares

| Aspecto | EchoCUA (GRU drafter) | Eagle / Medusa (drafters de proposito general) | Recuperacion de respuestas previas (sin entrenamiento) | Modelo objetivo (`OpenCUA-7B`, `GUI-Owl-7B`) |
|---|---|---|---|---|
| Parametros | 81,2 M por drafter | No disponible en la informacion | 0 (sin pesos) | 7B aprox. |
| Contexto | Ventanas de 64 tokens de respuesta | No disponible | Depende del historial de la tarea | No disponible |
| Funcion | Especificacion de tokens para dos modelos GUI concretos | Especificacion de tokens generica | Especificacion por reutilizacion | Generacion y vision-lenguaje |
| Licencia | Apache 2.0 | No disponible en la informacion | No aplica | No disponible |
| Disponibilidad | Repositorio de Hugging Face y GitHub del proyecto | Repositorios publicos | Integrada en EchoTree | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene un modelo inferible autonomamente: los ficheros son borradores GRU que solo funcionan acoplados al modelo objetivo al que fueron entrenados y al servidor EchoTree. Cargarlos con `AutoModelForCausalLM` o con `llama.cpp` no produce resultados.
- El emparejamiento con los modelos objetivo es estricto: `opencua-7b/gru-drafter.safetensors` para `xlangai/OpenCUA-7B` y `gui-owl-7b/gru-drafter.safetensors` para `mPLUG/GUI-Owl-7B-Desktop-RL`. Usar un drafter con otro modelo objetivo o con otro tokenizador invalida las propuestas.
- El entrenamiento se limito a 221 tareas de OSWorld con ventanas de 64 tokens; el comportamiento fuera de ese dominio (ventanas largas, tareas de escritorio no representadas) no esta documentado.
- No se publican datos de sesgo, tasas de alucinacion ni evaluaciones multilingues; los idiomas y sesgos dependen integramente del modelo objetivo.
- La licencia Apache 2.0 del repositorio no cubre el modelo objetivo al que se acopla: deben verificarse por separado las condiciones de `OpenCUA-7B` y `GUI-Owl-7B-Desktop-RL` antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la ficha, y los pesos se publicaron el 2026-12-30, por lo que no existe validacion de la comunidad ni reputacion de estabilidad en produccion.
- El articulo de referencia (arXiv:2612.47105) no se ha cotejado en esta ficha: las cifras de aceleracion del metodo original deberian confirmarse en el texto antes de tomar decisiones de despliegue.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/HideOnBush/EchoCUA
- Articulo: https://arxiv.org/abs/2612.47105
- Codigo: https://github.com/Edward-JianQAQ/Echo_CUA
- Modelo objetivo 1: https://huggingface.co/xlangai/OpenCUA-7B
- Modelo objetivo 2: https://huggingface.co/mPLUG/GUI-Owl-7B-Desktop-RL

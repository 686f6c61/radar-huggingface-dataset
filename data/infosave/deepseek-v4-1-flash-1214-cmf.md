# infosave/DeepSeek-V4.1-Flash-1214-cmf

## Resumen

DeepSeek-V4.1-Flash-1214-cmf es una distribucion cuantizada y empaquetada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario infosave en formato CMF (Cortiq Model Format) para su uso con cortiq, un motor de inferencia escrito en Rust sin dependencias de Python. El modelo base es un transformer de mezcla de expertos (MoE) con 384 expertos enrutados mas uno compartido, activando 6 expertos por token, e incluye un mecanismo de memoria n-gram llamada Engram.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran escala (hasta 400,5 GB en cuantizacion q4tp completa) en hardware de estacion de trabajo o servidores modestos mediante una estrategia de niveles: los expertos mas usados residen en la GPU, los siguientes en RAM del sistema y el resto se leen del archivo en disco. Se ofrecen cuatro variantes que cubren desde un recorte optimizado para codigo de 213,3 GB hasta el archivo completo de 400,5 GB.

El pipeline declarado es image-text-to-text, con soporte de idiomas en, zh y ru, bajo licencia MIT. El repositorio ocupa 1135,1 GB en total y acumula 3717 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 384 expertos enrutados + 1 compartido, 6 expertos activos por token, memoria Engram n-gram |
| Parametros totales | no disponible |
| Parametros activos | no disponible (6 expertos enrutados por token, sin cifra de parametros activos publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q2tp-v2 y q4tp (GPTQ); recortes de expertos a 128 y 192 por capa en las variantes `code` |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | CMF (archivos unicos por variante, p. ej. `dsv41-1214-code-q2tp.cmf`) |

Variantes publicadas:

| Archivo | Tamano | Expertos por capa | Uso previsto | Medido en |
|---|---:|---|---|---|
| `dsv41-1214-code-q2tp.cmf` | 213,3 GB | 192 de 384, q2tp-v2 | codigo (recomendada) | RTX PRO 6000: CUDA, Vulkan |
| `dsv41-1214-code-q4tp.cmf` | 211,6 GB | 128 de 384, q4tp | codigo en ingles | RTX PRO 6000: CUDA, Vulkan; A100 |
| `dsv41-1214-q2tp.cmf` | 309,7 GB | 384 de 384, q2tp-v2 | cualquier tarea | no ejecutada |
| `dsv41-1214-q4tp.cmf` | 400,5 GB | 384 de 384, q4tp | cualquier tarea, la mas cercana al original | 4x Tesla V100: CUDA |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 384 expertos enrutados y un experto compartido adicional, activando 6 expertos por token. Incorpora un mecanismo denominado Engram, una memoria de n-gramas cuyas tablas ocupan 104 GB en las variantes completas y cuyas filas se leen desde el host en tiempo de inferencia, segun la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que la model card de esta publicacion se centra exclusivamente en el proceso de cuantizacion y empaquetado.

Esta ficha describe una cuantizacion derivada, no un entrenamiento nuevo. La contribucion tecnica de este repositorio es el formato CMF y la estrategia de recorte de expertos: las variantes `code` seleccionan, capa por capa y segun el peso del router, los expertos mas utilizados por una mezcla de prompts de codigo (35 % codigo, 30 % paginas web, 15 % razonamiento, 10 % trazas de agente y 10 % texto general). El recorte a 192 expertos conserva el 87 % del peso del router sobre codigo y el 73 % sobre texto general; el recorte a 128 expertos conserva el 74 % y el 55 % respectivamente. La model card advierte de que el recorte a 128 expertos degrada el rendimiento en nombres copiados y en idiomas distintos del ingles. Adicionalmente, cada archivo se acompaña de un `.profile` que registra la frecuencia con la que el router selecciona cada experto, lo que permite a cortiq ordenar la carga: expertos mas calientes en la GPU y los siguientes en RAM.

## Capacidades

- Generacion de texto y codigo en ingles, chino y ruso, con soporte declarado de entrada imagen-texto.
- Razonamiento y resolucion de tareas de programacion: la model card reporta 8 de 10 tareas superadas en las pruebas de codigo con q2tp (Python, Rust, SQL, JSON y correccion de bugs) y 6 de 10 con q4tp.
- Ejecucion one-shot con `cortiq run` y modo servidor con `cortiq serve` para peticiones multiples.
- Inferencia acelerada en GPU mediante backends CUDA y Vulkan, con compilacion de kernels en el primer arranque.
- Carga en niveles (GPU, RAM del sistema, archivo en disco) para ejecutar modelos mayores que la VRAM disponible.
- No se documenta soporte de tool calling, function calling ni comportamiento agente nativo en la informacion disponible.

## Casos de uso

- Generacion de codigo en estacion de trabajo: con `dsv41-1214-code-q2tp.cmf` sobre una RTX PRO 6000 Blackwell de 96 GB se obtienen 63,7 tok/s en respuestas de codigo de 256 tokens con CUDA, adecuado para asistentes de codigo interactivos en local sin dependencia de Python.
- Autocompletado y correccion de codigo en pipelines de desarrollo: el formato CMF se carga desde disco con checksum SHA-256, lo que permite integrar el archivo en entornos de integracion continua y verificar la integridad antes de servir peticiones mediante `cortiq serve`.
- Inferencia en cluster con GPUs de generacion anterior: el archivo completo q4tp de 400,5 GB se ejecuta en 4x Tesla V100 32 GB con NVLink y 184 GB de RAM a 19,5 tok/s, util para entornos que ya disponen de V100 y no pueden migrar a placas mas recientes.
- Portabilidad multi-vendor: el backend Vulkan permite ejecutar la misma variante en GPUs NVIDIA, AMD e Intel, con 28,3 tok/s medidos en RTX PRO 6000, lo que facilita desplegar el modelo en parques heterogeneos.
- Despliegue en entornos sin Python: cortiq es un motor Rust con binarios de release, por lo que puede instalarse con `cargo install` en servidores con politicas restrictivas respecto a entornos Python.
- Evaluacion de cuantizaciones para investigacion: el par de archivos `code-q2tp` y `code-q4tp` con perfiles de enrutamiento permite comparar el efecto de q2tp frente a q4tp y del recorte de expertos sobre perplejidad y tasa de exito.

## Benchmarks y rendimiento

Medidas de la model card sobre una NVIDIA RTX PRO 6000 Blackwell (96 GB) con 176 GB de RAM, decodificacion greedy y una peticion a la vez:

| Metrica | `code-q2tp` | `code-q4tp` |
|---|---:|---:|
| Decodificacion, respuesta de codigo de 256 tokens (`cortiq run`), tok/s | 63,7 | 60,7 |
| Decodificacion con Vulkan, misma prueba, tok/s | 28,3 | no disponible |
| Arranque con el archivo en cache de pagina, s | 10,9 | 9,3 |
| Decodificacion con `cortiq serve`, diez tareas cortas, tok/s | 15,7-51,2 | 17-52 |
| Perplejidad, wiki.test.raw / codigo | 12,96 / 4,25 | 22,95 / 5,06 |
| Tareas resueltas de 10 | 8 | 6 |

Otras mediciones publicadas:

| Escenario | Resultado |
|---|---|
| `dsv41-1214-q4tp.cmf` en 4x Tesla V100-SXM2 32 GB (NVLink), Xeon E5-2690 v4 de 14 nucleos, 184 GB DDR4-2400, NVMe | 19,5 tok/s en decodificacion; 21,6-23,3 tok/s con la respuesta en marcha |
| `code-q4tp` en A100 40 GB con 83 GB de RAM (lectura de expertos desde disco en cada token) | 1,3 tok/s |
| Uso de GPU del build CUDA en RTX PRO 6000 | 98,8 GB de los 96 GB de la tarjeta (medido, segun la model card) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con backend CUDA: se requiere el driver con `libnvrtc` y `libcublas` 12.x en la ruta de librerias; la compilacion usa cortiq 0.9.46 o superior con `--features cuda`.
- Tarjeta medida: RTX PRO 6000 Blackwell de 96 GB, con un consumo de GPU de 98,8 GB en el build CUDA.
- Memoria del sistema: 176 GB medidos en el caso de referencia, con un nivel de RAM de aproximadamente 10 GB de expertos y el cache de pagina de las tablas Engram (104 GB), cuyas filas se leen en el host.
- Tarjetas menores: en una A100 de 40 GB con 83 GB de RAM, `code-q4tp` cae a 1,3 tok/s porque los expertos que no caben en GPU ni en RAM se leen del archivo en cada token.
- Alternativa multi-GPU: 4x Tesla V100 32 GB con NVLink y 184 GB de RAM para el archivo completo q4tp.
- Backend Vulkan: compatible con NVIDIA, AMD e Intel, con driver Vulkan y una instalacion simple mediante `cargo install` o binarios de release.
- Almacenamiento: 214 GB de disco NVMe para un archivo de codigo; el primer arranque lee el archivo completo.
- Opciones de despliegue: cortiq (CLI con `cortiq run` y servidor con `cortiq serve`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el formato CMF.
- Latencia y throughput: 11 s de arranque con el archivo en cache de pagina; decodificacion de 63,7 tok/s con CUDA y 28,3 tok/s con Vulkan en RTX PRO 6000; entre 15,7 y 51,2 tok/s en modo servidor con tareas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Backends | Licencia | Rendimiento medido |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-cmf (esta ficha) | MoE con 384 expertos enrutados + 1 compartido; totales no disponibles | no disponible | q2tp-v2, q4tp | cortiq (CUDA, Vulkan) | MIT | 63,7 tok/s en RTX PRO 6000; perplejidad wiki 12,96 (q2tp) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | mismas especificaciones de arquitectura | no disponible | pesos originales | no documentado en esta ficha | no disponible | no aplica (es el origen de la cuantizacion) |
| Alternativas de tamano o tarea comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los recortes de expertos de las variantes `code` degradan el rendimiento: la model card informa de que el recorte a 128 expertos falla en nombres copiados y en idiomas distintos del ingles, y que conserva solo el 55 % del peso del router sobre texto general.
- El rendimiento depende fuertemente del hardware: en A100 40 GB con 83 GB de RAM la velocidad cae a 1,3 tok/s por lectura de expertos desde disco.
- La calidad y velocidad de la cuantizacion q2tp son inferiores a q4tp en perplejidad de wiki (12,96 frente a 22,95 en el sentido de la tabla de la model card), aunque q2tp gana en tareas de codigo resueltas (8 de 10 frente a 6).
- La variante `dsv41-1214-q2tp.cmf` no ha sido probada segun la model card, por lo que no hay datos de rendimiento.
- El arranque inicial lee el archivo completo desde disco y compila los kernels CUDA en `~/.cache/cortiq/cuda`, lo que penaliza el primer inicio y exige espacio adicional.
- El `.profile` debe conservarse junto al archivo: sin el, cortiq no puede priorizar los expertos mas usados al cargar.
- La cuantizacion puede introducir errores adicionales sobre el modelo base; la model card no cuantifica el sesgo ni la tasa de alucinacion.
- El modelo base no ofrece datos de contexto maximo, sesgos conocidos ni composicion del dataset en la informacion disponible.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de un uso comercial, ya que esta ficha no dispone de los terminos de dicho repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/DeepSeek-V4.1-Flash-1214-cmf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil publico del autor: https://huggingface.co/infosave

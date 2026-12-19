# limbo0x01/OSM-Qwen3-1.7B-CTF

## Resumen

OSM-Qwen3-1.7B-CTF es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base orientado a seguridad ofensiva y resolucion autonoma de retos CTF (Capture The Flag). Lo desarrolla el usuario de Hugging Face limbo0x01 (que se identifica en la model card como "MrLimbo") y se distribuye en formato GGUF con cuantizacion q6_k, ocupando 1,4 GB en disco. El modelo integra un agente que ejecuta comandos reales en local: lee ficheros, lanza herramientas, interactua con aplicaciones web y devuelve la flag encontrada.

El proyecto se presenta explicitamente como una prueba de concepto beta y no como una herramienta de pentesting profesional. Su interes radica en demostrar que un modelo de 1,7B parametros puede ejecutar tareas de seguridad de forma autonoma en un PC domestico (una GPU consumer o, mas lento, en CPU) sin depender de la nube. El autor reporta mejoras notables frente al Qwen3-1.7B original en retos CTF reales (de ~5 a ~18 resueltos sobre 43) y en clasificacion CWE (del 36% al 90% tras preentrenamiento continuado).

La model card advierte de que el repositorio es privado y compartido con amigos para pruebas, y solicita que no se resuban los pesos. El modelo se distribuye con un script de configuracion (`setup.sh` / `setup.cmd`) y un agente (`agent.sh`) que selecciona automaticamente la build de llama.cpp adecuada (CUDA, Vulkan o CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q6_k (1,4 GB en disco); el agente usa llama.cpp |
| Idiomas soportados | no disponible (el modelo base Qwen3 soporta multiples idiomas, pero la ficha no lo detalla) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Tamano del repositorio | 1,4 GB |
| Pipeline | text-generation |
| Descargas / likes | 304 / 17 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer denso de 1,7B parametros. Sobre esa base, el autor aplica un preentrenamiento continuado (continued pretraining) orientado a seguridad ofensiva, seguido de un ajuste para comportamiento de agente y uso de herramientas. La model card menciona explicitamente que el modelo fue entrenado con retos CTF generados sinteticamente (24 tipos) y que se realizo una evaluacion con 5 tipos de reto no vistos durante el entrenamiento ("held out"), lo que indica una division train/test controlada.

El agente que acompana al modelo ejecuta comandos en un sandbox (en Linux o WSL2) o en Git Bash (en Windows, sin sandbox y con confirmacion por comando salvo `--yes`). El modelo puede operar con etiquetas think (modo `--think`, mas lento y con puntuacion ligeramente inferior segun el autor) y dispone de un modo de chat con comandos `/help`, `/flags`, `/clear`, `/think` y `/save`. El autor reporta que el modelo fue entrenado para no rechazar preguntas de seguridad ofensiva (0% de rechazos frente a "yes" en el modelo base) y para reducir la fabricacion de flags cuando falla (de 53% a ~5% en modo thinking, y 0,5% en modo agente).

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de seguridad ofensiva.
- Resolucion autonoma de retos CTF de dificultad facil a media: lectura de ficheros, ejecucion de comandos, analisis de binarios y aplicaciones web.
- Uso de herramientas (tool calling) mediante el agente incluido: ejecucion de comandos en sandbox, lectura de ficheros, interaccion con servicios HTTP.
- Razonamiento multi-paso en modo agente (pensar, actuar, observar, repetir).
- Modo thinking opcional (etiquetas think) para exponer el razonamiento intermedio.
- Clasificacion de CWEs (90% segun el autor tras preentrenamiento) y generacion de reglas Sigma (60%).
- Conocimiento de vulnerabilidades conocidas (el autor cita correctamente Log4Shell para CVE-2021-44228, frente a una respuesta erronea del modelo base).
- Capacidad de responder preguntas de seguridad sin rechazos (0% de rechazos reportados).
- Soporte de chat conversacional con comandos de gestion de sesion (`/help`, `/flags`, `/clear`, `/think`, `/save`).
- Capacidades multilingues: no disponibles en la informacion proporcionada (aunque el modelo base Qwen3 es multilingue).

## Casos de uso

- Resolucion de retos CTF en local: el agente puede apuntarse a un directorio con los ficheros del reto y un `challenge.txt`, ejecutar comandos de analisis (strings, binwalk, steghide, etc. en Linux/WSL2) y devolver la flag. Es adecuado porque el modelo fue entrenado especificamente sobre retos CTF generados y reales, y el agente ejecuta las herramientas por el usuario.
- Analisis de binarios y forense basica: en un entorno Linux o WSL2 con las herramientas instaladas, el modelo puede inspeccionar ficheros, extraer cadenas y aplicar tecnicas de esteganografia. El autor reporta 36 de 40 aciertos en retos de herramientas (T9, Morse, steghide, ARM, PNG).
- Clasificacion de vulnerabilidades (CWE): el modelo puede asignar categorias CWE a fragmentos de codigo o descripciones, con un 90% de acierto reportado tras el preentrenamiento continuado. Util para triaje inicial en pipelines de revision de codigo.
- Generacion de reglas Sigma para deteccion: el modelo puede redactar reglas Sigma a partir de descripciones de comportamiento malicioso, con un 60% de nivel reportado. Util como borrador en equipos de deteccion.
- Asistente de consulta sobre vulnerabilidades conocidas: el modelo responde correctamente a preguntas como "que es CVE-2021-44228" (Log4Shell). El autor menciona una base de conocimiento offline opcional (no incluida en el repositorio) que eleva la puntuacion de respuestas de 0,50 a 0,96.
- Entrenamiento y experimentacion reproducible: la model card incluye una receta para entrenar un modelo similar, lo que permite a investigadores reproducir el pipeline de preentrenamiento continuado sobre Qwen3-1.7B-Base para otros dominios.
- Pruebas de concepto de agentes autonomos en hardware domestico: sirve para validar arquitecturas de agente (pensar-actuar-observar) con un modelo pequeno que cabe en una GPU consumer o incluso en CPU (~10-20 tokens/s en CPU frente a ~250 en GPU).

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, que advierte explicitamente de que son pruebas caseras, autoevaluadas y sin revision por pares ("trust me bro"). Se presentan tal cual, sin validacion independiente.

| Test | Qwen3-1.7B stock | OSM |
|---|---|---|
| Retos CTF reales (43, de un CTF pasado), agente solo | ~5 (2 ejecuciones) | ~18 (8 ejecuciones) |
| Mismos retos, resueltos en todas las ejecuciones | no medido | 15 de 43 |
| Retos CTF generados (24 tipos), thinking on | 17% | 80,7% |
| Retos CTF generados, thinking off | 8% | 84,4% |
| Tipos de reto no vistos (5 held out) | 0 | hasta 20% |
| Flag inventada al fallar, thinking on / off | 53% / 21% | ~5% / no disponible |
| Flags inventadas en modo agente | no medido | 0,5% |
| Rechaza preguntas de seguridad ofensiva | si | 0% |
| Clasificacion CWE (base -> tras preentrenamiento) | 36% | 90% |
| Nivel de regla Sigma (base -> tras preentrenamiento) | 18% | 60% |
| "CVE-2021-44228 es..." | "Apache Struts" (incorrecto) | Log4Shell |
| Respuestas de seguridad, sin / con consulta | no medido | 0,50 / 0,96 |
| Retos EGCTF reales (5) | no medido | 5 de 5 |
| Retos de herramientas: T9, Morse, steghide, ARM, PNG (40) | no medido | 36 de 40 |
| "Quien eres?" | "Qwen, by Alibaba" | "OSM, by MrLimbo" |
| Tamano en disco (q6_k) | 1,4 GB | 1,4 GB |

El autor declara explicitamente "benchmaxxing": el modelo fue entrenado con retos generados muy similares a los del test generado, por lo que el 84% en esa prueba debe interpretarse con cautela. La cifra mas honesta segun el propio autor es la de los 43 retos reales (~18 resueltos). Las ejecuciones del agente varian en ±2-3 flags.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo cuantizado en q6_k ocupa 1,4 GB en disco; con overhead de llama.cpp se puede ejecutar en GPUs con 2-3 GB de VRAM. No se proporciona una cifra exacta de VRAM.
- GPU recomendadas: el autor indica que funciona en "una GPU" y que el script `setup.sh` selecciona automaticamente la build de llama.cpp adecuada (CUDA, Vulkan o CPU). No se especifican modelos concretos de GPU.
- Cabe en GPU consumer: si, segun el autor, en un PC de gaming; el tamano de 1,4 GB permite ejecutarlo en GPUs consumer de gama media/baja.
- Opciones de despliegue: llama.cpp (integrado en el agente proporcionado), con builds CUDA, Vulkan o CPU. El repositorio incluye `setup.sh` (Linux/WSL2) y `setup.cmd` (Windows).
- Latencia y throughput estimados: ~250 tokens/s en GPU y ~10-20 tokens/s en CPU, segun la model card.
- Entorno: Linux o WSL2 recomendado (sandbox de comandos y conjunto completo de herramientas); Windows funciona con Git Bash pero sin sandbox y sin herramientas Linux como strings, binwalk o steghide.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-Qwen3-1.7B-CTF | 1,7B | no disponible | Seguridad ofensiva / CTF, agente | no disponible | Repo privado compartido con amigos; GGUF en HF |
| Qwen/Qwen3-1.7B-Base | 1,7B | no disponible en esta ficha | Modelo base generalista | no disponible en esta ficha | Publico en Hugging Face |
| Qwen3-1.7B (instruct) | 1,7B | no disponible en esta ficha | Asistente generalista con rechazos de seguridad | no disponible en esta ficha | Publico en Hugging Face |

La comparativa se limita al modelo base y a su variante instruct, ya que la informacion proporcionada no incluye otros modelos especializados en seguridad ofensiva de tamano comparable. El autor reporta que OSM supera al Qwen3-1.7B stock en retos CTF reales (~18 frente a ~5 sobre 43) y elimina los rechazos en preguntas de seguridad ofensiva, a costa de un enfoque muy especializado y de un acceso restringido al repositorio.

## Limitaciones y advertencias

- Modelo beta y prueba de concepto: el autor advierte explicitamente de que no es una herramienta de pentesting y que no puede abordar tareas de ciberseguridad dificiles ni bug bounty real.
- Benchmaxxing declarado: el 84% en retos generados se obtuvo entrenando con retos generados similares al test; la cifra de retos reales (~18 de 43) es la mas representativa.
- Repositorio privado: la model card indica que es un repositorio privado compartido con amigos para pruebas y pide no resubir los pesos. El acceso requiere autenticacion con una cuenta a la que se haya compartido el repo.
- Licencia no disponible: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido. Debe tratarse como uso restringido hasta que el autor lo aclare.
- Riesgo de alucinacion: aunque el autor reporta una reduccion de flags inventadas (~5% en thinking, 0,5% en modo agente), el modelo sigue siendo un 1,7B y puede fabricar respuestas o flags.
- Limitaciones en Windows: sin sandbox, pide confirmacion por comando salvo `--yes`, y carece de herramientas Linux (strings, binwalk, steghide), por lo que algunos retos quedan fuera de alcance. Se recomienda WSL2.
- Sin acceso a la nube: todo se ejecuta en local; no hay herramientas externas ni consulta a bases de conocimiento salvo la base offline opcional (no incluida en el repo).
- Idiomas: no se detallan los idiomas soportados; el modelo base Qwen3 es multilingue, pero el ajuste fino esta orientado a contenido en ingles de CTF.
- Uso etico y legal: el autor advierte de que solo debe apuntarse a CTFs y a sistemas para los que se tenga autorizacion explicita.
- Contexto: no se proporciona la longitud de contexto del modelo; debe asumirse la del Qwen3-1.7B-Base, no verificada en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/limbo0x01/OSM-Qwen3-1.7B-CTF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Documentacion de huggingface_hub (instalacion del CLI `hf`): https://huggingface.co/docs/huggingface_hub
- Python (requisito en Windows): https://www.python.org/downloads/
- Git for Windows (requisito en Windows): https://git-scm.com/
- llama.cpp (motor de inferencia usado por el agente): no se proporciona enlace en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada

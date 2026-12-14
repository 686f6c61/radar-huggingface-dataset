# ielfeqi-rgb/omni_engine

## Resumen

Omni Engine es un runtime de ingenieria de software autonomo escrito en Rust puro y distribuido a traves de un repositorio de Hugging Face. No se trata de un modelo de lenguaje entrenado desde cero, sino de un motor de agentes que orquesta un modelo base declarado, Qwen/Qwen2.5-Coder-1.5B-Instruct, mediante inferencia en proceso a traves de C-FFI sobre llama.cpp. Su propuesta central es ejecutar tareas de generacion y refactorizacion de codigo de forma completamente local y offline, sin telemetria ni claves de API externas.

El sistema se presenta como un enjambre multiagente que opera dentro de la maquina del usuario, con un sandbox de tipo cleanroom basado en Bubblewrap que aisla red, procesos y montajes tmpfs. Incorpora mecanismos de reutilizacion de KV-cache en memoria para reducir latencia entre turnos de razonamiento y una validacion estructural por AST que impide que diffs alucinados trunquen o borren ficheros de codigo.

Es relevante ahora porque propone un modelo de despliegue soberano para asistentes de codificacion, alejado de las suscripciones en la nube y de los daemons HTTP locales. Sin embargo, el repositorio de Hugging Face tiene un tamano de 0.0 GB y cero descargas, por lo que los pesos del modelo no parecen estar alojados en el; el contenido publicado es fundamentalmente la model card y la descripcion del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de agentes en Rust con inferencia en proceso via C-FFI sobre llama.cpp; modelo base transformer denso (Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.5B (modelo base declarado); el runtime en si no es un modelo de parametros |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; la model card menciona Q4_K_M en su benchmark |
| Idiomas soportados | en |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (tag declarado); el repositorio no contiene pesos (0.0 GB) |

## Arquitectura y entrenamiento

El repositorio no describe un entrenamiento propio. El modelo subyacente es Qwen2.5-Coder-1.5B-Instruct, un transformer denso de 1.5 mil millones de parametros afinado para instrucciones y generacion de codigo, del que no se aportan en esta ficha datos de composicion del dataset ni de fases de RLHF o DPO. La innovacion declarada por el autor no esta en el modelo sino en el runtime: inferencia en proceso mediante enlace estatico de llama.cpp como biblioteca C-FFI, lo que elimina la sobrecarga de un daemon HTTP local, y arenas persistentes de KV-cache en memoria para reutilizacion de contexto entre turnos de razonamiento.

El componente de agentes se apoya en un sandbox Bubblewrap con aislamiento de red (`--unshare-net`), arbol de procesos y montajes tmpfs, y en una invariante denominada Zero-Wipe (W = ∅) que valida estructuralmente el AST para evitar truncamientos de ficheros por diffs generados. El benchmark publicado por el autor compara 50 hilos concurrentes de refactorizacion: Omni Engine con un modelo de 7B en Q4_K_M reporta 50/50 exitos en 37m 58s y cero borrados destructivos, frente a Aider + Ollama con 4B Q4_K_M (11/50, 5h 24m, 14 borrados parciales) y Aider + Gemini 2.5 Flash (38/50, 12m 41s, 3 truncamientos). Cabe senalar que el modelo usado en ese benchmark (7B) no coincide con el modelo base declarado en el repositorio (1.5B).

## Capacidades

- Generacion de codigo y refactorizacion de repositorios existentes mediante el comando `modify --input-dir`.
- Generacion autonoma de proyectos completos a partir de una descripcion en lenguaje natural.
- Ejecucion, compilacion y smoke tests de codigo dentro de un sandbox aislado.
- Modo de revision interactiva (`--review`) para validar cambios antes de aplicarlos.
- Operacion 100% offline, sin telemetria ni claves de API.
- Validacion estructural por AST para prevenir truncamientos de ficheros.
- Soporte de concurrencia multiagente (benchmark con 50 hilos).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales, de audio o modo thinking: no disponibles.

## Casos de uso

- Generacion de proyectos desde cero: el comando `omni_engine run` con una descripcion textual produce una aplicacion completa, adecuado para prototipado rapido en entornos sin conectividad.
- Refactorizacion de repositorios existentes: `omni_engine modify --input-dir ./my_project --goal "..."` permite anadir funcionalidades como autenticacion JWT o limitacion de tasa sobre un arbol de codigo ya existente.
- Entornos con requisitos de confidencialidad: al no haber telemetria ni llamadas de red, encaja en desarrollos sobre codigo propietario que no puede salir de la maquina.
- Validacion automatizada en CI: el sandbox Bubblewrap y la invariante Zero-Wipe permiten ejecutar cambios generados y comprobar que compilan sin riesgo de borrado de ficheros.
- Desarrollo en portatiles sin GPU dedicada: el diseno apunta a CPU de portatil como hardware objetivo, lo que habilita asistentes de codigo en equipos modestos.
- Auditoria de cambios generados: el modo `--review` permite revisar propuestas antes de aplicarlas, util en equipos que exigen supervision humana.
- Experimentacion con agentes multiagente: la concurrencia de 50 hilos documentada permite estudiar estabilidad de flujos agenticos bajo carga.

## Benchmarks y rendimiento

Los unicos datos publicados son los del benchmark de concurrencia del propio runtime, no benchmarks del modelo base (MMLU, HumanEval, GSM8K no estan disponibles).

| Arquitectura | Motor / runtime | Concurrencia | Tasa de exito | Tiempo total | Borrados destructivos | Estado de salida |
|---|---|---|---|---|---|---|
| Omni Engine (7B Q4_K_M) | C-FFI en proceso (Rust) | 50 hilos | 50/50 (100%) | 37m 58s | 0 (W = ∅) | Exit 0 |
| Aider + Ollama (4B Q4_K_M) | Daemon HTTP local | 50 hilos | 11/50 (22%) | 5h 24m | 14 borrados parciales | SIGKILL |
| Aider + Gemini 2.5 Flash | API REST en la nube | 50 hilos | 38/50 (76%) | 12m 41s | 3 truncamientos | Panic 101 |

No se han publicado resultados de benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- Objetivo declarado: CPU de portatil convencional o GPU; el benchmark se ejecuto en una unica Tesla T4.
- VRAM estimada: no disponible de forma explicita; para un modelo de 1.5B en Q4_K_M cabe holgadamente en GPUs de consumo con 4-6 GB, y para el 7B Q4_K_M usado en el benchmark se requieren aproximadamente 5-6 GB.
- GPU recomendadas: Tesla T4 segun el benchmark publicado; A100, H100 o RTX 4090 no se mencionan.
- Cabe en GPU de consumo: si, segun el tamano del modelo base cargado (no confirmado con cifras oficiales).
- Opciones de despliegue: binario propio con llama.cpp enlazado via C-FFI; no se documenta soporte de vLLM, TGI, Ollama ni llama.cpp standalone.
- Latencia y throughput: se declara reutilizacion de KV-cache por debajo de 6 ms entre turnos; no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Sistema | Modelo subyacente | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Omni Engine | Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible | Runtime de agentes Rust con sandbox y C-FFI | AGPL-3.0 | Repositorio HF sin pesos (0.0 GB) |
| Aider + Ollama | Modelo local a eleccion (4B en el benchmark) | 4B en el benchmark | depende del modelo | CLI de edicion de codigo con daemon HTTP | Apache-2.0 (Aider) | Ampliamente disponible |
| Aider + Gemini 2.5 Flash | Gemini 2.5 Flash | no disponible | no disponible | CLI con API en la nube | Propietaria | Servicio en la nube |

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene 0.0 GB y cero descargas: no contiene pesos del modelo, solo la model card y la descripcion del runtime.
- El modelo base declarado (1.5B) no coincide con el usado en el benchmark publicado (7B Q4_K_M), lo que impide extrapolar los resultados de rendimiento al modelo del repositorio.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion inherente a un modelo de 1.5B, especialmente en tareas de codigo complejas.
- La licencia AGPL-3.0 impone obligaciones de copyleft que pueden ser incompatibles con uso comercial propietario sin revision legal.
- El sandbox Bubblewrap es especifico de Linux; el soporte en macOS se limita al script de instalacion y no se detalla el aislamiento.
- No hay informacion sobre sesgos, contexto maximo ni tool calling.
- El proyecto depende de un unico autor y de un repositorio con muy poca actividad verificable.

## Enlaces

- Hugging Face: https://huggingface.co/ielfeqi-rgb/omni_engine
- Repositorio GitHub: https://github.com/omni-engine-ai/omni_engine
- Documentacion y benchmarks: https://omni-engine-ai.github.io/omni_engine/
- Release v2.2.2: https://github.com/omni-engine-ai/omni_engine/releases/tag/v2.2.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct

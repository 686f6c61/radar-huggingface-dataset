# ljupco/klm-1.6-plan5-v11

## Resumen

klm-1.6-plan5-v11 es un ajuste fino (fine-tune) de MinimaLabs/KLM-1.6, un modelo de lenguaje pequeno de 99M parametros desarrollado originalmente por MinimaLabs. Lo publica el usuario ljupco en Hugging Face bajo licencia Apache-2.0. El modelo esta especializado en la generacion de comandos de shell POSIX/Linux/Termux y en su uso como agente de terminal local dentro de entornos Android con Termux, integrado con herramientas como pi, Hermes Agent u OpenCode.

El problema que resuelve es concreto: disponer de un asistente de CLI que funcione sin conexion, en telefono antiguo con CPU unicamente, con un consumo de memoria inferior a 115 MB y un arranque en frio de aproximadamente 0,1 s, generando comandos bash validos sin tokens de razonamiento que incrementen la latencia y el consumo de bateria. El modelo base emplea una arquitectura hibrida de 18 capas Gated DeltaNet, 6 capas GQA y una memoria de n-gramas Engram dispersa de coste O(1).

La relevancia actual radica en su empaquetado: se distribuye como un unico fichero Q8_0 de 107,63 MB, alineado a 8 bytes para carga zero-copy en ARM64, junto con un servidor de inferencia nativo escrito en Zig que expone una API compatible con OpenAI (`/v1/chat/completions`) con HTTP/1.1 y SSE. Esto permite sustituir a llama-server en un telefono Android sin dependencias de bibliotecas compartidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 18 capas Gated DeltaNet + 6 capas GQA + memoria Engram de n-gramas dispersa O(1) |
| Parametros totales | 98,98M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (grupo 32, 107,63 MB); variantes Q4 hybrid (79,79 MiB) y Q4 completa (58,70 MiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.klmq` (formato propio del runtime Zig); repo de 0,3 GB |
| Modelo base | MinimaLabs/KLM-1.6 |
| Metodo de ajuste | LoRA rank-32 sobre las 24 capas, alpha=64, fusionado a FP32 y cuantizado a Q8_0 |
| Runtime | `klm-vm` en Zig puro, CPU only, sin dependencias compartidas |
| Plataforma objetivo | Android ARM64 (bionic), Termux |

## Arquitectura y entrenamiento

El modelo parte de MinimaLabs/KLM-1.6, un transformer hibrido de 98,98M parametros que combina 18 capas Gated DeltaNet (atencion con estado recurrente lineal) con 6 capas de Grouped Query Attention y un modulo de memoria de n-gramas Engram disperso de coste O(1). Sobre esta base se aplico un LoRA de rango 32 y alpha 64 en las 24 capas, posteriormente fusionado en FP32 y cuantizado a Q8_0 con grupos de 32.

El entrenamiento se organizo en tres fases. Primero, un SFT sobre corpus de shell Linux/Termux validados sintacticamente con `bash -n` (nl2bash-custom, bash_command_data_6K, command-linux-bash-balanced-sft, bash-commands-dataset, Dans-Toolmaxx-ShellCommands), complementados con flujos propios de Termux, git, SSH y administracion de sistemas, y con rechazos de seguridad ante comandos destructivos (`rm -rf /`, `dd of=/dev/sd*`, `mkfs`, fork bombs). Segundo, una adaptacion multi-turno real usando ai-and/termgrade-trajectories, con episodios reales de contenedores Linux que incluyen recuperacion ante errores con codigo de salida distinto de cero (con los intentos fallidos enmascarados de la funcion de perdida), cadenas causales de descubrimiento de ficheros y resumen de salidas multilinea desordenadas.

Tercero, un RL en sandbox ejecutable con destilacion de profesor verificado: se construyo un sandbox Linux aislado de 600 tareas (500 de entrenamiento y 100 estrictamente reservadas para evaluacion) con verificadores objetivos en Python, se ejecuto harness-hub/Qwen3.8-27B-super-adapter dentro del sandbox (492/500 = 98,4% de victorias verificadas) y se destilaron unicamente trayectorias multi-turno con recompensa igual a 1,0 en el alumno de 99M. Segun la model card, esto elevo el Pass@1 en el sandbox ejecutable reservado del 17,0% al 74,0% y redujo las llamadas al shell en un 58,8%.

## Capacidades

- Generacion de comandos bash POSIX/Linux/Termux validos y concisos, sin tokens de razonamiento intermedios.
- Soporte nativo de tool calling en formato OpenAI (`tool_calls`) con streaming SSE.
- Integracion como agente de terminal en pi (herramienta `bash`), Hermes Agent (herramienta `terminal`) y OpenCode (herramienta `bash`).
- Recuperacion ante errores de ejecucion: interpreta codigos de salida distintos de cero y propone comandos correctivos.
- Cadenas de descubrimiento de ficheros (`ls`/`find` hacia `cat`/`grep`) y resumen de salidas multilinea (`git status -sb`, `free -m`, `df -h`, `ps aux`, JSON de Termux).
- Operaciones sobre texto, CSV, JSON, archivos comprimidos y flujos de git.
- Rechazo de comandos destructivos peligrosos.
- Escalado opcional a la nube mediante `--big-url` y `--big-api-key`, reenviando a cualquier endpoint compatible con OpenAI cuando hay conectividad.
- Compresion de system prompts de agente: reduce mas de 3.000 tokens de prompt verbose a aproximadamente 35 tokens.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistente de terminal sin conexion en Android: el modelo se ejecuta bajo Termux en un telefono antiguo con CPU unicamente, ocupando menos de 115 MB de RAM y arrancando en aproximadamente 0,1 s, lo que permite generar comandos bash sin depender de la red ni de APIs en la nube.
- Integracion en pi como backend local: el servidor `klm-vm serve` expone `/v1/chat/completions` con SSE, de modo que pi puede invocar la herramienta `bash` contra el modelo local sin cambios en el cliente.
- Agente de terminal con Hermes Agent: el modelo responde a la herramienta `terminal` con comandos validos y maneja el flujo multi-turno de recuperacion ante errores de ejecucion.
- Automatizacion de administracion de sistemas en movilidad: generacion de comandos para `git`, SSH, gestion de procesos y espacio en disco, con resumen de salidas como `df -h` o `free -m`, util para diagnosticos rapidos desde el telefono.
- Cadena de descubrimiento y analisis de ficheros: dado un objetivo, el modelo encadena `ls`/`find` y luego `cat`/`grep` para localizar y extraer informacion, aprovechando las trayectorias de recuperacion aprendidas del sandbox.
- Escalado hibrido local-nube: cuando el modelo detecta que una consulta excede su capacidad, `klm-vm serve` la reenvia a un endpoint compatible con OpenAI configurado con `--big-url`, manteniendo el funcionamiento completamente offline cuando no se configura.
- Entorno de desarrollo con restricciones de recursos: despliegue en contenedores o dispositivos embebidos ARM64 con el binario Zig sin dependencias compartidas, sustituyendo a llama-server en escenarios donde el tamaño del runtime es critico.

## Benchmarks y rendimiento

La model card incluye resultados del sandbox Linux ejecutable reservado (100 tareas no vistas, ejecucion real aislada de bash). La tabla de la model card aparece truncada en la informacion disponible, por lo que solo se recogen los datos textuales explicitos:

| Metrica | Valor |
|---|---|
| Pass@1 en sandbox ejecutable reservado (antes del RL) | 17,0% |
| Pass@1 en sandbox ejecutable reservado (tras RL y destilacion) | 74,0% |
| Reduccion de llamadas al shell | 58,8% |
| Victorias verificadas del profesor en el sandbox | 492/500 (98,4%) |
| Tareas superadas, Q8 publicado (8 casos sensibles al shell) | 74/100 |
| Tareas superadas, Q8 candidato | 73/100 |
| Tareas superadas, Q4 hybrid | 63/100 |
| Tareas superadas, Q4 completa | 55/100 |
| Prefill Q8 en 4 hilos Xeon | 179,3 tokens/s (frente a 96,9 previos) |
| Decode Q8 en 4 hilos Xeon | 123,6 tokens/s (frente a 94,8 previos) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM: inferior a 115 MB para el Q8_0 de 107,63 MB; 79,79 MiB para la variante Q4 hybrid y 58,70 MiB para la Q4 completa.
- No requiere GPU: el runtime `klm-vm` esta compilado con `-Dcpu_only=true` y funciona en CPU ARM64.
- Plataforma validada: telefonos Android antiguos con Termux (arquitectura arm64-bionic); pendiente de medicion de tiempos en el Redmi segun la model card.
- Servidor de referencia: 4 hilos Xeon para las mediciones de prefill y decode indicadas.
- Despliegue: binario `klm-vm` en Zig puro sin bibliotecas compartidas, con servidor HTTP/1.1 y SSE compatible con OpenAI; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Arranque en frio: aproximadamente 0,1 s.
- Throughput: 179,3 tokens/s de prefill y 123,6 tokens/s de decode en Q8 sobre 4 hilos Xeon; latencia en telefono no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klm-1.6-plan5-v11 | 98,98M | no disponible | Agente de shell para Android/Termux, runtime Zig | Apache-2.0 | Hugging Face |
| MinimaLabs/KLM-1.6 | 98,98M | no disponible | Modelo base hibrido Gated DeltaNet + Engram | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-super-adapter | 27B (aproximado por el nombre) | no disponible | Profesor usado para destilacion en sandbox | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para comandos de shell y tareas de terminal; su rendimiento en tareas generales de lenguaje, razonamiento o matematicas no esta documentado y probablemente sea limitado por sus 99M parametros.
- Idiomas: solo soporta ingles, lo que condiciona su uso en castellano.
- Longitud de contexto: no disponible; la model card menciona un presupuesto de contexto pequeno ("tiny 99M context budget"), lo que limita conversaciones y salidas largas.
- Riesgo de alucinacion: al generar comandos de shell, un comando incorrecto puede tener efectos destructivos; el modelo incluye rechazos para comandos peligrosos conocidos, pero no hay garantia de cobertura total.
- Riesgo de ejecucion: los comandos generados deben validarse antes de ejecutarse en produccion; la propia model card emplea validacion `bash -n` en el entrenamiento, lo que no equivale a correccion semantica.
- Rendimiento degradado en cuantizaciones bajas: el Q4 completo pasa 55/100 tareas frente a 74/100 del Q8 publicado en la prueba de 8 casos sensibles al shell.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datasets empleados tienen sus propias condiciones que deben verificarse.
- Runtime propietario: el formato `.klmq` y el servidor `klm-vm` son especificos del autor; no hay soporte documentado en ecosistemas estandar como llama.cpp u Ollama.
- Validacion incompleta: las mediciones en telefono (Redmi) estan pendientes segun la model card, y el binario candidato se distribuye como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5-v11
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
- Profesor de destilacion: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- pi: https://github.com/earendil-works/pi
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
- Mediciones del runtime movil: https://huggingface.co/ljupco/klm-1.6-plan5-v11/resolve/main/results/mobile-runtime.md
- Binario candidato: https://huggingface.co/ljupco/klm-1.6-plan5-v11/resolve/main/bin/klm-vm-android-arm64-bionic-candidate

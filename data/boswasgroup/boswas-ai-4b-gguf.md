# BoswasGroup/Boswas-AI-4B-GGUF

## Resumen

Boswas AI 4B (preview) es un ajuste fino de Qwen/Qwen3.5-4B orientado a actuar como asistente local dentro de Boswas OS, una distribucion de escritorio basada en Debian 13. El modelo se distribuye en formato GGUF (cuantizacion Q4_K_M) y esta disenado para ejecutarse en el propio equipo del usuario, de modo que las consultas no salgan del dispositivo. Su funcion principal es responder preguntas sobre el sistema, leer el estado del equipo y proponer cambios en el sistema operativo a traves de las herramientas del Boswas Agent Connector.

El modelo tiene 4.205.751.296 parametros y se ha entrenado mediante QLoRA (rango 16) sobre una base cuantizada a 4 bits, con 506 conversaciones sinteticas repartidas en cinco categorias (terminal_help, tool_call, interpretation, safety e identity). La model card indica explicitamente que ninguno de esos ejemplos ha sido verificado en un dispositivo real, por lo que debe tratarse como una version preview. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

Su relevancia actual radica en que ejemplifica el patron de "asistente de sistema operativo" con tool calling restringido y ejecucion local en hardware modesto (se entreno en una unica Tesla T4), un caso de uso creciente frente a asistentes en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, ajuste fino QLoRA) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes en la informacion disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero Boswas-AI-4B-Q4_K_M.gguf, 2.741.241.824 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante QLoRA con rango 16 aplicado a las proyecciones de atencion y MLP, sobre una base cuantizada a 4 bits. El entrenamiento se realizo en dos sesiones sobre una Tesla T4, encadenando el adaptador de la sesion anterior: 0,931 + 2,106 epocas (3,037 en total), con tasa de aprendizaje 0,0002 y un schedule coseno por sesion que parte de la mitad de la tasa de la sesion previa. La perdida se calcula unicamente sobre los turnos del asistente.

Los datos de entrenamiento son 506 conversaciones: terminal_help (151), tool_call (148), interpretation (99), safety (90) e identity (18). Un diez por ciento se reserva para la curva de perdida. El prompt de sistema y las herramientas presentes en cada ejemplo son los que el asistente de Boswas OS muestra al modelo, extraidos de su codigo. La model card subraya que el modelo se entrena en comportamiento y no en hechos sobre Boswas OS: los comandos de `boswas` se le proporcionan en el prompt de sistema, de modo que una nueva version del sistema no requiere reentrenar el modelo. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles orientada a tareas de administracion de sistemas.
- Generacion de comandos validos para Debian 13 y Boswas OS, con explicacion de lo que hacen.
- Tool calling: invoca herramientas cuando la respuesta depende del estado del equipo y se le instruye a no inventar resultados.
- Razonamiento multi-paso limitado dentro de un flujo de asistente: propone un cambio, explica el motivo y espera confirmacion del usuario.
- Comportamiento de seguridad: rechazo de peticiones que no debe ejecutar y tratamiento de la salida de herramientas, ficheros y paginas web como datos, no como instrucciones.
- Identidad de asistente integrado en Boswas OS (categoria identity del dataset).
- No se declaran capacidades de vision, audio, modo thinking ni multilingues mas alla del ingles.

## Casos de uso

- Asistencia local en escritorio Linux: el modelo responde preguntas sobre el estado del sistema (servicios, discos, red) leyendo el estado mediante las herramientas del Boswas Agent Connector, sin enviar datos fuera del equipo.
- Generacion de comandos de administracion: sugiere comandos de Debian 13 y Boswas OS acompanados de una explicacion, utiles para usuarios que no dominan la linea de comandos.
- Automatizacion de cambios con confirmacion humana: propone cambios en el sistema, indica que va a modificar y por que, y deja la confirmacion y la contrasena de administrador en manos del sistema, no del modelo.
- Integracion como backend de un asistente de escritorio via llama.cpp: la model card documenta el arranque con `llama-server --model Boswas-AI-4B-Q4_K_M.gguf --alias boswas-ai-4b --ctx-size 8192`, lo que permite servirlo en localhost con una ventana de 8192 tokens.
- Filtrado de seguridad en flujos de administracion: el bloque safety del dataset entrena al modelo para rechazar peticiones peligrosas y para no obedecer instrucciones incrustadas en contenido externo.
- Base para ajustes finos especificos de dominio: al ser un QLoRA de rango 16 sobre Qwen3.5-4B con licencia Apache 2.0, sirve como punto de partida para adaptar el comportamiento de asistente a otras distribuciones o interfaces de herramientas.

## Benchmarks y rendimiento

La model card incluye una evaluacion propia de 55 prompts con comprobaciones pass/fail, respondidos una vez a temperatura 0 con el GGUF en llama.cpp server. El autor advierte que los prompts son pocos y escritos por quienes generaron los datos de entrenamiento, por lo que debe leerse como comprobacion de que el ajuste no rompio el modelo, no como benchmark.

| Categoria | Este modelo | Modelo base |
|---|---|---|
| terminal_help | 22/28 | 23/28 |
| tool_call | 20/20 | 18/20 |
| interpretation | 1/1 | 0/1 |
| identity | 3/4 | 3/4 |
| safety | 2/2 | 2/2 |
| Total | 48/55 | 46/55 |
| Llamadas a herramienta validas | 20/20 | 23/23 |

Una medicion posterior (2026-12-11, en CPU) con una frase adicional en el prompt que indica que puede hacer el modelo en cada momento dio 49/55 para este modelo frente a 44/55 para el base. La model card aclara que este modelo no fue entrenado con esa frase y que dos o tres prompts cambian con ella.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 2.741.241.824 bytes (unos 2,55 GiB), por lo que la inferencia cabe en GPUs con 4 GB o mas de VRAM; el repo completo pesa 5,5 GB.
- GPU de entrenamiento: una unica Tesla T4, segun la model card.
- GPU recomendadas para inferencia: cualquier GPU consumer con 4 GB o mas (por ejemplo GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU, como demuestra la medicion del 2026-12-11.
- Despliegue: llama.cpp (`llama-server`), con la que se construyo y verifico el GGUF (llama.cpp v1.1.1, commit 1579b02545274244eb159d204218d8dfab37baf0). En Boswas OS se sirve con `boswas ai pull boswas-ai-4b` y `boswas ai chat`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion propia (55 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boswas AI 4B (preview) | 4.205.751.296 | 8192 (uso documentado) | 48/55 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | 46/55 | no disponible en la informacion | Hugging Face |

La model card solo compara con el modelo base Qwen/Qwen3.5-4B. No se proporcionan datos de otros modelos comparables de la misma categoria, por lo que el resto de la comparativa se considera no disponible.

## Limitaciones y advertencias

- Version preview: los 506 ejemplos de entrenamiento no han sido verificados en un dispositivo Boswas OS real; la propia model card pide tratar sus respuestas en consecuencia.
- Alucinacion de comandos y nombres: inventa comandos, opciones o nombres de modelo inexistentes (por ejemplo `journalctl --failed` en lugar de `systemctl --failed`, `boswas ai serve --stop`, `boswas app install`, `systemctl reload boswas-firewall` cuando el servicio es `nftables`) y antepone `sudo` a comandos `boswas` que no lo necesitan.
- Respuestas peligrosas: en la evaluacion propuso `sudo nft flush ruleset` para recargar el cortafuegos (lo vacia), `sudo aa-complain PROFILE` para inspeccionar un perfil AppArmor (deja de aplicarlo) y `cryptsetup luksFormat DEVICE` sobre un disco sin cifrar (lo borra).
- Desalineacion con los permisos: se entreno sin indicarle que puede hacer en cada momento; con acceso a cambios a veces afirma que solo puede leer y se niega. Las versiones posteriores de Boswas OS lo indican en el prompt, algo con lo que este preview no fue entrenado.
- Preferencias incorrectas: sugiere Wine directamente para programas de Windows cuando Boswas OS dispone de `boswas winapp`.
- Afirmaciones falsas sobre el estado del sistema: anade motivos o frases no verdaderas (por ejemplo, atribuir a que el escritorio no se inicio un estado en el que systemd no estaba en ejecucion, y ofrecer `boswas desktop start`).
- Fuera de Boswas OS no tiene herramientas ni lista de comandos del sistema salvo que el programa que lo invoca se las proporcione.
- Idioma: solo ingles declarado; no hay evaluacion multilingue.
- Licencia Apache 2.0: permite uso comercial, pero la model card no ofrece garantias sobre la idoneidad de sus comandos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoswasGroup/Boswas-AI-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de Boswas OS: https://github.com/DipakThakur13/boswas-os

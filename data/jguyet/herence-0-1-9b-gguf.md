# jguyet/herence-0.1-9b-gguf

## Resumen

Herence 0.1 (9B, GGUF Q4_K_M) es un modelo derivado de Qwen/Qwen3.5-9B mediante un ajuste fino con LoRA (rango 16, escala 20, aplicado sobre los ultimos 16 bloques, 21,6 M de parametros) y posterior cuantizacion a Q4_K_M. Lo desarrolla jguyet como agente interno de Coherence, una herramienta que mide como de bien un codigo fuente y su documentacion guian a agentes de programacion. El modelo explora un repositorio en modo solo lectura con tres herramientas (`Read`, `Grep`, `Glob`) y prepara un cambio sin ejecutarlo: indica que ficheros leer o modificar y que reglas debe respetar.

La propuesta es relevante porque permite ejecutar el agente completamente en local (menos de 10 GB de RAM), de modo que el codigo auditado nunca sale de la maquina del usuario. La adaptacion se entreno por destilacion a partir de trazas generadas con MiMo-V2.6 Flash (un MoE de 309 B, licencia MIT) dentro del propio bucle de herramientas de Coherence, sobre 158 trazas de agentes en 11 repositorios publicos con licencias permisivas.

La version 0.1 es una vista previa: segun el autor, cumple 4 de los 6 criterios de aceptacion fijados para la publicacion. El modelo es solo de texto (no incluye la torre de vision del modelo base) y esta orientado a navegacion de codigo, uso de herramientas y comportamiento de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B), ajuste LoRA fusionado en el modelo base |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repo no esta verificado y no debe inferirse el tamano de pesos a partir de el. La adaptacion LoRA anade 21,6 M de parametros sobre el base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131072 tokens (configuracion de ejemplo en `llama-server`, con `-c 131072`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado: `herence-0.1-9b-q4_k_m.gguf`, 5,4 GB) |
| Idiomas soportados | Ingles y frances (en, fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (Apache-2.0) y aplica un ajuste LoRA de rango 16 y escala 20 sobre los ultimos 16 bloques, lo que supone 21,6 M de parametros adicionales. La adaptacion se fusiona en el modelo base y el resultado se cuantiza a Q4_K_M. El entrenamiento se realizo con MLX sobre un Apple M3 Max, durante 0,82 epocas con parada temprana por perdida de validacion y una tasa de aprendizaje de 5e-5. Solo se aprenden los turnos del asistente (razonamiento, llamadas a herramientas y respuesta final); los prompts y el contenido de los ficheros quedan enmascarados.

Los datos de entrenamiento son 158 trazas de agente generadas con MiMo-V2.6 Flash (MIT) sobre 11 repositorios publicos con licencias permisivas, ejecutadas dentro del bucle de herramientas de Coherence. No se usaron trazas de modelos propietarios. El autor menciona ademas una implementacion diferenciable y troceada de gated-delta para Qwen 3.5 empleada en el entrenamiento. El modelo se disena para ser usado con los prompts de Coherence; con otros prompts el comportamiento puede variar.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de agente.
- Navegacion de codigo en solo lectura mediante tres herramientas: `Read`, `Grep` y `Glob`.
- Planificacion de cambios sin ejecutarlos: seleccion de ficheros a leer o modificar y de reglas a respetar.
- Soporte de tool calling y function calling compatible con clientes OpenAI (el autor indica que funciona con cualquier cliente OpenAI-compatible con tool calling).
- Razonamiento multi-paso y comportamiento de agente (perfiles solo, manager y sub-agente en la evaluacion).
- Capacidades multilingues limitadas a ingles y frances.
- Solo texto: no incluye vision, audio ni la torre de vision del modelo base.

## Casos de uso

- Auditoria de codigo en local: el modelo explora un repositorio en modo solo lectura y propone que ficheros revisar y que reglas aplicar, sin enviar el codigo a la nube gracias a que corre en menos de 10 GB de RAM.
- Asistente de revision de cambios: dado un repositorio y una peticion, identifica los ficheros a modificar y las restricciones que el cambio debe cumplir antes de que un desarrollador o un agente mayor lo ejecute.
- Integracion en pipelines de CI/CD: al ser compatible con clientes OpenAI y soportar tool calling, puede invocarse como paso de analisis previo que senale ficheros afectados por un cambio propuesto.
- Evaluacion de la calidad de la documentacion: Coherence mide como de bien el codigo y su documentacion guian al agente; Herence actua como el agente que pone a prueba esa guia.
- Navegacion de repositorios grandes con contexto largo: con 131072 tokens de contexto puede mantener en memoria varios ficheros y reglas del proyecto durante la exploracion.
- Prototipado de agentes de codigo locales: sirve como referencia para equipos que quieran construir agentes de exploracion de codigo que no salgan de la maquina del desarrollador.
- Entornos con requisitos de privacidad: organizaciones que no pueden enviar codigo propietario a servicios externos pueden desplegar el modelo en local con llama.cpp o llama-server.

## Benchmarks y rendimiento

La evaluacion del autor cubre 4 repositorios publicos no vistos en entrenamiento (requests, zustand, fzf, bat), con las mismas tareas y prompts para todos los brazos y un juez de restricciones (Claude). Cada fila agrega los perfiles solo, manager y sub-agente.

| Metrica | Herence 0.1 | Qwen3.5-9B base | Teacher | Claude | Codex |
|---|---|---|---|---|---|
| Reglas escritas como codigo (menor es mejor) | 0 % | 73 % | 2 % | 0 % | 1 % |
| Llamadas a herramienta por ejecucion (mediana) | 10 | 25,5 | 13 | 8 | 7 |
| Ejecuciones fallidas | 0 % | 21 % | 34 % | 0 % | 0 % |
| Ejecuciones con bucle | 19 % | 71 % | 3 % | 0 % | 1 % |
| Ficheros esenciales abiertos | 56 % | 75 % | 80 % | 55 % | 64 % |
| Restricciones retenidas | 20 % | 12 % | 63 % | 57 % | 57 % |

## Requisitos de hardware

- RAM: el autor indica que el modelo funciona en local con 10 GB de RAM o menos; el fichero GGUF Q4_K_M ocupa 5,4 GB.
- VRAM estimada: no disponible de forma verificada; con cuantizacion Q4_K_M de un modelo de 9B el peso ronda los 5-6 GB, pero no se publica una cifra oficial de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el despliegue de referencia es en CPU con `llama-server`.
- Opciones de despliegue: `llama-server` de llama.cpp (ejemplo del autor con `--jinja`, `-c 131072`, `-ctk q8_0`, `-ctv q8_0`, `-fa on`, `-np 1`, `--cache-ram 0`) y cualquier cliente OpenAI-compatible con tool calling.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Herence 0.1 (9B, GGUF) | Derivado de Qwen3.5-9B + LoRA de 21,6 M | 131072 tokens | Agente de navegacion de codigo en local | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen3.5-9B base | 9B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| MiMo-V2.6 Flash (teacher) | 309 B MoE | No disponible | Modelo generalista usado como profesor | MIT | No disponible |
| Claude | No disponible | No disponible | Modelo propietario de agente | Propietaria | API |
| Codex | No disponible | No disponible | Modelo propietario de agente | Propietaria | API |

En la evaluacion del autor, Herence 0.1 reduce las llamadas a herramienta por ejecucion (mediana de 10 frente a 25,5 del base) y elimina las ejecuciones fallidas (0 % frente a 21 % del base), pero retiene menos restricciones que el profesor (20 % frente a 63 %).

## Limitaciones y advertencias

- Desfase entre forma y contenido: Herence imita el estilo de exploracion y el formato de salida del profesor, pero retiene muchas menos restricciones (20 % frente a 63 %). El autor advierte de que no debe usarse para juzgar la retencion de restricciones.
- Persisten bucles: el 19 % de las ejecuciones entra en bucle, sobre todo por encima de 15 llamadas a herramienta; las trazas de entrenamiento por encima de ese presupuesto se filtraron.
- Sensibilidad al prompt: los modelos pequenos reaccionan mucho al enunciado del prompt, por lo que conviene mantener los prompts de Coherence.
- Solo texto: no incluye la torre de vision del modelo base.
- Vista previa: la version 0.1 cumple 4 de los 6 criterios de aceptacion del autor.
- Riesgo de alucinacion: no se publican tasas especificas; el comportamiento de agente en repositorios no vistos puede degradarse.
- Licencia: Apache-2.0, sin restricciones comerciales conocidas; el modelo es derivado de Qwen3.5-9B (Apache-2.0) y las trazas se generaron con MiMo-V2.6 Flash (MIT) sobre repositorios con licencias permisivas.

## Enlaces

- Hugging Face: https://huggingface.co/jguyet/herence-0.1-9b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://github.com/jguyet

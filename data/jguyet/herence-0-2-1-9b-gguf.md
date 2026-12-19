# jguyet/herence-0.2.1-9b-gguf

## Resumen

Herence 0.2.1 9B GGUF es un ajuste fino (LoRA fusionado y cuantizado a Q4_K_M) de Qwen/Qwen3.5-9B, desarrollado por jguyet como modelo local de la herramienta Herence, que mide la coherencia entre un repositorio de codigo y su documentacion para agentes de programacion. El modelo explora un repositorio en modo solo lectura mediante tres herramientas (`Read`, `Grep`, `Glob`) y prepara una modificacion sin ejecutarla: indica que ficheros leer o modificar y que reglas debe respetar el cambio.

La version 0.2.1 es todavia una preview. Frente a 0.1 retiene 1,7 veces mas restricciones, entra en bucles 3 veces menos y abre mas ficheros esenciales, sin ejecuciones fallidas. Esta pensado para ejecutarse integramente en la maquina del usuario con un limite de 10 GB de RAM, de modo que el codigo auditado no sale del equipo. El modelo esta entrenado con los prompts de Herence, que piden respuestas en frances, y su licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-9B) con adaptacion LoRA fusionada |
| Parametros totales | 9B (segun el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 131072` |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, 5,8 GB) |
| Idiomas soportados | Ingles y frances (entrenado con prompts en frances) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`herence-0.2.1-9b-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (Apache-2.0) y aplica una adaptacion LoRA de rango 16, escala 20, sobre los ultimos 16 bloques. El adaptador se fusiona en el modelo base y despues se cuantiza a Q4_K_M. El profesor utilizado para la destilacion es MiMo-V2.6 Pro (Xiaomi, MIT), ejecutado dentro del propio bucle de herramientas de Herence.

Los datos de entrenamiento consisten en 584 trazas de agente (348 tareas) sobre 46 repositorios publicos con licencias permisivas, sin trazas de modelos propietarios. Las trazas se seleccionaron por calidad (las 2 mejores ejecuciones por tarea segun restricciones retenidas, luego ficheros esperados abiertos y finalmente concision) y se filtraron por concision (razonamiento de como maximo 4.096 tokens por turno y 6.000 por ejecucion). El entrenamiento se hizo en PyTorch sobre una H200, 2 epocas (269 pasos, 98 minutos), con perdida de validacion de 0,969 a 0,760. Solo se aprenden los turnos del asistente (razonamiento, llamadas a herramientas y respuesta final); los prompts y el contenido de los ficheros estan enmascarados.

## Capacidades

- Exploracion de repositorios en solo lectura mediante las herramientas `Read`, `Grep` y `Glob`.
- Preparacion de cambios sin ejecutarlos: seleccion de ficheros a leer o modificar y enumeracion de reglas que debe respetar el cambio.
- Razonamiento multi-paso dentro de un bucle de agente con tool calling.
- Soporte de function calling compatible con clientes OpenAI (endpoints compatibles).
- Generacion de texto conversacional en ingles y frances; el comportamiento esperado se obtiene con prompts en frances.
- Capacidad de distillation de trazas de agente: imita el patron de uso de herramientas del profesor (mediana de 14 llamadas por ejecucion frente a 13 del profesor).
- No dispone de vision, audio ni modo de razonamiento extendido documentado.

## Casos de uso

- Auditoria local de coherencia documentacion-codigo: ejecutar `npx herence audit .` con el modelo servido en local permite medir si la documentacion de un repositorio guia correctamente a un agente, sin enviar codigo a servicios externos.
- Navegacion de codigo en entornos con requisitos de privacidad: al caber en 10 GB de RAM y ejecutarse con llama-server en la maquina del usuario, es adecuado para repositorios propietarios que no pueden salir de la red corporativa.
- Planificacion de cambios previa a la edicion: el modelo identifica que ficheros leer o modificar y que restricciones aplicar, lo que sirve como paso de pre-analisis antes de un agente de edicion con permisos de escritura.
- Integracion en pipelines de CI para revision de documentacion: con tool calling compatible con OpenAI, puede invocarse desde scripts para comprobar que los cambios en codigo no dejan la documentacion desactualizada.
- Evaluacion de agentes de programacion: su uso como brazo local en experimentos de exploracion de codigo (por ejemplo, en el subconjunto de 60 tickets de SWE-Explore) permite comparar politicas de herramientas sin coste de API.
- Asistente de exploracion en IDE o CLI: al emitir llamadas `Grep`/`Glob` con una mediana de 14 llamadas por ejecucion, encaja en flujos de busqueda guiada sobre repositorios medianos con contexto de hasta 131.072 tokens en el ejemplo de despliegue.
- Destilacion de trazas para otros dominios: el esquema de entrenamiento (LoRA sobre los ultimos 16 bloques, solo turnos del asistente) es replicable para crear modelos locales especializados en tareas de navegacion de codigo.

## Benchmarks y rendimiento

Evaluacion interna sobre 4 repositorios publicos no vistos en entrenamiento (requests, zustand, fzf, bat), agregando los perfiles solo, manager y sub-agent:

| Metrica | Herence 0.2.1 | Herence 0.1 | Qwen3.5-9B base | Profesor (MiMo-V2.6 Pro) | Claude (Sonnet 5.5) | Codex |
|---|---|---|---|---|---|---|
| Ejecuciones | 48 | 48 | 43 | 46 | 96 | 96 |
| Ejecuciones fallidas | 0 % | 0 % | 21 % | 9 % | 0 % | 0 % |
| Ejecuciones con bucle | 6 % | 19 % | 71 % | 7 % | 0 % | 1 % |
| Llamadas a herramientas (media / mediana) | 14,3 / 14 | 11,8 / 10 | 24,3 / 25,5 | 14,0 / 13 | 9,1 / 8 | 7,8 / 7 |
| Ficheros esenciales abiertos | 64 % | 56 % | 75 % | 74 % | 55 % | 64 % |
| Restricciones retenidas | 34 % | 20 % | 12 % | 68 % | 57 % | 57 % |
| Reglas escritas como codigo (menor es mejor) | 0 % | 0 % | 73 % | 0 % | 0 % | 1 % |

SWE-Explore (subconjunto de 60 tickets, harness propio con bucle solo lectura `Read`/`Grep`/`Glob`, llama-server en Q4_K_M, 4 ejecuciones en paralelo, 600 s por ticket, un timeout puntua cero):

| Metrica | Qwen3.5-9B base | Herence 0.1 | Herence 0.2.1 |
|---|---|---|---|
| F1 (60 tickets) | 0,107 | 0,183 | 0,225 |
| HitReg (60 tickets) | 0,367 | 0,444 | 0,487 |
| HitFile (60 tickets) | 0,417 | 0,505 | 0,587 |
| Tickets con timeout | 6 | 2 | 4 |
| F1 (35 tickets completados por todos) | 0,151 | 0,207 | 0,246 |
| Recall / precision (mismos 35 tickets) | 0,104 / 0,684 | 0,166 / 0,552 | 0,187 / 0,639 |

Criterios de aceptacion declarados por el autor: cumple 4 de 6 (reglas como codigo 0 %, llamadas cercanas al profesor, restricciones retenidas 34 % frente al 12 % del base, RAM ≤ 10 GB); no cumple ficheros esenciales abiertos ≥ 75 % (64 %) y se queda cerca en bucles ≤ 5 % (6 %). El autor advierte que los numeros de SWE-Explore provienen de un subconjunto, un harness distinto y un modelo cuantizado, por lo que no son directamente comparables con los publicados con el benchmark.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica ejecucion local con un maximo de 10 GB de RAM para el fichero Q4_K_M de 5,8 GB; la VRAM exacta no esta medida en la model card.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una H200, pero la inferencia esta pensada para hardware de consumo.
- Cabe en GPU de consumo: si, al ser un GGUF Q4_K_M de 5,8 GB es compatible con tarjetas de 8 GB o mas, aunque el autor no da una lista de modelos validados.
- Opciones de despliegue: llama-server (ejemplo oficial con `--jinja -c 131072 -ctk q8_0 -ctv q8_0 -fa on -np 1 --cache-ram 0`) y cualquier cliente compatible con OpenAI con tool calling; al ser GGUF, tambien es compatible con llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en exploracion de codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Herence 0.2.1 9B | 9B (LoRA sobre Qwen3.5-9B) | No disponible (ejemplo con 131072) | F1 0,225 en SWE-Explore (60 tickets, harness propio) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-9B base | 9B | No disponible | F1 0,107 en el mismo harness | Apache-2.0 | Hugging Face |
| MiMo-V2.6 Pro (profesor) | No disponible | No disponible | 68 % restricciones retenidas; 9 % ejecuciones fallidas | MIT | Hugging Face |
| Claude Sonnet 5.5 | No disponible | No disponible | 57 % restricciones retenidas; 0 % fallos | Propietaria | API/CLI |

La comparativa se limita a los brazos evaluados por el autor en su propio harness; no hay datos publicados de otros modelos de 9B especializados en navegacion de codigo en la informacion disponible.

## Limitaciones y advertencias

- La retencion de contenido aun queda por detras del profesor: 34 % de restricciones retenidas frente al 57 % de Claude y Codex y el 68 % del profesor; el autor desaconseja confiar en el modelo en solitario para juzgar la retencion de restricciones.
- Rol de lector unicamente: fue entrenado como agente que explora un repositorio y prepara un cambio; en una primera prueba desempenando los roles de auditor, autor de tareas y juez de Herence, el resultado no se detalla en la informacion disponible.
- Entrenado con los prompts de Herence, que piden respuestas en frances; otros prompts o idiomas pueden dar un comportamiento distinto.
- Es una version preview (0.2.1) y no cumple 2 de los 6 criterios de aceptacion declarados (ficheros esenciales abiertos y bucles).
- Los resultados de SWE-Explore proceden de un subconjunto de 60 tickets, un harness propio y un modelo cuantizado a Q4_K_M, con una sola pasada por brazo; diferencias de pocos puntos estan dentro del ruido.
- SWE-Explore tiene licencia CC-BY-NC-ND 4.0 y sus tareas no se redistribuyen; los resultados se publican solo para comparacion de investigacion.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se han documentado sesgos especificos ni tasas de alucinacion en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jguyet/herence-0.2.1-9b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor (MiMo-V2.6 Pro): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Herence: https://herence.dev
- SWE-Explore Bench: https://github.com/Qiushao-E/SWE-Explore-Bench

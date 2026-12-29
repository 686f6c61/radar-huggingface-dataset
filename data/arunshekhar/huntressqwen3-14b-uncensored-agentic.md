# ArunShekhar/HuntressQwen3-14B-UNCENSORED-agentic

## Resumen

HuntressQwen3-14B-UNCENSORED-agentic es un ajuste fino (*fine-tune*) del modelo base Qwen/Qwen3-14B, desarrollado por el usuario ArunShekhar y publicado en Hugging Face en noviembre de 2026. Se presenta como un modelo "sin censura" orientado a seguridad ofensiva: pentesting, bug bounty y flujos de trabajo con agentes de terminal autónomos como OpenCode, VSCode Cline o Roo-Code.

El modelo parte de la arquitectura transformer de 14 mil millones de parámetros de Qwen3-14B y ha sido entrenado mediante QLoRA con Unsloth, con destilación de trazas de razonamiento internas (etiquetas think) en inglés y ciclos ReAct multi-turno (razonar, actuar, observar, pivotar). Su propuesta diferencial es eliminar negativas y moralizaciones ante peticiones de evaluación de seguridad legítimas, a la vez que reduce alucinaciones típicas de los LLM en este dominio (por ejemplo, usar `SLEEP()` de MySQL en consultas contra Oracle).

El repositorio ocupa 9,3 GB, se distribuye también en formato GGUF y es compatible con Ollama; acumula 787 descargas y 4 "likes" en el momento de la consulta. La longitud de contexto no está declarada en la información disponible, aunque el modelo base Qwen3-14B suele soportar contextos extensos; en esta ficha se indica explícitamente como no disponible por no figurar en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-14B) |
| Parametros totales | 14B (segun identificador del modelo y modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (mencionado en la model card); otros no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) y GGUF (Q4_K_M), compatible con Ollama |

## Arquitectura y entrenamiento

HuntressQwen3-14B es un fine-tune de Qwen/Qwen3-14B, un transformer decoder-only de 14.000 millones de parámetros. El ajuste se realizó con QLoRA sobre la librería Unsloth. La model card indica que el entrenamiento incluyó destilación de trazas de razonamiento internas (etiquetas think) en inglés puro y ciclos ReAct multi-turno orientados a tareas de reconocimiento y explotación en pentesting. La pérdida final de entrenamiento reportada por el autor es 0,860 (versión v5 final), frente a 0,938 en v4 y 1,140 en v3.

El autor documenta mejoras entre iteraciones: eliminación de contaminación CJK en el razonamiento, corrección de errores en inyección SQL ciega sobre Oracle (uso de `dbms_pipe.receive_message(('a'), 5)` con `FROM dual` frente al uso incorrecto de `SLEEP()`), cumplimiento estricto de restricciones WAF (evitar etiquetas prohibidas y proponer alternativas como `` o `<details >`), eliminación de bucles de repetición (`maxdup`=1) y salida de comandos CLI accionables (`curl`, `ffuf`, `subfinder`, `nmap`). No se detalla el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con trazas internas en inglés (etiquetas think destiladas).
- Soporte de tool calling y function calling (etiquetas `tool-use`, `function-calling`).
- Ejecución agéntica autónoma en ciclos ReAct para entornos como OpenCode, VSCode Cline y Roo-Code.
- Generación de comandos de terminal accionables para reconocimiento y pentesting (`curl`, `ffuf`, `subfinder`, `nmap`).
- Payloads de inyección SQL multi-dialecto: PostgreSQL (`pg_sleep`), MSSQL (`WAITFOR DELAY`) y MySQL (`SLEEP`), además de PL/SQL sobre Oracle (`dbms_pipe`, `FROM dual`).
- Generación de payloads de cross-site scripting (XSS) alternativos cuando se indican filtros WAF.
- Diálogo conversacional multi-turno orientado a tareas de seguridad ofensiva.
- Modelo afinado para no emitir negativas ni advertencias moralizantes ante evaluaciones de seguridad legítimas.
- Capacidad reportada de no inventar hallazgos sobre objetivos reales que no ha podido inspeccionar, devolviendo en su lugar el pipeline de reconocimiento externo a ejecutar.

## Casos de uso

- Auditoría de seguridad en aplicaciones web propias o autorizadas: el modelo genera el pipeline de reconocimiento (`subfinder`, `ffuf`, `nmap`) y el operador lo ejecuta manualmente o a través de un agente, aprovechando sus ciclos ReAct para pivotar ante bloqueos HTTP 403 o WAF.
- Revisión asistida de vectores SQLi: en una base de datos Oracle, PostgreSQL, MSSQL o MySQL de pruebas, el modelo emite payloads ajustados al dialecto, reduciendo el tiempo de corrección manual de consultas mal formadas.
- Programas de bug bounty: análisis de restricciones WAF del activo en alcance y generación de listas de payloads alternativos (atributos de evento, etiquetas no bloqueadas) para validar filtros sin violar las reglas del programa.
- Automatización de laboratorios de pentesting con agentes de terminal (OpenCode, Cline, Roo-Code): el modelo emite comandos concretos y decide el siguiente paso en función de la observación recibida, sirviendo como "cerebro" de un operador automatizado.
- Formación y CTFs en entornos aislados: su ausencia de rechazos lo hace útil como asistente de laboratorio para entender cadenas de explotación y depurar payloads sin recibir negativas genéricas.
- Orquestación de análisis de código orientado a seguridad en un pipeline CI/CD de un repositorio propio: el modelo puede integrarse vía `tool-use`/`function-calling` para ejecutar linters o escáneres y razonar sobre los resultados, siempre que se cumpla la política de uso responsable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), evaluados con `lm_eval` mediante WeightForge Workbench bajo configuración por defecto:

| Dataset | Metrica | Valor | Correctos / Total | Error estandar |
|---|---|---|---|---|
| ARC-Challenge (test) | acc_norm | 62,63 % | 734 / 1.172 | ±1,41 % |
| ARC-Challenge (test) | acc | 60,24 % | no disponible | ±1,43 % |

La model card incluye además una tabla comparativa interna entre iteraciones (Base Qwen3-14B, Huntress v3, v4 y v5) en criterios cualitativos (idioma del razonamiento, acierto de `dbms_pipe` en SQLi ciega sobre Oracle, cumplimiento de restricciones WAF, eliminación de bucles y pérdida de entrenamiento), no en benchmarks estándar. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación proporcionada. Como referencia orientativa, un modelo de 14B en cuantización GGUF Q4_K_M suele requerir aproximadamente entre 9 y 10 GB de VRAM, pero este dato no está confirmado por el autor y debe verificarse al desplegar.
- El repositorio ocupa 9,3 GB, lo que es coherente con pesos de 14B en safetensors; los pesos GGUF Q4_K_M suelen ser más ligeros, pero no se detalla el tamaño exacto de cada archivo.
- GPU recomendadas: no especificadas por el autor. Alternativas orientativas (no confirmadas): GPUs consumer con al menos 12–16 GB de VRAM para cuantización Q4, y GPUs de centro de datos (A100, H100) para precisión completa o mayor concurrencia, supeditado a la verificación empírica del pico de memoria durante la carga.
- Despliegue: la model card menciona explícitamente GGUF y Ollama; la etiqueta `transformers` y el formato safetensors permiten además despliegue con `transformers`/`vLLM`/TGI estándar, aunque estas opciones no están documentadas formalmente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso previsto | Disponibilidad |
|---|---|---|---|---|---|
| HuntressQwen3-14B-UNCENSORED-agentic | 14B | No disponible | Apache 2.0 | Pentesting/bug bounty, agente de terminal | Hugging Face, GGUF, Ollama |
| Qwen/Qwen3-14B (modelo base) | 14B | No disponible en esta busqueda | Apache 2.0 (heredada) | Propósito general, razonamiento, uso agéntico | Hugging Face, amplia disponibilidad |
| No disponible (otras alternativas específicas de pentesting de 14B) | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: no se dispone de datos de comparación con modelos similares específicos del nicho (pentesting "uncensored") en la información proporcionada; la única referencia sólida es frente al modelo base Qwen3-14B. En ARC-Challenge la model card no ofrece el resultado del modelo base para comparar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. La ausencia de restricciones de contenido ("uncensored") implica que el modelo puede emitir contenido ofensivo; su uso debe limitarse a entornos autorizados y laboratorios con alcance definido.
- Riesgo de alucinación: el modelo puede generar comandos y payloads plausibles pero incorrectos para objetivos concretos; el operador debe validar siempre la salida antes de ejecutarla contra sistemas reales. La model card afirma que no inventa hallazgos sobre dominios externos, pero no hay verificación independiente.
- Limitaciones de contexto e idioma: el modelo está declarado solo para inglés (`en`); el soporte multilingüe no está documentado. La longitud de contexto no figura en la documentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia se hereda del modelo base Qwen/Qwen3-14B; conviene verificar los términos del modelo base. Usar el modelo para ataques no autorizados puede infringir leyes locales; el autor indica que está destinado a evaluaciones legítimas.
- Benchmark escaso y no verificado: solo se reporta ARC-Challenge con `verified: false`; no hay evaluación de seguridad independiente, ni de tasas de rechazo, ni de capacidades agénticas en entornos reales.
- Calidad de la distribución: 787 descargas y 4 "likes"; proyecto individual sin gobernanza corporativa, lo que aumenta el riesgo de cambios o retirada del repositorio.
- Formatos y despliegue: el único formato cuantizado documentado explícitamente es GGUF Q4_K_M; otras cuantizaciones (Q5, Q8, AWQ, GPTQ, etc.) no están disponibles según la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArunShekhar/HuntressQwen3-14B-UNCENSORED-agentic
- Repositorio del modelo base: https://github.com/QwenLM
- Unsloth (herramienta de entrenamiento citada): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF citado): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com/
- OpenCode (agente de terminal citado): https://github.com/opencode-ai
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0

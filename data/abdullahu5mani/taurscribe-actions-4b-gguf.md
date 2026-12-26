# Abdullahu5mani/Taurscribe-Actions-4B-GGUF

## Resumen

Taurscribe Actions 4B (GGUF) es un modelo de 4.205.751.296 parametros (~4,2 B) afinado mediante LoRA sobre Qwen/Qwen3.5-4B y publicado por Abdullahu5mani. Su proposito es extraer de transcripciones de reuniones los elementos de accion (action items) pendientes: tarea, responsable, fecha limite, grado de compromiso (committed, requested o tentative), turnos de origen y una cita literal como evidencia. La salida se restringe con una gramatica JSON (actions.gbnf) para garantizar JSON valido.

El modelo esta disenado para ejecutarse completamente en local dentro de la aplicacion de transcripcion Taurscribe, sobre llama.cpp, sin depender de APIs externas. Se distribuye exclusivamente en formato GGUF con varias cuantizaciones (de F16 a Q3_K_M), lo que permite desplegarlo en equipos de escritorio convencionales. Su contexto operativo esta pensado para extractos de hasta unos 5.800 tokens de prompt; la aplicacion divide las reuniones mas largas.

Su relevancia actual radica en la combinacion de un modelo compacto de 4B, licencia Apache 2.0 y una tarea de extraccion estructurada con evaluacion publicada sobre 45 extractos reales. En esa evaluacion obtiene F1 de 0,61-0,62, con precision de 0,79-0,82 y recall de 0,48-0,51, y mantiene vacios los 11 extractos sin acciones en el 100 % de los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B), ajuste LoRA fusionado |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Extractos de hasta ~5.800 tokens de prompt; la app divide reuniones mas largas |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (recomendada), IQ4_XS, Q3_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors completos en Abdullahu5mani/Taurscribe-Actions-4B |

## Arquitectura y entrenamiento

Modelo derivado de Qwen/Qwen3.5-4B (solo texto) mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales, durante 2 epocas. El checkpoint publicado corresponde al mejor resultado (paso 800 de 1.576), fusionado con los pesos base y convertido a GGUF en varias cuantizaciones. El autor indica que el prompt es fijo y debe usarse tal cual, con etiquetas think en el turno del asistente, decodificacion greedy (temperatura 0) y la gramatica JSON `actions.gbnf`, con hasta 1.800 tokens de salida.

El entrenamiento se realizo sobre aproximadamente 12.600 extractos de transcripciones de reuniones, en su mayoria generados por un LLM. Todas las etiquetas fueron asignadas por un LLM siguiendo las mismas instrucciones y posteriormente validadas con reglas automaticas. Ningun extracto del conjunto de test (45 reuniones privadas no publicadas) se uso en entrenamiento. El autor no documenta en la model card si hubo fases de RLHF, DPO u optimizacion por preferencias.

## Capacidades

- Extraccion estructurada de action items a partir de transcripciones de reuniones con marcas de turno `[T{id} {start}ms] {speaker}: {text}`.
- Por cada accion devuelve: `task`, `owner`, `deadline`, `kind` (committed, requested, tentative), `source_ids` y `evidence_quote`.
- Salida garantizada como JSON valido mediante gramatica GBNF (`actions.gbnf`).
- Distincion de compromisos: identifica trabajo ya completado y lo omite (por ejemplo, "I already finished the slides").
- Distincion entre tareas comprometidas, solicitadas y planes tentativos.
- Configuracion mediante una frase de ajustes opcional con tres interruptores (sugerencias al grupo sin responsable, reuniones propias, planes tentativos).
- Soporte de conversacion con formato de chat (etiquetas `im_start`/`im_end`).
- Capacidad multilingue: no disponible (modelo orientado solo a ingles).
- Tool calling, agentes y razonamiento multimodal: no disponibles en la informacion publicada.

## Casos de uso

- Minutas automaticas en aplicaciones de transcripcion local: integrar el GGUF en Taurscribe (o cualquier cliente llama.cpp) para procesar una grabacion en formato texto con marcas temporales y obtener las acciones pendientes con responsable y fecha limite.
- Seguimiento de proyectos en equipos remotos: ejecutar el modelo sobre reuniones semanales y consolidar los campos `owner` y `deadline` en una base de datos o tablero Kanban para verificar tareas abiertas.
- Procesos con requisitos de privacidad: al ejecutarse 100 % offline en llama.cpp, permite analizar reuniones privadas sin enviar transcripciones a APIs externas.
- Enrutado de tareas hacia herramientas de gestion: como la salida es JSON valido y determinista (temperatura 0 + gramatica), puede alimentar directamente scripts que creen tickets en Jira, Linear o Notion.
- Deteccion de compromisos tentativos: usar el campo `kind` para separar declaraciones firmes de planes dudosos y enviar alertas solo de las comprometidas.
- Auditoria de reuniones: el campo `evidence_quote` y `source_ids` permiten enlazar cada accion con el turno exacto de la transcripcion para revision humana.
- Aplicaciones de escritorio para portatiles: la cuantizacion Q4_0 (2,5 GB) y la latencia de ~9,7 s por extracto en Apple M4 permiten ejecutar la extraccion en un portatil sin GPU dedicada.
- Preprocesado en pipelines de documentacion: procesar cientos de transcripciones archivadas por lotes divididas en segmentos de 5.800 tokens para construir un indice de acciones historicas.

## Benchmarks y rendimiento

Evaluacion sobre 45 extractos reales no usados en entrenamiento (11 sin action items). Un item cuenta como encontrado si coincide con una referencia; las redacciones nuevas se juzgaron a mano y las no juzgadas cuentan como fallos.

| Modelo | Precision | Recall | F1 | Responsable correcto | Extractos vacios mantenidos |
|---|---:|---:|---:|---:|---:|
| Este modelo, Q4_0 | 0,82 | 0,48 | 0,61 | 0,84 | 11/11 |
| Este modelo, Q4_K_M | 0,79 | 0,51 | 0,62 | 0,83 | 11/11 |
| Claude Sonnet 5.5 (API) | 0,89 | 0,56 | 0,69 | 0,81 | 9/11 |
| Claude Opus 5.5 (API) | 0,86 | 0,91 | 0,88 | 0,78 | 9/11 |

El autor advierte que las respuestas de referencia se redactaron con Claude y luego se corrigieron, por lo que las puntuaciones de Claude estan sesgadas al alza.

Comparativa de cuantizaciones (mismos 45 extractos, mismo motor):

| Cuantizacion | Tamano | F1 | Tiempo medio por extracto |
|---|---:|---:|---:|
| Q8_0 | 4,5 GB | 0,58 | 11,5 s |
| Q6_K | 3,5 GB | 0,62 | 12,0 s |
| Q4_K_M | 2,7 GB | 0,62 | 10,9 s |
| Q4_0 | 2,5 GB | 0,61 | 9,7 s |
| Q3_K_M | 2,3 GB | 0,51 | 9,4 s |

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q3_K_M 2,3 GB; Q4_0 e IQ4_XS 2,5 GB; Q4_K_M 2,7 GB; Q5_K_M 3,1 GB; Q6_K 3,5 GB; Q8_0 4,5 GB; F16 8,4 GB (mas el overhead de contexto KV para prompts de hasta ~5.800 tokens).
- Cabe en GPU de consumo general: la variante Q4_0 (2,5 GB) entra en cualquier GPU con 4-6 GB de VRAM (GTX 1650, RTX 3050/3060, RTX 4060, etc.).
- GPU de datacenter: A100, H100 y similares no son necesarias; el modelo esta optimizado para CPU/GPU de escritorio.
- Opciones de despliegue: llama.cpp (`llama-cli` / `llama-server`), cualquier frontend compatible con GGUF (Ollama, LM Studio, Jan); vLLM o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: ~9,7 s de media por extracto con Q4_0 en Apple M4 Mac mini con Metal; entorno ~7 s para un extracto tipico. La salida esta limitada a 1.800 tokens con decodificacion greedy y gramatica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en tarea (45 extractos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taurscribe Actions 4B (Q4_0) | ~4,2 B | ~5.800 tokens de prompt | 0,61 | Apache 2.0 | GGUF en Hugging Face; safetensors en repo aparte |
| Claude Sonnet 5.5 | no disponible | no disponible | 0,69 | Propietaria (API) | API pago |
| Claude Opus 5.5 | no disponible | no disponible | 0,88 | Propietaria (API) | API pago |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | no disponible | no disponible | Hugging Face |

Nota: la comparativa con los modelos Claude esta sesgada por el metodo de referencia descrito en la seccion de benchmarks. No se dispone de comparativas con otros modelos de extraccion de action items en la informacion proporcionada.

## Limitaciones y advertencias

- Recall bajo: el autor indica que pierde aproximadamente la mitad de los action items (recall 0,48-0,51); esta ajustado para ser preciso, con ~4 de cada 5 items devueltos siendo reales.
- Idiomas: solo ingles; no se garantiza funcionamiento en castellano ni en otros idiomas.
- Contexto limitado: disenado para extractos de hasta ~5.800 tokens; las reuniones mas largas deben dividirse manualmente o mediante la aplicacion.
- Prompt fijo: debe usarse exactamente el formato de instrucciones y plantilla de la app, junto con la gramatica `actions.gbnf` y temperatura 0.
- Datos de entrenamiento generados por LLM y etiquetados por LLM: riesgo de sesgos derivados de las convenciones del modelo anotador y de los estilos de transcripcion sinteticos.
- Riesgo de alucinacion en citas: aunque `evidence_quote` se exige literalmente, no se documenta un mecanismo automatico de verificacion contra la transcripcion.
- Conjunto de test privado no publicado: los resultados no son reproducibles de forma independiente.
- Por debajo de 4 bits (Q3_K_M) el modelo pierde items de forma notable (F1 0,51).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen/Qwen3.5-4B, no detalladas en la informacion disponible.
- La model card original se interrumpe en la seccion "Limits"; no consta informacion adicional sobre restricciones o sesgos conocidos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Abdullahu5mani/Taurscribe-Actions-4B-GGUF
- Safetensors completos: https://huggingface.co/Abdullahu5mani/Taurscribe-Actions-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Taurscribe: https://github.com/Abdullahu5mani/Taurscribe
- Gramatica JSON: `actions.gbnf` (incluida en el repositorio GGUF)
- Prompts e implementacion: `src-tauri/prompts/meeting-actions.txt` y `src-tauri/src/action_extraction.rs` en el repositorio Taurscribe
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada

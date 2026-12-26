# JaySmith502/legal-aid-intake-desk

## Resumen

Intake Desk es un ajuste fino (LoRA) de Qwen/Qwen3.5-4B publicado por el usuario JaySmith502, orientado a convertir el relato informal de una persona que busca asistencia jurídica en una ficha estructurada de admision en formato JSON. El modelo base es un transformer de 4.000 millones de parametros con 130 MB de adaptador LoRA y una version fusionada y cuantizada a Q4_K_M de 2,74 GB para llama.cpp, pensada para ejecutarse sin conexion en un PC Windows convencional.

El problema que aborda es la extraccion estructurada de informacion en un dominio sensible (vivienda, fechas de juzgado, composicion del hogar, plazos) bajo la restriccion de que los datos no salgan del equipo. La model card es explicita: se trata de una demostracion entrenada con datos sinteticos y no debe usarse con clientes reales. Su mayor interes tecnico es el diseno hibrido: el modelo extrae las palabras del usuario y codigo de reglas externo convierte esas expresiones en fechas de calendario, lo que eleva la precision agregada del 67% del modelo base al 92-94% con el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5-4B con adaptador LoRA (PEFT) |
| Parametros totales | No disponible de forma verificada (modelo base Qwen/Qwen3.5-4B, recuento del repo sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de servicio de 8192 tokens en llama-server (contexto maximo del modelo base: no disponible) |
| Tipos de cuantizacion | Q4_K_M (GGUF de 2,74 GB); adaptador en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador) y GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de 130 MB sobre Qwen/Qwen3.5-4B, es decir, un transformer denso de 4B parametros con pesos base congelados y un ajuste de bajo rango. El repositorio incluye el adaptador (`adapter/`), un modelo fusionado y cuantizado a Q4_K_M de 2,74 GB (`laptop/intake-desk-4b-Q4_K_M.gguf`) y el prompt de sistema obligatorio (`instructions-full.txt`), que debe enviarse siempre porque el modelo fue entrenado y evaluado con el exacto.

Los datos de entrenamiento son historias legales sinteticas e inventadas acompanadas de la salida JSON esperada; estan etiquetadas como `synthetic-data` y el repositorio incluye los ficheros `*.jsonl`. No hay informacion sobre numero de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF/DPO: no disponible. El entrenamiento se realizo con pensamiento desactivado, temperatura 0 y un diseno de razonamiento estructurado: el modelo extrae las expresiones temporales literales del usuario (`court_date_words`, `other_deadline_words`) en lugar de calcular fechas, y un fichero de reglas externo (no distribuido en el repositorio) convierte esas expresiones en fechas, asigna la urgencia y anade las preguntas estandar de seguimiento.

## Capacidades

- Extraccion de informacion estructurada: genera un objeto JSON con nueve campos (issue, court_date, court_date_words, other_deadline, other_deadline_type, other_deadline_words, warning_flags, urgency, children_in_home, other_adults_in_home, what_happened, ask_next).
- Salida estructurada estricta (tags `structured-output`) consumible por codigo aguas abajo.
- Abstención controlada: cuando el relato no fija un dia concreto (por ejemplo, "next Friday" o "10 days to appeal"), el valor correcto esperado es `unclear` en lugar de una invencion.
- Clasificacion de tipo de problema legal y deteccion de banderas de advertencia (warning flags).
- Conteo de menores y otros adultos en el hogar; tipo de plazo y plazo distinto de la fecha de juzgado.
- Generacion de preguntas de seguimiento estandar (`ask_next`).
- Conversacion de un solo turno con prompt de sistema fijo; no se documenta soporte de tool calling ni de razonamiento multi-paso.
- Modo de pensamiento (`thinking`) soportado por el modelo base y desactivable, pero debe desactivarse en este ajuste (`--reasoning off`).
- Unilingue: solo ingles.

## Casos de uso

- Admision en despachos de asistencia juridica: el modelo convierte un relato en primera persona enviado por formulario web en una ficha JSON normalizada en 2,2 segundos por caso en un PC Windows, permitiendo triaje rapido con los datos en local.
- Despliegue sin conexion en equipos de la organizacion: el GGUF de 2,74 GB se ejecuta con llama.cpp en un PC ordinario, de modo que la historia del cliente no abandona el emplazamiento.
- Priorizacion por urgencia: las categorias de urgencia y las banderas de advertencia permiten ordenar la cola de casos de la semana, siempre que un trabajador revise la ficha.
- Enrutamiento por tipo de problema: la clasificacion `issue` permite derivar a vivienda, laboral, familiar u otros flujos mediante logica de codigo.
- Extraccion de datos para sistemas de gestion: la salida JSON se inserta directamente en un CRM o hoja de calculo de casos sin postprocesado manual del texto libre.
- Prototipado de pipelines de extraccion con datos sinteticos: el repositorio publica `results.md`, `training-log.json` y los `*.jsonl`, lo que sirve como base reproducible para evaluar el patron "modelo lee palabras, codigo calcula fechas".
- Generacion de preguntas de seguimiento estandarizadas: la lista `ask_next` alimenta formularios y correos de siguiente paso en el flujo de admision.

## Benchmarks y rendimiento

La model card publica aciertos sobre 50 historias inventadas no vistas en entrenamiento, todas con las instrucciones completas. Columnas: base sin ajuste, modelo ajustado, base con codigo de fechas, modelo ajustado con codigo de fechas y fichero GGUF de 2,74 GB con codigo de fechas.

| Metrica (aciertos de 50) | Qwen3.5-4B base | Este modelo | Base + codigo fechas | Este modelo + codigo | GGUF 2,74 GB + codigo |
|---|---|---|---|---|---|
| Fecha de juzgado | 44 | 44 | 48 | 49 | 47 |
| Urgencia | 35 | 34 | 34 | 46 | 46 |
| Banderas de advertencia | 31 | 48 | 31 | 48 | 49 |
| Tipo de problema | 43 | 48 | 43 | 48 | 48 |
| Menores en el hogar | 32 | 48 | 32 | 48 | 47 |
| Otros adultos en el hogar | 31 | 49 | 31 | 49 | 48 |
| Preguntas de seguimiento estandar | 5 | 31 | 28 | 47 | 45 |
| Otro plazo | 41 | 46 | 44 | 46 | 44 |
| Tipo de plazo | 39 | 43 | 39 | 43 | 42 |
| **Porcentaje de acierto agregado** | 67% | 87% | 73% | 94% | 92% |

Comparativa con modelos frontera sobre las mismas 50 historias, instrucciones y codigo de fechas, con esfuerzo de razonamiento medio, diciembre de 2026:

| Metrica (aciertos de 50) | GGUF 2,74 GB en PC | Claude Opus 5.6 | GPT-6.3 Astra |
|---|---|---|---|
| Fecha de juzgado | 47 | 50 | 49 |
| Urgencia | 46 | 49 | 48 |
| Banderas de advertencia | 49 | 49 | 48 |
| Tipo de problema | 48 | 47 | 45 |
| Menores en el hogar | 47 | 46 | 43 |
| Otros adultos en el hogar | Datos no disponibles (la informacion proporcionada se corta en este punto) | No disponible | No disponible |

Notas publicadas por el autor: el entrenamiento no mejoro las fechas de juzgado (44 en el base frente a 44 en el ajustado); el codigo de reglas fue lo que subio las fechas a 48-49. Sin el codigo de fechas, el fichero GGUF obtiene 44 aciertos en fecha de juzgado, 37 en urgencia y 31 en preguntas estandar; el resto de filas no cambia. Velocidad: 2,2 segundos por historia de media en un PC Windows. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,9 GB en total; el adaptador LoRA pesa 130 MB y el GGUF cuantizado a Q4_K_M pesa 2,74 GB. No se dispone de medidas propias de VRAM: no disponible.
- Ejecucion en CPU comprobada por el autor en un PC Windows convencional, a 2,2 segundos por historia con la cuantizacion Q4_K_M.
- GPU de consumo: con un modelo de 4B en Q4_K_M cabe con holgura en tarjetas de 8 GB VRAM o superiores (estimacion por tamano de pesos, no verificada en la informacion disponible). Para el adaptador en bfloat16 sobre el modelo base completo se necesitaria mas memoria: no disponible de forma verificada.
- Opciones de despliegue documentadas: llama.cpp (`llama-server` v1.2.0, build b13368) con `-c 8192 --reasoning off`, y Transformers + PEFT con `enable_thinking=False`. Ollama, vLLM y TGI no se mencionan: no disponible.
- Latencia: 2,2 segundos por historia en CPU (GGUF Q4_K_M). Throughput en GPU: no disponible.
- Interfaz de servicio: endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`, con `temperature` 0 y `max_tokens` 700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intake Desk (Qwen3.5-4B + LoRA) | Base 4B + LoRA de 130 MB | 8192 tokens en servicio | 94% agregado con codigo de fechas; 92% en GGUF | Apache 2.0 | Hugging Face, GGUF y adaptador |
| Qwen/Qwen3.5-4B sin ajustar | 4B | No disponible | 67% agregado; 73% con codigo de fechas | No disponible | Hugging Face |
| Claude Opus 5.6 | No disponible | No disponible | 50/50 aciertos en fecha de juzgado, 49 en urgencia, 49 en banderas | Propietaria | API |
| GPT-6.3 Astra | No disponible | No disponible | 49/50 aciertos en fecha de juzgado, 48 en urgencia, 48 en banderas | Propietaria | API |

En la comparativa no hay modelos abiertos especializados de tamano equivalente en la informacion disponible.

## Limitaciones y advertencias

- La model card advierte explicitamente: es una demostracion; no usar con clientes reales; todas las historias de entrenamiento son inventadas; ninguna persona de asistencia juridica las ha revisado.
- Comete errores que importan, incluidos errores en fechas de juzgado; una persona debe revisar cada ficha.
- No ofrece asesoramiento juridico.
- Datos de entrenamiento sinteticos: existe riesgo de sobreajuste al formato de ejemplo y de comparacion distinto al usado en entrenamiento (la entrada debe seguir exactamente el layout `Received` / `Came in by` / `Story`).
- Requiere el prompt de sistema completo de `instructions-full.txt`; omitirlo degrada la calidad y la adherencia al formato JSON.
- Requiere pensamiento desactivado y temperatura 0; otros valores de muestreo no se han validado.
- Solo ingles; cualquier relato en otro idioma queda fuera del alcance declarado.
- Riesgo de alucinacion en fechas: la mitigacion consiste en copiar las palabras del usuario y calcular fuera del modelo; el fichero de reglas complementario no esta publicado en el repositorio.
- Licencia Apache 2.0: permisiva para uso comercial sobre el adaptador, aunque la advertencia de "no usar con clientes reales" aplica como recomendacion tecnica del autor.
- Cualquier uso en produccion requiere evaluacion propia, auditoria de calidad de los campos JSON y revision humana sistematica.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JaySmith502/legal-aid-intake-desk
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentacion de PEFT (libreria declarada): no disponible en la informacion proporcionada
- llama.cpp (build b13368): no disponible en la informacion proporcionada

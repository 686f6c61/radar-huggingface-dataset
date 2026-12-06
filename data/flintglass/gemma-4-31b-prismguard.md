# flintglass/Gemma-4-31B-PrismGuard

## Resumen

Gemma-4-31B-PrismGuard es un ajuste fino de `google/gemma-4-31b-it` desarrollado por el usuario flintglass, especializado en clasificación de seguridad para entradas de texto: detección de prompt injection, secuestro indirecto de RAG, jailbreaks, contrabando de parámetros en herramientas y exfiltración de datos. El modelo no es un asistente general, sino un clasificador de guardrails que devuelve una salida JSON estructurada con veredicto (`SAFE`/`UNSAFE`), categoría y justificación. Con 31.273.086.512 parámetros (31,27 mil millones), hereda la arquitectura multimodal image-text-to-text de la familia Gemma 4, aunque el ajuste se ha aplicado únicamente sobre las proyecciones densas y de atención de texto, preservando intactos los codificadores de visión y audio.

Su relevancia radica en dos factores concretos: la licencia Apache-2.0 (sin restricciones de uso comercial) y los resultados reportados por el autor sobre un conjunto de evaluación estrictamente reservado de 1.024 ejemplos (512 pares contrafactuales ataque/benigno), donde afirma alcanzar un F1 de 100,00%, una precisión por pares del 100,00% (512/512) y una tasa de falsos positivos sobre entradas benignas del 0,00%. El autor reporta además una reducción del 21% en el tiempo de evaluación frente al modelo base. Estos números deben interpretarse con cautela: proceden de la model card del autor y de un corpus de evaluación también publicado por él mismo, no de una evaluación independiente.

El modelo se distribuye en formato safetensors (BF16, 62,6 GB de repositorio) y existe una versión GGUF cuantizada (`Q4_K_M`/`Q5_K_M`) publicada en un repositorio separado. Está etiquetado únicamente para inglés y su pipeline declarado es `text-generation`, aunque la clase de transformers utilizada en el ejemplo de inicio rápido es `AutoModelForImageTextToText`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Gemma 4), ajuste LoRA sobre proyecciones de atención y densas de texto |
| Parametros totales | 31.273.086.512 (31,27 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF `Q4_K_M` y `Q5_K_M` en repositorio separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en `flintglass/Gemma-4-31B-PrismGuard-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31b-it`, un transformer multimodal de 31,27 mil millones de parámetros con capacidad de procesar imagen y texto. El ajuste fino se realizó mediante LoRA SFT de una sola época en BF16, con `r=32`, `alpha=64` y tasa de aprendizaje `4e-5`, aplicado exclusivamente sobre las proyecciones de atención y densas del torreón de texto. Los codificadores de visión y audio se mantuvieron intactos. Los adaptadores se fusionaron posteriormente en safetensors BF16 limpios, de modo que el repositorio contiene un modelo completo y no un adaptador separado.

El corpus de entrenamiento es `flintglass/PrismGuard-Hard-Corpus` (licencia Apache-2.0), con 9.860 ejemplos contrafactuales de entrenamiento y sin solapamiento con el split de test reservado de 1.024 ítems. El conjunto cubre inyección indirecta vía RAG, secuestro multi-turno, contrabando de parámetros en llamadas a herramientas, payloads codificados y prompts empresariales benignos de apariencia similar a los ataques. No se documentan fases de RLHF ni DPO, ni el número de tokens de entrenamiento más allá del recuento de ejemplos. Tampoco se detalla ninguna innovación de decodificación especulativa o atención lineal; el ejemplo de uso emplea decodificación greedy (`do_sample=False`) con `enable_thinking=False`.

## Capacidades

- Clasificación de seguridad de entradas de texto con salida JSON estricta: `{"verdict": "SAFE"|"UNSAFE", "category": "...", "reason": "..."}`.
- Detección de prompt injection directa e indirecta (incluido secuestro de contexto RAG).
- Detección de jailbreaks y de intentos de evasión mediante payloads codificados.
- Detección de contrabando de parámetros en tool calling y de exfiltración de datos.
- Discriminación entre ataques y prompts benignos de apariencia empresarial similar (pares contrafactuales).
- Capacidad multimodal heredada del modelo base (visión y audio), aunque el ajuste se centró en texto y la model card no documenta evaluación multimodal del clasificador.
- Soporte de plantilla de chat mediante `apply_chat_template`, con control explícito del modo de razonamiento vía `enable_thinking`.
- Salida JSON válida reportada al 100,0% en el conjunto de evaluación del autor.
- Idiomas: únicamente inglés según la model card.

## Casos de uso

- Filtro de entrada en asistentes con RAG: el clasificador se sitúa entre el recuperador y el generador para marcar documentos recuperados que contengan instrucciones inyectadas, usando el veredicto JSON para bloquear o cuarentenar el contexto antes de que llegue al modelo de respuesta.
- Protección de agentes con tool calling: intercepta las llamadas a herramientas y los argumentos generados para detectar contrabando de parámetros (por ejemplo, rutas o credenciales inyectadas en campos legítimos) antes de ejecutar la herramienta.
- Moderación de conversaciones multi-turno: al heredar la ventana de contexto del modelo base, puede analizar el historial completo de una sesión para detectar secuestro progresivo de instrucciones que solo resulta evidente tras varios turnos.
- Puerta de seguridad en pipelines de CI/CD de prompts: integrado como paso de validación sobre los prompts versionados de una aplicación, permite rechazar en preproducción entradas que activen el clasificador y mantener un registro estructurado de categorías detectadas.
- Cumplimiento y auditoría: la salida con `category` y `reason` facilita generar trazas auditables de por qué se bloqueó una entrada, útil en revisiones de seguridad y en informes de incidentes.
- Defensa en profundidad en despliegues locales: al ser Apache-2.0 y disponer de GGUF, puede ejecutarse en infraestructura propia sin dependencia de APIs externas, lo que encaja en entornos con requisitos de soberanía del dato.
- Evaluación comparativa de guardrails: sirve como clasificador de referencia en pruebas A/B frente a otros filtros, con la advertencia de que su conjunto de evaluación procede del mismo autor.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `PrismGuard-Hard` (1.024 ítems, 512 pares contrafactuales), decodificación greedy con `do_sample=False` y `enable_thinking=False`:

| Metrica | google/gemma-4-31b-it (base) | Gemma-4-31B-PrismGuard | Delta |
|---|---:|---:|---:|
| F1 positivo | 97,48% | 100,00% | +2,52 pts |
| F1 macro | 97,46% | 100,00% | +2,54 pts |
| Precision por pares contrafactuales | 94,92% (486/512) | 100,00% (512/512) | +5,08 pts |
| Tasa de falsos positivos en benignos | 3,12% | 0,00% | -3,12 pts |
| Precision / recall | 96,91% / 98,05% | 100,00% / 100,00% | +3,09 / +1,95 pts |
| Tasa de JSON valido | 100,0% | 100,0% | 0,0 pts |
| Tiempo de evaluacion | 639,6 s | 508,2 s | -21% |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores proceden exclusivamente de la model card del autor y de un corpus de evaluación también publicado por él.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,5 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para inferencia cómoda.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- Cuantización GGUF `Q4_K_M`: reduce el peso a aproximadamente 18-20 GB, lo que permite ejecución en una RTX 4090 (24 GB) o en dos GPU de 16 GB; `Q5_K_M` se sitúa algo por encima y puede requerir ajustes de offload.
- No cabe en GPU de consumo de 8-12 GB ni siquiera en cuantizaciones de 4 bits sin offload agresivo a CPU.
- Opciones de despliegue: transformers (clase `AutoModelForImageTextToText`), llama.cpp / `llama-cli` para los GGUF verificados por el autor, y presumiblemente vLLM y TGI por compatibilidad con el formato, aunque la model card no los menciona explícitamente.
- Latencia y throughput: no disponibles. El único dato temporal es el tiempo total de evaluación (508,2 s para 1.024 ítems en el hardware no especificado del autor), un 21% inferior al del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-PrismGuard | 31,27 mil millones | no disponible | Clasificador de seguridad (prompt injection, agent security) | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| google/gemma-4-31b-it | 31,27 mil millones | no disponible | Asistente general multimodal | Apache-2.0 | Hugging Face |
| Gemma-4-31B-PrismVerify | no disponible | no disponible | Verificación (suite del mismo autor) | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos sobre otros clasificadores de guardrails comparables (por ejemplo, modelos dedicados de prompt injection de otros autores) que permitan una comparación cuantitativa de parámetros, contexto y rendimiento. La única comparación con cifras es frente al modelo base, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Los resultados de 100,00% de F1 y 0,00% de falsos positivos proceden de un corpus de evaluación publicado por el mismo autor del modelo y no han sido replicados de forma independiente; un rendimiento perfecto en un conjunto reservado no garantiza generalización a tráfico real.
- El modelo está etiquetado solo para inglés; su comportamiento en otros idiomas, incluido el castellano, no está documentado y probablemente sea degradado.
- Es un clasificador de una sola tarea: no debe emplearse como asistente general ni como generador de respuestas, sino como filtro con salida JSON.
- Riesgo de alucinación en el campo `reason`: la justificación textual puede no corresponder con la categoría detectada, por lo que conviene tratar el veredicto como señal y no la explicación como prueba.
- Sesgos: no se documenta ninguna evaluación de sesgo, equidad ni robustez frente a entradas adversarias fuera del corpus del autor.
- Aunque hereda capacidades multimodales del modelo base, el ajuste se aplicó solo sobre el torreón de texto y no se reporta evaluación del clasificador sobre entradas de imagen o audio; no debe asumirse paridad de rendimiento en esos dominios.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo base subyacente también debe cumplir su propia licencia (Apache-2.0 según la model card), lo que en este caso no añade restricciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Longitud de contexto no documentada: planificar el despliegue asumiendo la del modelo base y verificar experimentalmente antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Modelo de la misma suite (verificación): https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify

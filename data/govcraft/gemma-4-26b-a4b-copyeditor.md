# govcraft/gemma-4-26b-a4b-copyeditor

## Resumen

`govcraft/gemma-4-26b-a4b-copyeditor` es un adaptador LoRA de 11,5 MB entrenado por Roland Rodriguez (Govcraft) sobre el modelo instructivo `google/gemma-4-26B-A4B-it`. Su propósito es especializar el modelo base en tareas de corrección de estilo y redacción breve en inglés: revisar borradores existentes y generar textos nuevos a partir de un brief, manteniendo la voz del autor y la fidelidad factual.

El adaptador se distribuye en formato GGUF (`writing.gguf`) y requiere cargar por separado el modelo base cuantizado. La evaluación publicada por el autor compara el modelo base con el modelo adaptado sobre 112 peticiones construidas (56 de revisión y 56 de redacción nueva), con dos revisores ciegos y un criterio de doble aprobación. El resultado agregado pasa de un 35 % (39/112) en el modelo base a un 62 % (69/112) con el adaptador, una mejora de 27 puntos porcentuales.

La relevancia de esta ficha es acotada: se trata de un adaptador pequeño, con cero descargas y cero likes en el momento de la consulta, orientado exclusivamente al inglés y con una evaluación limitada a un conjunto propio del autor. Es útil como ejemplo de especialización mediante LoRA sobre un modelo MoE grande y de flujo de trabajo con `llama-server` y LoRA en GGUF, pero no debe considerarse un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina "26B" en el identificador, dato no verificado |
| Parametros activos | No disponible (el sufijo "A4B" del identificador sugiere arquitectura MoE, sin cifra confirmada) |
| Longitud de contexto | 4.096 tokens en la configuración de prueba documentada; el modelo base no se especifica |
| Tipos de cuantizacion | El adaptador es GGUF de 11,5 MB; la prueba usó el base en UD-Q4_K_M de Unsloth. Otras cuantizaciones no evaluadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`writing.gguf`), cargado como LoRA sobre el GGUF del base |

## Arquitectura y entrenamiento

El adaptador es un LoRA de 11,5 MB entrenado sobre `google/gemma-4-26B-A4B-it`, un modelo de la familia Gemma 4 de Google en su variante instruida. La model card no detalla la arquitectura interna del base, el número de tokens de entrenamiento del adaptador, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se describe el rango del LoRA ni los módulos adaptados.

El entrenamiento se orientó a dos tareas: revisión de borradores breves en inglés y redacción desde un brief. La evaluación se realizó con 112 peticiones construidas por el autor, puntuadas por dos revisores ciegos de IA con criterios de utilidad para el lector previsto y fidelidad a la fuente. En las 34 decisiones de revisión se exigió además que la primera oración sustantiva enunciara la elección o recomendación. El autor documenta un caso concreto (caso 84) donde el adaptador adelanta la recomendación al inicio del texto, y advierte de un fallo de fidelidad en el caso 1, donde el adaptador erró al calcular los días entre dos fechas mientras el base acertó.

## Capacidades

- Revisión de textos breves en inglés con instrucciones de claridad, concisión y reorganización.
- Redacción de textos nuevos a partir de un brief con audiencia, objetivo, hechos, tono y formato.
- Preservación de citas literales, nombres, cantidades, atribuciones y matices, según las instrucciones de la model card.
- Mantenimiento de la voz del autor, el humor y el énfasis deliberado cuando se le indica.
- Soporte de etiquetas think desactivables mediante `chat_template_kwargs` (`enable_thinking: false`).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Corrección de estilo en documentación técnica: el adaptador reescribe párrafos para mejorar claridad y concisión manteniendo términos, cifras y citas, y puede servir como paso previo a revisión humana en un pipeline de docs.
- Redacción de notas de prensa y comunicados breves: a partir de un brief con hechos y tono, el modelo genera un borrador inicial en inglés, útil para equipos de comunicación que luego editan.
- Reorganización de informes con recomendación al inicio: en documentos donde la conclusión debe ir primero (informes ejecutivos, propuestas), el adaptador adelanta la recomendación, como muestra el caso 84 de la evaluación.
- Revisión de correos y mensajes comerciales: textos cortos con audiencia y objetivo definidos, donde la instrucción de "dejar intactas las buenas líneas" evita reescrituras innecesarias.
- Edición de transcripciones y actas: el modelo puede condensar borradores con citas literales, siempre que se le indiquen las reglas de conservación de comillas y atribuciones.
- Banco de pruebas para especialización con LoRA: sirve como ejemplo reproducible de adaptador LoRA en GGUF cargado con `llama-server`, útil para equipos que quieran montar su propio flujo de ajuste fino.

## Benchmarks y rendimiento

La model card publica una evaluación propia sobre 112 peticiones construidas, con dos revisores ciegos y criterio de doble aprobación:

| Peticiones retenidas | Gemma original | Con adaptador |
|---|---:|---:|
| Revisiones | 11 de 56 | 34 de 56 |
| Borradores nuevos | 28 de 56 | 35 de 56 |
| Total | 39 de 112 (35 %) | 69 de 112 (62 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La evaluación del autor no es comparable con benchmarks públicos: usa peticiones propias, revisores de IA y un criterio de aprobación definido ad hoc.

## Requisitos de hardware

- El adaptador pesa 11,5 MB; el requisito real lo marca el modelo base `gemma-4-26B-A4B-it` en GGUF.
- La prueba documentada usó la cuantización UD-Q4_K_M de Unsloth y una GPU NVIDIA RTX PRO 5000 de portátil con 24 GB de VRAM, con `-ngl all` (todas las capas en GPU).
- VRAM estimada para el base en Q4_K_M: no disponible en la información proporcionada; el dato de la máquina de prueba (24 GB) es el único punto de referencia.
- No se documenta compatibilidad con GPU de consumo de gama media ni con cuantizaciones menores (Q3, Q2).
- Despliegue: `llama-server` de llama.cpp con soporte de LoRA (build 1.1.1-dev en la prueba), socket Unix, un slot, contexto de 4.096 tokens, `-b 512`, `-ub 256`, `-t 6`, `--reasoning off`, `--no-mmproj`.
- Latencia y throughput: no disponibles.
- No se documenta despliegue con vLLM, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `govcraft/gemma-4-26b-a4b-copyeditor` | LoRA GGUF sobre Gemma 4 26B-A4B-it | 4.096 en prueba | 62 % en 112 peticiones propias | Apache 2.0 | Hugging Face, 0 descargas |
| `google/gemma-4-26B-A4B-it` | Modelo base instructivo | No disponible | 35 % en las mismas 112 peticiones | No disponible en la información | Hugging Face |
| `unsloth/gemma-4-26B-A4B-it-GGUF` (UD-Q4_K_M) | Cuantización GGUF del base | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos sobre otros adaptadores de corrección de estilo comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de fidelidad: el autor documenta un fallo en el caso 1, donde el adaptador calculó mal los días entre dos fechas; recomienda verificar los hechos antes de publicar.
- Evaluación limitada: 112 peticiones construidas por el autor, revisores de IA y criterio ad hoc; no hay benchmarks estándar ni evaluación independiente.
- Solo inglés: la model card declara `language: en` y no se documenta soporte multilingüe.
- Contexto corto en la configuración probada (4.096 tokens); no se ha evaluado con ventanas mayores.
- Compatibilidad restringida: solo se ha probado con la cuantización UD-Q4_K_M de Unsloth y `llama-server` 1.1.1-dev; otras cuantizaciones y runtimes no han sido evaluados.
- Licencia Apache 2.0 para el adaptador; las condiciones del modelo base deben consultarse por separado, ya que no se detallan en la información disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su comportamiento en producción.
- El tamaño del repo figura como 0,0 GB, coherente con un adaptador de 11,5 MB, pero no incluye el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/govcraft/gemma-4-26b-a4b-copyeditor
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantización GGUF usada en las pruebas: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF/blob/c099eb48e663fd284577b04978a94ffccb261841/gemma-4-26B-A4B-it-UD-Q4_K_M.gguf
- Documentación del servidor de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md

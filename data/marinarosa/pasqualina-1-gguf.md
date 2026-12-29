# marinarosa/pasqualina-1-GGUF

## Resumen

Pasqualina-1 (GGUF) es la exportación cuantizada en formato GGUF de Pasqualina-1, un modelo de corrección gramatical en inglés (GEC, *grammatical error correction*) desarrollado por Marina Rosa. El modelo está especializado en edición mínima de inglés americano para hablantes no nativos, con especial atención a interferencias del portugués de Brasil (calcos, falsos amigos y construcciones transferidas del PT-BR). Su objetivo es corregir solo lo estrictamente necesario y copiar literalmente el texto que ya suena natural, lo que lo hace adecuado para tareas de edición conservadora en producción.

El modelo base es un `LlamaForCausalLM` de 1.080.632.832 parámetros (aproximadamente 1,08B) derivado de `openbmb/MiniCPM5-1B-Base`, afinado sobre conjuntos de datos permisivos. La versión GGUF está pensada para inferencia local rápida en CPU y GPU mediante `llama.cpp` y `llama-cpp-python`, con cuantizaciones Q4_K_M, Q8_0 y F16. La licencia es Apache-2.0, lo que permite uso comercial, y el repositorio ocupa 4,0 GB.

La relevancia actual radica en su enfoque de "minimal edit" con baja tasa de falsos positivos sobre texto limpio (5,0% FPR en inglés americano limpio y 8,57% en negativos difíciles con guardas), un problema habitual en sistemas GEC que tienden a sobreeditar. Existe una versión más reciente, `marinarosa/pasqualina-1.2`, que incorpora RL pedagógico, SFT con compuerta de sorpresa y *off-policy weight grafting*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`LlamaForCausalLM`) |
| Parametros totales | 1.080.632.832 (aprox. 1,08B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `n_ctx=512`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | Inglés (en); especializado en hablantes de portugués de Brasil como L1 |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp` / `llama-cpp-python`) |

## Arquitectura y entrenamiento

Pasqualina-1 es un modelo de lenguaje causal de arquitectura transformer tipo Llama (`LlamaForCausalLM`) con 1,08B parámetros, construido a partir de `openbmb/MiniCPM5-1B-Base`. Se ha afinado exclusivamente sobre conjuntos de datos permisivos: CoEdit (Apache-2.0), `juancavallotti/multilingual-gec` (Apache-2.0), `martinsr/gec-targeted-corrections-esl` (MIT), FineWeb-Edu (ODC-By) y un corpus y reglas de PT-BR propiedad del usuario. No se indica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

La innovación principal del modelo no es arquitectónica sino de comportamiento: está entrenado para realizar ediciones mínimas, preservando el texto ya natural. La model card indica que la inferencia debe hacerse con `temperature=0.0` y `repeat_penalty=1.0`, ya que la penalización por repetición por defecto de `llama.cpp` (1,1) provoca sobreedición en texto limpio. Para producción se recomienda envolver la función de edición con guardas ligeras de entrada y salida (normalización de mayúsculas, enmascarado de URL y correos, preservación de secuencias de dígitos y eliminación de etiquetas de rol), disponibles en `examples/p1_guards.py` del repositorio fuente.

## Capacidades

- Edición mínima de inglés americano para hablantes no nativos, con foco en interferencias del portugués de Brasil.
- Corrección gramatical (GEC) conservadora: corrige solo lo necesario y devuelve el texto literal si ya es natural.
- Preservación de texto limpio con baja tasa de falsos positivos (diseñado para no sobreeditar).
- Modo conversacional con plantilla system/user (`system: ... / user: ...`).
- Compatible con `llama.cpp` y `llama-cpp-python` para inferencia local.
- Guardas opcionales para producción: normalización de ALL-CAPS, enmascarado de URL y correo, preservación de dígitos y eliminación de etiquetas de rol.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Corrección de textos de soporte al cliente: el modelo reescribe consultas o respuestas de usuarios brasileños en inglés americano natural con el mínimo de cambios, reduciendo el riesgo de reescribir mensajes válidos.
- Revisión de documentación técnica redactada por equipos no nativos: se integra como paso previo a la publicación para corregir calcos y errores gramaticales sin alterar terminología ni estilo deliberado.
- Pretratamiento de correos comerciales y mensajes de venta: normaliza expresiones transferidas del PT-BR (por ejemplo, "make a question" → "ask a question") manteniendo intactos nombres propios, cifras y URLs gracias a las guardas.
- Edición en pipelines de localización: se aplica como capa de post-edición sobre traducciones PT→EN para eliminar interferencias del idioma origen antes de la revisión humana.
- Anonimizado y edición de reseñas o formularios: el modelo corrige gramática en texto de usuario sin reescribir el contenido, preservando secuencias de dígitos y enlaces con las guardas recomendadas.
- Inferencia local en portátiles o servidores sin GPU: el formato GGUF Q4_K_M (688,06 MB) permite ejecutar la edición en CPU con `llama.cpp`, adecuado para herramientas de escritorio o extensiones de editor.
- Evaluación y docencia de inglés como segunda lengua: sirve como corrector de bajo coste y conservador para señalar y corregir calcos típicos de aprendices brasileños.

## Benchmarks y rendimiento

Resultados publicados en la model card (referencia FP16, evaluados sobre particiones permisivas sin fuga de datos):

| Benchmark | Resultado | Notas |
|---|---|---|
| CoEdit GEC val (485, limpio) | 50,27 F0.5 (P 60,24 / R 30,26) | Frente a 37,54 de `pasqualina-b2-230m` |
| Held-out PT-EN Calques (218, 18 categorías) | 83,91 F0.5 (P 85,84 / R 76,98) | — |
| Clean AmE FPR (500) | 5,0% | Tasa de falsos positivos en texto limpio |
| Hard-Negative Clean FPR (35, con guardas) | 8,57% (3/35) | 4× menor que `pasqualina-b2-230m` |

Paridad de cuantizaciones frente a la referencia FP16 en la suite Battery 35 (`temperature=0.0`, `repeat_penalty=1.0`, con `p1_guards`):

| Fichero | Cuantización | Tamaño | Battery 35 Exact | Keep Probes | Paridad FP16 | Recomendación |
|---|---|---:|---:|---:|---:|---|
| `pasqualina-1-q4_k_m.gguf` | Q4_K_M | 688,06 MB | 24/35 | 7/7 | 33/35 (94,3%) | Por defecto / recomendada |
| `pasqualina-1-q8_0.gguf` | Q8_0 | 1.153,52 MB | 23/35 | 6/7 | 32/35 (91,4%) | Alternativa de mayor precisión |
| `pasqualina-1-f16.gguf` | F16 | 2.166,54 MB | 25/35 | 7/7 | 35/35 (referencia) | Referencia FP16 sin cuantizar |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): aproximadamente 0,69 GB en Q4_K_M, 1,15 GB en Q8_0 y 2,17 GB en F16.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las tres cuantizaciones; Q4_K_M incluso en GPUs integradas con memoria compartida o en CPU.
- En CPU: `llama.cpp` permite ejecución local sin GPU; el Q4_K_M de 688 MB es la opción más práctica para portátiles.
- Opciones de despliegue: `llama.cpp` y `llama-cpp-python` (documentados); otros runtimes GGUF como Ollama o servidores compatibles con GGUF son compatibles por formato, aunque no se citan explícitamente en la model card. El tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración recomendada de inferencia: `n_ctx=512`, `max_tokens=128`, `temperature=0.0`, `repeat_penalty=1.0` y stop tokens `</s>`, `<|im_end|>`, `\nuser:`, `\nsystem:`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GEC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina-1 (GGUF) | 1,08B | No disponible | CoEdit 50,27 F0.5; PT-EN Calques 83,91 F0.5; FPR limpio 5,0% | Apache-2.0 | Hugging Face (GGUF) |
| `pasqualina-b2-230m` | 230M (aprox.) | No disponible | CoEdit 37,54 F0.5; FPR negativos difíciles 4× mayor | No disponible | Referenciado en la model card |
| `marinarosa/pasqualina-1.2` | No disponible | No disponible | No disponible en esta ficha | Apache-2.0 (según el enlace del autor) | Hugging Face (y GGUF) |
| `openbmb/MiniCPM5-1B-Base` | 1B (aprox.) | No disponible | No es un modelo GEC especializado | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos GEC comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo está especializado en inglés americano y en interferencias del portugués de Brasil; su comportamiento en otros pares de idiomas o en inglés británico no está documentado.
- Riesgo de sobreedición si no se respeta la configuración: la penalización por repetición por defecto de `llama.cpp` (1,1) provoca ediciones excesivas en texto limpio; debe usarse `repeat_penalty=1.0` y `temperature=0.0`.
- Tasa de falsos positivos no nula: 5,0% en inglés americano limpio y 8,57% en negativos difíciles con guardas, por lo que en producción conviene aplicar las guardas de entrada y salida.
- Riesgo de alucinación y reescritura: al ser un modelo generativo, puede introducir cambios no solicitados; la evaluación de paridad muestra divergencias de hasta 2/35 en Q4_K_M respecto a FP16.
- Limitaciones de contexto: la ventana de contexto no está documentada en la información disponible; el ejemplo emplea `n_ctx=512`, insuficiente para documentos largos sin troceado.
- Licencia Apache-2.0: permite uso comercial, pero se deben mantener las atribuciones y avisos correspondientes.
- Versión obsoleta: la model card advierte de que existe una versión más reciente (Pasqualina 1.2) con técnicas de entrenamiento adicionales; conviene evaluar la migración.
- Guardas recomendadas en producción: normalización de ALL-CAPS, enmascarado de URL y correo, preservación de secuencias de dígitos y eliminación de etiquetas de rol.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/marinarosa/pasqualina-1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/marinarosa/pasqualina-1
- Versión más reciente (1.2): https://huggingface.co/marinarosa/pasqualina-1.2
- Versión GGUF de 1.2: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Repositorio de código y evaluación: https://github.com/amphetamarina/pasqualina-1
- Modelo fundacional: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Conjunto CoEdit: no se proporciona enlace directo en la información disponible
- Datasets referenciados: `juancavallotti/multilingual-gec`, `martinsr/gec-targeted-corrections-esl`, FineWeb-Edu (enlaces no proporcionados en la model card)

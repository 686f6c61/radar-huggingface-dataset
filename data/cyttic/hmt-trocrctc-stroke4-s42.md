# cyttic/hmt-trocrctc-stroke4-s42

## Resumen

`cyttic/hmt-trocrctc-stroke4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer` (oleada 1). El modelo emplea una arquitectura de tipo TrOCR con cabecera CTC (Connectionist Temporal Classification) y se ha entrenado con la variante de aumento `stroke4` y la semilla 42, sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo.

El modelo está especializado en hebreo (`he`) y contiene 87.279.756 parámetros en formato safetensors, con un tamaño de repositorio de aproximadamente 0,3 GB. Su relevancia es acotada: se trata de un artefacto de investigación reproducible dentro de un estudio comparativo de técnicas de aumento de datos para HTR, no de un modelo de propósito general. Sobre el conjunto de test HHD Option-B y con decodificación greedy sin modelo de lenguaje, obtiene un CER de 0,1069 y un WER de 0,4465.

La licencia `cc-by-nc-sa-4.0` restringe el uso comercial y obliga a compartir bajo la misma licencia, lo que condiciona su aplicabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabecera CTC (reconocimiento de texto manuscrito) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema TrOCR (Transformer OCR) combinado con una cabecera CTC para el alineamiento secuencia a secuencia de la imagen de línea de texto manuscrito. El identificador `trocrctc` indica esta combinación de un encoder visual tipo ViT con un decoder o cabecera CTC, aunque la model card no detalla la configuración exacta del encoder, la resolución de entrada ni la profundidad del transformer.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en el conjunto de desarrollo, y aplicando el aumento `stroke4` con semilla 42 como parte del estudio `htr-metrics-transfer` (wave 1). No se reporta en la información disponible el número de tokens o muestras de texto, la composición del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en HTR). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a partir de imágenes de línea de texto en hebreo.
- Decodificación CTC con estrategia greedy (sin modelo de lenguaje según la model card).
- Salida a nivel de caracteres y palabras, evaluable con CER y WER.
- Capacidad multilingüe: limitada al hebreo (`he`) según los metadatos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible (no es un modelo generativo conversacional).
- Capacidades especiales (modo de razonamiento, visión general, audio): no disponible; la componente de visión está restringida a OCR de texto manuscrito.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo transcribe líneas manuscritas escaneadas y permite convertir colecciones documentales en texto indexable, aprovechando su entrenamiento específico sobre escritura hebrea manuscrita.
- Investigación en aumento de datos para HTR: sirve como punto de referencia reproducible (semilla 42, aumento `stroke4`) para comparar el impacto de técnicas de aumento sobre CER y WER frente a otras configuraciones de la misma oleada.
- Automatización de formularios manuscritos hebreos: integrado en un pipeline de OCR de líneas, puede procesar formularios escaneados y volcar el texto a una base de datos para su posterior validación.
- Transcripción asistida de cuadernos y notas de campo: ofrece una primera pasada de transcripción que un humano revisa, reduciendo el esfuerzo manual en documentos manuscritos en hebreo.
- Evaluación comparativa de arquitecturas OCR: su pareja TrOCR+CTC permite comparar frente a enfoques seq2seq con modelo de lenguaje en tareas de HTR hebrea.
- Análisis de colecciones académicas digitalizadas: permite extraer texto de manuscritos hebreos para búsqueda, análisis lingüístico o estadístico sin intervención manual línea a línea.

## Benchmarks y rendimiento

Datos reportados en la model card sobre el test set HHD Option-B, decodificación greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,1069 |
| WER | 0,4465 |

No se han publicado resultados adicionales de benchmarks (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo HTR) ni comparativas numéricas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros, en fp32 ocuparía aproximadamente 0,35 GB de pesos, y en fp16/bf16 alrededor de 0,17 GB, más el coste de activaciones del encoder visual.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU moderna con al menos 2-4 GB de VRAM sería suficiente.
- Cabe en GPU de consumo: previsiblemente sí (por ejemplo RTX 3060, RTX 4090), aunque no está verificado en la información disponible.
- Opciones de despliegue: no documentadas; al estar en safetensors, requeriría cargarse con PyTorch/Transformers o un framework compatible. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-stroke4-s42 | 87,3 M | no disponible | CER 0,1069 / WER 0,4465 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR base (Microsoft) | ~334 M (versión base) | no disponible | no disponible | MIT (según versión) | Hugging Face |

La comparativa con otros modelos queda limitada por la ausencia de datos publicados en la información proporcionada; no se dispone de cifras verificadas de alternativas para HTR en hebreo.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia, lo que limita su aplicación en productos o servicios con ánimo de lucro.
- Especialización exclusiva en hebreo (`he`): no debe esperarse buen rendimiento en otros idiomas o alfabetos.
- Modelo de investigación: procede de un estudio de aumento de datos (wave 1) y no está pensado como producto final; su utilidad está ligada al contexto experimental `htr-metrics-transfer`.
- WER elevado (0,4465) frente a CER bajo (0,1069): indica errores frecuentes a nivel de palabra, probablemente por segmentación o por caracteres confundidos, lo que exige revisión humana en aplicaciones sensibles.
- Decodificación greedy sin modelo de lenguaje: no incorpora corrección contextual, por lo que la precisión puede ser inferior a la de sistemas con LM de rescoring.
- Riesgo de alucinación: aunque es un modelo CTC y no generativo libre, puede producir transcripciones incorrectas o caracteres espurios en imágenes de baja calidad.
- Ausencia de datos sobre sesgos, dominio de entrenamiento exacto y robustez fuera de distribución; no se documentan métricas por escritor ni por tipo de documento.
- Sin pipeline declarado en el Hub ni instrucciones de uso en la model card, lo que dificulta la reproducción directa de la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-stroke4-s42
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.

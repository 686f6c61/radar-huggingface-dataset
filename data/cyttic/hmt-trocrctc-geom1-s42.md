# cyttic/hmt-trocrctc-geom1-s42

## Resumen

`cyttic/hmt-trocrctc-geom1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` en el marco de un estudio de aumento de datos denominado «htr-metrics-transfer, wave 1». En concreto se trata de la variante `trocrctc` con la estrategia de aumento `geom1` y semilla 42, entrenada sobre el conjunto `cyttic/hhd-optionb-split` (partición de entrenamiento sin los escritores de dev) y evaluada en el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje. Su relevancia reside en que documenta un punto experimental concreto de una comparativa sistemática sobre transferencia de métricas HTR, más que un modelo generalista listo para producción.

Arquitectura y entrenamiento no están descritos en la model card más allá del identificador `trocrctc` y la etiqueta `ctc`, que apuntan a un modelo de tipo TrOCR con cabeza CTC (clasificación temporal conexionista) en lugar de una cabeza seq2seq. El repositorio ocupa 0,3 GB y los metadatos del Hub informan de 87.279.756 parámetros, con pesos en `safetensors`. El modelo está etiquetado para hebreo (`he`) y se distribuye bajo licencia CC BY-NC-SA 4.0, lo que restringe el uso comercial.

La model card solo aporta un resultado de evaluación: CER 0,0773 y WER 0,3366 sobre el test HHD Option-B con decodificación greedy y sin LM. No hay información publicada sobre benchmarks estándar (MMLU, HumanEval, GSM8K), sobre datos de entrenamiento en detalle ni sobre requisitos de despliegue.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (según identificador `trocrctc` y etiqueta `ctc`; detalles no disponibles) |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Según la model card, el modelo pertenece a la familia experimental `trocrctc`, es decir, un modelo basado en la arquitectura TrOCR de reconocimiento de texto manuscrito con decodificación CTC en lugar de una cabeza generativa seq2seq. El sufijo `geom1` indica la aplicación de una estrategia de aumento geométrico de datos denominada «geom1», y `s42` corresponde a la semilla aleatoria 42. No se describen en la información disponible la configuración exacta del encoder/decoder, el tamaño de la ventana de contexto visual, ni la composición detallada del conjunto de entrenamiento.

El entrenamiento se realizó sobre el split `cyttic/hhd-optionb-split` (partición de entrenamiento excluyendo los escritores de desarrollo) y se evaluó sobre el test HHD Option-B. La evaluación se hizo con decodificación greedy y sin modelo de lenguaje adicional, lo que da una medición limpia del rendimiento del modelo acústico/visual puro. La model card remite a un `results.json` para los detalles completos, aunque ese archivo no se ha proporcionado en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo, con salida mediante decodificación CTC greedy.
- Transcripción de líneas o regiones de texto manuscrito en imágenes, orientada a conjuntos de la familia HHD.
- Funciona sin modelo de lenguaje auxiliar, lo que simplifica el pipeline de inferencia.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen a texto.
- No se ha documentado soporte multilingüe más allá del hebreo.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas manuscritas a texto plano con una CER del 0,0773 sobre el conjunto de evaluación indicado, adecuado para proyectos de digitalización de documentos históricos o administrativos en hebreo que no requieran uso comercial.
- Investigación en HTR: sirve como punto de referencia experimental (`geom1`, semilla 42) dentro de estudios de transferencia de métricas y comparación de estrategias de aumento de datos en reconocimiento de texto manuscrito.
- Evaluación comparativa de pipelines CTC: al usar decodificación greedy sin LM, permite aislar el rendimiento del modelo base frente a variantes con post-procesado lingüístico.
- Reconocimiento de formularios manuscritos en hebreo: integrable como componente de un pipeline de OCR que recorta regiones de formularios y las pasa al modelo para obtener texto.
- Generación de transcripciones para anotación asistida: utilizable para pre-anotar corpus manuscritos en hebreo y reducir el esfuerzo manual de revisión.
- Prototipado de sistemas de lectura para aplicaciones de documentación patrimonial: al ser un modelo pequeño (87M parámetros) y en safetensors, es fácil de cargar en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor | Condiciones |
|---|---|---|---|
| HHD Option-B test | CER | 0,0773 | Greedy, sin LM |
| HHD Option-B test | WER | 0,3366 | Greedy, sin LM |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. No se dispone de comparativa numérica frente a otros modelos HTR.

## Requisitos de hardware

- Parámetros: 87.279.756 (aproximadamente 87M), con pesos en safetensors de unos 0,3 GB.
- VRAM estimada para inferencia en FP16/FP32: no disponible en la información proporcionada; por tamaño de parámetros, el modelo es pequeño y debería caber en GPUs de consumo, pero no hay medidas publicadas.
- GPU recomendadas: no disponible; por tamaño, sería viable en RTX 3090/4090 o GPUs de datacenter, pero no hay confirmación en la model card.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-geom1-s42 | 87.279.756 | no disponible | CER 0,0773 / WER 0,3366 (HHD Option-B test, greedy sin LM) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes de la familia `trocrctc` | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR (Microsoft) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; las variantes de la misma familia no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; requiere atribución.
- Idioma restringido a hebreo (`he`); no hay evidencia de funcionamiento en otros idiomas.
- Evaluación únicamente sobre el conjunto HHD Option-B test con decodificación greedy y sin LM; no hay métricas en otros corpus ni con post-procesado.
- WER de 0,3366 relativamente alto frente al CER de 0,0773, lo que sugiere errores frecuentes a nivel de palabra (posibles sustituciones o segmentaciones) que conviene revisar en aplicaciones reales.
- Riesgo de alucinación y errores en caracteres manuscritos ambiguos o imágenes de baja calidad; no hay información sobre robustez frente a dominios fuera de HHD.
- Es un punto experimental de un estudio de aumento de datos (wave 1, semilla 42), no un modelo afinado para producción.
- No se documentan sesgos conocidos ni comportamiento en textos fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-geom1-s42
- Conjunto de datos de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- `results.json` (referenciado en la model card, no incluido en la información proporcionada): sin URL disponible

# cyttic/hmt-trocrscratchline-photo4-s42

## Resumen

`cyttic/hmt-trocrscratchline-photo4-s42` es un modelo de reconocimiento de texto manuscrito (HTR) publicado por el autor `cyttic` como parte de un estudio de aumentación de datos denominado `htr-metrics-transfer`. El modelo corresponde a la variante `trocrscratchline` entrenada con la estrategia de aumentación `photo4` y la semilla 42, sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo.

Se trata de un modelo de aproximadamente 22,4 millones de parámetros con pesos en formato safetensors y una cabeza de decodificación CTC (tag `ctc`), entrenado exclusivamente para hebreo (`he`). Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación para medir la transferencia de métricas de HTR bajo distintas condiciones de aumento de datos. En la evaluación con decodificación greedy y sin modelo de lenguaje alcanza un CER de 0,4052 y un WER de 0,9683 sobre el conjunto de test HHD Option-B.

La model card no documenta arquitectura interna, longitud de contexto, proceso de entrenamiento detallado ni datos de benchmarks adicionales; toda la información disponible proviene de los metadatos del Hub y de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `htr` con decodificacion `ctc`) |
| Parametros totales | 22.421.004 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Las etiquetas del Hub lo clasifican como `htr` (reconocimiento de texto manuscrito) y `ctc`, lo que indica que emplea decodificación Connectionist Temporal Classification sobre una secuencia de entrada de imagen y una salida de caracteres. El nombre del experimento, `trocrscratchline`, sugiere una variante de la familia TrOCR entrenada desde cero sobre líneas de texto, aunque la model card no confirma explícitamente esta correspondencia ni describe la arquitectura del encoder o decoder.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en el conjunto de desarrollo. La condición experimental es la aumentación `photo4` con semilla 42, dentro del estudio `htr-metrics-transfer`. No se documentan el número de tokens, la composición del dataset, el uso de RLHF o DPO ni innovaciones técnicas específicas. La evaluación reportada emplea decodificación greedy y no utiliza modelo de lenguaje.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sobre imágenes de líneas de texto.
- Decodificación CTC con salida de secuencia de caracteres.
- Evaluación mediante métricas CER y WER.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües: el modelo está etiquetado únicamente para hebreo (`he`).
- No se documentan capacidades de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo puede transcribir imágenes de líneas manuscritas en hebreo a texto plano, lo que permite indexar y buscar en archivos documentales que hasta ahora solo existían en papel.
- Investigación en aumentación de datos para HTR: sirve como punto de referencia reproducible (condición `photo4`, semilla 42) para comparar cómo distintas estrategias de aumento afectan al CER y al WER en hebreo.
- Evaluación comparativa de métricas de transferencia: al publicarse dentro del estudio `htr-metrics-transfer`, permite contrastar la transferencia de métricas entre condiciones de entrenamiento y evaluar la robustez del modelo frente a variaciones de dominio.
- Línea base en pipelines de reconocimiento documental: puede integrarse como primer estadio de transcripción para documentos hebreos, con posterior corrección humana o mediante un modelo de lenguaje externo para reducir el WER.
- Generación de conjuntos de datos de entrenamiento: las transcripciones producidas pueden servir para preetiquetar grandes volúmenes de imágenes manuscritas y acelerar la anotación posterior.
- Análisis de calidad de captura fotográfica: al entrenarse con la aumentación `photo4`, el modelo es adecuado para estudiar cómo afectan condiciones fotográficas adversas (iluminación, perspectiva, ruido) a la precisión de transcripción.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,4052 | 0,9683 |

No se han publicado resultados de benchmarks adicionales en la información disponible. El único dato de rendimiento documentado es el CER y el WER sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,4 millones de parámetros en safetensors, el peso del modelo ocupa aproximadamente 90 MB en precisión completa (fp32) y alrededor de 45 MB en fp16. La memoria adicional depende del tamaño de las imágenes de entrada y del batch, no disponible en la documentación.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por capacidad de memoria; no se dispone de datos de latencia ni throughput específicos.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: no se documentan opciones específicas; al estar en formato safetensors, es compatible con frameworks de inferencia estándar de Hugging Face Transformers, aunque la model card no especifica la clase o pipeline exactos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-photo4-s42 | 22.421.004 | no disponible | CER 0,4052 / WER 0,9683 (HHD Option-B) | CC BY-NC-SA 4.0 | Hub de Hugging Face |
| cyttic/hhd-optionb-split (dataset asociado) | no aplica | no disponible | no aplica | no disponible | Hub de Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (HTR en hebreo) en la documentación proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia; cualquier uso en producción con fines lucrativos requiere autorización expresa del autor.
- El modelo está entrenado únicamente para hebreo (`he`); no se garantiza su funcionamiento en otros idiomas.
- El WER de 0,9683 es muy elevado, lo que indica que la salida a nivel de palabra es poco fiable sin postprocesado o corrección con un modelo de lenguaje.
- El CER de 0,4052 implica que aproximadamente el 40 % de los caracteres se transcriben incorrectamente en el conjunto de test evaluado, por lo que no es apto para transcripción automática de alta precisión sin revisión humana.
- El resultado se obtuvo con decodificación greedy y sin modelo de lenguaje; el rendimiento real puede variar al añadir un LM o cambiar la estrategia de decodificación.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un modelo de investigación con muy pocas descargas y sin validación externa, debe tratarse como un artefacto experimental.
- No se documenta la longitud de contexto ni el tamaño de las imágenes de entrada esperadas, lo que limita la reproducibilidad de la inferencia.

## Enlaces

- [Hugging Face: cyttic/hmt-trocrscratchline-photo4-s42](https://huggingface.co/cyttic/hmt-trocrscratchline-photo4-s42)
- Dataset asociado mencionado en la model card: `cyttic/hhd-optionb-split` (enlace no disponible en la información proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

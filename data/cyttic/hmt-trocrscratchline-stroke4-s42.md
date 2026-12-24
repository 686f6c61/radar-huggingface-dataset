# cyttic/hmt-trocrscratchline-stroke4-s42

## Resumen

`cyttic/hmt-trocrscratchline-stroke4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que se evalúa cómo distintas estrategias de *augmentation* afectan al rendimiento de un modelo base TrOCR sobre escritura manuscrita en hebreo. La variante documentada aquí corresponde a la configuración `trocrscratchline` con aumento `stroke4` y semilla 42.

El modelo resuelve el problema de transcribir imágenes de texto manuscrito a texto plano mediante un cabezal CTC, y está entrenado específicamente sobre el conjunto `cyttic/hhd-optionb-split` (parte de entrenamiento excluyendo los escritores de validación). Su relevancia es fundamentalmente experimental: sirve como punto de comparación dentro de un estudio reproducible de aumentación de datos, no como un modelo de propósito general. El autor reporta sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje, un CER de 0,3523 y un WER de 0,9431.

El repositorio ocupa aproximadamente 0,1 GB y contiene pesos en formato safetensors con 22.421.004 parámetros totales. La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para vision y texto) con cabezal CTC, según la nomenclatura del autor (`trocrscratchline`, tag `ctc`) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, un transformer de tipo encoder-decoder orientado a reconocimiento de texto en imágenes, adaptado en esta variante con un esquema de decodificación CTC (tag `ctc`). El autor lo denomina `trocrscratchline`, lo que sugiere un entrenamiento desde cero o con inicialización específica para el dominio de líneas manuscritas, aunque la model card no detalla la inicialización exacta ni la configuración de capas y dimensiones ocultas.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores reservados para validación, con una estrategia de aumento de datos etiquetada como `stroke4` y semilla 42. No se documenta en la información disponible el número de tokens, la composición del dataset, ni si hubo etapas de ajuste con RLHF o DPO (poco habitual en tareas HTR). La evaluación reportada emplea decodificación greedy sin modelo de lenguaje, lo que aísla el rendimiento puro del modelo acústico-visual frente al aporte de un LM externo.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes de líneas de texto.
- Decodificación CTC con salida de secuencia de caracteres.
- Evaluación reproducible mediante métricas CER y WER sobre el conjunto HHD Option-B.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al hebreo según el campo `language`.

## Casos de uso

- Transcripción de manuscritos hebreos históricos: el modelo puede procesar imágenes de líneas manuscritas y producir transcripciones automáticas, útil en proyectos de digitalización de archivos con revisión humana posterior dado su CER de 0,3523.
- Estudio comparativo de aumento de datos: sirve como referencia dentro de la serie `htr-metrics-transfer` para medir el impacto de la estrategia `stroke4` frente a otras variantes de augmentation y semillas.
- Línea base en experimentos de HTR: al emplear decodificación greedy sin LM, permite aislar la contribución del modelo frente a sistemas con corrección lingüística.
- Evaluación de transferencia de métricas: el autor lo enmarca en un estudio de transferencia de métricas HTR, por lo que es adecuado para analizar cómo se correlacionan CER/WER entre configuraciones.
- Investigación académica en reconocimiento de escritura semítica: el soporte de hebreo lo hace relevante para trabajos sobre alfabetos no latinos.
- Prototipado de pipelines de digitalización con modelos ligeros: con 22,4 M de parámetros y 0,1 GB de pesos, puede integrarse en entornos de experimentación con recursos limitados.
- Validación de reproducibilidad: la semilla 42 y la configuración explícita permiten replicar resultados en estudios comparativos.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | Modelo de lenguaje | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Greedy | No | 0,3523 | 0,9431 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores provienen de la model card del autor y de `results.json`, no verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,4 M de parámetros en precisión completa (fp32) se requieren aproximadamente 90 MB de pesos; en fp16 unos 45 MB. La VRAM efectiva dependerá de la resolución de las imágenes de entrada y del tamaño de lote, no disponible en la información.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, ampliamente, dado el tamaño reducido del modelo (0,1 GB en el repo).
- Opciones de despliegue: al publicarse solo safetensors, el despliegue se hará con librerías compatibles con Transformers; no se documentan conversiones a GGUF ni integración con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER reportados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-stroke4-s42 | 22,4 M | No disponible | CER 0,3523 / WER 0,9431 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| TrOCR base (Microsoft, referencia general) | No disponible en esta ficha | No disponible | No disponible | No disponible | Hugging Face |
| Otras variantes de la serie htr-metrics-transfer | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone en la información proporcionada de resultados cuantitativos de los modelos comparables para establecer una comparación rigurosa. La comparativa se limita a señalar la existencia de la familia TrOCR y de otras variantes del mismo estudio.

## Limitaciones y advertencias

- El WER de 0,9431 es muy alto, lo que indica que la salida a nivel de palabra requiere una corrección sustancial; el CER de 0,3523 también refleja un error elevado a nivel de carácter.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- El modelo está restringido al idioma hebreo; no se garantiza su funcionamiento en otros alfabetos o idiomas.
- No se documenta la longitud de contexto ni la resolución máxima de imagen soportada, lo que limita su uso en líneas muy largas o documentos de alta resolución sin validación previa.
- La evaluación se realizó sin modelo de lenguaje, por lo que el rendimiento en producción con corrección lingüística podría diferir y no está cuantificado.
- Riesgo de alucinación y de sesgos: no se documentan análisis específicos de sesgo; en HTR los errores suelen concentrarse en escritores y estilos poco representados en el conjunto de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y el autor lo enmarca como parte de un estudio experimental, no como un modelo validado para producción.
- No se proporcionan conversiones a formatos de inferencia optimizados (GGUF, ONNX), lo que puede complicar el despliegue en entornos sin Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-stroke4-s42
- Conjunto de datos referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Archivo de resultados citado en la model card: `results.json` (dentro del repositorio del modelo)
- Repositorio del estudio `htr-metrics-transfer`: no disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada

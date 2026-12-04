# cyttic/exp42-crnn-p3ft-pinkasadapt-seed44

## Resumen

exp42-crnn-p3ft-pinkasadapt-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) especializado en texto hebreo histórico, desarrollado por el grupo cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, afinada a partir del modelo base cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k. El objetivo concreto es la transcripción de líneas manuscritas del corpus Pinkas, un conjunto de registros comunitarios judíos históricos.

El modelo es deliberadamente pequeño: 5.329.926 parámetros totales en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPU de gama baja. No es un modelo de lenguaje generativo, sino un transcriptor de líneas de imagen a secuencia de caracteres, y por tanto sus capacidades se limitan a la lectura de texto manuscrito en el dominio para el que fue entrenado.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación (exp42, semilla 44) con cero descargas y sin pipeline declarado, orientado a la adaptación de dominio sobre 18 páginas del corpus Pinkas. Su interés reside en documentar el proceso de *fine-tuning* y los resultados de validación (CER 0,1233; WER 0,4221) más que en su uso como componente de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: texto hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC para reconocimiento de líneas de texto manuscrito. El modelo parte del checkpoint cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k y se afina sobre 564 líneas reales del corpus Pinkas procedentes de 18 páginas de adaptación. La semilla del experimento es 44. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las líneas Pinkas citadas, ni sobre el uso de técnicas de alineación o aumento de datos más allá del contraste aplicado en la evaluación.

El conjunto de validación consta de 3 páginas con 108 líneas, evaluadas con contraste estirado (*contrast-stretched*) y decodificación voraz (*greedy*). Los datos Pinkas provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). El repositorio incluye model.safetensors, results.json, dev_predictions.tsv y el registro de entrenamiento, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Reconocimiento de líneas de escritura manuscrita hebrea histórica (transcripción imagen a secuencia de caracteres).
- Decodificación CTC voraz sobre líneas pre-segmentadas.
- Adaptación de dominio a un subconjunto específico del corpus Pinkas (18 páginas).
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No soporta *tool calling* ni *function calling*.
- No está diseñado para flujos de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el dominio es el hebreo manuscrito histórico.
- No dispone de modo *thinking*, visión general ni audio.

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, lo que permite convertir imágenes de páginas en texto indexable para archivos y bibliotecas.
- Investigación en HTR histórica: sirve como punto de partida para experimentos de adaptación de dominio sobre colecciones manuscritas judías, dado que parte de un checkpoint preentrenado y se afina con pocas páginas.
- Reproducción de experimentos: al incluir results.json, dev_predictions.tsv y el registro de entrenamiento, permite replicar el *fine-tuning* con la semilla 44 y comparar variantes.
- Evaluación de pipelines de preprocesado: el uso de contraste estirado en la validación permite medir el impacto de técnicas de mejora de imagen sobre la tasa de error de carácter.
- Anotación asistida de corpus: las predicciones del modelo pueden servir como preanotación para revisión humana en proyectos de transcripción de manuscritos, reduciendo el esfuerzo manual.
- Prototipado en entornos con recursos limitados: con 5,3 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto de lectura de líneas.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER (dev) | 0,1233 | 3 paginas, 108 lineas, contraste estirado, greedy |
| WER (dev) | 0,4221 | 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las metricas de validacion propias del experimento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 millones de parámetros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier modelo consumer actual (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch a partir de model.safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-pinkasadapt-seed44 | 5,3 M | no aplica | 0,1233 | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos HTR para hebreo historico | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría en términos de rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y sin pipeline declarado; no está pensado para uso en producción sin validación adicional.
- Especializado exclusivamente en líneas manuscritas del corpus Pinkas; el rendimiento fuera de ese dominio no está documentado.
- El WER de 0,4221 es elevado, lo que indica una tasa considerable de errores a nivel de palabra que requiere revisión humana.
- La evaluación se realizó sobre solo 108 líneas de 3 páginas, por lo que las métricas tienen alta varianza y poca representatividad.
- No hay información sobre sesgos; al tratarse de un transcriptor, el riesgo principal es la alucinación de caracteres en zonas de imagen ambiguas o de bajo contraste.
- La licencia MIT permite uso comercial, pero el corpus de entrenamiento Pinkas está bajo CC-BY-4.0, lo que conviene verificar en caso de redistribución de datos derivados.
- No soporta texto fuera de línea ni documentos completos sin segmentación previa en líneas.

## Enlaces

- [Hugging Face: cyttic/exp42-crnn-p3ft-pinkasadapt-seed44](https://huggingface.co/cyttic/exp42-crnn-p3ft-pinkasadapt-seed44)
- [Modelo base: cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k](https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k)
- [The Pinkas Dataset (Zenodo, 2019)](https://zenodo.org/record/3236356)

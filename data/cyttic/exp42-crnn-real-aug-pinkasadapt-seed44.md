# cyttic/exp42-crnn-real-aug-pinkasadapt-seed44

## Resumen

El modelo `cyttic/exp42-crnn-real-aug-pinkasadapt-seed44` es un lector CRNN (red neuronal convolucional recurrente) con capa de salida CTC, entrenado desde cero por el autor `cyttic` para el reconocimiento de texto manuscrito sobre lineas del corpus Pinkas. Forma parte del "Pinkas pilot (exp42)", una serie de experimentos de adaptacion sobre datos reales del citado corpus historico.

El modelo se ha afinado con 564 lineas reales procedentes de 18 paginas de adaptacion, usando aumento de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`) y la semilla 44. En las 3 paginas de desarrollo (108 lineas, con estiramiento de contraste y decodificacion greedy) reporta un CER de 0,1251 y un WER de 0,4253.

Es relevante como pieza de investigacion reproducible en OCR de manuscritos historicos (hebreo/Pinkas) y como ejemplo de pipeline ligero de adaptacion con datos reales escasos. El peso total es pequeno (en torno a 5,3 millones de parametros), por lo que es desplegable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una red convolucional recurrente (CRNN) con cabeza de decodificacion CTC, disenada para transcripcion de lineas de texto en imagen. El modelo se entrena "from scratch" (no se indica un checkpoint previo del que partir) con la semilla 44, sobre 564 lineas reales extraidas de 18 paginas del corpus Pinkas usadas como datos de adaptacion. Durante el entrenamiento se aplica aumento de datos segun el script `exp42_pinkas/pinkas_augment.py`.

La evaluacion en desarrollo se realiza sobre 3 paginas (108 lineas) con preprocesado de estiramiento de contraste y decodificacion greedy, obteniendo CER 0,1251 y WER 0,4253. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens ni si se aplicaron tecnicas de RLHF/DPO (no procede en un modelo de OCR supervisado).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (OCR a nivel de linea).
- Transcripcion con decodificacion CTC (greedy reportado en la model card).
- Aumento de datos aplicado en entrenamiento (no es una capacidad de inferencia).
- No se indica soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se indica capacidad multilingue ni lista de idiomas; el corpus de origen (Pinkas) es de manuscritos hebreos historicos, pero no aparece declarado en los metadatos.
- No se indica soporte de vision generativa ni de audio; se trata de entrada imagen y salida secuencia de caracteres.

## Casos de uso

- Digitalizacion de manuscritos historicos: transcribir lineas segmentadas del corpus Pinkas para construir ediciones digitales buscables, aprovechando el ajuste especifico a ese dominio.
- Investigacion en HTR (Handwritten Text Recognition): servir como linea base reproducible (semilla 44 y datos documentados) para comparar variantes de aumento de datos o arquitecturas CRNN.
- Pipeline de adaptacion a dominios con pocos datos: el modelo ilustra como 564 lineas reales de 18 paginas permiten un ajuste razonable, replicable en otros corpus historicos.
- Extraccion de indices y registros: extraer nombres y entradas de documentos administrativos manuscritos para bases de datos genealogicas o de archivo.
- Preservacion cultural y archivos: procesar lotes de imagenes ya segmentadas en lineas en entornos con recursos limitados dado el reducido tamano del modelo.
- Validacion de preprocesado: evaluar el impacto de tecnicas como el estiramiento de contraste en la calidad de transcripcion (CER/WER) frente a otros pipelines.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de desarrollo reportados por el autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1251 | 3 paginas de desarrollo (108 lineas), contraste estirado, greedy |
| WER | 0,4253 | 3 paginas de desarrollo (108 lineas), contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 millones de parametros, el modelo es muy ligero y cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, es viable en GPUs consumer (por ejemplo, RTX 3060 o superiores) e incluso en CPU.
- Cabe en GPU consumer: si, dado el reducido numero de parametros.
- Opciones de despliegue: no se indican; al estar en safetensors, requeriria cargarlo con PyTorch u otro runtime compatible. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada, ni de benchmarks que permitan una comparacion con alternativas de HTR/OCR como CRNN clasicos o modelos tipo TrOCR.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| cyttic/exp42-crnn-real-aug-pinkasadapt-seed44 | 5,33 M | no disponible | CC-BY-NC-SA-4.0 | CER 0,1251 / WER 0,4253 (dev) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia (ShareAlike) las obras derivadas.
- No se declaran idiomas soportados; el dominio de aplicacion parece restringido a lineas del corpus Pinkas, por lo que la generalizacion a otros manuscritos o idiomas no esta garantizada.
- Riesgo de alucinacion en transcripcion: en OCR, el modelo puede producir caracteres o palabras plausibles pero incorrectas, con un WER de 0,4253 en desarrollo, lo que indica una tasa de error de palabra considerable.
- Rendimiento medido sobre solo 3 paginas (108 lineas) de desarrollo, por lo que la varianza estadistica es alta y las metricas pueden no reflejar el comportamiento en otros conjuntos.
- Dependencia del preprocesado (estiramiento de contraste) y de la decodificacion greedy reportados; cambios en el pipeline de entrada pueden degradar los resultados.
- Uso en produccion: requiere validacion humana y control de calidad dada la licencia no comercial y las limitaciones del conjunto de evaluacion.
- Los datos de origen del corpus Pinkas estan bajo CC-BY-4.0, independientemente de la licencia del modelo; conviene revisar los terminos de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-pinkasadapt-seed44
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL en la informacion disponible.
- Otros enlaces (paper, blog, demo, repositorio): no disponibles en la informacion proporcionada.

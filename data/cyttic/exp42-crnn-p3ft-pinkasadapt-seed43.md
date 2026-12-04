# cyttic/exp42-crnn-p3ft-pinkasadapt-seed43

## Resumen

exp42-crnn-p3ft-pinkasadapt-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el grupo cyttic. Se trata de un modelo CRNN (red convolucional recurrente) con decodificación CTC, especializado en la transcripción de líneas de texto manuscrito del corpus histórico Pinkas. El modelo parte de un ajuste fino sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` y se ha entrenado con 564 líneas reales del Pinkas Dataset correspondientes a 18 páginas adaptadas, usando la semilla 43.

Con 5.329.926 parámetros, es un modelo de escala muy reducida, pensado para una tarea concreta de transcripción de manuscritos históricos más que para uso general. Su relevancia es acotada: sirve como experimento reproducible dentro de una línea de investigación sobre adaptación de lectores CTC a dominios específicos (Pinkas), y publica métricas de validación (CER 0.1237, WER 0.4240 sobre 3 páginas de desarrollo con 108 líneas) junto con las predicciones y el registro de entrenamiento.

No es un modelo de lenguaje generativo ni un transformer: es un sistema de visión para secuencias de texto manuscrito, con licencia MIT y pesos en formato safetensors. No se dispone de información sobre idiomas soportados ni sobre pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas de texto, no secuencias de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | no disponible |
| Tamano del repo | 0.0 GB |
| Semilla de entrenamiento | 43 |
| Checkpoint base | cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con cabecera CTC, una arquitectura clasica en HTR que combina capas convolucionales para extraer rasgos visuales de la imagen de la linea manuscrita con capas recurrentes que modelan la secuencia de caracteres, y una salida CTC que evita la necesidad de alineamiento caracter a caracter. El checkpoint se obtiene por ajuste fino (*finetune*) desde `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, dentro de la campana experimental "exp42" y la ejecucion `crnn_p3ft_s43`.

El entrenamiento utiliza 564 lineas reales del Pinkas Dataset repartidas en 18 paginas adaptadas. La evaluacion se realiza sobre 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion voraz (*greedy*), obteniendo CER 0.1237 y WER 0.4240. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion mas alla del ajuste fino indicado. El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagenes del corpus Pinkas.
- Transcripcion a nivel de caracter mediante decodificacion CTC (voraz en la evaluacion reportada).
- Adaptacion de dominio a partir de un checkpoint preentrenado en glifos Pinkas generados.
- Evaluacion reproducible: el repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de registros historicos Pinkas: el modelo transcribe lineas manuscritas de este corpus concreto, adecuado para proyectos de patrimonio documental que trabajen con dicho dataset.
- Investigacion en HTR historico: sirve como punto de partida reproducible (semilla fija, checkpoint base identificado) para experimentos de ajuste fino sobre dominios manuscritos similares.
- Evaluacion comparativa de lectores CTC: al publicar CER y WER sobre un conjunto de desarrollo definido, permite comparar variantes de la campana exp42.
- Prototipado de bajo coste: con 5,3 millones de parametros, puede ejecutarse en hardware modesto para pruebas de transcripcion linea a linea.
- Generacion de transcripciones auxiliares para anotacion humana: las predicciones en `dev_predictions.tsv` pueden usarse como borrador para revisores.
- Reproduccion de experimentos: el registro de entrenamiento y la semilla permiten replicar el ajuste en entornos de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1237 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0.4240 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (5,3 millones de parametros); no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada; por escala, cabria en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: previsiblemente si, aunque no se documenta.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no estan indicados para este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (HTR sobre Pinkas) ni sus metricas.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado con 564 lineas de 18 paginas del Pinkas; su generalizacion fuera de ese dominio no esta documentada.
- WER elevado (0.4240) en el conjunto de desarrollo, lo que indica una tasa de error por palabra considerable para uso directo en produccion sin revision humana.
- Evaluacion limitada a 3 paginas de desarrollo (108 lineas); las metricas pueden no ser representativas de un corpus mayor.
- No se documentan sesgos, pero al trabajar con manuscritos historicos puede heredar sesgos de la transcripcion y del dataset de origen.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de errores de transcripcion (sustituciones, omisiones e inserciones de caracteres).
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Licencia MIT para el modelo; el dataset Pinkas es CC-BY-4.0, por lo que debe respetarse la atribucion correspondiente.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la informacion disponible.

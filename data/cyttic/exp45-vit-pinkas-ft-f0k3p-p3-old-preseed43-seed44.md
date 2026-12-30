# cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43-seed44

## Resumen

`cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43-seed44` es un modelo de vision por computador especializado en reconocimiento optico de escritura manuscrita historica (HTR), concretamente un lector basado en Vision Transformer con decodificacion CTC entrenado sobre el conjunto de datos Pinkas. Lo publica el usuario `cyttic` en Hugging Face y corresponde al run `ft_f0k3p_P3_old_ps43_s44` del piloto experimental exp42/exp45.

Se trata de un fine-tuning sobre el checkpoint previo `cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43`, realizado con 108 lineas reales de Pinkas repartidas en 3 paginas de adaptacion y semilla 44, con aumento de datos activado (rotacion, fold 0). El modelo tiene 88.496.664 parametros y un repositorio de 0,4 GB en formato safetensors, lo que lo hace ejecutable en GPU de consumo.

Su relevancia es acotada pero concreta: documenta un experimento reproducible de adaptacion de un lector CTC a un dominio muy especifico (documentos manuscritos judios historicos del dataset Pinkas) con paginas de validacion explicitamente retenidas, y publica metricas de desarrollo (CER 0,1903 y WER 0,6143) junto con predicciones y log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con cabecera CTC (lector de lineas manuscritas) |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el dataset fuente es manuscrito historico en hebreo segun la literatura del dataset Pinkas, pero el modelo no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector de lineas basado en Vision Transformer con decodificacion CTC, segun indica la model card ("vit CTC reader"). No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, resolucion de entrada, tamano de vocabulario ni el esquema exacto de la cabecera CTC.

El entrenamiento consiste en un fine-tuning desde `cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43` con semilla 44 sobre 108 lineas reales de Pinkas correspondientes a 3 paginas de adaptacion. Se aplico aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con rotacion (A1, fold 0). Las paginas retenidas para evaluacion son pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo empleado para las metricas consta de 3 paginas y 108 lineas, con contraste estirado y decodificacion voraz (greedy). No se documenta uso de RLHF, DPO ni otras tecnicas de alineacion, ni el numero de tokens o pasos de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de documentos historicos (transcripcion linea a linea mediante CTC).
- Lectura de documentos del corpus Pinkas (manuscritos judios historicos) en el dominio de adaptacion.
- Evaluacion reproducible: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento para auditar el comportamiento en las paginas de desarrollo.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo thinking, audio ni capacidades multilingues declaradas.

## Casos de uso

- Digitalizacion de manuscritos historicos del corpus Pinkas: el modelo transcribe lineas individuales de paginas escaneadas, lo que permite construir indices buscables sobre archivos historicos digitalizados.
- Investigacion en HTR (handwritten text recognition): sirve como punto de partida reproducible (semilla y paginas de validacion fijadas) para comparar estrategias de adaptacion con pocas paginas y aumento de datos.
- Pipeline de transcripcion asistida con revision humana: dado el CER de 0,1903 en desarrollo, el modelo puede generar transcripciones preliminares que un paleografo corrige, reduciendo el tiempo de tecleado manual.
- Extraccion de lineas para entrenamiento posterior: las predicciones y el checkpoint permiten generar pseudoetiquetas sobre paginas no anotadas del corpus y filtrarlas por confianza CTC.
- Analisis de legibilidad y calidad de escaneo: comparando el CER obtenido con distintas condiciones de preprocesado (por ejemplo, contraste estirado, que es el usado en la evaluacion) se puede calibrar el pipeline de digitalizacion.
- Benchmark interno de experimentos: el repositorio funciona como referencia base (baseline) frente a otros runs de la misma serie exp42/exp45 para medir el efecto del numero de paginas de adaptacion, la semilla y el aumento de datos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1903 | Conjunto de desarrollo: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0,6143 | Mismas condiciones que el CER |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a esta tarea) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,5 millones de parametros, los pesos en fp32 ocupan aproximadamente 0,35 GB y en fp16/bf16 unos 0,18 GB; el pico de memoria dependera de la resolucion de entrada de las lineas, no documentada, y sera del orden de 0,5 a 2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: el repositorio solo publica safetensors, por lo que la inferencia requiere cargar el checkpoint con la libreria del autor (no especificada en la informacion disponible); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que en cualquier caso no son el formato natural para un lector CTC de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43-seed44 | 88,5 M | no disponible | CER 0,1903 / WER 0,6143 en 3 paginas de desarrollo | MIT | Hugging Face (0 descargas, 0 likes) |
| cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base del fine-tuning) |
| Otros lectores HTR tipo Kraken, Calamari o TrOCR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de terceros en la informacion proporcionada; cualquier comparacion con modelos genericos de HTR requeriria ejecutar evaluaciones sobre el mismo conjunto de desarrollo, que no se ha hecho aqui.

## Limitaciones y advertencias

- Riesgo de alucinacion: en un modelo CTC no hay generacion autoregresiva, pero si errores de sustitucion, omision e insercion; el CER de 0,1903 y el WER de 0,6143 en desarrollo indican que alrededor de una quinta parte de los caracteres y mas de la mitad de las palabras se transcriben incorrectamente en ese conjunto, por lo que no es apto para transcripcion sin revision humana.
- Sesgo de dominio: entrenado con 108 lineas de 3 paginas de un unico corpus y con paginas retenidas especificas; la generalizacion fuera de Pinkas o a estilos de escritura y soportes distintos no esta evaluada.
- Limitacion de contexto e idioma: el modelo esta pensado para lineas individuales, no para paginas completas ni para texto largo; no declara idiomas soportados.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y modificaciones, con atribucion; los datos fuente (Pinkas Dataset, Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) se distribuyen bajo CC-BY-4.0, cuya atribucion debe respetarse si se redistribuyen derivados.
- Caveats para produccion: no se documenta el codigo de inferencia, el preprocesado exacto ni la resolucion de entrada; las descargas y likes son 0, lo que sugiere un artefacto de investigacion sin soporte comunitario.
- Al ser un experimento con semilla y paginas de validacion fijadas, las metricas publicadas no deben extrapolarse a otros conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la informacion proporcionada.
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.

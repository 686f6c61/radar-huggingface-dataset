# cyttic/exp42-crnn-p0augft-aug-k1p

## Resumen

`cyttic/exp42-crnn-p0augft-aug-k1p` es un modelo de reconocimiento optico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, desarrollado por el usuario `cyttic` como parte de una serie experimental denominada exp42. El modelo se ha afinado (fine-tune) a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y esta especializado en la lectura de lineas de texto manuscrito del dataset Pinkas.

El modelo resuelve el problema de transcripcion automatica de lineas manuscritas en imagenes, un caso de uso tipico en digitalizacion de archivos historicos y documentos manuscritos. Su relevancia es limitada y experimental: se trata de un checkpoint de investigacion con 5.329.926 parametros, entrenado con solo 12 lineas reales de Pinkas en 1 pagina de adaptacion, y con un rendimiento en dev de CER 0,3914 y WER 0,9234, lo que indica una precision baja y un uso adecuado unicamente para experimentacion.

No se dispone de informacion sobre arquitectura interna detallada, contexto (no aplica a un modelo OCR), idiomas o formatos de cuantizacion mas alla de los pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificacion CTC, orientada a la transcripcion de secuencias de texto a partir de imagenes de lineas manuscritas. La model card no detalla el numero de capas convolucionales, el tipo de capa recurrente (LSTM/GRU) ni las dimensiones internas, por lo que esos datos deben considerarse no disponibles.

El entrenamiento parte de un fine-tune del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 42, usando 12 lineas reales de Pinkas correspondientes a 1 pagina de adaptacion. Se aplico aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`. Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se indica el uso de RLHF, DPO ni tecnicas de alineacion, ni el numero total de tokens o ejemplos de entrenamiento mas alla de las 12 lineas mencionadas.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR a nivel de linea).
- Decodificacion greedy con CTC para generar la secuencia de caracteres.
- Especializacion en el dominio del dataset Pinkas (documentos manuscritos historicos).
- Aumento de datos aplicado durante el entrenamiento para mejorar la robustez.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo de pensamiento.
- Soporte multilingue: no disponible.

## Casos de uso

- Digitalizacion experimental de lineas manuscritas del dataset Pinkas: el modelo puede transcribir lineas individuales de imagenes contrastadas del corpus Pinkas, aunque su CER de 0,3914 limita su uso a prototipos de investigacion.
- Linea base en experimentos de OCR historico: sirve como referencia para comparar tecnicas de aumento de datos o fine-tuning en el dominio Pinkas dentro de la serie exp42.
- Investigacion sobre adaptacion con pocos datos: al haberse afinado con solo 12 lineas, es un caso de estudio de fine-tuning de bajo regimen en OCR.
- Pruebas de pipelines de preprocesado (contraste, normalizacion): el modelo permite evaluar como afecta el preprocesado de imagen a la tasa de error de caracteres.
- Evaluacion de decodificacion CTC greedy: util para comparar estrategias de decodificacion (greedy frente a beam search) en tareas de reconocimiento de secuencias.
- Reproduccion de experimentos: dado que se publican `results.json`, `dev_predictions.tsv` y el log de entrenamiento, el modelo permite reproducir y auditar los resultados del run `crnn_k1p_p0augft_aug_s42`.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son los del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,3914 |
| WER (dev) | 0,9234 |
| Paginas de dev | 3 |
| Lineas de dev | 108 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros, el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente; tambien es viable en CPU para inferencia por lineas.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo CRNN/CTC en safetensors, requeriria un entorno de inferencia propio (por ejemplo, PyTorch) para cargar los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El modelo pertenece a una serie experimental privada del autor (`cyttic/exp42-*`) sin referencias publicas de comparacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p0augft-aug-k1p | 5.329.926 | no disponible | CER 0,3914 / WER 0,9234 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0,3914 y WER de 0,9234 en dev, lo que implica que aproximadamente 4 de cada 10 caracteres y 9 de cada 10 palabras pueden ser erroneos; no es apto para produccion.
- Entrenamiento muy limitado: solo 12 lineas reales de adaptacion, lo que reduce la generalizacion a otras paginas, estilos de escritura o dominios.
- Sesgos conocidos: no disponibles, aunque la especializacion en el dataset Pinkas implica un sesgo claro hacia ese corpus y sus condiciones de imagen.
- Riesgo de alucinacion: en OCR/CTC no aplica el concepto clasico de alucinacion, pero si la generacion de secuencias plausibles incorrectas; el riesgo de errores de transcripcion es alto.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el modelo esta orientado a texto manuscrito del corpus Pinkas.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohibe el uso comercial y exige atribucion y compartir bajo la misma licencia las obras derivadas; esto limita su uso en productos comerciales.
- Caveats para produccion: modelo experimental sin pipeline definido, sin cuantizaciones publicadas y sin integraciones de despliegue estandar; requiere validacion adicional antes de cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k1p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible como URL directa en la informacion proporcionada
- Paper del Pinkas Dataset: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible

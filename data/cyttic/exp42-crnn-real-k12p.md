# cyttic/exp42-crnn-real-k12p

## Resumen

exp42-crnn-real-k12p es un modelo de reconocimiento optico de caracteres (OCR) para texto manuscrito hebreo, entrenado sobre el conjunto de datos Pinkas. Lo desarrolla el autor identificado como cyttic como parte de un experimento denominado "Pinkas pilot (exp42)", con la ejecucion concreta `crnn_real_k12_s42`. Se trata de una red neuronal convolucional recurrente (CRNN) con funcion de perdida CTC, entrenada desde cero (finetune from scratch) con semilla 42 sobre 326 lineas reales del dataset Pinkas.

El modelo resuelve la transcripcion de lineas manuscritas en escritura hebrea, un dominio con escasez de datos anotados y alta variabilidad caligrafica. Su relevancia es acotada: es un experimento piloto de investigacion, no un modelo de produccion, y sus metricas de validacion (CER 0.2044, WER 0.5967 sobre 108 lineas de 3 paginas) reflejan un rendimiento modesto propio de un entrenamiento con pocos datos.

Con 5.329.926 parametros, el modelo es muy pequeno y no es un transformer generativo ni un modelo de lenguaje: es un reconocedor de lineas de imagen a texto. No dispone de ventana de contexto conversacional, tool calling ni capacidades multilingues declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (por el dataset, orientado a hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, un esquema clasico para reconocimiento de texto en imagenes: capas convolucionales extraen caracteristicas de la imagen de la linea, una capa recurrente modela la secuencia y la salida CTC permite alinear imagen y transcripcion sin segmentacion explicita a nivel de caracter. El modelo se entrena desde cero, sin inicializacion desde un checkpoint previo, con semilla 42.

Los datos de entrenamiento son 326 lineas reales del dataset Pinkas, procedentes de 12 paginas adaptadas. El conjunto de validacion consta de 3 paginas (108 lineas) con contraste estirado y decodificacion greedy. No se documentan en la informacion disponible el numero de tokens, la composicion detallada del dataset ni el uso de RLHF o DPO, algo que no aplica a este tipo de modelo.

## Capacidades

- Reconocimiento de lineas de texto manuscrito hebreo a partir de imagenes, mediante decodificacion CTC.
- Transcripcion linea a linea con salida de secuencia de caracteres.
- Entrenado especificamente sobre el dataset Pinkas, por lo que su dominio es el de manuscritos de ese corpus.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Investigacion en OCR de manuscritos hebreos: sirve como linea base reproducible (semilla 42, datos y predicciones de validacion publicadas) para comparar futuras arquitecturas sobre el mismo split de Pinkas.
- Digitalizacion experimental de documentos historicos: permite probar la transcripcion automatica de lineas manuscritas en corpus con caligrafia similar a la de Pinkas, aceptando una tasa de error elevada.
- Reproduccion de experimentos academicos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, facilita la verificacion de resultados por terceros.
- Prototipado de pipelines de OCR: puede integrarse como componente de reconocimiento en un sistema que segmente lineas y las pase al modelo, para validar el flujo antes de invertir en modelos mayores.
- Estudio de tecnicas de aumento de datos: con solo 326 lineas de entrenamiento, es un caso util para medir el impacto de preprocesado (por ejemplo, estiramiento de contraste) en el CER.
- Docencia sobre arquitecturas CRNN-CTC: su tamano reducido (5,3 millones de parametros) y su licencia MIT lo hacen apto para ejercicios practicos de reconocimiento de secuencias.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0.2044 | Dev, 3 paginas, 108 lineas, contraste estirado |
| WER (greedy) | 0.5967 | Dev, 3 paginas, 108 lineas, contraste estirado |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,3 millones de parametros en precision completa el peso ronda los 21 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (RTX 3060 o superior, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de memoria.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere cargar los pesos con PyTorch u otra libreria compatible; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de OCR de manuscritos hebreos ni resultados que permitan una comparacion directa con alternativas.

## Limitaciones y advertencias

- Rendimiento limitado: un CER de 0.2044 y un WER de 0.5967 sobre validacion indican que aproximadamente una de cada cinco letras y mas de la mitad de las palabras se transcriben incorrectamente.
- Entrenamiento con muy pocos datos: solo 326 lineas reales, lo que limita la generalizacion a caligrafias, autores o condiciones de escaneo distintas de las de Pinkas.
- Dominio restringido: el modelo esta especializado en lineas manuscritas del dataset Pinkas y no debe esperarse un comportamiento correcto fuera de ese corpus.
- Riesgo de alucinacion en la transcripcion: la decodificacion CTC puede producir caracteres o secuencias plausibles pero incorrectas, especialmente en lineas con ruido o caligrafia atipica.
- Sesgos: no documentados en la informacion disponible; al derivarse de un unico corpus, puede heredar los sesgos de estilo y seleccion de ese dataset.
- Licencia MIT: permite uso comercial y modificacion, pero el dataset de origen (Pinkas, Zenodo 2019) se distribuye bajo CC-BY-4.0, por lo que conviene revisar las obligaciones de atribucion si se redistribuyen datos derivados.
- No apto para produccion sin validacion adicional: es un experimento piloto con cero descargas y sin pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k12p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la informacion proporcionada.

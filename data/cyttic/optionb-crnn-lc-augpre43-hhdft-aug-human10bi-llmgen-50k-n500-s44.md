# cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n500-s44

## Resumen
`optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n500-s44` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`. Implementa un lector de lineas CRNN con salida CTC: cinco bloques convolucionales seguidos de una BiLSTM de tres capas al estilo PyLaia. No es un modelo generativo de lenguaje generalista, sino un reconocedor de lineas de escritura manuscrita entrenado sobre parte del corpus histórico HHD (Hispanic Handwritten Dataset).

El modelo forma parte de un experimento de curva de aprendizaje (`lc_wgsaug43_n500_s44`, semilla 44) en el que se entrena sobre solo 500 lineas de 29 escribientes, con subconjuntos anidados de escritores, y se evalua sobre un conjunto fijo de desarrolladores del 20% y un test de 955 lineas. Sobre el test obtiene CER 0.1029 y WER 0.4292 (decodificacion greedy con entrada con contraste estirado), lo que resulta relevante para investigar cuanta calidad de transcripcion se alcanza con presupuestos de anotacion muy reducidos en escritura historica.

El checkpoint se inicializa a partir de `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` y aplica aumento de datos en tiempo de entrenamiento. Es un artefacto de investigacion, no un servicio listo para produccion. El repositorio declarado en el Hub ocupa 0,0 GB y no presenta descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con salida CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo recurrente sobre secuencia de imagenes; longitud efectiva ligada a la imagen de linea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre HHD, corpus de escritura historica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es una red convolucional recurrente (CRNN) para reconocimiento de lineas de texto, en la linea del esquema PyLaia: cinco bloques convolucionales que extraen caracteristicas de la imagen de linea, seguidos de una BiLSTM de tres capas que modela la secuencia y una cabeza CTC para alinear la salida con el texto objetivo sin segmentacion previa. El checkpoint hereda pesos de `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43`.

El entrenamiento se enmarca en el split `cyttic/hhd-optionb-split`, con subconjuntos anidados de escritores (29 escritores, `SUBSET_SEED 42`) y 500 lineas de entrenamiento de una curva de aprendizaje. Se activo aumento de datos en entrenamiento (`exp42_pinkas/pinkas_augment.py`) y el mejor epoch fue el 45 sobre los escritores de desarrollo fijos (20% del split), sin fase 2. La evaluacion de test se hizo sobre 955 lineas con decodificacion greedy y entrada con contraste estirado.

## Capacidades
- Reconocimiento optico de escritura manuscrita (HTR) a nivel de linea mediante transcripcion secuencial con CTC.
- Salida de transcripcion alineada con imagenes de linea, sin necesidad de segmentar palabras o caracteres individuales.
- Entrenamiento y evaluacion sobre corpus historico (HHD), con subconjuntos de escritores controlados, lo que permite estudiar generalizacion entre escribientes.
- Pipeline reproducible de evaluacion: se incluyen `results.json`, `test_predictions.tsv` y registros de entrenamiento.
- No dispone de tool calling, agentes, vision general, audio ni modo de razonamiento: no es un LLM.
- Capacidades multilingues: no disponibles; el rendimiento esta declarado solo sobre HHD.

## Casos de uso
- Experimentos de curva de aprendizaje en HTR: sirve como punto de referencia para evaluar cuanta CER/WER se logra con solo 500 lineas anotadas, replicando el setup con `SUBSET_SEED 42`.
- Transcripcion asistida de documentos historicos: transcribe lineas de manuscrito con CER 0.1029 para prellenar transcripciones que despues revisa un paleografo.
- Comparativa de checkpoints preentrenados: permite contrastar el efecto del preentrenamiento (`exp42`) frente a entrenamiento desde cero sobre el mismo split.
- Estudio de aumento de datos: al entrenarse con la pipeline `pinkas_augment.py`, sirve para aislar la contribucion del aumento frente a variantes sin augmentation.
- Extraccion de metadatos para catalogacion de archivo: las lineas reconocidas pueden alimentar indices de busqueda de registros historicos, compensando la CER con correccion humana.
- Validacion de splits por escribiente: el diseno de subconjuntos anidados permite evaluar robustez frente a escritores no vistos con un protocolo reproducible.
- Base para ajuste fino a otros corpus: los pesos safetensors pueden reentrenarse o adaptarse a nuevas colecciones con presupuesto de anotacion reducido.

## Benchmarks y rendimiento
| Conjunto | Metricas | Valor |
|---|---|---|
| Test (955 lineas, greedy, entrada con contraste estirado) | CER | 0.1029 |
| Test (955 lineas, greedy, entrada con contraste estirado) | WER | 0.4292 |
| Dev (20% de escritores, mejor epoch 45) | no disponible en la informacion proporcionada | no disponible |

No se han publicado resultados frente a otros modelos comparables en la informacion disponible.

## Requisitos de hardware
- Con 5,3 millones de parametros, la huella de pesos en fp32 ronda los 21 MB; en fp16 unos 11 MB. La VRAM real la dominan las activaciones de la BiLSTM y del mapa convolucional de la imagen de linea, no los pesos.
- Cabe con holgura en cualquier GPU de consumo: RTX 3060, RTX 4060 o superiores; no requiere A100 ni H100.
- Tambien es viable en CPU para transcripcion por lotes; los tiempos por linea dependen del tamano de entrada y no se publican en la informacion disponible.
- Despliegue: al ser PyTorch/safetensors, no se declara soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a una CRNN). El checkpoint se ejecuta cargando los pesos en un entorno PyTorch con la arquitectura PyLaia correspondiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible. No se han facilitado modelos comparables de la misma categoria y tamano; los datos del Hub solo describen este checkpoint.

## Limitaciones y advertencias
- Es un modelo de investigacion con checkpoint de semilla especifica (seed 44) y curva de aprendizaje reducida (500 lineas, 29 escritores); su generalizacion a otros corpus y dominios no esta documentada.
- WER de 0.4292 sobre test: la tasa de error por palabra es alta, por lo que las salidas requieren revision humana en usos documentales.
- Los resultados se midieron con decodificacion greedy y entrada con contraste estirado; otras condiciones de inferencia pueden variar las cifras.
- Sesgos: no hay analisis de sesgos por escribiente, idioma o periodo; el entrenamiento esta limitado a escritura historica de HHD.
- Idiomas soportados no declarados; no hay garantia de funcionamiento fuera de los datos de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero el repositorio no incluye garantias ni soporte.
- No dispone de cuantizaciones publicadas, configuracion de inferencia detallada ni pipeline de Hugging Face (`pipeline: no disponible`), lo que complica su integracion directa en entornos estandar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n500-s44
- Split del corpus: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.

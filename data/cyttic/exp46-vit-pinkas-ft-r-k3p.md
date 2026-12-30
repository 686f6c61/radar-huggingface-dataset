# cyttic/exp46-vit-pinkas-ft-r-k3p

## Resumen

exp46-vit-pinkas-ft-r-k3p es un modelo de reconocimiento optico de caracteres manuscritos (HTR, por sus siglas en ingles *handwritten text recognition*) basado en una arquitectura Vision Transformer con decodificacion CTC, desarrollado por cyttic. El modelo se ha afinado desde cero sobre 83 lineas reales procedentes de tres paginas del corpus Pinkas, un conjunto de datos de manuscritos historicos hebreos. Forma parte de una serie de experimentos del autor (exp42, exp46) orientados a evaluar el comportamiento de lectores ViT+CTC en dominios de escritura historica.

El modelo se presenta como un piloto de investigacion mas que como un producto final: apenas cuenta con 83 lineas de entrenamiento real, lo que se refleja en unas metricas de desarrollo muy altas (CER 0.3563 y WER 0.8737 sobre tres paginas de desarrollo). Su interes es metodologico: documenta el proceso de finetuning desde cero, el uso de aumentos de datos y la evaluacion con decodificacion voraz (*greedy decoding*), sirviendo como punto de partida para estudios de reproduccion o de escalado sobre el Corpus Pinkas.

Con 88.496.664 parametros de pesos completos, un tamano de repositorio de 0,4 GB y licencia MIT, el modelo se publica en formato safetensors junto con artefactos de evaluacion (results.json, dev_predictions.tsv y registro de entrenamiento). No se proporcionan datos sobre pipeline, idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificacion CTC |
| Parametros totales | 88.496.664 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es Pinkas historical Hebrew, pero la model card no declara el idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un codificador Vision Transformer con una cabeza CTC para la lectura de lineas manuscritas, de acuerdo con la descripcion de la model card ("vit CTC reader"). El entrenamiento se ha realizado mediante finetuning desde cero (*finetune from scratch*) con semilla 42, sobre 83 lineas reales extraidas de tres paginas del corpus Pinkas. No se especifica el numero de tokens, el tamano de la ventana de imagen, la profundidad del ViT ni detalles del optimizador o del scheduler.

La principal innovacion documentada es la activacion de aumentos de datos en tiempo de entrenamiento (*train-time augmentation*), mediante el script exp42_pinkas/pinkas_augment.py. La evaluacion se realizo sobre tres paginas de desarrollo con 108 lineas, aplicando contraste estirado (*contrast-stretched*) y decodificacion voraz, obteniendo CER 0,3563 y WER 0,8737. No se mencionan fases de RLHF, DPO ni entrenamiento preferencial.

## Capacidades

- Reconocimiento de lineas de texto manuscrito mediante decodificacion CTC sobre imagenes de linea.
- Lectura de escritura historica del dominio Pinkas (manuscritos hebreos), aunque el modelo solo ha sido entrenado con 83 lineas reales.
- Entrenamiento con aumentos de datos orientados a variabilidad visual de manuscritos.
- Decodificacion voraz (*greedy decoding*) como esquema de inferencia evaluado.
- No dispone de capacidades documentadas de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, function calling, agentes, multi-step reasoning ni multilingue.

## Casos de uso

- Evaluacion academica de HTR en manuscritos historicos: sirve como referencia reproducible para medir el impacto de los aumentos de datos y del finetuning desde cero sobre un corpus pequeno como Pinkas.
- Linea base en estudios de escalado de datos: al estar entrenado con solo 83 lineas, es util para comparar curvas CER/WER frente a modelos entrenados con cientos o miles de lineas del mismo dominio.
- Reproduccion de experimentos: el repositorio incluye results.json, dev_predictions.tsv y el registro de entrenamiento, lo que permite validar la reproducibilidad de los resultados reproducidos en la model card.
- Ajuste fino posterior sobre un corpus mayor: el checkpoint puede utilizarse como inicializacion para finetuning sobre conjuntos mas amplios de manuscritos hebreos o de escritura historica europea.
- Investigacion sobre aumentos de datos en imagen documental: el script de aumentos y el checkpoint permiten aislar el efecto de las transformaciones aplicadas a las lineas de entrenamiento.
- Docencia y demostracion tecnica del esquema ViT+CTC: por su tamano reducido (0,4 GB y 88,5 M de parametros) y su licencia MIT, es facil de desplegar en entornos de laboratorio o aula para ilustrar HTR con decodificacion CTC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los unicos datos de rendimiento documentados son los del conjunto de desarrollo del propio autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,3563 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0,8737 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No hay comparativas publicadas con modelos equivalentes (por ejemplo, TrOCR, Kraken o modelos HTR sobre Pinkas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 88,5 millones de parametros el peso en fp32 seria de aproximadamente 0,35 GB, y en fp16 de aproximadamente 0,18 GB. La VRAM efectiva dependera del tamano de las lineas de imagen procesadas por el ViT.
- GPU recomendadas: no especificadas; cualquier GPU moderna con 8 GB de VRAM o superior (por ejemplo, RTX 3060, RTX 4090, A100, H100) deberia ser suficiente por el tamano del modelo, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: previsiblemente si (targets como RTX 3060 o superiores), si bien no hay confirmacion en la model card.
- Opciones de despliegue: no disponible. El repositorio solo incluye safetensors, results.json, dev_predictions.tsv y el registro de entrenamiento, sin configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp46-vit-pinkas-ft-r-k3p | 88,5 M | no aplica (imagen) | CER 0,3563 / WER 0,8737 en dev propio | MIT | Hugging Face |
| Alternativas HTR (TrOCR, Kraken) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otros experimentos del autor (exp42, series exp) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos de otros modelos de la misma categoria que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Entrenamiento con solo 83 lineas reales de tres paginas, lo que provoca un sobreajuste esperado y unas metricas de desarrollo muy altas (CER 0,3563, WER 0,8737).
- La ventana de evaluacion (108 lineas, tres paginas) es demasiado pequena y homogenea para extrapolar el rendimiento a manuscritos fuera del dominio Pinkas.
- No se declara el idioma soportado ni el alfabeto, aunque el dominio aparente es hebreo historico; el uso en otros alfabetos o epocas no esta respaldado.
- No se documenta el preprocesamiento de imagen (estimacion de contraste, redimensionado, umbralizacion), lo que dificulta reproducir la inferencia fuera del pipeline del autor.
- No hay benchmarks estandar (por ejemplo, MMLU, HumanEval, GSM8K o conjuntos de HTR publicos) que permitan comparar con modelos alternativos.
- No hay informacion sobre sesgos, latencia, throughput ni configuraciones de cuantizacion.
- La licencia MIT permite uso comercial, pero el uso del corpus Pinkas subyacente esta sujeto a CC-BY-4.0 (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).
- El modelo es un piloto de investigacion; no se recomienda su uso en produccion sin un finetuning y evaluacion adicionales sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-r-k3p
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- Repositorio del autor con el script de aumentos: exp42_pinkas/pinkas_augment.py, referenciado en la model card pero sin URL en la informacion proporcionada.
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.

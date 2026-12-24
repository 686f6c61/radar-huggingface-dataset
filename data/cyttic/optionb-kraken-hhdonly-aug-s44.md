# cyttic/optionb-kraken-hhdonly-aug-s44

## Resumen

`optionb-kraken-hhdonly-aug-s44` es un modelo de reconocimiento de lineas de texto manuscrito (HTR, *Handwritten Text Recognition*) entrenado con Kraken 7.3 mediante el comando `ketos train` y la red VGSL por defecto. Lo publica el usuario `cyttic` y forma parte de una serie de experimentos reproducibles sobre el conjunto de datos HHD, en concreto sobre su particion "Option-B" (`cyttic/hhd-optionb-split`).

El modelo se entrena desde cero sobre 3.872 lineas de entrenamiento y aplica *early stopping* sobre 949 lineas de validacion (20 % de los escribanos del conjunto de entrenamiento, semilla 42), con evaluacion final unica sobre 955 lineas de test disjuntas por escribano y parrafo. Se activa el aumento de datos (`--augment`) y la ejecucion se etiqueta como `kraken_aug_s44` con semilla 44.

Su relevancia es acotada y operativa: sirve como linea base (`baseline`) para el item de revision #12 de un estudio comparativo sobre el split HHD Option-B. No es un modelo fundacional ni de proposito general: es un reconocedor de lineas especializado, sin ficha de pipeline declarada y con un repositorio que no contiene pesos publicados (tamano del repo 0,0 GB en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken 7.3 (reconocedor de lineas de Kraken `ketos train`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | no disponible (no se han publicado pesos en el repositorio; tamano 0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la red VGSL por defecto que genera `ketos train` de Kraken 7.3, una arquitectura de redes neuronales convolucionales y recurrentes orientada al reconocimiento de lineas de manuscrito con decodificacion CTC, propia del ecosistema Kraken/Ketos. No se dispone del detalle de capas, canales ni dimensiones del modelo porque la model card no lo explicita.

El entrenamiento se realiza desde cero (no hay *fine-tuning* indicado) sobre el split Option-B de HHD: 3.872 lineas de entrenamiento, 949 lineas de validacion para *early stopping* (20 % de los escribanos del conjunto de entrenamiento, semilla 42) y 955 lineas de test disjuntas en cuanto a escribano y parrafo. Se utiliza `batch_size` 16 y aumento de datos (`--augment`). La ejecucion se identifica como `kraken_aug_s44` con semilla 44. No se indica el uso de RLHF, DPO ni tecnicas adicionales de alineacion, lo cual es coherente con un modelo supervisado de reconocimiento de caracteres.

## Capacidades

- Reconocimiento de lineas de texto manuscrito a texto plano (HTR) en formato de salida de Kraken.
- Transcripcion de lineas aisladas segmentadas previamente; no gestiona la deteccion o segmentacion de lineas por si mismo.
- Evaluacion mediante CER y WER sobre texto crudo (sin normalizacion) con la libreria `jiwer`.
- Uso como linea base reproducible para comparaciones controladas sobre el split HHD Option-B.
- No se documentan capacidades de *tool calling*, agentes, razonamiento multi-paso, vision mas alla del texto manuscrito ni modo de razonamiento.
- No se documentan capacidades multilingues ni idiomas soportados.

## Casos de uso

- Linea base de investigacion en HTR: sirve para fijar un punto de referencia reproducible (CER 0,0748 y WER 0,3174 en test) frente al que medir mejoras de arquitectura, aumentos de datos o preprocesado en el item de revision #12.
- Evaluacion de pipelines Kraken: permite ejecutar de extremo a extremo `ketos`/Kraken 7.3 con una configuracion concreta (`batch_size` 16, `--augment`, semilla 44) para validar el flujo de entrenamiento antes de escalar a corpus mayores.
- Reproducibilidad experimental: al fijar semilla, particion de escribanos y parrafo, y metrica de evaluacion, el modelo facilita la verificacion de resultados por terceros.
- Estudio de tecnicas de aumento de datos: el sufijo `aug` identifica una ejecucion con aumento, lo que permite compararla con variantes sin aumento del mismo autor.
- Analisis de generalizacion entre escribanos: la separacion estricta de escribanos y parrafos entre train, dev y test permite medir la degradacion del reconocedor ante escritores no vistos.
- Deteccion de errores de transcripcion: la combinacion de CER y WER (jiwer, texto crudo) permite caracterizar el tipo de fallo predominante (sustituciones de caracteres frente a palabras completas) en el corpus HHD.

## Benchmarks y rendimiento

Unicos resultados publicados en la model card (evaluacion unica sobre 955 lineas de test, metricas `jiwer` sobre texto crudo):

| Metrica | Valor |
|---|---|
| CER (test) | 0,0748 |
| WER (test) | 0,3174 |
| Lineas de entrenamiento | 3.872 |
| Lineas de validacion | 949 |
| Lineas de test | 955 |
| Batch size | 16 |
| Semilla de entrenamiento | 44 |
| Semilla de particion | 42 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no contiene pesos (0,0 GB) y la model card no incluye datos de memoria.
- GPU recomendadas: no disponible. El entrenamiento indicado (`batch_size` 16, red VGSL estandar de Kraken) es viable en GPU de gama media, pero no se especifica hardware real de ejecucion.
- Cabe en GPU de consumo: no se puede confirmar sin conocer los pesos; los reconocedores de linea de Kraken suelen ser ligeros, pero este dato no esta verificado.
- Opciones de despliegue: Kraken 7.3 (`ketos`) para entrenamiento e inferencia; no se documentan conversiones a GGUF, vLLM, TGI, llama.cpp ni Ollama, que por otra parte no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la model card no referencia modelos comparables, no se han publicado benchmarks frente a alternativas y el repositorio carece de pesos que permitan ejecucion comparativa.

## Limitaciones y advertencias

- Repositorio sin pesos: el tamano del repo es 0,0 GB y no hay formato de pesos declarado, por lo que el modelo no es directamente descargable ni desplegable a partir de esta referencia.
- Licencia `cc-by-nc-sa-4.0`: prohibido el uso comercial y obligatoria la comparticion bajo la misma licencia de las obras derivadas; ademas exige atribucion.
- Documentacion minima: sin parametros, sin idiomas declarados, sin pipeline definido y sin requisitos de hardware.
- Alcance restringido a reconocimiento de lineas de manuscrito: no es un modelo generativo, no soporta prompts, tool calling ni agentes.
- Metrica sobre texto crudo (sin normalizacion): el WER de 0,3174 no es directamente comparable con resultados publicados que aplican normalizacion o correccion ortografica.
- Riesgo de sobreajuste al dominio HHD y a la particion Option-B concreta; la generalizacion a otros corpus manuscritos no esta evaluada.
- Sesgos: no se documentan sesgos, pero el corpus se limita a los escribanos y parrafos de HHD Option-B, sin informacion sobre su composicion demografica o linguistica.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-aug-s44
- Particion de datos referenciada: `cyttic/hhd-optionb-split` (no se ha podido verificar una URL directa en la informacion proporcionada)

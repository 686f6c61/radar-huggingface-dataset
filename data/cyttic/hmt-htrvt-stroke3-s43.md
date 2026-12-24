# cyttic/hmt-htrvt-stroke3-s43

## Resumen

`cyttic/hmt-htrvt-stroke3-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) entrenado con cabecera CTC sobre el modelo `htrvt`, como parte de un estudio de aumento de datos (*data augmentation*) denominado `stroke3` con semilla 43. Lo publica el autor `cyttic` dentro del proyecto `htr-metrics-transfer`, y su proposito es medir la transferencia de metricas bajo distintas estrategias de aumento de datos aplicadas a un corpus manuscrito en hebreo.

El modelo trabaja exclusivamente con texto en hebreo (`he`), tiene 13.821.574 parametros y un repositorio de 0,1 GB, lo que indica pesos en formato `safetensors` de tamano reducido y adecuados para entrenamiento y evaluacion en una unica GPU consumer. Se entreno sobre la particion de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, y se evaluo sobre el conjunto de test HHD Option-B con decodificacion voraz (*greedy*) y sin modelo de lenguaje.

Es relevante ahora por dos motivos: primero, porque el dominio HTR en escrituras no latinas, como el hebreo, cuenta con muy pocos modelos abiertos documentados; y segundo, porque la ficha publica una metrica reproducible (CER 0,0596 y WER 0,2721) con una configuracion de inferencia explicita, lo que facilita comparar estrategias de aumento de datos sin ambiguedad metodologica. Su publicacion data de noviembre de 2026 y la ultima actualizacion es de diciembre de 2026, con cero descargas y cero *likes*, por lo que debe considerarse un artefacto de investigacion experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con cabecera CTC para reconocimiento de texto manuscrito (backbone `htrvt`; arquitectura interna detallada no disponible) |
| Parametros totales | 13.821.574 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el contexto en HTR lo determina la imagen de entrada, no una ventana de tokens documentada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto manuscrito con funcion de perdida CTC (*Connectionist Temporal Classification*), lo que permite alinear secuencias de etiquetas con imagenes sin necesidad de segmentacion a nivel de caracter. El backbone es `htrvt` y la salida se decodifica de forma voraz (*greedy decoding*) sin modelo de lenguaje, segun la propia model card. Al tratarse de una variante especifica de un estudio de aumento de datos, no se documentan en la informacion disponible el numero de capas, el mecanismo de atencion ni el numero de tokens de entrenamiento.

El entrenamiento se realizo sobre la particion de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores (*writers*) reservados para desarrollo, con la augmentacion `stroke3` y la semilla 43. La evaluacion se hizo sobre el conjunto de test HHD Option-B con decodificacion voraz y sin modelo de lenguaje, y los resultados detallados se publican en un archivo `results.json`. Un criterio habitual en estudios de HTR es la separacion por escritor, que evita filtraciones de estilo entre particiones y da a las metricas un caracter de generalizacion mas estricto.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imagenes de linea o fragmento de texto.
- Decodificacion CTC voraz (*greedy decoding*), sin integracion de modelo de lenguaje en la evaluacion publicada.
- Alineacion implicita entre imagen y secuencia de caracteres sin segmentacion previa.
- Generacion de texto, razonamiento, codigo, matematicas, vision generativa, audio y *tool calling*: no disponibles en este modelo, orientado exclusivamente a transcripcion de manuscrito.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidad multilingue: limitada al hebreo (`he`) segun las etiquetas del repositorio y la model card.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: transcripcion automatica de lineas manuscritas escaneadas para construir corpus de texto consultables, aprovechando el entrenamiento especifico en escritura hebrea y la metrica CER publicada como referencia de calidad.
- Evaluacion de investigacion en HTR: el modelo sirve como punto de comparacion reproducible para medir el efecto de distintas augmentaciones (como `stroke3`) sobre CER y WER, dado que la configuracion de inferencia es explicita (voraz, sin LM).
- Linea base (*baseline*) de bajo coste: con 13,8 millones de parametros y un repositorio de 0,1 GB, puede ejecutarse en una unica GPU consumer para prototipar pipelines de transcripcion antes de invertir en modelos mayores.
- Generacion de datos etiquetados semi-automaticos: en un flujo de *active learning*, el modelo propone transcripciones que revisores humanos corrigen, reduciendo el esfuerzo de anotacion en el dominio hebreo.
- Control de calidad en procesos de microfilm o bibliotecas digitales: uso como primer pase de OCR/HTR para detectar paginas mal escaneadas a partir de tasas de confianza CTC anormalmente bajas.
- Investigacion sobre transferencia de metricas entre dominios: el proyecto `htr-metrics-transfer` sugiere su uso para estudiar si la mejora en CER medida en un conjunto se mantiene en otro, caso realista en estudios comparativos de HTR.
- Nota: dado que el modelo no ofrece *tool calling*, generacion libre ni soporte multilingue, estos casos se limitan a transcripcion de imagen a texto en hebreo y a evaluacion experimental.

## Benchmarks y rendimiento

Unica metrica publicada en la model card, evaluada sobre HHD Option-B test con decodificacion voraz y sin modelo de lenguaje:

| Metrica | Valor | Conjunto | Configuracion |
|---|---|---|---|
| CER | 0,0596 | HHD Option-B test | Greedy decoding, sin LM |
| WER | 0,2721 | HHD Option-B test | Greedy decoding, sin LM |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que ademas no son aplicables a un modelo HTR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 13,8 millones de parametros en `safetensors` (repositorio de 0,1 GB), la huella de pesos en precision de 16 bits ronda decenas de MB, pero no se documenta el pico de memoria durante la codificacion de imagenes.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna (por ejemplo de la familia RTX 3060 o superior) deberia ser suficiente para inferencia, pero es una estimacion, no un dato publicado.
- Cabe en GPU consumer: si, con alta probabilidad dado el tamano del modelo y del repositorio; no se especifica un minimo confirmado.
- Opciones de despliegue: no disponibles. Al ser un modelo HTR con cabecera CTC es probable que requiera el codigo de entrenamiento del proyecto (no incluido en esta informacion) mas que un *runtime* generico de LLM como vLLM o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. No obstante, dentro del mismo proyecto existen variantes hermanas del estudio `htr-metrics-transfer` (mismo backbone `htrvt` con otras augmentaciones y semillas), que serian las alternativas naturales de comparacion, si bien sus metricas especificas no estan disponibles en el material consultado.

| Modelo | Parametros | Contexto | CER (HHD Option-B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-htrvt-stroke3-s43` | 13.821.574 | No aplica (imagen) | 0,0596 | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes de `htr-metrics-transfer` | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatorio compartir las obras derivadas bajo la misma licencia, con atribucion. Cualquier aplicacion productiva lucrativa requiere permiso del autor.
- Uso limitado a hebreo: las etiquetas del repositorio y la model card describen un unico idioma, por lo que no hay garantia de funcionamiento en otros alfabetos o sistemas de escritura.
- Riesgo de alucinacion: como modelo CTC sin modelo de lenguaje, no "inventa" texto de forma generativa, pero puede producir sustituciones, omisiones e inserciones de caracteres; el WER de 0,2721 indica un margen de error apreciable a nivel de palabra.
- Configuracion de evaluacion restrictiva: las metricas publicadas se obtuvieron sin modelo de lenguaje; cualquier mejora con LM no esta documentada ni garantizada.
- Artefacto de investigacion: cero descargas y cero *likes* al momento de la ficha, sin pipeline declarado y sin documentacion adicional sobre datos de entrenamiento, lo que supone una baja madurez para produccion.
- No se especifican sesgos conocidos, ni requisitos de preprocesado de imagen, ni un intervalo de confianza para CER/WER.
- No debe asumirse compatibilidad con *runtimes* estandar de inferencia (vLLM, llama.cpp, Ollama) sin verificar el codigo del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-stroke3-s43
- Conjunto de datos de entrenamiento referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- No se han encontrado en la informacion de busqueda papers, blogs, repositorios de codigo ni demos adicionales.

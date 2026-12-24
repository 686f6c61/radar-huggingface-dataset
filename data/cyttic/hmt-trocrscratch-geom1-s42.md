# cyttic/hmt-trocrscratch-geom1-s42

## Resumen

`cyttic/hmt-trocrscratch-geom1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) en hebreo, desarrollado por `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo emplea una aproximación CTC sobre una arquitectura TrOCR entrenada desde cero (`trocrscratch`) y se corresponde con la configuración de aumento `geom1` y la semilla 42.

La ficha del Hub indica 22.421.004 parámetros totales (unos 22,4 millones), un repositorio de 0,1 GB en formato safetensors y un vocabulario/idioma limitado al hebreo. La decodificación es voraz (*greedy decoding*) y sin modelo de lenguaje auxiliar, lo que lo convierte en una pieza pequeña y rápida para pipelines de OCR/HTR, no como un modelo de propósito general.

Su relevancia es metodológica: documenta un punto concreto del estudio de transferencia de métricas entre aumentos geométricos, con resultados reproducibles reportados sobre el conjunto de test HHD Option-B (CER 0,1703 y WER 0,6718). No está pensado como modelo de producción generalista, sino como referencia experimental dentro de la familia `hmt-*`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR entrenado desde cero sobre CTC (según la model card) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 (`cc-by-nc-sa-4.0`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `trocrscratch`, nombre que indica un entrenamiento de TrOCR desde cero (sin inicializar los componentes encoder/decoder a partir de un checkpoint preentrenado de más escala). El objetivo de entrenamiento es CTC (*Connectionist Temporal Classification*), lo que se deduce de los tags `htr` y `ctc` de la ficha del Hub y del uso de decodificación greedy sin modelo de lenguaje.

Los datos de entrenamiento corresponden al split de train de `cyttic/hhd-optionb-split`, excluyendo a los escritores del conjunto de desarrollo (dev writers), una práctica habitual para evitar filtración por autor y evaluar generalización a escritores no vistos. El resto de detalles de la composición del dataset (número de tokens, tamaño de imágenes, resolución, posible RLHF/DPO) no está disponible en la información proporcionada.

La innovación destacable, dentro del contexto de este estudio, es el eje experimental: se compara la configuración de aumento geométrico `geom1` con una semilla fija (42) para medir el impacto en las métricas de HTR. Las métricas reportadas por el autor sobre el conjunto de test HHD Option-B son CER 0,1703 y WER 0,6718, con decodificación greedy y sin LM; los detalles completos están en el archivo `results.json` referenciado en la model card (no incluido en la información proporcionada).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes de líneas o palabras.
- Decodificación CTC voraz, sin corrección posterior con modelo de lenguaje.
- Salida de tokens/palabras con métrica de calidad documentada (CER y WER) en el split de test HHD Option-B.
- Un solo idioma (`he`), sin capacities multilingües declaradas.
- No hay soporte declarado de tool calling, function calling, agentes o razonamiento multi-paso: el modelo es un módulo de reconocimiento de imagen a texto.
- No se declaran capacidades de visión más allá del reconocimiento de texto manuscrito, ni audio, ni generación general de texto.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo recibe recortes de líneas de manuscrito y devuelve la transcripción. Es adecuado por su tamaño reducido (22,4 M parámetros), que permite ejecutarlo por miles de páginas en CPU o una sola GPU.
- Pipeline de OCR manuscrito con postprocesado propio: dado que el autor despliega greedy decoding sin LM, el modelo se usa como pieza base y se añade un modelo de lenguaje o diccionario hebreo externo para reducir el WER (0,6718) mediante corrección léxica.
- Investigación reproducible en HTR: es un punto concreto del estudio `hmt-*` que permite reproducir la comparativa entre aumentos geométricos con semilla 42 y medir el efecto de `geom1` sobre CER/WER.
- Anotación asistida en proyectos de caligrafía hebrea: transcripciones preliminares revisadas manualmente, donde un CER de ~0,17 sobre el conjunto de test sirve como punto de partida y el humano corrige los errores.
- Evaluación de modelos HTR en conjuntos con separación por escritor: el uso de un split que excluye a los escritores de dev sirve para medir generalización a autores no vistos y comparar frente a otros modelos `hmt-*`.
- Fine-tuning posterior sobre un dominio específico (por ejemplo, un archivo particular): al ser un checkpoint pequeño y con peso reducido, se reentrena fácilmente sobre una colección de líneas con transcripción manual.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (conjunto HHD Option-B, greedy decoding, sin LM):

| Metrica | Valor |
|---|---|
| CER | 0,1703 |
| WER | 0,6718 |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores. No hay comparación numérica con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada, pero con 22,4 M de parámetros en fp32 ocupa del orden de 90 MB, por debajo de 0,1 GB, según el tamaño del repositorio (0,1 GB).
- GPU recomendadas: no disponible por modelo; un modelo de este tamaño puede ejecutarse en prácticamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y probablemente en CPU.
- Cabe en GPU consumer: sí, por tamaño del checkpoint.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama, TGI ni similares; la arquitectura TrOCR/CTC suele servirse con PyTorch/Transformers).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: en la información proporcionada no se listan modelos comparables pertenecientes a la misma familia `hmt-*` ni alternativas de HTR en hebreo con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: **no permite uso comercial**. Cualquier aplicación en producción con ánimo de lucro queda fuera de la licencia. Además, la cláusula *ShareAlike* obliga a distribuir obras derivadas con la misma licencia.
- Errores notables: el WER reportado es 0,6718 sobre el test HHD Option-B, muy alto en términos de palabra; para textos donde la exactitud a nivel de palabra sea crítica, requiere postprocesado con LM o diccionario.
- Riesgo de alucinación: no aplica como en un modelo generativo de texto libre, pero sí existen errores de sustitución, inserción y borrado propios de CTC, especialmente con caligrafía distinta a la vista en entrenamiento.
- Cobertura limitada de idioma: solo hebreo (`he`); no está entrenado para otros alfabetos ni para texto impreso moderno.
- Resultados condicionados al split: los CER/WER corresponden a HHD Option-B y se obtienen con escritores de test no vistos; el rendimiento puede degradarse con dominios, resoluciones o estilos muy distintos.
- Sin modelo de lenguaje: el propio autor indica "greedy decoding, no LM", lo que limita la corrección de errores a nivel de frase.
- Sin descargas ni likes en el Hub (0/0) y actualización reciente (2026-12-17): no hay evidencia pública de uso en producción ni soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-geom1-s42
- Dataset de entrenamiento (referenciado en la model card): `cyttic/hhd-optionb-split`
- Resultados completos (referenciado en la model card): `results.json`
- Otros enlaces relevantes: no disponible

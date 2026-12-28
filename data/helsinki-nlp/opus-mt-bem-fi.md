# Helsinki-NLP/opus-mt-bem-fi

## Resumen

opus-mt-bem-fi es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion Helsinki-NLP de la Universidad de Helsinki. Su funcion es traducir texto del bemba (bem) al finlandes (fi), un par de idiomas de bajos recursos donde la cobertura de sistemas comerciales es practicamente inexistente. El modelo se construyo con la infraestructura OPUS-MT-train y emplea una arquitectura transformer-align con preprocesamiento de normalizacion y tokenizacion SentencePiece.

Aunque el par bem-fi tiene un uso muy especializado, el modelo es relevante como ejemplo de traduccion abierta para lenguas de bajos recursos y como componente en pipelines multilingues de investigacion. Con 107 descargas y sin likes en Hugging Face, es un artefacto de investigacion mas que un producto desplegado ampliamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; los pesos se distribuyen en safetensors y formatos de transformers/tensorflow |
| Idiomas soportados | bemba (bem) como origen, finlandes (fi) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / binarios de transformers (PyTorch y TensorFlow) y pesos originales en zip |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-align de Marian, el framework de traduccion de Helsinki-NLP, con mecanismos de atencion estandar y preprocesamiento basado en normalizacion de texto y SentencePiece. El entrenamiento se realizo sobre datos del corpus OPUS, concretamente el dataset OPUS con el conjunto de evaluacion JW300.bem.fi. No se publica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicional.

La innovacion principal del proyecto OPUS-MT es la democratizacion de la traduccion automatica: modelos pequenos, entrenados con datos abiertos y publicados con licencia permisiva, que cubren pares de lenguas poco representados en sistemas comerciales. El modelo se preprocesa con normalizacion y SentencePiece, y los pesos originales estan disponibles en un paquete zip alojado en object.pouta.csc.fi.

## Capacidades

- Traduccion de texto del bemba al finlandes.
- Generacion de texto condicionada a secuencias de entrada (text2text-generation).
- Procesamiento por oraciones o segmentos cortos con tokenizacion SentencePiece.
- Compatible con la libreria transformers y con endpoints de inferencia.
- Soporte de PyTorch y TensorFlow.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio, segun la informacion disponible.
- Capacidades multilingues limitadas estrictamente al par bem-fi.

## Casos de uso

- Traduccion de documentacion y materiales de investigacion sobre lenguas bantu al finlandes para equipos academicos que colaboran con hablantes de bemba.
- Localizacion de contenido de salud publica o educacion en contextos de cooperacion internacional donde se requiere finlandes como lengua puente.
- Incremento de datos para entrenar modelos multilingues: generar traducciones sinteticas bem-fi en pipelines de aumento de datos.
- Investigacion en traduccion de bajos recursos: servir como linea base para comparar arquitecturas o tecnicas de entrenamiento en pares poco representados.
- Normalizacion y estructura de corpus: usar el modelo como componente en una cadena de procesamiento para alinear o limpiar textos bemba.
- Pruebas de infraestructura de inferencia: modelo pequeno y ligero para validar despliegues con transformers o endpoints compatibles.
- Integracion en API de traduccion interna para consultas puntuales de usuarios que manejan finlandes.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bem.fi | 22.8 | 0.439 |

No se han publicado otros resultados de benchmarks en la informacion disponible. Los valores anteriores corresponden a la evaluacion del autor sobre el conjunto JW300.bem.fi.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; por el tamano del repo (0,9 GB) y la arquitectura transformer-align, cabe en GPU consumer de 4-8 GB en precision fp32/fp16.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; para lotes grandes se recomienda RTX 3060 o superior.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 2060, RTX 3060, etc.).
- Opciones de despliegue: transformers (PyTorch/TensorFlow), endpoints compatibles, y conversion a otros formatos mediante herramientas de la comunidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se dispone de datos comparativos con otros modelos del mismo par de idiomas en la informacion proporcionada.

## Limitaciones y advertencias

- El BLEU de 22.8 en JW300.bem.fi indica una calidad moderada, con riesgo de errores de traduccion y omisiones.
- El par bem-fi es de bajos recursos: el modelo puede degradarse ante textos fuera de dominio o con vocabulario no visto en el corpus OPUS.
- No se ha documentado el comportamiento con sesgos linguisticos o culturales; al entrenarse con datos de OPUS, puede heredar sesgos presentes en esas fuentes.
- La longitud de contexto no esta documentada: se recomienda limitar las entradas a oraciones o segmentos cortos.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de incluir aviso de licencia y atribucion.
- Al ser un modelo de 2022 y con pocas descargas, no hay evidencia de mantenimiento o actualizaciones recientes.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Helsinki-NLP/opus-mt-bem-fi)
- [README del modelo bem-fi en OPUS-MT-train](https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bem-fi/README.md)
- [Pesos originales opus-2020-01-08.zip](https://object.pouta.csc.fi/OPUS-MT-models/bem-fi/opus-2020-01-08.zip)
- [Traducciones del test set](https://object.pouta.csc.fi/OPUS-MT-models/bem-fi/opus-2020-01-08.test.txt)
- [Puntuaciones del test set](https://object.pouta.csc.fi/OPUS-MT-models/bem-fi/opus-2020-01-08.eval.txt)
- [Articulo de OPUS-MT (DOI)](https://doi.org/10.1007/s10579-023-09704-w)

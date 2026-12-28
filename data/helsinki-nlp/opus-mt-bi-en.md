# Helsinki-NLP/opus-mt-bi-en

## Resumen

El modelo `Helsinki-NLP/opus-mt-bi-en` es una traducción automática neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigación Helsinki-NLP (Universidad de Helsinki). Convierte texto de biksi (código ISO 639-1 `bi`) a inglés (`en`). Es un modelo de tipo transformer con alineación de atención, entrenado sobre el corpus paralelo OPUS y empaquetado para su uso directo con la librería `transformers` y con compatibilidad con endpoints de inferencia.

Por su tamaño (0,9 GB en el repositorio) y su arquitectura Marian, está pensado para despliegues ligeros y traducción de alto rendimiento en texto corto, sin requerir infraestructura GPU de gran escala. Es una pieza de la colección de más de mil direcciones lingüísticas publicadas por Helsinki-NLP para facilitar el acceso a traducción automática de calidad en pares de idiomas de bajos recursos, como el biksi, que apenas cuentan con modelos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con alineación (transformer-align), framework Marian |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | biksi (bi) -> ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `transformer-align` de Marian, un encoder-decoder con mecanismos de atención que incorpora alineación de palabras durante el entrenamiento. El preprocesamiento combina normalización de texto y tokenización con SentencePiece. El entrenamiento se realizó sobre datos del corpus PARALLEL-OPUS, el repositorio de corpus paralelos multilingües abiertos de la red OPUS.

No se han publicado en la información disponible detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; los modelos OPUS-MT se entrenan de forma supervisada con datos paralelos.

## Capacidades

- Traducción de texto de biksi a inglés (text2text).
- Compatible con el pipeline `translation` de `transformers`.
- Preparado para despliegue vía endpoints de inferencia compatibles.
- Entrada de texto plano con normalización y SentencePiece integradas.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No incluye modo de pensamiento ni capacidades de visión o audio.

## Casos de uso

- Traducción de documentos comunitarios: materiales en biksi (comunidades hablantes en Camerún y Guinea Ecuatorial) a inglés para difusión en ONG y organismos internacionales.
- Localización de interfaces: traducción de cadenas de texto cortas de aplicaciones al inglés para su revisión por equipos que no dominan biksi.
- Subtitulación y transcripción: paso previo a la revisión humana para generar subtítulos en inglés a partir de guiones en biksi.
- Digitalización de archivos históricos: conversión de textos etnográficos o misioneros escritos en biksi a inglés para su indexación y búsqueda.
- Investigación lingüística: generación de traducciones de referencia para estudios comparativos de lenguas bantúes.
- Asistencia a traductores humanos: borrador de traducción en inglés que un revisor nativo puede corregir, dado el bajo coste computacional del modelo.
- Corpus de evaluación: punto de partida para construir conjuntos de datos paralelos biksi-inglés anotados.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300 bi.en | 30,3 | 0,458 |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB, por lo que cabe en GPU de consumo y en CPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1660, RTX 3060, RTX 4090, A100, H100), aunque el modelo no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, en toda la gama actual.
- Opciones de despliegue: `transformers` (PyTorch y TensorFlow), servidores de inferencia compatibles con Marian, y conversión a otros formatos si se requiere.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada. Existen otros modelos de la familia OPUS-MT para pares de bajos recursos, pero no se dispone de datos comparativos concretos en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los corpus OPUS pueden arrastrar sesgos de las fuentes originales.
- Riesgo de alucinación: inherente a los modelos de traducción neuronal; conviene revisar las salidas en dominios especializados.
- Limitaciones de contexto: no se especifica la longitud máxima de entrada; Marian suele manejar segmentos de unas pocas centenas de tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución.
- Caveat de producción: la calidad BLEU de 30,3 sobre JW300 indica un rendimiento moderado; para textos largos o muy técnicos, el modelo puede degradarse.
- Cobertura lingüística: solo traduce de biksi a inglés; no soporta otros idiomas ni la dirección inversa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bi-en
- README de OPUS-MT para bi-en: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bi-en/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bi-en/opus-2020-01-20.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bi-en/opus-2020-01-20.test.txt
- Evaluación del test set: https://object.pouta.csc.fi/OPUS-MT-models/bi-en/opus-2020-01-20.eval.txt
- Artículo de citación: https://doi.org/10.1007/s10579-023-09704-w

# Halfgear/baldusgateTranslator

## Resumen

baldusgateTranslator es un checkpoint de traduccion automatica ingles-coreano obtenido mediante ajuste fino del modelo multilingue facebook/m2m100_418M, desarrollado por el usuario Halfgear. El modelo esta especializado en la traduccion linea a linea de texto procedente de Baldur's Gate 3, un videojuego de rol con dialogos densos y terminologia propia, y se publica bajo licencia Apache 2.0 en Hugging Face.

El ajuste se realizo con el optimizador Adam sobre 124.613 pares ingles-coreano extraidos del juego. La arquitectura subyacente es la de M2M100, un transformer encoder-decoder de 483,9 millones de parametros con soporte nativo para traduccion entre multiples idiomas mediante tokens de idioma. El checkpoint resultante se presenta como una alternativa ligera y de codigo abierto para tareas de localizacion de videojuegos en el par ingles-coreano, con un rendimiento declarado de 21,54 BLEU en el mejor epoch sobre un conjunto de validacion de 500 lineas.

Su relevancia practica radica en que demuestra que un modelo de 418 millones de parametros puede superar a sistemas de mayor tamano en un dominio muy concreto cuando se dispone de datos paralelos de calidad, y en que puede ejecutarse en CPU con dependencias estandar de PyTorch y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100) |
| Parametros totales | 483.905.536 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (M2M100 base admite hasta 1024 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion via herramientas externas como bitsandbytes o llama.cpp no verificada) |
| Idiomas soportados | ingles (en) y coreano (ko) como par de traduccion; el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 3,9 GB |
| Modelo base | facebook/m2m100_418M |
| Pipeline | translation (text2text-generation) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura M2M100 de Facebook AI: un transformer encoder-decoder con atencion completa, tokenizacion SentencePiece y mecanismos de identificacion de idioma mediante tokens especiales (`src_lang` y `forced_bos_token_id`). El modelo base fue preentrenado de forma multilingue sobre grandes volumenes de texto en decenas de idiomas, lo que proporciona una representacion compartida entre lenguas que facilita el ajuste fino en pares de baja disponibilidad como ingles-coreano.

El ajuste fino se llevo a cabo con el optimizador Adam sobre 124.613 pares paralelos ingles-coreano procedentes de Baldur's Gate 3. Se entrenaron dos epochs y se selecciono el segundo como mejor checkpoint, con 21,54 BLEU sobre un conjunto de validacion de 500 lineas. No se documenta en la informacion disponible el uso de tecnicas de alineacion adicionales como RLHF o DPO, ni la composicion detallada del dataset mas alla de su origen en el videojuego. La inferencia de ejemplo utiliza decodificacion voraz (`num_beams=1`, `do_sample=False`) con un limite de 128 tokens nuevos.

## Capacidades

- Traduccion automatica de texto en ingles a coreano, orientada a lineas individuales de dialogo.
- Generacion de texto secuencial condicionada por tokens de idioma origen y destino.
- Especializacion en terminologia y estilo de Baldur's Gate 3, incluyendo nombres propios, frases hechas y registros de fantasia medieval.
- Ejecucion en CPU con PyTorch 2.8.0, Transformers 4.57.6 y SentencePiece 0.2.3.
- Compatibilidad con el pipeline `translation` de Transformers y con `text2text-generation`.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, vision, audio ni capacidades multimodales.

## Casos de uso

- Localizacion de videojuegos con tematica similar: el modelo traduce lineas de dialogo ingles-coreano con terminologia de fantasia, por lo que puede servir como punto de partida para proyectos de localizacion de RPG con presupuesto limitado, revisando manualmente las salidas.
- Traduccion de guiones y dialogos de mods de Baldur's Gate 3: al haberse ajustado sobre pares del propio juego, mantiene coherencia con nombres de personajes, lugares y objetos, reduciendo el esfuerzo de post-edicion.
- Generacion de subtitulos para contenido en ingles: la salida de una linea por invocacion encaja con el formato de subtitulos, aunque requiere segmentacion previa del texto.
- Prototipado de pipelines de traduccion en entornos sin GPU: el ejemplo oficial funciona en CPU con unas dependencias minimas, lo que permite validar flujos de traduccion en portatiles o contenedores sin acelerador.
- Investigacion sobre ajuste fino de modelos multilingues pequenos: el checkpoint sirve como caso de estudio reproducible de fine-tuning de M2M100 sobre un dominio cerrado con 124.613 pares.
- Traduccion de documentacion o notas de comunidad en ingles a coreano: para textos generales el modelo puede usarse como traductor base, aunque su especializacion en videojuegos puede introducir un registro inadecuado.
- Evaluacion comparativa de traductores: el modelo incluye resultados BLEU y BERTScore frente a Kanana, lo que permite reproducir la comparacion con el mismo conjunto de 500 lineas.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la traduccion de 500 lineas inglesas retenidas con decodificacion voraz, usando las traducciones oficiales al coreano como referencia. Las puntuaciones BLEU-4 se calcularon con `ko-mecab`.

| Modelo | Corpus BLEU-4 (ko-mecab) | BERTScore F1 medio |
|---|---:|---:|
| M2M100 ajustado con BG3 | 20,46 | 0,8186 |
| Kanana | 13,14 | 0,7872 |

La model card indica ademas que el segundo epoch alcanzo 21,54 BLEU sobre el conjunto de validacion de 500 lineas. No se han publicado resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,94 GB de pesos, segun la propia model card, mas memoria de activaciones y cache de atencion; en la practica se recomienda al menos 3-4 GB de VRAM.
- En fp16/bf16 los pesos ocupan alrededor de 1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090).
- Ejecucion en CPU viable: el ejemplo oficial corre en CPU con Python 3.12 y descarga unos 1,94 GB en la primera ejecucion.
- GPU recomendadas para produccion con mayor throughput: A100, H100 o L4, aunque por el tamano del modelo tambien son suficientes T4 o RTX 4090 para lotes pequenos.
- Opciones de despliegue: Transformers con `M2M100ForConditionalGeneration`, servidores de inferencia compatibles con `text2text-generation` (por ejemplo, Hugging Face Inference Endpoints, dado el tag `endpoints_compatible`), y exportacion a ONNX o cuantizacion con bitsandbytes si se requiere menor huella de memoria.
- Latencia y throughput estimados: no disponibles. La decodificacion voraz con `num_beams=1` y `max_new_tokens=128` sugiere latencias bajas por linea en GPU, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el conjunto BG3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baldusgateTranslator (M2M100 418M ajustado) | 483,9 M | no disponible (base M2M100: hasta 1024 tokens) | BLEU-4 20,46; BERTScore 0,8186 | Apache 2.0 | Hugging Face, 44 descargas |
| Kanana | no disponible | no disponible | BLEU-4 13,14; BERTScore 0,7872 | no disponible | no disponible |
| facebook/m2m100_418M (base) | 418 M | hasta 1024 tokens | no evaluado en el conjunto BG3 | MIT (modelo base) | Hugging Face, ampliamente utilizado |

La comparativa se limita a los datos publicados en la model card. Kanana se menciona como referencia en la evaluacion, pero no se detallan su tamano, licencia ni contexto en la informacion disponible. El modelo base facebook/m2m100_418M es la alternativa natural para comparar el efecto del ajuste fino, aunque no se han publicado sus metricas sobre el mismo conjunto de 500 lineas.

## Limitaciones y advertencias

- El modelo esta especializado en el dominio de Baldur's Gate 3; fuera de ese registro puede producir traducciones con estilo inadecuado o terminologia incorrecta.
- Riesgo de alucinacion y de traducciones inventadas en lineas ambiguas o con jerga no vista durante el entrenamiento, especialmente al usar decodificacion voraz sin revisión humana.
- El conjunto de evaluacion es pequeno (500 lineas) y procede del mismo dominio que el entrenamiento, por lo que las metricas publicadas no garantizan un rendimiento equivalente en textos generales.
- No se documenta el comportamiento con entradas largas ni con documentos de varios parrafos; el ejemplo oficial traduce una linea por invocacion.
- Solo se declaran los idiomas ingles y coreano para el ajuste; aunque el modelo base es multilingue, no hay evidencia de que el ajuste preserve la calidad en otros pares.
- La licencia Apache 2.0 permite uso comercial, pero el contenido de Baldur's Gate 3 esta sujeto a derechos de autor de Larian Studios; el uso de los datos de entrenamiento y de las salidas en productos comerciales debe evaluarse legalmente.
- El numero de descargas (44) y de likes (0) indica un modelo poco validado por la comunidad; se recomienda evaluacion propia antes de usarlo en produccion.
- No se especifican sesgos conocidos ni limitaciones de genero, registro o dialecto en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Halfgear/baldusgateTranslator
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Paper de M2M100 (Fan et al., 2020): https://arxiv.org/abs/2010.11105
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentacion del pipeline de traduccion: https://huggingface.co/docs/transformers/main/en/tasks/translation

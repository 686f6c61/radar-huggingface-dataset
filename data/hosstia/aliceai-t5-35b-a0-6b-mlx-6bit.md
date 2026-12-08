# Hosstia/AliceAI-T5-35B-A0.6B-MLX-6bit

## Resumen

AliceAI-T5-35B-A0.6B-MLX-6bit es una version cuantizada a 6 bits, empaquetada para Apple Silicon mediante el framework MLX, del modelo de traduccion AliceAI-T5-35B-A0.6B desarrollado por Yandex. Se trata de un transformer encoder-decoder con arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y solo 600 millones activos por token, disenado especificamente para traduccion chino-ruso. La version MLX la publica el usuario Hosstia e incorpora codigo de inferencia propio (paquete `aliceai_mlx`, script `chat.py`) para ejecutar el modelo en GPUs Metal de Apple.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo Apple: la cuantizacion affine de 6 bits con group size 64 sobre expertos y atencion reduce el peso en disco a 26,25 GB y el pico de memoria a 27,03 GB, lo que permite ejecutarlo en un Apple M4 Pro con 48 GB de memoria unificada. La innovacion principal que documenta el autor es el uso de `gather_qmm` fusionado para el despacho de expertos, que elimina 224 barreras de sincronizacion de GPU por token y multiplica por 8,46 el throughput en batch 1 respecto a una implementacion previa basada en bucles.

Es relevante ahora porque demuestra que un MoE de 35B con 512 expertos y enrutamiento top-8 puede correr de forma interactiva (159,85 tok/s en batch 1, 332,29 tok/s en batch 8) en un portatil Apple, algo poco habitual en modelos de este tamano. No obstante, su alcance funcional esta muy acotado: traduccion zh-ru y Q&A en ruso, con calidad degradada en otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder MoE T5 |
| Parametros totales | 7.930.348.544 (safetensors); 35B segun model card |
| Parametros activos | 0,6B por token |
| Longitud de contexto | 9.984 posiciones originales, escalado YaRN con factor 20,0 |
| Tipos de cuantizacion | Affine 6 bits, group size 64 (expertos y atencion); embeddings sin cuantizar |
| Idiomas soportados | Chino (zh) y ruso (ru) |
| Licencia | other |
| Formato de pesos | safetensors (MLX), cuantizado |
| Expertos | 512, enrutamiento top-8 |
| Capas encoder / decoder | 16 / 12 |
| Hidden size | 1.536 |
| Cabezas de atencion (encoder) | 12 |
| Cabezas KV (decoder) | 4 |
| Dimension de cabeza | 128 |
| Vocabulario | 135.040 |
| Tamano intermedio de experto | 512 |
| Activacion | silu |
| Tipo de RoPE | YaRN |
| Embeddings compartidos / atados | Si / Si |
| Tamano en disco | 26,25 GB |
| Pico de memoria | 27,03 GB |
| Tamano del repo | 56,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura T5 encoder-decoder con capas MoE: 16 capas en el encoder y 12 en el decoder, hidden size de 1.536, 12 cabezas de atencion en el encoder y 4 cabezas KV en el decoder, con dimension de cabeza 128. El componente MoE consta de 512 expertos con enrutamiento top-8 y un tamano intermedio de experto de solo 512, lo que explica que, pese a los 35B de parametros totales, solo se activen 0,6B por token. Usa activacion silu, embeddings compartidos y atados, y posiciones rotatorias de tipo YaRN con maximo original de 9.984 y factor de escalado 20,0, lo que en teoria permite extender el contexto mas alla de la ventana nativa. El vocabulario es de 135.040 tokens.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base de Yandex y no se reproducen en esta ficha. La aportacion tecnica documentada por el autor de la version MLX es la conversion y el empaquetado: corrige un bug de empaquetado de pesos de 6 bits calculando el ancho empaquetado como `hidden_size * bits / 32` (288 palabras) en lugar de `hidden_size // (32 // bits)` (307), lo que rompia `mx.dequantize`. Los pesos de expertos se verificaron numericamente (w1 con coincidencia exacta, w2 con ruido de recuantizacion <= 0,0023). Ademas, el despacho MoE fusionado con `gather_qmm` sustituye el bucle plano previo y elimina 224 barreras de sincronizacion de GPU por token.

## Capacidades

- Traduccion chino a ruso, tarea principal para la que fue entrenado el modelo base.
- Modo "professor": fusiona dos traducciones candidatas (una de referencia y otra del modelo) y devuelve un texto corregido.
- Traduccion por lotes (`complete_batch`) para aumentar el throughput.
- Modo Q&A en ruso, con respuestas de cierta calidad segun la model card.
- Generacion de texto basica en modo "raw".
- Interfaz de chat interactiva con historial multi-turno, comandos con barra y limpieza de stream.
- Parametro `min_new_tokens` para suprimir el logit de EOS durante los primeros N tokens y evitar truncamientos prematuros en modelos cuantizados.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a zh y ru; el Q&A en chino es explicitamente poco fiable.

## Casos de uso

- Traduccion editorial chino-ruso: el modelo traduce frases y parrafos del chino al ruso con una ventana de contexto de casi 10.000 posiciones, adecuada para articulos y documentos de longitud media; conviene segmentar textos largos por el riesgo de truncamiento en variantes cuantizadas.
- Localizacion de documentacion tecnica: integrado en un pipeline que lea Markdown o HTML en chino y genere versiones en ruso, con el modo `professor` para contrastar dos candidatas y elegir la mejor.
- Traduccion por lotes en servidor Apple: usando `complete_batch` sobre un Mac Studio o un M4 Pro se alcanzan 332 tok/s en batch 8, lo que permite procesar volumenes moderados de textos sin GPU dedicada.
- Asistente de Q&A en ruso: el modo `qa` con `min_new_tokens=128` responde preguntas tecnicas o generales en ruso; util para bases de conocimiento internas en ese idioma.
- Herramienta de escritorio para traductores: la interfaz `chat.py` con modos `translate`, `correct`, `professor` y `qa` sirve como base para una aplicacion local de apoyo a la traduccion sin enviar datos a la nube.
- Prototipado e investigacion de MoE en Apple Silicon: el codigo incluido y el articulo `ARTICLE.md` documentan la conversion, el empaquetado de 6 bits y el despacho `gather_qmm`, utiles para reproducir el proceso con otros MoE.
- Correccion de traducciones automaticas: el modo `professor` permite pasar una traduccion de un sistema "profesor" y otra del "estudiante" y obtener una version corregida, como paso de post-edicion en un flujo de MT.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de rendimiento del autor en un Apple M4 Pro (48 GB unificados) con MLX 0.32.0, no benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Esta variante (6 bits) | Baseline legacy |
|---|---|---|
| Throughput (batch 1) | 159,85 tok/s | 18,89 tok/s |
| Throughput (batch 8) | 332,29 tok/s | no disponible |
| Throughput mediano (batch 1) | 159,19 tok/s | 18,56 tok/s |
| Throughput mediano (batch 8) | 315,63 tok/s | no disponible |
| Utilizacion de GPU (batch 1) | 73,1% | 51,2% |
| Utilizacion de GPU (batch 8) | 89,2% | no disponible |
| Utilizacion pico de GPU | 100% | 84% |
| Tamano en disco | 26,25 GB | 18,30 GB |
| Pico de memoria | 27,03 GB | 19,87 GB |
| Aceleracion vs legacy (batch 1) | 8,46x | 1,0x |
| Aceleracion vs legacy (batch 8) | 17,59x | no disponible |

No se han publicado resultados de benchmarks de calidad (traduccion, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: pico de 27,03 GB con la cuantizacion de 6 bits; se recomienda al menos 32 GB de memoria unificada, y 48 GB para margen comodo (configuracion medida: Apple M4 Pro de 48 GB).
- GPU: disenado para Apple Silicon con Metal y MLX; probado en M4 Pro. No hay soporte documentado para CUDA ni ROCm en esta variante.
- Cabe en GPU de consumo Apple: si, en chips con 32 GB o mas de memoria unificada; en GPUs NVIDIA consumer no se documenta.
- Despliegue: libreria MLX 0.32.0, paquete propio `aliceai_mlx`, script `chat.py` y `requirements.txt` incluidos en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 159,85 tok/s en batch 1 y 332,29 tok/s en batch 8 sobre M4 Pro; utilizacion de GPU del 73,1% y 89,2% respectivamente.
- Disco: 26,25 GB de pesos; el repositorio completo ocupa 56,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AliceAI-T5-35B-A0.6B-MLX-6bit | 35B totales / 0,6B activos | 9.984 (YaRN factor 20) | Traduccion zh-ru en MLX | other | Hugging Face, 31 descargas |
| yandex/AliceAI-T5-35B-A0.6B (base) | 35B totales / 0,6B activos | 9.984 (YaRN factor 20) | Traduccion zh-ru | no disponible | Hugging Face |
| Variante MLX 4 bits del mismo modelo | 35B totales / 0,6B activos | 9.984 (YaRN factor 20) | Traduccion zh-ru en MLX | other | Incluida en el mismo repositorio |

No se dispone de datos de benchmarks de calidad para comparar con alternativas como NLLB, M2M-100 o modelos de traduccion especializados; esa comparacion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La variante de 6 bits tiene menor calidad de Q&A que la de 4 bits: respuestas mas cortas y con mas repeticiones.
- `min_new_tokens` es obligatorio en modo Q&A: sin el, los modelos cuantizados emiten EOS de forma prematura y las respuestas se truncan a mitad de frase.
- El modo traduccion puede truncar entradas largas en variantes cuantizadas; conviene dividir textos muy largos en segmentos.
- El Q&A en chino es poco fiable: el modelo de 6 bits degenera en bucles de marcadores vacios y el de 4 bits produce caracteres corruptos.
- El modelo esta entrenado principalmente para traduccion chino-ruso, no para Q&A multilingue; el Q&A en ruso funciona bien, pero no debe asumirse calidad equivalente en otras tareas.
- Licencia "other": no se detallan los terminos exactos, por lo que es necesario revisar las condiciones del modelo base de Yandex antes de un uso comercial.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo de traduccion, el riesgo principal es la fidelidad de la traduccion y la omision de contenido.
- La discrepancia entre los 35B declarados en la model card y los 7.930.348.544 parametros de los safetensors debe tenerse en cuenta al planificar recursos; el conteo de safetensors corresponde a los pesos realmente almacenados.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no hay soporte documentado para otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hosstia/AliceAI-T5-35B-A0.6B-MLX-6bit
- Modelo base: https://huggingface.co/yandex/AliceAI-T5-35B-A0.6B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX: https://ml-explore.github.io/mlx/

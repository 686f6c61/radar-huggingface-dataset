# Kkauanh/autotradutor-opus-mt-en-pt

## Resumen

AutoTradutor: opus-mt-tc-big-en-pt en ONNX es un modelo de traduccion automatica neural del par ingles a portugues, derivado del modelo Helsinki-NLP/opus-mt-tc-big-en-pt de la familia OPUS-MT, desarrollada por Jörg Tiedemann y el equipo Helsinki-NLP. La version publicada por Kkauanh convierte los pesos originales a formato ONNX con cuantizacion dinamica int8, con el objetivo de permitir traduccion offline dentro del mod de Minecraft AutoTradutor para traducir ingles a portugues de Brasil sin conexion a servidores.

La arquitectura subyacente es un transformer encoder-decoder de tipo Marian, el mismo que emplea la familia OPUS-MT, orientado exclusivamente a la tarea de traduccion. El paquete se distribuye como tres variantes de grafos ONNX que cubren tanto el decoder sin cache (compatible con versiones antiguas del mod y como respaldo) como el modo rapido con KV-cache, y ocupa aproximadamente 2,0 GB en el repositorio de Hugging Face.

Su relevancia actual es acotada pero util: demuestra un patron de exportacion y cuantizacion ONNX reproducible para despliegue en entornos sin GPU y sin red, aplicado a un caso de uso concreto de videojuego, y sirve como referencia de como estructurar un encoder-decoder Marian con cache de atencion cruzada y cache de autoatencion separados en archivos ONNX independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Marian (familia OPUS-MT) |
| Parametros totales | no disponible (modelo base: Helsinki-NLP/opus-mt-tc-big-en-pt; numero exacto no publicado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (onnxruntime quantize_dynamic) |
| Idiomas soportados | en, pt (traduccion en->pt) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (encoder.onnx, cruzado.onnx, decoder-kv.onnx, decoder.onnx) mas tokenizer.json (SentencePiece) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian, la base de la familia OPUS-MT. El paquete ONNX descompone la inferencia en cuatro grafos: encoder.onnx recibe input_ids y attention_mask y produce los estados ocultos; cruzado.onnx toma esos estados y genera las claves y valores de la atencion cruzada de cada capa (cruzado_k0, cruzado_v0, etc.), calculadas una sola vez por texto; decoder-kv.onnx acepta solo el ultimo token de entrada junto con la mascara del encoder, las claves/valores cruzados y el cache de autoatencion (passado_*), devolviendo los logprobs del siguiente token y el cache actualizado (novo_*); y decoder.onnx implementa el decoder sin cache con decoder_input_ids, encoder_hidden_states y encoder_attention_mask, usado por versiones antiguas del mod y como respaldo.

La exportacion se realizo con los scripts ferramentas/exportar_modelo.py (encoder, decoder y tokenizador) y ferramentas/exportar_modelo_kv.py (cruzado y decoder-kv) del repositorio del mod, y los pesos se cuantizaron a int8 mediante onnxruntime quantize_dynamic para reducir el tamano. No se dispone de datos sobre el corpus de entrenamiento del modelo base, el numero de tokens ni si hubo etapas de ajuste como RLHF o DPO.

## Capacidades

- Traduccion automatica de ingles a portugues (pipeline translation), orientada a portugues de Brasil segun el uso declarado en el mod.
- Inferencia completamente offline sobre pesos cuantizados int8 en formato ONNX.
- Decodificacion autoregresiva con dos modos: decoder con KV-cache (rapido, usado por versiones nuevas del mod) y decoder sin cache (respaldo y versiones antiguas).
- Cache de atencion cruzada precalculado por texto mediante cruzado.onnx, reutilizado en cada paso de generacion.
- Tokenizacion SentencePiece incluida en tokenizer.json.
- No dispone de tool calling, modo de razonamiento, capacidades de vision ni audio.
- Soporte multilingue limitado a los dos idiomas declarados (en, pt).

## Casos de uso

- Traduccion offline en Minecraft dentro del mod AutoTradutor: el paquete incluye los grafos ONNX necesarios para traducir mensajes de chat y textos del juego de ingles a portugues de Brasil sin conexion a servidores, lo que encaja con una cuantizacion int8 orientada a equipos modestos.
- Traduccion en tiempo real de cadenas cortas de interfaz: el modo con KV-cache (cruzado.onnx y decoder-kv.onnx) evita recalcular la atencion cruzada en cada token, lo que reduce trabajo por inferencia en frases de longitud corta y media.
- Despliegue en dispositivos sin GPU: al estar en ONNX, el modelo puede ejecutarse sobre CPU con onnxruntime, adecuado para aplicaciones de escritorio o integraciones que no pueden depender de CUDA.
- Integracion en aplicaciones de escritorio con versiones heredadas del mod: decoder.onnx sin cache mantiene compatibilidad con versiones antiguas del AutoTradutor y actua como respaldo si el modo con cache falla.
- Servicio de traduccion en un pipeline local sin red: el bundle puede embeberse en un contenedor o aplicacion que traduzca contenidos en->pt en un entorno aislado, usando el tokenizer SentencePiece incluido en el propio repositorio.
- Referencia de ingenieria para exportar encoder-decoder Marian a ONNX con cache separado: los graficos ilustran como separar el precalculo de atencion cruzada (cruzado.onnx) del paso autoregresivo del decoder (decoder-kv.onnx), una tecnica replicable a otros modelos OPUS-MT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. El repositorio ocupa 2,0 GB, e incluye los cuatro grafos ONNX y el tokenizador; cada grafo cuantizado a int8 es sustancialmente menor que su equivalente en punto flotante.
- GPU recomendadas: no disponible. Al ser un modelo en ONNX con cuantizacion int8 dinamica, puede ejecutarse en CPU con onnxruntime; no se especifican GPU concretas.
- Ejecucion en GPU de consumo: compatible con onnxruntime en GPUs de consumo por su tamano reducido tras cuantizacion, aunque no se publican cifras de VRAM ni latencia.
- Opciones de despliegue: onnxruntime (CPU o GPU) con los grafos encoder.onnx, cruzado.onnx, decoder-kv.onnx y decoder.onnx; el tokenizador SentencePiece se carga desde tokenizer.json. No se documentan despliegues con vLLM, TGI, llama.cpp ni Ollama, porque el formato no es GGUF ni safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kkauanh/autotradutor-opus-mt-en-pt | no disponible | no disponible | no publicado | cc-by-4.0 | Hugging Face, formato ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-pt | no disponible | no disponible | no publicado en la ficha | cc-by-4.0 | Hugging Face, modelo base original |
| Helsinki-NLP/opus-mt-en-pt | no disponible | no disponible | no publicado en la ficha | no disponible en la ficha | Hugging Face, variante mas ligera de OPUS-MT |

## Limitaciones y advertencias

- Es un modelo solo de traduccion en->pt; no realiza otras tareas (resumen, preguntas y respuestas, generacion libre) ni soporta traduccion inversa pt->en.
- No se dispone de datos sobre el contexto maximo, el corpus de entrenamiento ni evaluaciones BLEU/COMET; cualquier conclusion sobre calidad debe validarse con pruebas propias.
- La cuantizacion dinamica int8 puede introducir degradacion de calidad respecto al modelo base de punto flotante; no se han publicado metricas comparativas que la cuantifiquen.
- El modelo se publica para un uso concreto (mod de Minecraft, traduccion de textos de juego), por lo que su calidad en dominios tecnicos, literarios o legales no esta avalada.
- La licencia CC-BY-4.0 exige atribucion al modelo original de Jörg Tiedemann y el equipo OPUS-MT / Helsinki-NLP, tanto en el uso como en cualquier obra derivada.
- No hay informacion publicada sobre sesgos, tasa de alucinacion o problemas de fidelidad de traduccion; deben mitigarse con revision humana en entornos sensibles.
- El repositorio tiene 0 descargas y 0 likes en la fecha de los datos; no existen senales de comunidad ni de validacion externa que respalden su fiabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kkauanh/autotradutor-opus-mt-en-pt
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt

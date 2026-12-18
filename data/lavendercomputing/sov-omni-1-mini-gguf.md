# lavendercomputing/SOV-Omni-1-Mini-GGUF

## Resumen

SOV-Omni-1-Mini es un modelo multimodal de audio a texto desarrollado por Salesforce (bajo el sello salesforce-sovereign-intelligence) y empaquetado en formato GGUF por lavendercomputing. Combina un codificador de audio Whisper large-v3-turbo, un proyector SwiGLU con frame-stacking 8x y un decodificador Gemma 4 de 31B parámetros afinado por Salesforce. El modelo recibe voz junto con contexto textual y devuelve texto o llamadas a herramientas, lo que lo orienta a agentes de voz.

La relevancia de esta ficha radica en que es la versión cuantizada en GGUF del modelo original, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp. No obstante, el soporte de audio requiere un parche específico de llama.cpp incluido en el repositorio, ya que la versión estándar no reproduce el preprocesamiento de referencia de Salesforce. El modelo es solo de inglés, no genera voz y su licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder de audio) + proyector SwiGLU 8x frame-stacking + Gemma 4 31B (decoder) |
| Parámetros totales | 30.697.345.596 (metadatos del Hub) |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantización | UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, BF16; mmproj en F16 y Q8_0 |
| Idiomas soportados | inglés únicamente |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (decoder en múltiples tiers; BF16 en dos shards; mmproj separado) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tres componentes: un encoder de audio Whisper large-v3-turbo que procesa ventanas completas de 30 segundos, un proyector SwiGLU con frame-stacking de factor 8 que comprime las representaciones de audio, y un decoder basado en Gemma 4 31B afinado por Salesforce. Los pesos del decoder son los de Gemma 4 31B IT con el fine-tune de Salesforce fusionado; no son los pesos originales de Google. El tokenizador y la plantilla de chat son los estándar de Gemma 4 31B IT.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona que Salesforce dispone de una cabeza separada de enrutamiento de razonamiento que no está incluida en esta conversión GGUF. Las cuantizaciones se generaron a partir de una conversión F16 de los pesos BF16 de Salesforce usando la matriz de importancia `imatrix_unsloth.gguf` de unsloth/gemma-4-31B-it-GGUF, calculada sobre Gemma 4 31B IT estándar y no sobre SOV.

## Capacidades

- Transcripción de voz a texto con contexto textual adicional.
- Generación de llamadas a herramientas (tool calling) en formato Gemma 4, parseadas por la ruta `--jinja` de llama-server.
- Modo de razonamiento activable o desactivable mediante `enable_thinking` en `chat_template_kwargs`; por defecto el modelo razona antes de responder.
- Soporte de conversaciones multi-turno con audio y texto combinados.
- Capacidad de agentes de voz con razonamiento multi-paso.
- No genera voz: la salida es únicamente texto o llamadas a herramientas.
- Solo inglés.

## Casos de uso

- Atención al cliente por voz: el modelo puede transcribir la intervención del usuario y, con contexto textual de la conversación, emitir llamadas a herramientas para consultar pedidos o datos de cuenta, como demuestra el ejemplo `lookup_order` de la model card.
- Extracción de datos estructurados desde audio: la validación del autor muestra extracción correcta de un correo deletreado a partir de audio, útil para formularios o registros de contacto.
- Agentes de voz con tool calling: integrado en llama-server con `--jinja`, el modelo puede encadenar transcripción y ejecución de herramientas en un flujo de agente.
- Asistentes telefónicos o de centralita: con decodificación greedy (`temperature: 0`) y modo sin razonamiento, se obtienen respuestas directas adecuadas para interacción en tiempo real.
- Pipelines de transcripción con contexto: al aceptar texto adicional junto al audio, sirve para transcribir reuniones o llamadas con glosario o contexto previo.
- Despliegue en hardware limitado: las cuantizaciones desde UD-IQ1_S (7,16 GB) permiten ejecutar el modelo en GPUs de consumo, aunque con pérdida de calidad en los tiers más bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una validación de fidelidad de la cuantización frente a la referencia de Salesforce en BF16, con KL media en nats:

| Decoder | Text KL | Text top-1 | Audio KL | Audio top-1 |
|---|---:|---:|---:|---:|
| F16 | 0,0000025 | 12/12 | 0,00287 | 8/8 |
| Q8_0 | 0,00082 | 12/12 | 0,00210 | 8/8 |
| Q4_K_M | 0,0209 | 12/12 | 0,0177 | 7/8 |
| IQ4_XS | 0,0366 | 11/12 | 0,0232 | 8/8 |

El encoder de audio (mmproj F16) alcanzó una similitud coseno de 0,9999997 en embeddings proyectados frente a la referencia FP32 de Salesforce sobre el clip `three_turns.wav` (126 embeddings). Con Q4_K_M y mmproj F16 en dos Tesla V100, llama-server produjo la transcripción correcta, extrajo un correo deletreado y ejecutó llamadas a herramientas correctas a aproximadamente 10,8 tokens/s. El autor advierte que son fixtures pequeños y no un benchmark. Los tiers con receta Unsloth no se evaluaron por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 7,16 GB (UD-IQ1_S) hasta 18,82 GB (UD-Q4_K_XL) para el decoder, más el mmproj F16 o Q8_0. El BF16 (61,4 GB) no cabe en GPUs típicas.
- GPU recomendadas: el autor probó con dos Tesla V100 (SM70) usando `-sm layer -ts 1,1 -ngl all`; también se menciona compilación con `-DGGML_CUDA=ON` para NVIDIA.
- Cabe en GPU de consumo: sí, los tiers hasta UD-Q4_K_XL deberían caber en dos GPUs de 16 GB con el mmproj F16; un Q4_K_M (18,3 GB) corrió completamente descargado a contexto 4K en dos GPUs de 16 GB.
- Opciones de despliegue: llama.cpp con el parche `llama.cpp-sov-omni-audio.patch` (obligatorio para audio) sobre el commit `e0c4891`; llama-server con `--jinja -fa on -c 8192 -ngl all`. El texto funciona con llama.cpp estándar.
- Latencia y throughput estimados: aproximadamente 10,8 tokens/s con Q4_K_M y mmproj F16 en dos Tesla V100.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas en la información proporcionada. Como referencia estructural, el decoder deriva de Gemma 4 31B IT (31B parámetros densos, licencia Apache 2.0 según este repo) y el encoder de Whisper large-v3-turbo; no obstante, no hay cifras publicadas que permitan comparar rendimiento con esos modelos base ni con otras alternativas de audio a texto.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe.
- No genera voz; únicamente texto y llamadas a herramientas.
- El audio requiere un llama.cpp parcheado; con la versión estándar los resultados de audio difieren de la referencia porque el número de embeddings por ventana no coincide.
- La matriz de importancia usada para cuantizar se calculó sobre Gemma 4 31B IT estándar, no sobre SOV, lo que puede afectar la fidelidad de los tiers cuantizados.
- Los tiers IQ1 pierden calidad sustancial en un modelo denso de 31B, según advierte el autor.
- La cabeza de enrutamiento de razonamiento de Salesforce no está incluida.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, aunque los pesos derivan de un fine-tune de Salesforce sobre Gemma 4 y conviene verificar las condiciones del modelo base original.
- Los tiers con receta Unsloth no se evaluaron por separado; la validación publicada usa cuantizaciones de preset estándar sin imatrix.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lavendercomputing/SOV-Omni-1-Mini-GGUF
- Modelo base: https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/e0c4891475aa1cf0d8e6cf25dab2df468d429bff
- Matriz de importancia Unsloth: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Receta de tiers de referencia: https://huggingface.co/lavendercomputing/Qwen4-35B-A3B-abliterated-GGUF

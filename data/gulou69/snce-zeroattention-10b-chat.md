# gulou69/SNCE-ZeroAttention-10B-Chat

## Resumen

SNCE-ZeroAttention-10B-Chat es un modelo de lenguaje de tipo investigacion desarrollado por el autor gulou69 (gulou), que propone una arquitectura sin mecanismo de atencion clasico ("Zero-Attention") basada en memoria recurrente 2D Matrix-FHRR con borrado delta y un scan paralelo chunkwise exacto. El modelo combina esta memoria de estado constante con un mecanismo de aislamiento de esquema cognitivo denominado SNCE-SchemaIso v3, que congela la capa 0 mediante una puerta de Fisher invariante para permitir adaptacion continua sin olvido catastrofico.

El modelo se presenta como un release de investigacion con 417,06 M de parametros totales y 182,0 M activos por token, entrenado en dos etapas: 10.000 B de tokens de FineWeb-Edu en preentrenamiento y UltraChat-200k (100k dialogos) en SFT con aislamiento de esquema y sin replay. Su relevancia radica en demostrar inferencia con estado O(1) y sin KV-cache, ademas de una adaptacion conversacional con una penalizacion minima en las metricas de evaluacion (delta de +0,62 % en la media de 6 tareas frente al modelo base).

A pesar del nombre "10B" del identificador, el modelo no tiene 10.000 millones de parametros: la cifra hace referencia a los 10.000 B de tokens de preentrenamiento. El checkpoint publicado ocupa 1,87 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pure Zero-Attention SNCE (`SNCESchemaIsoChatModel`), sin atencion clasica; memoria recurrente 2D Matrix-FHRR con borrado delta |
| Parametros totales | 417,06 M (metadatos del Hub: 468.576.512) |
| Parametros activos | 182,0 M por token |
| Longitud de contexto | No disponible (la memoria es de estado constante O(1), sin KV-cache) |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 1,87 GB) y checkpoints PyTorch `.pt` |

## Arquitectura y entrenamiento

La arquitectura es un transformer modificado que elimina por completo el mecanismo de atencion. En su lugar utiliza 16 capas con dimension oculta d = 1024 y 8 cabezas Matrix-FHRR que implementan una memoria recurrente de estado constante mediante un scan paralelo chunkwise WY exacto con C = 32. El resultado es una inferencia recurrente con estado O(1) y sin cache de clave-valor, lo que reduce el coste de memoria en generacion larga a un valor fijo independiente de la longitud de la secuencia.

El aislamiento de esquema cognitivo (`SNCE-SchemaIso v3`) se apoya en dos bancos de esquema de 8 elementos y una puerta de Fisher invariante en la capa 0 congelada. Durante la inferencia se usa `force_bank=0` para un enrutamiento automatico sin identificador de tarea. El preentrenamiento de la etapa 1 consumio 10.000 B de tokens de FineWeb-Edu, con una perdida final de 2,9417 y una perplejidad de 18,95. La etapa 2 de alineacion conversacional se realizo sobre UltraChat-200k (100k dialogos) mediante SFT con aislamiento de esquema en el banco 2 y sin replay. Al forzar `force_bank=1` sobre el checkpoint final, las 7 metricas coinciden de forma identica con el checkpoint base preentrenado, lo que evidencia una deriva de pesos nula en el banco 1.

## Capacidades

- Generacion de texto autoregresiva en ingles con inferencia recurrente de estado constante.
- Razonamiento de sentido comun y comprension lectora a escala de modelo pequeno (evaluado en PIQA, ARC, HellaSwag, WinoGrande y LAMBADA).
- Alineacion conversacional mediante SFT sobre UltraChat-200k con tokens especiales `<|im_start|>` y `<|im_end|>`.
- Adaptacion continua sin olvido catastrofico gracias al aislamiento de esquema por bancos y puerta de Fisher en la capa 0.
- Enrutamiento automatico de esquema sin identificador de tarea (`force_bank=0`).
- Inferencia con memoria O(1) y sin KV-cache, adecuada para secuencias largas con coste de memoria fijo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en arquitecturas sin atencion: el modelo sirve como referencia reproducible para estudiar memoria recurrente Matrix-FHRR con scan paralelo chunkwise y comparar su comportamiento frente a transformers con atencion clasica.
- Experimentos de aprendizaje continuo: la combinacion de dos bancos de esquema y la puerta de Fisher congelada en la capa 0 permite probar tecnicas de adaptacion secuencial sin replay y medir la deriva de pesos entre etapas.
- Evaluacion de inferencia con estado O(1): al no necesitar KV-cache, es util para medir latencia y memoria en generacion de secuencias largas en entornos con restricciones de memoria.
- Prototipado de asistentes conversacionales en ingles a baja escala: el SFT sobre UltraChat-200k con tokens de chat permite generar respuestas multi-turno en tareas sencillas de dialogo.
- Docencia y divulgacion tecnica: el repositorio incluye logs de entrenamiento, transcripciones de generacion recurrente y resultados de evaluacion, lo que facilita explicar el funcionamiento interno de un modelo sin atencion.
- Banco de pruebas para tecnicas de alineacion: comparar SFT con aislamiento de esquema frente a SFT ingenuo de parametros completos (el autor reporta una caida de -1,24 % en la media de 6 tareas con el enfoque ingenuo en el modelo de 5B).
- Analisis de perplejidad y calibracion: los resultados en WikiText-2 (PPL 37,01 tras SFT) permiten estudiar el impacto de la alineacion conversacional en la modelizacion del lenguaje.

## Benchmarks y rendimiento

Resultados oficiales zero-shot publicados por el autor (21.848 items de test + WikiText-2), con `force_bank=0` para el modelo SchemaIso:

| Benchmark | 5B Base | 5B + SFT ingenuo | 10B Base (`force_bank=1`) | 10B SchemaIso (`force_bank=0`) | Delta SFT 10B |
|---|---|---|---|---|---|
| WikiText-2 Test PPL (menor es mejor) | 45,19 | 108,17 | 37,02 | 37,01 | -0,01 |
| LAMBADA OpenAI (5.153) | 23,54 % | 21,37 % | 29,17 % | 30,20 % (PPL 50,58) | +1,03 % |
| PIQA (1.838) | 64,74 % | 65,13 % | 64,69 % | 65,72 % (norm 65,89 %) | +1,03 % |
| ARC-Easy (2.376) | 54,42 % | 49,83 % | 56,27 % | 56,52 % (norm 49,83 %) | +0,25 % |
| ARC-Challenge (1.172) | 23,46 % | 24,23 % | 23,46 % | 23,81 % (norm 27,22 %) | +0,35 % |
| HellaSwag (10.042) | 30,38 % | 30,83 % | 31,74 % | 32,11 % (norm 37,55 %) | +0,37 % |
| WinoGrande XL (1.267) | 51,70 % | 49,41 % | 50,75 % | 51,46 % | +0,71 % |
| Media de 6 tareas (acc) | 41,37 % | 40,13 % (-1,24 %) | 42,68 % | 43,30 % | +0,62 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 1,87 GB en precision nativa; con pesos en FP16/BF16 el requisito ronda los 0,9-1,0 GB, y en FP32 unos 1,7-1,9 GB. Al usar estado O(1) sin KV-cache, la memoria no crece con la longitud de la secuencia.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar el modelo en FP16; no se han publicado mediciones especificas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, dado el tamano de 417 M de parametros totales.
- Opciones de despliegue: el autor indica cargar `model.safetensors` con la clase `SNCESchemaIsoChatModel` del repositorio `gulou99/SNCE-ZeroAttention` en PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El propio autor compara el modelo con su propio checkpoint de 5B (base y SFT ingenuo), cuyos resultados aparecen en la tabla de benchmarks. Como referencia de escala, el modelo tiene 417 M de parametros totales y 182 M activos, un orden de magnitud inferior a los modelos de 7B-8B habituales, por lo que no se dispone de una comparativa directa con alternativas de atencion clasica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SNCE-ZeroAttention-10B-Chat | 417 M totales / 182 M activos | No disponible (estado O(1)) | MIT | Hugging Face + GitHub |
| SNCE 5B (checkpoint previo del autor) | No disponible | No disponible | MIT | Referenciado en la model card |
| Alternativas de atencion clasica de escala similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Escala pequena: con 417 M de parametros totales y 182 M activos, el razonamiento absoluto, la deduccion multi-salto y la generacion de codigo quedan al nivel de un modelo pequeno, segun reconoce el propio autor.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles (`language: en`).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al tratarse de un modelo de 417 M con datos de FineWeb-Edu y UltraChat, el riesgo es alto en tareas de conocimiento factual.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo es un release de investigacion sin garantias de produccion.
- Dependencia de codigo propio: la carga requiere la clase `SNCESchemaIsoChatModel` del repositorio GitHub del autor; no hay integracion estandar con frameworks de inferencia populares.
- Contexto no especificado: la model card no indica una longitud de contexto maxima; la memoria O(1) es una propiedad de la arquitectura, pero no se documenta el limite practico de secuencia.
- Discrepancia de parametros: los metadatos del Hub indican 468.576.512 parametros frente a los 417,06 M declarados en la model card; conviene verificar el conteo real antes de planificar recursos.
- Nomenclatura enganosa: el sufijo "10B" del identificador alude a los 10.000 B de tokens de preentrenamiento, no al numero de parametros.
- Adopcion muy baja: 92 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/gulou69/SNCE-ZeroAttention-10B-Chat
- Repositorio GitHub (codigo e informe tecnico): https://github.com/gulou99/SNCE-ZeroAttention
- Checkpoint base preentrenado: `checkpoints/pretrained_10b_base.pt` (en el repo de Hugging Face)
- Checkpoint final de chat: `checkpoints/final_schema_iso_chat.pt` (en el repo de Hugging Face)
- Resultados de evaluacion zero-shot: `snce_10b_zeroshot_results.json` (en el repo de Hugging Face)

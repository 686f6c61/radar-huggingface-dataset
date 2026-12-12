# espnet/slurp_esp2_slu_training_conformer

## Resumen

El modelo `espnet/slurp_esp2_slu_training_conformer` es un sistema de comprensión del habla (spoken language understanding, SLU) empaquetado como bundle de ESPnet3 a partir de la receta `egs3/slurp/esp2_slu`. Lo desarrolla el usuario KimHaeri dentro del ecosistema ESPnet y se publica bajo el identificador del autor `espnet`. Resuelve una tarea doble: transcribir un enunciado de audio y, en el mismo paso de decodificación, predecir la etiqueta de intención asociada. El resultado es una única hipótesis que contiene primero la intención y después la transcripción, que el runner de inferencia separa en `hyp_intent` y `hyp_transcript`.

Arquitectónicamente es un modelo seq2seq clásico de reconocimiento de voz: un encoder Conformer de 12 bloques con atención relativa y módulo convolucional, y un decoder Transformer de 6 bloques, con un total de 109.994.960 parámetros (439,98 MB en float32) y un vocabulario BPE de 1000 tokens. Está entrenado sobre el corpus SLURP, un conjunto de referencia para SLU en inglés orientado a asistentes de voz y comandos de dominio.

Su relevancia es acotada pero clara: sirve como referencia reproducible de la pila ESPnet3 para SLU, con el pipeline completo de creación de dataset, tokenizador, entrenamiento e inferencia empaquetado en el repositorio. No es un modelo generativo de propósito general ni compite con LLMs; es un componente especializado de ASR más clasificación de intención para integrarse en pipelines de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (12 bloques, rel_pos, rel_selfattn, macaron, CNN kernel 31) + decoder Transformer (6 bloques), seq2seq con CTC auxiliar (ctc_weight 0.3) |
| Parametros totales | 109.994.960 (100% entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de inferencia no documentada) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible en la model card; el corpus SLURP es en inglés |
| Licencia | no disponible |
| Formato de pesos | bundle ESPnet3 (`InferenceModel.from_pretrained`), pesos en torch.float32; tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema ESPnet2/ESPnet3 `esp2_asr` con encoder Conformer: 512 dimensiones de salida, 8 cabezas de atención, 2048 unidades lineales, 12 bloques, normalización previa, estilo macaron, codificación posicional relativa y módulo convolucional con kernel 31. El decoder es un Transformer de 6 bloques con 8 cabezas y 2048 unidades lineales. La pérdida combina atención y CTC con `ctc_weight: 0.3`, `lsm_weight: 0.1` y normalización por utterance (utterance_mvn). El frontend usa ventanas de 400 muestras, hop de 160 y FFT de 512 a 16 kHz, con SpecAugment (time warp, 2 máscaras de frecuencia de hasta 30 bins y 2 máscaras de tiempo de hasta 40 frames).

El tokenizador es BPE con vocabulario de 1000 tokens y cobertura de caracteres 1.0, construido a partir de los splits `train` y `train_synthetic`. Las etiquetas de intención se incorporan como símbolos definidos por el usuario del tokenizador, de modo que la intención se emite como primer token de la secuencia decodificada. El entrenamiento usa Adam con lr 1e-3, weight decay 1e-6, scheduler WarmupLR con 5000 pasos de calentamiento y selección de mejor modelo por `valid/acc` (modo max, paciencia 10). Se entrena en un solo dispositivo y un solo nodo, con batches de tipo `numel` (batch_bins 4.000.000). No se documentan número de tokens de entrenamiento, composición exacta del dataset ni fases de RLHF/DPO; tampoco se incluyen métricas de evaluación en el bundle.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio a 16 kHz con transcripción en texto.
- Clasificación de intención (SLU) integrada en la misma secuencia de salida: la intención se emite como primer token y la transcripción después.
- Salida unificada `hyp` que el `SLUInferenceRunner` descompone en `hyp_intent` y `hyp_transcript`.
- Configuración de dos pasadas opcional: acepta una entrada `transcript` adicional que el post-decoder codifica, útil para rescoring o corrección con una primera hipótesis.
- Soporte de decodificación con CTC y atención combinados según `ctc_weight`.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento es SLURP, orientado a inglés.

## Casos de uso

- Asistentes de voz de dominio cerrado: el modelo transcribe el enunciado y devuelve la intención en una sola pasada, lo que permite enrutar comandos (por ejemplo, reservar, consultar o cancelar) sin un clasificador separado.
- Integración en pipelines ESPnet3: al estar empaquetado como bundle con la receta completa, sirve como punto de partida reproducible para experimentos de SLU y para comparar configuraciones de encoder/decoder.
- Evaluación de sistemas de comprensión del habla: el runner separa intención y transcripción, lo que evita cargar la etiqueta de intención como error de palabra al calcular WER y permite medir ambas métricas por separado.
- Rescoring de dos pasadas: usando la configuración que acepta `transcript`, se puede redecodificar con una hipótesis de primera pasada o con una transcripción de referencia para estudiar el impacto en la precisión de intención.
- Prototipado de interfaces de voz en investigación: con 110 M de parámetros y 440 MB en float32, el modelo es ligero y cabe en una GPU de consumo para experimentación rápida.
- Generación de datos sintéticos o aumentados: el split `train_synthetic` del pipeline muestra cómo el sistema incorpora datos sintéticos al entrenamiento, patrón reutilizable para aumentar cobertura de intenciones.
- Baseline para comparativas de SLU: sirve como referencia Conformer estándar frente a arquitecturas más recientes en tareas de intención y transcripción conjuntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas no se incluyeron en el bundle y que debe ejecutarse la etapa `measure` antes de `pack_model` para incorporar resultados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en float32 para los 110 M de parámetros, más el overhead de activaciones y del frontend de audio; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento se usó un solo dispositivo, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1660, RTX 3060, RTX 4060 y superiores; no hay requisitos publicados.
- Opciones de despliegue: el camino documentado es `espnet3.publication.InferenceModel` con `from_pretrained`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/slurp_esp2_slu_training_conformer | 109.994.960 | no disponible | ASR + intencion (SLU) | no disponible | Hugging Face, bundle ESPnet3 |
| Otros modelos ESPnet sobre SLURP | no disponible | no disponible | SLU | no disponible | no disponible en la informacion proporcionada |
| Modelos ASR Conformer genericos de ESPnet | no disponible | no disponible | ASR | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No se incluyen métricas de evaluación en el bundle; cualquier cifra de rendimiento debe obtenerse ejecutando la etapa `measure`.
- El corpus SLURP es en inglés y de dominio acotado (comandos de asistente); el comportamiento fuera de ese dominio o en otros idiomas no está documentado.
- Riesgo de alucinación y errores de transcripción inherentes a un modelo ASR seq2seq; no hay datos publicados sobre tasas de error.
- La intención se emite como primer token de la secuencia: puntuar la hipótesis cruda contra una transcripción de referencia contabiliza la etiqueta como error de palabra. Es obligatorio usar el `SLUInferenceRunner` para separar `hyp_intent` y `hyp_transcript`.
- En configuración de dos pasadas, un modelo entrenado con hipótesis de primera pasada pero evaluado contra transcripciones de referencia se mide en una condición distinta a la de entrenamiento; hay que usar la configuración de inferencia con la que se entrenó.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor o al repositorio de origen.
- El repositorio se generó desde una rama con estado git "dirty", lo que puede afectar a la reproducibilidad exacta del entrenamiento.
- No se documentan sesgos conocidos; al ser un modelo entrenado sobre un corpus específico, es previsible que herede los sesgos de dicho corpus, pero no hay análisis publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/slurp_esp2_slu_training_conformer
- Repositorio de origen del autor: https://github.com/KimHaeri/espnet
- Corpus SLURP: no disponible en la informacion proporcionada
- Paper de ESPnet: no disponible en la informacion proporcionada
- Documentacion de ESPnet3: no disponible en la informacion proporcionada

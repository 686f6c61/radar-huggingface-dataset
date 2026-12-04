# mikasa0231/japanese-hubert-base-phoneme-ctc-v4-onnx

## Resumen

El modelo `mikasa0231/japanese-hubert-base-phoneme-ctc-v4-onnx` es una exportación a ONNX del modelo `prj-beatrice/japanese-hubert-base-phoneme-ctc-v4`, un sistema de reconocimiento automático del habla (ASR) a nivel de fonema para japonés basado en la arquitectura HuBERT. El autor de esta versión (mikasa0231) no ha reentrenado el modelo: se limita a exportar los pesos originales a formato ONNX y a aplicar una cuantización dinámica int8 restringida exclusivamente a las operaciones de multiplicación de matrices (MatMul). El resultado es un artefacto ligero (unos 0,1 GB en el repositorio) pensado para inferencia en CPU.

La particularidad del modelo es su salida: no transcribe texto, sino que emite log-probabilidades CTC sobre un vocabulario de 48 símbolos fonéticos en notación pyopenjtalk, con `PAD` (índice 0) reservado como token en blanco de CTC. Esta salida se utiliza en la herramienta YNC Neo (ゆかりねっとコネクター NEO) para desambiguar la lectura de kanji: dado un texto ya reconocido y segmentado con MeCab, el modelo puntúa cada lectura candidata (por ejemplo, 明日 como "ashita" o "asu") según la probabilidad fonética de lo que realmente se pronunció, y selecciona la más compatible.

Su relevancia es acotada pero concreta: demuestra que un modelo HuBERT base puede cuantizarse selectivamente (solo MatMul) sin pérdida de precisión en esta tarea, y ofrece un pipeline ONNX reproducible con inferencia de aproximadamente 0,1 segundos por emisión en CPU. No es un modelo de propósito general, sino un componente especializado dentro de un sistema mayor de síntesis y reconocimiento de voz japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT base (transformer encoder) con cabeza CTC (`HubertForCTC`) |
| Parametros totales | no disponible (el modelo base es "base", típicamente ~95M en HuBERT, pero no se confirma en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de longitud variable en muestras; frames de salida variables) |
| Tipos de cuantizacion | int8 dinámica solo en operaciones MatMul (resto en fp32); pesos originales en fp32 vía ONNX |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`phoneme_ctc.onnx`), más `vocab.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un HuBERT base configurado para CTC (`HubertForCTC`). La exportación a ONNX se realiza con `torch.onnx.export` en opset 17, incluyendo la operación `log_softmax(-1)` dentro del grafo, de modo que la salida `log_probs` ya viene normalizada. Las dimensiones de entrada (muestras de audio) y de salida (frames) son dinámicas. La entrada espera `input_values` en float32 con forma `[1, samples]`, audio mono a 16 kHz normalizado en el rango -1 a 1.

La cuantización se aplica con `onnxruntime.quantization.quantize_dynamic` usando `weight_type=QInt8` y `op_types_to_quantize=["MatMul"]`. El autor documenta una decisión técnica relevante: cuantizar todas las operaciones a int8 degradaba la precisión de selección de lectura (de 108 a 97 aciertos sobre 112 palabras de voz sintética), mientras que limitar la cuantización a MatMul mantiene el rendimiento idéntico al fp32 (108 aciertos). No se documenta en la información disponible el proceso de entrenamiento del modelo base original (número de tokens, composición del dataset, uso de RLHF/DPO); esta ficha solo cubre la exportación y cuantización.

## Capacidades

- Reconocimiento fonético del habla japonesa: emite log-probabilidades CTC sobre 48 fonemas en notación pyopenjtalk.
- Desambiguación de lectura de kanji: puntúa lecturas candidatas de un texto segmentado con MeCab comparando su secuencia fonética con el audio pronunciado.
- Inferencia en CPU: el autor reporta ~0,1 segundos por emisión.
- Entrada de audio de longitud variable (samples dinámicos) y salida de frames variable.
- No realiza transcripción a texto de forma directa: la salida es fonética, no ortográfica.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Desambiguación de lecturas en YNC Neo: el escenario principal documentado. Tras el reconocimiento de voz y la segmentación con MeCab, el modelo elige entre lecturas alternativas (por ejemplo, 明日 = "ashita" / "asu") según la probabilidad fonética del audio. Es adecuado por su salida CTC a nivel de fonema y su latencia baja en CPU.
- Post-procesado de pipelines ASR japoneses: integrar el modelo como verificador fonético para corregir lecturas ambiguas generadas por un transcriptor de texto, usando la señal de audio original como referencia.
- Sistemas de subtitulado o karaoke con lecturas correctas: seleccionar la lectura de kanji homógrafos para mostrar furigana o sincronizar letras con la pronunciación real.
- Asistencia a la síntesis de voz (TTS): en pipelines que generan audio a partir de texto, usar el modelo para validar que la lectura elegida coincide con la pronunciación esperada en un corpus de referencia.
- Herramientas de aprendizaje de japonés: evaluar la pronunciación del estudiante comparando la secuencia fonética detectada con la lectura esperada de un texto dado.
- Despliegue ligero en entornos sin GPU: al ser ONNX cuantizado en int8 con inferencia en CPU (~0,1 s por emisión), encaja en aplicaciones de escritorio o servidores modestos donde no hay acelerador disponible.

## Benchmarks y rendimiento

El autor proporciona métricas internas de la tarea de selección de lectura, no benchmarks estándar de ASR:

| Prueba | Resultado |
|---|---|
| Selección de lectura con cuantización total int8 (112 palabras sintéticas) | 97 aciertos |
| Selección de lectura con cuantización solo MatMul (112 palabras sintéticas) | 108 aciertos (igual que fp32) |
| Selección de lectura en prueba ampliada (195 palabras sintéticas) | 175 aciertos frente a 106 con lectura por defecto de MeCab |
| Latencia en CPU | ~0,1 s por emisión |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER en corpus ASR) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. El repositorio ocupa ~0,1 GB.
- GPU recomendadas: no aplica para el caso de uso documentado; cualquier GPU compatible con ONNX Runtime podría ejecutarlo, pero no se reportan cifras.
- Cabe en cualquier equipo de consumo: el tamaño del artefacto ONNX cuantizado es reducido y la inferencia se hace en CPU.
- Opciones de despliegue: ONNX Runtime (documentado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: ~0,1 s por emisión en CPU según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (ONNX int8 MatMul) | HuBERT base + CTC | Japonés | Fonemas (48) | Apache 2.0 | ONNX |
| prj-beatrice/japanese-hubert-base-phoneme-ctc-v4 | HuBERT base + CTC | Japonés | Fonemas (48) | Apache 2.0 | PyTorch (modelo base) |
| Wav2Vec2/HuBERT ASR estándar para japonés | Transformer + CTC | Japonés | Texto | variable | PyTorch/ONNX |

La comparación con otros modelos fonéticos japoneses no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato (ONNX cuantizado) y no la capacidad.

## Limitaciones y advertencias

- No es un modelo ASR de propósito general: su salida es fonética, no textual; requiere un pipeline externo (MeCab, lógica de candidatos) para producir lecturas.
- El uso documentado es muy específico (YNC Neo); su generalización a otras tareas no está validada.
- Las métricas reportadas se basan en voz sintética (112 y 195 palabras), no en habla natural, por lo que el rendimiento en condiciones reales puede diferir.
- La cuantización total a int8 degrada la precisión (97 frente a 108 aciertos); solo la configuración MatMul int8 conserva el rendimiento fp32.
- Riesgo de alucinación fonética inherente a CTC: secuencias de fonemas plausibles pero incorrectas en audio ruidoso o con acento no contemplado.
- Sesgos: no se documentan sesgos específicos; al ser un modelo entrenado para japonés, su cobertura de dialectos y registros no está descrita.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE` del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikasa0231/japanese-hubert-base-phoneme-ctc-v4-onnx
- Modelo base: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v4
- Revisión del modelo base citada: `f5fe07043bcb0b77a86faf72ac6d8fc1ae558f99`
- Repositorio YNC Neo (mencionado en la model card): no disponible como enlace directo en la información proporcionada
- Paper de HuBERT: no disponible en la información proporcionada
- Demos: no disponibles

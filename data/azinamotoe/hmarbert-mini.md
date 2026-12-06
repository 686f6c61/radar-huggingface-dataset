# azinamotoe/HmarBERT-mini

## Resumen

HmarBERT-mini es un modelo de lenguaje enmascarado (MLM) tipo BERT entrenado desde cero para el hmar (código ISO 639-3 `hmr`), una lengua de la familia zo hablada en el noreste de la India. Lo desarrolla el usuario azinamotoe sobre datos curados por la Hmar Heritage Foundation, y su función principal es la predicción de tokens enmascarados (pipeline `fill-mask`), además de servir como encoder base para tareas posteriores como clasificación o NER.

Con 16,9 millones de parámetros y una arquitectura compacta de 4 capas, 384 dimensiones ocultas y 6 cabezas de atención, el modelo ocupa unos 32 MB en FP16. Esa huella mínima permite ejecutarlo en CPU, portátiles o incluso dispositivos móviles, algo relevante para una lengua de bajos recursos donde el acceso a infraestructura GPU es limitado.

Su relevancia radica en que cubre una lengua con escasísima representación en modelos multilingües, usando un vocabulario WordPiece de 24.576 tokens adaptado a los caracteres y dígrafos del hmar. La ventana de contexto es de 512 tokens y la licencia Apache 2.0 facilita su reutilización comercial y académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (4 capas, 384 dimensiones ocultas, 6 cabezas de atención) |
| Parametros totales | 16.906.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16; no se documentan GGUF ni otras) |
| Idiomas soportados | hmar (`hmr`, familia zo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT entrenado desde cero, no un fine-tuning de un modelo multilingüe existente. Cuenta con 4 capas, tamaño oculto de 384 y 6 cabezas de atención, con un vocabulario WordPiece sin distinción de mayúsculas de 24.576 tokens. El tokenizador normaliza acentos (por ejemplo, `tirin` y `tîrin` mapean al mismo token) y preserva los caracteres y dígrafos propios del hmar (`ṭ`, `kh`, `th`, `ng`, `ch`), además de limpiar emojis y símbolos para evitar tokens `[UNK]` accidentales.

El entrenamiento se dividió en dos fases: las primeras 24 épocas usaron unas 265.000 frases cortas del dataset `hmar-heritage-org/sentences` para aprender gramática, afijos y estructura oracional; las épocas 25 a 48 usaron unos 33.000 párrafos (aproximadamente 3,86 millones de palabras) del dataset `hmar-heritage-org/paragraphs`, con textos religiosos, prosa, ensayos y comentarios en línea, para cubrir el contexto completo de 512 tokens. Se aplicó enmascaramiento de palabra completa en ciclos de 6 épocas con cobertura del 100 % de los tokens, hasta un total de 48 épocas (8 ciclos). No se documenta uso de RLHF, DPO ni objetivos distintos del MLM.

## Capacidades

- Predicción de tokens enmascarados (`fill-mask`) en hmar, con ejemplos funcionales en prosa y en registro religioso.
- Representaciones contextuales del hmar utilizables como encoder base para clasificación de texto, etiquetado de secuencias o NER.
- Normalización de texto sin acentos y con acentos al mismo espacio de tokens.
- Manejo de vocabulario y ortografía específicos del hmar, incluidos dígrafos y caracteres diacríticos.
- Procesamiento de secuencias de hasta 512 tokens.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder MLM, no un modelo generativo instruido.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al hmar; no se documenta transferencia a otras lenguas zo.

## Casos de uso

- Corrección ortográfica asistida: dado un texto en hmar con una palabra omitida o dudosa, el modelo propone candidatos mediante `fill-mask`, útil para herramientas de edición y revisión de publicaciones en esta lengua.
- Autocompletado en teclados y editores: con 16,9 M de parámetros y ~32 MB en FP16, puede ejecutarse en un dispositivo móvil para sugerir la siguiente palabra en aplicaciones de escritura en hmar.
- Etiquetado y clasificación de textos del patrimonio cultural: el encoder sirve de base para fine-tuning en tareas de categorización de documentos de la Hmar Heritage Foundation (escrituras, ensayos, comentarios).
- Extracción de entidades en corpus históricos y religiosos: fine-tuning sobre las representaciones contextuales para identificar nombres propios, topónimos y términos rituales en párrafos de hasta 512 tokens.
- Filtrado y moderación de comentarios en línea: clasificador ligero entrenado sobre el encoder para detectar contenido inapropiado en foros y redes en hmar, donde los modelos multilingües generales rinden mal.
- Investigación lingüística computacional: análisis de afijos, estructura morfológica y frecuencia de dígrafos mediante sondas sobre las representaciones internas del modelo.
- Enseñanza de la lengua: generación de ejercicios de rellenar huecos a partir de textos reales, aprovechando la predicción de tokens enmascarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los archivos `BENCHMARK.md`, `benchmark_metrics.json` y `benchmark_predictions.jsonl` del repositorio, pero no se incluyen cifras en el material proporcionado, por lo que no se presentan valores de MMLU, HumanEval, GSM8K ni métricas de MLM como perplejidad o accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~68 MB de pesos más activaciones para 512 tokens); en FP16, ~32 MB de pesos.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles y Raspberry Pi.
- Opciones de despliegue: `transformers` con pipeline `fill-mask`, ONNX Runtime, TorchScript o exportación a TFLite para móvil. vLLM y TGI no están orientados a encoders MLM de este tamaño.
- Latencia y throughput: no disponibles de forma medida en la información proporcionada; por el tamaño, se espera latencia de milisegundos en CPU para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HmarBERT-mini | 16,9 M | 512 | hmar | Apache 2.0 | Hugging Face |
| mBERT (bert-base-multilingual-cased) | 178 M | 512 | 104 idiomas (sin hmar documentado) | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | 278 M | 512 | 100 idiomas (sin hmar documentado) | MIT | Hugging Face |
| MuRIL | 236 M | 512 | 17 idiomas del sur de Asia (sin hmar) | Apache 2.0 | Hugging Face |

La comparativa de rendimiento no está disponible: no hay métricas publicadas para HmarBERT-mini ni evaluaciones de los modelos multilingües sobre hmar que permitan una comparación cuantitativa. La ventaja principal de HmarBERT-mini frente a los multilingües es la cobertura específica del vocabulario y la ortografía del hmar, además de su tamaño 10-16 veces menor.

## Limitaciones y advertencias

- Modelo exclusivamente MLM: no genera texto libre ni sigue instrucciones; no debe usarse como chatbot ni para tareas generativas.
- Cobertura lingüística limitada al hmar; no se ha evaluado su transferencia a otras lenguas zo.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas en `fill-mask`, especialmente en dominios alejados del corpus de entrenamiento (textos técnicos, legales o neologismos).
- Sesgo de dominio: el corpus incluye escrituras religiosas, prosa y comentarios en línea, lo que puede sesgar las predicciones hacia registros formales o religiosos.
- Ventana de 512 tokens: documentos más largos requieren truncamiento o segmentación.
- El repositorio tiene 70 descargas y 0 likes, y fue creado en septiembre de 2026; no hay evidencia de validación externa ni de uso en producción.
- No se documentan evaluaciones de sesgo demográfico ni de robustez; para uso comercial bajo Apache 2.0 se recomienda validación propia antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de la Hmar Heritage Foundation y conviene revisar sus condiciones de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azinamotoe/HmarBERT-mini
- Dataset de frases: https://huggingface.co/datasets/hmar-heritage-org/sentences
- Dataset de párrafos: https://huggingface.co/datasets/hmar-heritage-org/paragraphs
- Organización Hmar Heritage Foundation en Hugging Face: https://huggingface.co/hmar-heritage-org
- Sitio de la Hmar Heritage Foundation: https://hmarheritage.pages.dev
- Informe de evaluación: https://huggingface.co/azinamotoe/HmarBERT-mini/blob/main/BENCHMARK.md
- Métricas de entrenamiento: https://huggingface.co/azinamotoe/HmarBERT-mini/blob/main/benchmark_metrics.json
- Predicciones sobre el conjunto de test: https://huggingface.co/azinamotoe/HmarBERT-mini/blob/main/benchmark_predictions.jsonl

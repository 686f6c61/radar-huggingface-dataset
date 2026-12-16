# guest363/gigaam-v4-e2e-rnnt-int8-onnx

## Resumen

GigaAM-v4 e2e RNNT (ONNX INT8) es una conversión optimizada del modelo de reconocimiento automático del habla `ai-sage/GigaAM-v4`, publicada por el usuario `guest363`. Mantiene la arquitectura Zapformer con decodificador RNN-T y la cabeza `e2e` (que ya incluye puntuación, mayúsculas y normalización de texto) y la empaqueta en formato ONNX con cuantización dinámica QInt8 en el codificador, pensada para inferencia local en CPU.

La conversión aplica tres optimizaciones principales: exportación de una sola cabeza (`e2e`, eliminando la cabeza `raw`), cuantización simétrica QInt8 con `per_channel=False` solo en capas lineales del codificador y preoptimización del grafo con `ORT_ENABLE_ALL`. El resultado reduce el tamaño de 921,3 MB a 235,4 MB y acelera la carga de sesiones de 2,51 s a 0,64 s, manteniendo el WER prácticamente idéntico al modelo FP32 original.

Es relevante porque permite ejecutar un ASR de calidad para ruso (y con soporte declarado para inglés) en máquinas sin GPU, con un factor de tiempo real de aproximadamente 0,0204 (unas 49 veces más rápido que tiempo real en CPU de 8 hilos), lo que lo hace apto para transcripción local, aplicaciones de escritorio o pipelines sin acceso a aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder) + decodificador RNN-T, exportación ONNX de una sola cabeza (`e2e`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana dependiente de la longitud del audio de entrada) |
| Tipos de cuantizacion | QInt8 dinamico simetrico (`per_channel=False`) en capas lineales del encoder; decoder en FP32 |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | ONNX (`rnnt_encoder.onnx`, `rnnt_advance.onnx`) + tokenizer SentencePiece (`rnnt_e2e_tokenizer.model`) y vocabulario (`gigaam_vocab.txt`) |

## Arquitectura y entrenamiento

El modelo deriva de `ai-sage/GigaAM-v4`, que emplea la arquitectura Zapformer como codificador acústico y un decodificador RNN-T para la transcripción. La exportación conserva únicamente la cabeza `e2e`, que produce texto con puntuación, mayúsculas y normalización, y descarta la cabeza `raw` para evitar calcular dos ramas en cada paso de decodificación. El decodificador `rnnt_advance.onnx` implementa el ciclo de decodificación voraz RNN-T.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Las innovaciones documentadas corresponden al proceso de conversión: cuantización dinámica QInt8 únicamente en operaciones `MatMul` y `Gemm` del codificador (con `per_channel=False`, que según el autor preserva mejor la precisión en habla ruidosa que `per_channel=True` o QUInt8), preprocesado de formas con `quant_pre_process` y fusión de grafos preaplicada con `ORT_ENABLE_ALL`. El decodificador se mantiene en FP32 (6,1 MB) porque cuantizar matrices de dimensión 320 dentro del bucle de decodificación añadía sobrecoste.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Transcripción con puntuación, mayúsculas y normalización de texto mediante la cabeza `e2e`.
- Decodificación RNN-T voraz integrada en el grafo ONNX (`rnnt_advance.onnx`).
- Inferencia en CPU mediante ONNX Runtime con `CPUExecutionProvider`.
- Tokenización con SentencePiece (vocabulario de 1024 tokens) o mediante el vocabulario textual `gigaam_vocab.txt` para runtimes sin SentencePiece.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción local de audio en aplicaciones de escritorio: el modelo se ejecuta en CPU con ONNX Runtime y un RTF de 0,0204, por lo que puede transcribir grabaciones largas sin GPU ni servicios en la nube.
- Generación de subtítulos y actas de reuniones en ruso: la cabeza `e2e` entrega puntuación y mayúsculas directamente, reduciendo el postprocesado necesario.
- Aplicaciones de podcast o dictado (como el proyecto Podtekst para el que se preparó la conversión): el tamaño de 235,4 MB y la carga de sesiones en 0,64 s permiten arranques rápidos en equipos de usuario final.
- Pipelines de procesamiento por lotes en servidores sin acelerador: con 8 hilos de CPU y decodificación voraz, es adecuado para transcribir grandes volúmenes de audio en entornos donde no hay GPU disponible.
- Integración en dispositivos de borde o entornos con restricciones de memoria: la cuantización QInt8 reduce el codificador de 909,1 MB a 229,4 MB, facilitando el despliegue en máquinas con poca RAM.
- Evaluación y prototipado de ASR en investigación: al mantener un WER cercano al FP32 original y ser compatible con ONNX Runtime estándar, sirve como referencia reproducible en CPU para comparar técnicas de cuantización.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión, comparando la versión FP32 original (921,3 MB) con esta build (235,4 MB) en CPU (`CPUExecutionProvider`, 8 hilos):

| Conjunto | Archivos | FP32 WER / CER | Esta build WER / CER |
|---|---:|---:|---:|
| `fleurs-ru/test` | 50 | 0,0397 / 0,0174 | 0,0386 / 0,0172 |
| `golos-farfield/farfield` | 100 | 0,0430 / 0,0102 | 0,0430 / 0,0111 |
| `golos-crowd/crowd` | 300 | 0,1095 / 0,0753 | 0,1137 / 0,0746 |

Rendimiento adicional: RTF de 0,0204 (aproximadamente 49 veces más rápido que tiempo real) sobre un corte de 150 archivos y 813,4 s de audio de `fleurs-ru` + `golos-farfield`; carga de sesiones de 0,64 s frente a 2,51 s en FP32. El decodificador se redujo de 12,2 MB a 6,1 MB y el autor reporta una aceleración de decodificación de aproximadamente el 31 %. No se han publicado resultados de benchmarks frente a otros modelos ASR en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo está optimizado para `CPUExecutionProvider`; el autor utiliza 8 hilos (`intra_op_num_threads = 8`).
- VRAM estimada: no aplica en el modo documentado (CPU); no se proporcionan datos de ejecución en GPU.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se documenta ejecución con CUDA/TensorRT).
- Tamaño en disco/RAM: 235,4 MB de pesos (codificador QInt8 de 229,4 MB + decodificador FP32 de 6,1 MB) más el tokenizer.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` y `ORT_DISABLE_ALL` al cargar (los grafos ya están preoptimizados con `ORT_ENABLE_ALL`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR ONNX.
- Latencia y throughput: RTF de 0,0204 en CPU de 8 hilos; carga de sesiones de 0,64 s.
- Preprocesado requerido: `center=False`, `n_mels=64`, `n_fft=320`, `hop_length=160`, `mel_scale="htk"`, sin preemphasis, audio a 16 kHz.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| GigaAM-v4 e2e RNNT ONNX INT8 (este) | ASR Zapformer + RNN-T | 235,4 MB | ru, en | MIT | ONNX | Optimizado para CPU; WER 0,0386 en fleurs-ru/test |
| ai-sage/GigaAM-v4 (FP32) | ASR Zapformer + RNN-T | 921,3 MB | ru, en | MIT | original | Modelo base; misma precisión, más lento y pesado |
| Otros modelos ASR rusos (p. ej. Whisper, Vosk) | ASR | no disponible | ru (Whisper multilingüe) | variable | variable | No se dispone de datos comparativos en la información proporcionada |

La comparación con alternativas externas no está respaldada por datos en la información disponible; solo se dispone de la comparación directa frente a la versión FP32 del propio modelo base.

## Limitaciones y advertencias

- El modelo está orientado principalmente al ruso; el soporte de inglés aparece en los metadatos, pero no se aportan métricas de calidad en inglés.
- El WER empeora ligeramente en audio de multitud (`golos-crowd`: 0,1137 frente a 0,1095 en FP32), aunque la diferencia es pequeña.
- La cuantización QInt8 puede degradar la precisión en condiciones de ruido no representadas en los conjuntos de evaluación publicados.
- No se documentan sesgos específicos del modelo; al ser un ASR entrenado sobre corpus rusos, es previsible un sesgo hacia variantes y acentos presentes en esos datos.
- Riesgo de alucinación en ASR: no se documenta comportamiento en silencios, ruido extremo o audio fuera de dominio.
- La licencia MIT permite uso comercial, pero se hereda del modelo base `ai-sage/GigaAM-v4`; conviene verificar las condiciones del modelo original.
- El uso requiere respetar exactamente los parámetros de extracción de características (ventana 320, hop 160, 64 mel, `center=False`); desviaciones degradan la transcripción.
- Al cargar con `ORT_DISABLE_ALL` se evita reoptimizar el grafo; usar otra configuración puede aumentar el tiempo de carga o alterar el rendimiento esperado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una conversión de terceros, no oficial de ai-sage.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guest363/gigaam-v4-e2e-rnnt-int8-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Aplicación Podtekst: https://guest363.github.io/Podtekst/
- Repositorio GitHub de Podtekst: https://github.com/guest363/Podtekst

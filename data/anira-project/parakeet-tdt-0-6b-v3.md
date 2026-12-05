# anira-project/parakeet-tdt-0.6b-v3

## Resumen

Parakeet TDT 0.6B v3 para anira es una distribución optimizada del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, publicada por el proyecto anira. El modelo original es un sistema de transcripción de extremo a extremo basado en FastConformer con decodificación TDT (Token-and-Duration Transducer) y 0,6 mil millones de parámetros, entrenado para 25 idiomas europeos con detección automática de idioma. Esta versión concreta no es un reentrenamiento, sino un empaquetado de pesos en múltiples formatos de despliegue: ONNX (float32, int8 y un encoder cuantizado a 4 bits reproducible), ExecuTorch y Core ML.

La relevancia de esta ficha radica en la ingeniería de despliegue: el encoder cuantizado a 4 bits reduce el peso de 2,4 GB (float32) a 434 MB, es decir, una sexta parte, con una degradación de solo el 2,5 % de WER respecto al modelo en float32 sobre 45 segmentos de prueba. Además, el autor documenta que su exportación int8 dinámica falla en algunas longitudes de audio (produce únicamente tokens en blanco), lo que convierte al q4 en la opción robusta del catálogo. Se incluyen también exportaciones ExecuTorch y Core ML para una ventana fija de 31 segundos, pensadas para ejecución local en dispositivos.

El modelo se integra en anira foundation models, un motor de voz a texto que transcribe cada segmento de habla tras una pausa, precedido por un detector de actividad de voz (VAD). El idioma de destino es el castellano de España para esta ficha, aunque el modelo cubre 25 lenguas europeas, incluido el español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT (Token-and-Duration Transducer) decoder-joint; frontend log-mel de 128 bandas |
| Parámetros totales | 0,6 mil millones (0.6B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 31 s por segmento en las exportaciones ExecuTorch/Core ML (30 s de habla + 0,4 s de padding a cada lado); en ONNX la longitud depende del export de istupakov |
| Tipos de cuantización | float32, int8 dinámico (encoder, descartado del catálogo por fallos), 4 bits (MatMulNBits, bloques de 32, asimétrico), float16 para encoder en Core ML |
| Idiomas soportados | 25 idiomas europeos: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk; con detección de idioma |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (encoder q4/int8/float32, decoder_joint int8, frontend nemo128), ExecuTorch (.pte), Core ML (.mlpackage), vocabulario SentencePiece (vocab.txt) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de NVIDIA Parakeet TDT 0.6B v3: un encoder FastConformer que procesa características log-mel de 128 bandas y un decodificador TDT que predice conjuntamente tokens y duraciones, lo que permite saltos de tiempo variables durante la decodificación y reduce el número de pasos frente a un transducer clásico. El frontend de características es el de NeMo, con su STFT implementada como convolución sobre una base DFT en las exportaciones Core ML (Core ML no admite tensores complejos). El vocabulario contiene 8192 tokens más el token en blanco, y la salida del decoder_joint incluye 5 duraciones posibles.

Esta distribución no aporta información sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF o DPO); esos datos pertenecen a la model card de NVIDIA y no se detallan aquí. La innovación técnica documentada es la cuantización reproducible del encoder a 4 bits: las convoluciones pointwise se reescriben como MatMul y los pesos de cada MatMul se cuantizan con `MatMulNBits` de ONNX Runtime (bloques de 32, asimétrico), generando `encoder-model.q4.onnx` a partir del export float32 con onnxruntime 1.32.0. Las exportaciones ExecuTorch y Core ML se generan desde el checkpoint NeMo con nombres de tensor idénticos a los del export ONNX, para una ventana fija de 31 s, con audio más corto rellenado con ceros y longitudes que enmascaran el padding.

## Capacidades

- Transcripción de voz a texto (ASR) de extremo a extremo en 25 idiomas europeos, con detección automática de idioma.
- Procesamiento por segmentos: transcribe cada segmento de habla tras una pausa, coordinado con un detector de actividad de voz.
- Frontend de características log-mel de 128 bandas integrado (`nemo128.onnx` en ONNX; preprocessor en ExecuTorch y Core ML).
- Decodificación TDT con predicción conjunta de token y duración, que permite avanzar varios frames por paso.
- Ejecución local en CPU mediante ExecuTorch (XNNPACK) y aceleración en Apple Silicon mediante Core ML.
- No se documentan capacidades de traducción, diarización de hablantes, timestamps por palabra ni tool calling; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa segmentos de hasta 31 s tras cada pausa detectada por el VAD, lo que encaja con el flujo natural de una conversación y permite ejecutar todo en el dispositivo sin enviar audio a la nube.
- Subtitulado de contenido audiovisual multilingüe: al cubrir 25 idiomas europeos con detección automática, un mismo pipeline puede transcribir vídeos en español, francés, alemán o polaco sin cambiar de modelo.
- Asistentes de voz y dictado en aplicaciones de escritorio: la exportación Core ML con encoder en float16 ejecuta una ventana de 31 s en 111 ms en un Mac con chip de la serie M, adecuada para dictado interactivo.
- Aplicaciones móviles y de borde: los paquetes ExecuTorch (encoder de 2,47 GB en float32 CPU, o 1,21 GB en Core ML) permiten integrar ASR en apps sin depender de servidores, con la variante Core ML como opción más ligera en Apple.
- Servicios de transcripción por lotes en servidor: el encoder q4 ONNX de 434 MB reduce el uso de memoria y el ancho de banda de carga frente al float32 de 2,4 GB, lo que abarata el despliegue en contenedores y permite más instancias por GPU o CPU.
- Investigación en ASR multilingüe: los exports reproducibles y los scripts de cuantización del repositorio de anira permiten estudiar el impacto de la cuantización a 4 bits en el WER y comparar formatos de despliegue (ONNX, ExecuTorch, Core ML) sobre el mismo checkpoint.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva, ejecutada localmente para preservar la privacidad del audio.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de fidelidad y latencia de las exportaciones, no benchmarks estándar de ASR (WER sobre LibriSpeech, Common Voice, etc.):

| Métrica | Valor |
|---|---|
| WER del encoder q4 frente a float32 | 2,5 % (45 segmentos de prueba) |
| Segmentos vacíos con encoder q4 | 0 de 45 |
| Segmentos vacíos con encoder int8 | falla en algunas longitudes (solo tokens en blanco) |
| Latencia ExecuTorch CPU (XNNPACK), float32, ventana de 31 s | 0,9 a 1,8 s (Mac serie M) |
| Latencia ExecuTorch Core ML, encoder float16, ventana de 31 s | 111 ms (Mac serie M) |
| Desviación máxima frente a NeMo (features) | 1,6e-5 |
| Desviación máxima frente a NeMo (encoder) | 3,1e-6 (CPU) / 8,7e-3 (Core ML) |
| Desviación máxima frente a NeMo (decoder_joint) | 3,1e-7 (CPU) / 4 (Core ML, dato truncado en la información) |

No se han publicado resultados de benchmarks estándar de ASR (MMLU, HumanEval, GSM8K no aplican; WER por idioma no disponible) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para el encoder q4 ONNX: aproximadamente 434 MB de pesos más overhead de activaciones; el decoder_joint int8 añade unos 18 MB y el frontend 140 KB.
- Encoder float32 ONNX: 2,4 GB de pesos (`encoder-model.onnx.data`), más el grafo de 42 MB.
- ExecuTorch CPU: encoder de 2,47 GB en float32; ExecuTorch Core ML: encoder de 1,21 GB con encoder en float16.
- Core ML nativo: encoder de 1,21 GB, decoder_joint de 72,5 MB y preprocessor de 4,8 MB.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU (XNNPACK) y para el Neural Engine/GPU de Apple vía Core ML. En servidor con GPU no se documenta soporte de CUDA ni de vLLM.
- Cabe en GPU de consumo: el encoder q4 (434 MB) y el decoder int8 (18 MB) caben holgadamente en cualquier GPU de consumo, aunque la ruta de ejecución documentada es ONNX Runtime en CPU.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.32.0 para la cuantización), ExecuTorch 1.3.1 con backends XNNPACK y Core ML, Core ML nativo en Apple, y el motor anira foundation models.
- Latencia y throughput: 111 ms por ventana de 31 s con Core ML en Mac serie M; 0,9 a 1,8 s con ExecuTorch CPU. No se documenta throughput agregado ni latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto/ventana | Licencia | Formatos |
|---|---|---|---|---|---|
| anira-project/parakeet-tdt-0.6b-v3 (esta ficha) | 0,6B | 25 europeos | 31 s por segmento (ExecuTorch/Core ML) | cc-by-4.0 | ONNX q4/int8/float32, ExecuTorch, Core ML |
| nvidia/parakeet-tdt-0.6b-v3 (modelo base) | 0,6B | 25 europeos | no disponible en esta información | no disponible en esta información | NeMo (.nemo) |
| Export ONNX de istupakov (referencia del autor) | 0,6B | 25 europeos | según export | no disponible en esta información | ONNX |
| Whisper large-v3 (referencia de la categoría) | 1,55B | ~99 idiomas | 30 s por ventana | MIT | PyTorch, ONNX, GGML, etc. |

La comparación con Whisper large-v3 se incluye como referencia de categoría; los datos de Whisper no provienen de la información proporcionada y deben verificarse en su model card. No se dispone de comparativas de WER entre estos modelos en la información disponible.

## Limitaciones y advertencias

- El encoder int8 dinámico incluido en el repositorio produce únicamente tokens en blanco para algunas longitudes de audio; el autor lo excluye del catálogo. No debe usarse en producción.
- La cuantización q4 introduce un 2,5 % de WER adicional frente a float32, medido sobre solo 45 segmentos; la muestra es pequeña y no cubre todos los idiomas ni condiciones acústicas.
- Las exportaciones ExecuTorch y Core ML están fijadas a una ventana de 31 s; audio más largo debe segmentarse y audio más corto se rellena con ceros, lo que puede afectar a la eficiencia en clips muy breves.
- El decoder_joint en Core ML muestra una desviación máxima de 4 frente a NeMo en la información disponible (dato truncado), muy superior a la de CPU; conviene validar la calidad de transcripción en esa ruta antes de desplegar.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento en audio con ruido, acentos marcados o habla solapada; deben evaluarse empíricamente.
- El modelo es exclusivamente ASR: no traduce, no diariza hablantes y no genera timestamps por palabra según la información disponible.
- La licencia cc-by-4.0 permite uso comercial con atribución; debe conservarse la atribución a NVIDIA (modelo base) y al proyecto anira (exportaciones y cuantización).
- El repo ocupa 9,4 GB por incluir todos los formatos; en producción conviene descargar solo los archivos necesarios (por ejemplo, el encoder q4, el decoder int8, nemo128 y vocab.txt).
- El modelo base es de NVIDIA; esta distribución no documenta el dataset de entrenamiento ni los procedimientos de alineación del original, por lo que las garantías de calidad dependen de la model card de NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/anira-project/parakeet-tdt-0.6b-v3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio del proyecto anira: https://github.com/anira-project/anira
- Exportaciones y scripts: https://github.com/anira-project/models/tree/main/models/parakeet-tdt/export
- Script de cuantización: https://github.com/anira-project/models/blob/main/models/parakeet-tdt/export/quantize_encoder.py

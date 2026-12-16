# ekremcet/nano-conformer-tr

## Resumen

Nano Conformer TR v6 es un sistema de reconocimiento automático del habla (ASR) para turco desarrollado por ekremcet, entrenado desde cero sobre corpus públicos y sintéticos. Combina un encoder Conformer-CTC de 20 capas con una arquitectura de dos pasadas: una primera pasada con decodificación por haz (beam search) y una segunda pasada de re-puntuación (rescoring) mediante un Transformer causal con atención cruzada sobre las tramas del encoder. El modelo está diseñado específicamente para despliegue en CPU y dispositivos edge, con pesos exportados a ONNX cuantizados a QInt8.

El sistema completo suma aproximadamente 65,64 M de parámetros en el encoder y 14,40 M en el rescorer, con un tamaño total de repositorio de 1,1 GB. La versión cuantizada a QInt8 ocupa 70,26 MB para el encoder y 16,27 MB para el rescorer, lo que permite inferencia en CPU con latencias de decenas de milisegundos por clip. Según la model card, alcanza un 12,94 % de WER y un 3,42 % de CER en FLEURS-TR, con un 0 % de alucinación en silencio.

Su relevancia radica en ofrecer un ASR turco de precisión competitiva con requisitos de hardware muy bajos, orientado a escenarios de telefonía 8 kHz con ruido y a la transcripción fiable de entidades y dígitos, un caso crítico en aplicaciones de atención al cliente y verificación de identidad en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC de 20 capas con Squeeze-RoPE, frontend Conv2D Log-Mel, U-Net temporal squeeze y rescorer Transformer causal con atención cruzada |
| Parametros totales | 65,64 M (encoder) + 14,40 M (rescorer) + 380,9 K (cabeza de contexto de etiquetas) + 98,3 K (atención acústica local) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR; procesa clips de audio, no texto arbitrario) |
| Tipos de cuantizacion | QInt8 por canal (ONNX), FP16 (cabeza de contexto), FP32 (ONNX y PyTorch) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (QInt8 y FP32), PyTorch (.pt), NumPy (.npz), tabla PMI comprimida (.pkl.gz) |

## Arquitectura y entrenamiento

El encoder es un Conformer-CTC de 20 capas con Squeeze-RoPE y auto-condicionamiento. El frontend Conv2D procesa espectrogramas Log-Mel de 80 bins con tramas de 40 ms, mantenido en FP32 durante la exportación a QInt8. Incluye un mecanismo de compresión temporal tipo U-Net con factores (4, 16), de modo que las capas intermedias operan a 80 ms y luego se reescalan a 40 ms mediante skip-upsampling. El modelo usa InterCTC auto-condicionado con pesos compartidos en las capas (4, 16, 18) y un tokenizador BPE turco de 512 tokens con separación atómica de dígitos (`split_digits=True`).

El entrenamiento se realizó sobre corpus turcos 100 % públicos y sintéticos, con optimizadores Muon y AdamW, EMA y destilación acústica online a nivel de trama con denoising. Durante el entrenamiento se alimentaba al estudiante con telefonía G.711 de 8 kHz con ruido de fondo, alineando las tramas internas con las capas 16 y 32 de Whisper-Large-v3-Turbo limpio; las cabezas de destilación se descartan en la exportación para no añadir coste en inferencia. Sobre el encoder se añade una cabeza de contexto de etiquetas con residual en los logits (k=2, 380,9 K parámetros) y una atención acústica local dilatada de 7 taps sobre desplazamientos (-4, -2, -1, 0, +1, +2, +4), es decir, ±160 ms, para modelar la morfología aglutinante del turco en una sola pasada. La tabla PMI de contexto de palabras turcas (4-gram, 9,31 MB) puntúa fronteras de palabra durante la búsqueda por haz sin sesgo de borrado. El rescorer de segunda pasada es un decoder Transformer Pre-LN de 6 capas (d=384, 8 cabezas, FFN=1536) que puntúa los 16 candidatos del haz en una única pasada paralela con pesos w_p1=1.0, w_aed=0.30 y w_len=0.20.

## Capacidades

- Reconocimiento automático del habla en turco con CTC y decodificación por haz o greedy.
- Transcripción fiable de dígitos y entidades habladas (números de teléfono, códigos de verificación, números de identidad), con 100 % de coincidencia exacta en dígitos en el conjunto de evaluación de 551 muestras.
- Robustez ante telefonía de 8 kHz con ruido (G.711 a 6 dB SNR).
- Modo de dos pasadas con rescorer neural para reducir sustituciones sin alucinación autorregresiva.
- Cero alucinación en silencio (0 % en 100 muestras de silencio).
- Inferencia en CPU mediante ONNX Runtime con latencias de decenas de milisegundos.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Atención al cliente telefónica en turco: el modelo está entrenado específicamente con telefonía G.711 de 8 kHz y ruido a 6 dB, con un 21,60 % de WER en ese escenario, lo que lo hace adecuado para transcribir llamadas de centros de contacto sin infraestructura GPU.
- Verificación de identidad y códigos de un solo uso: la coincidencia exacta del 100 % en dígitos (551/551) permite transcribir números de identidad, códigos de verificación y números de cuenta con fiabilidad, como muestran los ejemplos de la model card.
- Transcripción en dispositivos edge: los 70,26 MB del encoder QInt8 y los 28,2 ms de latencia en CPU permiten ejecutar ASR local en dispositivos con recursos limitados sin conexión a la nube.
- Procesamiento por lotes de archivos de audio en servidores CPU: al no requerir GPU, se puede desplegar en flotas de CPU para transcribir grandes volúmenes de grabaciones turcas con ONNX Runtime.
- Sistemas de subtitulado o indexación de contenido en turco: la ventana de 40 ms por trama y el soporte de beam search permiten generar transcripciones con marcas temporales para búsqueda y accesibilidad.
- Análisis de llamadas para cumplimiento normativo: la baja tasa de alucinación en silencio (0 %) y la precisión en entidades facilitan la extracción de datos estructurados de conversaciones grabadas sin riesgo de inventar contenido.
- Integración en pipelines de voz a texto para asistentes en turco: el modo greedy a ~28 ms por clip permite respuestas de baja latencia en aplicaciones interactivas.

## Benchmarks y rendimiento

| Modelo / Modo de decodificacion | FLEURS-TR test (715) WER / CER | Telefonia 8 kHz G.711 6 dB (715) WER / CER | Entidades y digitos hablados (551) WER / CER | Coincidencia exacta de digitos | Alucinacion en silencio (100) | Latencia CPU (Enc + Rescore) |
|---|---:|---:|---:|---:|---:|---:|
| Nano Conformer TR v3 (9,8 M, 11,7 MB INT8) | 26,90 % / — | — | 6,10 % / — | 97,6 % | 0 % | ~14 ms |
| Nano Conformer TR v5 (38,0 M + 10,0 M, 54,0 MB INT8, 2-Pass) | 17,57 % / 4,58 % | 29,89 % / 10,21 % | 2,16 % / 0,66 % | 100,0 % | 0 % | 23,5 + 27,5 ms |
| v6 Stage 1 Plain CTC Greedy (sin cabeza / sin LM) | 15,64 % / 3,88 % | 25,26 % / 7,63 % | 2,04 % / 0,43 % | 100,0 % | 0 % | ~26 ms |
| v6 Single-Pass Greedy (71,3 MB CPU QInt8) | 14,14 % / 3,62 % | 23,22 % / 7,46 % | 5,29 % / 2,06 % | 99,7 % | 0 % | 28,2 ms |
| v6 Pass-1 Beam-16 (71,3 MB CPU QInt8) | 13,51 % / 3,60 % | 22,02 % / 7,28 % | 3,10 % / 0,91 % | 99,7 % | 0 % | 28,2 ms + beam |
| v6 2-Pass Rescore (87,6 MB CPU QInt8, por defecto) | 12,94 % / 3,42 % | 21,60 % / 7,08 % | 2,99 % / 0,94 % | 100,0 % (551/551) | 0 % | 28,2 + 39,7 ms |

Según la model card, la cuantización QInt8 por canal iguala o mejora el rendimiento en BF16 sobre GPU en todos los conjuntos de evaluación (12,94 % frente a 13,01 % en FLEURS; 21,60 % frente a 21,70 % en telefonía 8 kHz a 6 dB; 2,99 % frente a 3,18 % en entidades habladas; 100,0 % en dígitos exactos).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el encoder FP32 (251 MB) y el rescorer QInt8 (16,27 MB) caben holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU con ONNX Runtime.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU), con script `transcribe_onnx.py` y modos `greedy`, `beam` y `rescore`; también existen checkpoints PyTorch (`pytorch_model.pt`, `pytorch_rescorer.pt`).
- Latencia y throughput: 28,2 ms de encoder más 39,7 ms de rescoring en CPU QInt8 para el modo por defecto; ~26 ms en modo greedy CTC puro; ~14 ms en la versión v3 de 9,8 M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLEURS-TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nano Conformer TR v6 | 65,64 M + 14,40 M | No disponible (ASR) | 12,94 % WER / 3,42 % CER | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| Nano Conformer TR v5 | 38,0 M + 10,0 M | No disponible (ASR) | 17,57 % WER / 4,58 % CER | Apache 2.0 | Hugging Face (mismo autor) |
| Nano Conformer TR v3 | 9,8 M | No disponible (ASR) | 26,90 % WER | Apache 2.0 | Hugging Face (mismo autor) |
| Whisper-Large-v3-Turbo | No disponible en la informacion | No disponible | Usado como profesor de destilacion; sin resultados propios en la ficha | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- El modelo solo soporta turco; no se ha evaluado en otros idiomas.
- El rendimiento en telefonía ruidosa (21,60 % WER a 6 dB) es notablemente peor que en audio limpio (12,94 % WER en FLEURS-TR), por lo que en entornos muy ruidosos la precisión cae.
- La coincidencia exacta de dígitos es del 100 % en el conjunto de 551 muestras, pero el WER en entidades habladas es del 2,99 %, lo que implica errores en palabras que rodean a las entidades.
- El modo de dos pasadas añade 39,7 ms de latencia sobre los 28,2 ms del encoder; en aplicaciones de tiempo real estricto puede ser preferible el modo greedy, con mayor WER (14,14 %).
- La tabla PMI de 4-gram (9,31 MB) y las cabezas de contexto de etiquetas son componentes específicos del turco; no son reutilizables para otros idiomas.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, al tratarse de un modelo de ASR.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento sintéticos.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/nano-conformer-tr
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

# alisharjeell/SilentWhisper2

## Resumen

Silent Whisper 2 es un paquete de modelos ONNX cuantizados en INT8 para lectura labial (lip-reading) y reconocimiento de habla silenciosa o susurrada en inglés, desarrollado por Ali Sharjeell dentro del proyecto Kespora. No es un modelo de lenguaje generativo al uso, sino un sistema híbrido de reconocimiento visual y acústico que combina un encoder visual Conformer de 12 capas con cabeza CTC, un decoder Transformer de atención de 6 capas, un encoder/decoder acústico Faint-Whisper-Tiny de 39M de parámetros y un modelo de lenguaje SmolLM2-360M en INT8 para re-puntuación contextual y fusión audio-visual.

El objetivo es permitir dictado silencioso 100 % local y en tiempo real sobre CPU en Windows, sin micrófono en el modo puramente visual. El repositorio ocupa aproximadamente 0,7 GB y se distribuye como ficheros ONNX listos para `onnxruntime`, con verificación SHA-256. Su relevancia radica en que demuestra que es viable ejecutar lectura labial y reconocimiento de susurros en hardware de consumo sin GPU, con mejoras sustanciales frente a la versión 1 (por ejemplo, de 19,28 % a 11,23 % de WER en LRS3 Unseen Dev).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Conformer visual (12 capas) + Transformer decoder (6 capas) + Faint-Whisper-Tiny acústico (39M) + SmolLM2-360M para rescoring |
| Parámetros totales | No disponible (desglose por componente: encoder visual 230,7 MB INT8, decoder 80,7 MB INT8, acústico 39M, LM 360M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 per-channel (cabezas en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) + tokenizers JSON |

## Arquitectura y entrenamiento

El sistema se compone de cuatro bloques ejecutados sobre `onnxruntime` en CPU. El encoder visual es un Conformer de 12 capas con cabeza CTC de 5.049 tokens (vocabulario SentencePiece visual), cuantizado en INT8 por canal con cabezas en FP32. El decoder es un Transformer de atención de 6 capas que aplica puntuación de prefijos CTC in-beam según el método de Watanabe. Para la parte acústica se emplea un Faint-Whisper-Tiny de 39M de parámetros, afinado con un filtro paso alto a 180 Hz y procesado DSP de fricativas entre 1,5 y 6,5 kHz, orientado a susurros tenues. Finalmente, SmolLM2-360M en INT8 actúa como modelo de lenguaje local para re-puntuación contextual y fusión audio-visual.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los benchmarks publicados sugieren entrenamiento y evaluación sobre LRS3 (TED) y grabaciones propias con webcam de portátil, incluyendo clips silenciosos sin voz. La innovación principal es la combinación de un motor visual puro con un motor acústico de susurros tenues y un LM de rescoring, todo cuantizado a INT8 para ejecución local en CPU.

## Capacidades

- Reconocimiento de habla visual (lectura labial) en inglés a partir de vídeo.
- Reconocimiento de susurros tenues y voz de baja intensidad mediante el encoder acústico Faint-Whisper-Tiny.
- Fusión audio-visual para mejorar la precisión cuando hay señal de audio débil.
- Re-puntuación contextual de hipótesis mediante SmolLM2-360M.
- Decodificación CTC con puntuación de prefijos in-beam.
- Ejecución 100 % local en CPU con `onnxruntime` (sin GPU ni conexión a red).
- Orientado a aplicaciones de dictado en tiempo real en Windows.
- No soporta tool calling, agentes, visión general ni otros idiomas distintos del inglés.

## Casos de uso

- Dictado silencioso en entornos ruidosos: el modo puramente visual permite transcribir lo que el usuario articula sin emitir sonido, útil en oficinas abiertas, bibliotecas o salas de reunión donde hablar no es viable.
- Accesibilidad para personas con discapacidad vocal: usuarios que no pueden producir voz audible pero sí articular palabras pueden dictar texto a aplicaciones de escritorio mediante la webcam.
- Comunicación en entornos con requisitos de privacidad: al ejecutarse 100 % en local sobre CPU, ningún fotograma ni audio sale del equipo, lo que encaja en contextos sanitarios, legales o industriales con datos sensibles.
- Transcripción de susurros en grabaciones de baja intensidad: el bloque Faint-Whisper-Tiny, con filtro HPF a 180 Hz y DSP de fricativas, reduce el WER de 66,92 % a 41,15 % en susurros a -22 dB con SNR de 4 dB frente a tiny.en estándar.
- Integración en aplicaciones de escritorio Windows: el paquete ONNX puede incrustarse en apps nativas mediante `onnxruntime` sin dependencias de GPU, facilitando la distribución a usuarios finales.
- Investigación en reconocimiento visual del habla: los pesos y el pipeline sirven como línea base reproducible para experimentos de lip-reading en CPU, con métricas publicadas sobre LRS3 y clips propios de webcam.
- Sistemas de control por voz silenciosa: en cabinas, quirófanos o entornos industriales donde el micrófono no es fiable, la lectura labial con fusión audio-visual ofrece una vía alternativa de entrada.

## Benchmarks y rendimiento

| Benchmark | Silent Whisper 1 (v1.0.1) | Silent Whisper 2 (v2.0.0) | Mejora |
|---|---:|---:|---:|
| LRS3 Unseen Dev (TED) | 19,28 % WER | 11,23 % WER | -8,05 pp (-41,7 % errores) |
| LRS3 Held-Out Test (561 clips) | 29,45 % (176 exact) | 27,19 % (233 exact) | -2,26 pp (+32 % clips exactos) |
| Webcam real silenciosa `p3` (80 clips sin voz) | 54,49 % (7/80 exact) | 44,94 % (21/80 exact) | -9,55 pp (3× clips exactos) |
| Webcam portátil, frases no vistas (silencio puro) | ~60 %+ WER | 39,30 % WER | -21+ pp |
| Webcam portátil, frases no vistas (faint whisper boost) | N/A | 25,74 % WER (51,2 % exact) | Nuevo motor audio-visual |
| Susurro tenue ruidoso portátil (-22 dB, SNR 4 dB) | 66,92 % (tiny.en stock) | 41,15 % WER | -25,77 pp |

## Requisitos de hardware

- Inferencia en CPU: el paquete está diseñado y cuantizado en INT8 para ejecutarse en CPU sin GPU, con un tamaño total de ~708 MB en disco.
- VRAM: no requiere VRAM; el consumo es de RAM del sistema (no se especifica la cifra exacta en la información disponible).
- GPU recomendadas: no aplica; el objetivo declarado es CPU.
- Compatibilidad con GPU de consumo: no es el caso de uso previsto, aunque ONNX Runtime podría ejecutar los grafos en GPU si se dispone de proveedor compatible (no documentado).
- Opciones de despliegue: `onnxruntime` (librería declarada), con aplicación de escritorio Windows distribuida vía instalador en GitHub Releases.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona "tiempo real" en CPU como objetivo de diseño.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silent Whisper 2 | Lip-reading + susurro (ONNX INT8) | No disponible (componentes: 39M acústico + 360M LM + encoder/decoder visuales) | No disponible | MIT | Hugging Face + GitHub |
| Whisper tiny.en (stock) | ASR acústico | ~39M | 30 s de audio | MIT | OpenAI / Hugging Face |
| Auto-AVSR / AV-HuBERT | Lip-reading / AVSR | No disponible en la información | No disponible | Variable | Investigación |
| LRS3 baselines (Conformer CTC) | Lip-reading | No disponible | No disponible | Variable | Papers |

La comparativa más directa en la información disponible es frente a Whisper tiny.en estándar, donde Silent Whisper 2 reduce el WER en susurros tenues de 66,92 % a 41,15 %. Frente a Silent Whisper 1, la mejora es consistente en todos los benchmarks publicados.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El WER en condiciones reales de webcam sigue siendo alto (39,30 % en silencio puro y 44,94 % en el hablante `p3`), lo que limita su uso en producción sin revisión humana.
- El rendimiento depende fuertemente de la calidad de la imagen, la iluminación y el ángulo de la cara; la model card no documenta robustez frente a oclusiones o movimiento.
- No hay información sobre sesgos demográficos, de género o de acento en el conjunto de entrenamiento.
- Riesgo de alucinación textual por parte del LM de rescoring (SmolLM2-360M) al corregir hipótesis ambiguas; conviene validar en dominios específicos.
- La licencia MIT permite uso comercial, pero el proyecto se distribuye como app de escritorio para Windows; el soporte en Linux o macOS no está documentado.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopción muy temprana y poca validación externa.
- No se especifican requisitos mínimos de CPU ni latencias medidas, por lo que el rendimiento en tiempo real debe verificarse en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/alisharjeell/SilentWhisper2
- GitHub del proyecto: https://github.com/AliSharjeell/SilentWhisper
- Instalador Windows v2.0.0: https://github.com/AliSharjeell/SilentWhisper/releases/tag/v2.0.0
- Sitio web: https://kespora.co

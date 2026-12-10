# ekremcet/tiny-voice-anon-tr

## Resumen

Tiny Voice Anon TR es un modelo ONNX de anonimización de voz para turco, desarrollado por el usuario ekremcet, que combina un cuello de botella acústico libre de hablante con un renderizador TTS sintético. El sistema elimina la huella biométrica del hablante (voiceprint) y sustituye la información personal hablada (PII) por un tono de censura de 1 kHz, de modo que el audio resultante no es vinculable con la persona original. Está pensado para el cumplimiento del reglamento turco de protección de datos (KVKK), que clasifica la voz cruda como dato personal biométrico.

El componente principal es un encoder Conformer de 10 capas con 13,31 millones de parámetros, cuantizado a INT8 en un archivo ONNX de 14,71 MB, que predice fonemas IPA turcos, acentuación léxica y máscaras de PII a 25 Hz en una sola pasada. La reconstrucción del audio se delega en el modelo TTS externo `wite-tech/clarvia-tts-tiny` (20 MB ONNX), que sintetiza una voz genérica entre diez disponibles (cinco masculinas y cinco femeninas). El conjunto corre a 102,8 veces tiempo real en CPU, lo que lo hace viable en navegador y dispositivos edge.

Su relevancia actual radica en que ofrece anonimización biométrica real (no solo bleeping de palabras) con un coste computacional mínimo y licencia Apache 2.0, un perfil poco común en el ecosistema de privacidad del habla, dominado por soluciones propietarias o mucho más pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) de 10 capas Macaron + TTS externo para renderizado |
| Parametros totales | 13,31 M (encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en ventanas; sin límite de contexto textual documentado) |
| Tipos de cuantizacion | INT8/UINT8 (encoder_quantized.onnx, encoder_int8.onnx), FP32 (encoder.onnx) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El encoder es un Conformer de 10 capas con dimensión oculta d=256, convoluciones depthwise Conv1d de kernel 15 y regularización CTC intermedia. Recibe características Log-Mel de 80 bins con CMVN a 16 kHz y hop de 160, y produce tres salidas sincronizadas a 25 Hz: logits de fonemas (57 clases: 56 símbolos IPA turcos más el blank de CTC), logits de acento léxico (2 clases) y logits de máscara PII a nivel de frame (2 clases). La clave del diseño es el cuello de botella discreto de fonemas: al forzar la representación a símbolos IPA discretos, no atraviesan ni el timbre del hablante, ni el tracto vocal, ni la línea base de tono. El renderizado posterior lo realiza `wite-tech/clarvia-tts-tiny`, que sintetiza una voz genérica a 24 kHz a partir de los fonemas y el acento, sin necesidad de G2P textual ni de Pyodide.

El entrenamiento utilizó 355.676 clips únicos de voz turca de fuentes públicas abiertas (FLEURS-TR train, Common Voice TR, ISSAI Turkish, YODAS2 TR, MediaSpeech TR, Alania CC-BY TR y Antalia TR), combinados con clips sintéticos multivotz de PII hablada con fronteras alineadas al milisegundo. Se aplicaron perturbaciones de velocidad y tono (0,88–1,12×), simulación de bandlimit telefónico a 8 kHz, ruido de fondo real (SNR 6–24 dB) y SpecAugment. No se usó audio privado ni de clientes.

## Capacidades

- Anonimización biométrica de voz: elimina la huella del hablante mediante un cuello de botella de fonemas discretos, con EER biométrico que pasa de 20,83 % a 80,00 % tras la anonimización.
- Detección y censura de PII hablada: enmascara a nivel de frame las categorías PERSON, TCKN, PHONE, ADDRESS, PLATE, DATE_OF_BIRTH, ACCOUNT_NO y SECRET, sustituyéndolas por un tono de censura de 1 kHz.
- Reconocimiento fonético turco: salida de fonemas IPA a partir de audio, con Phone Error Rate del 7,15 % en FLEURS-TR test.
- Predicción de acento léxico turco alineado a frame.
- Generación de audio anonimizado a 24 kHz mediante TTS sintético con diez voces genéricas (male_1..5, female_1..5).
- Ejecución en navegador y edge: formato ONNX con runtime ligero, sin dependencia de GPU.
- Sin soporte de tool calling, agentes, visión ni audio de entrada distinto del habla turca.

## Casos de uso

- Cumplimiento KVKK en centros de atención telefónica: el modelo procesa grabaciones de llamadas y devuelve audio anonimizado con voz sintética y PII censurada, de modo que las grabaciones almacenadas dejan de ser dato biométrico y pueden retenerse o compartir con menor exposición legal.
- Publicación de datasets de voz turca: permite liberar corpus de habla sin exponer la identidad de los hablantes, sustituyendo la voz original por una de las diez voces sintéticas y eliminando nombres, TCKN y teléfonos hablados.
- Transcripción con privacidad en pipelines ASR: al eliminar la PII hablada antes de cualquier proceso posterior, se reduce el riesgo en la cadena de transcripción y en el envío de audio a servicios externos.
- Procesamiento en navegador para aplicaciones de salud o banca: al correr a 102,8× tiempo real en CPU y en formato ONNX, puede integrarse en el cliente sin enviar audio crudo al servidor.
- Anonimización de material para investigación lingüística: investigadores pueden compartir muestras de habla turca con fonética preservada (los fonemas se mantienen) pero sin voiceprint, útil para estudios fonéticos y de acento.
- Enmascarado de PII en asistentes de voz y kioscos: el modelo puede insertarse en la ruta de audio de un asistente para censurar datos sensibles antes de que el audio se almacene o se reenvíe.
- Modo híbrido de alta precisión: para grabaciones ruidosas, encadenar `ekremcet/moonshine-tiny-tr` → `ekremcet/tiny-pii-tr` → `wite-tech/clarvia-tts-tiny` para maximizar fidelidad de transcripción y precisión de 12 clases KVKK.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---:|---|
| Tamano encoder INT8 ONNX | 14,71 MB | 52,40 MB en FP32; paridad dinámica exacta (8,73e-05) |
| Velocidad encoder en CPU | 397,4× RT | Pasada única Log-Mel 80 bins → fonemas + acento + PII |
| Velocidad extremo a extremo en CPU | 102,8× RT | ~97 ms de CPU para un clip turco de 10 segundos |
| EER espectral biometrico (orig → anon) | 20,83 % → 80,00 % | FLEURS-TR test sellado (738 clips, female_4); no vinculable |
| Recall de spans de PII hablada | 100,00 % | 467 spans no vistos: nombres, TCKN, teléfonos, direcciones, matrículas, PINs |
| F1 de frame de PII / FPR en limpio | 99,84 % / 0,00 % | Cero pitidos falsos en clips limpios |
| Phone Error Rate en habla real (FLEURS-TR test) | 7,15 % | Cuello de botella CTC acústico-a-IPA directo de 13,3 M |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el encoder INT8 ocupa 14,71 MB y el TTS externo 20 MB, por lo que el conjunto cabe holgadamente en memoria de cualquier dispositivo.
- GPU recomendadas: no necesarias; el modelo está optimizado para CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja significativa frente a CPU para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU de gama baja y en navegador.
- Opciones de despliegue: ONNX Runtime (Python), WebAssembly/Pyodide para navegador, integración con el helper `anonymize.py` incluido en el repo.
- Latencia y throughput: 397,4× tiempo real en CPU para el encoder y 102,8× tiempo real extremo a extremo con el TTS; ~97 ms de CPU para un clip de 10 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voice-anon-tr | 13,31 M (encoder) | No disponible | Anonimización biométrica + PII hablada, turco | Apache 2.0 | Hugging Face |
| moonshine-tiny-tr | No disponible | No disponible | ASR turco ligero (modo híbrido) | No disponible | Hugging Face |
| tiny-pii-tr | No disponible | No disponible | Detección de PII turca (modo híbrido) | No disponible | Hugging Face |
| clarvia-tts-tiny | No disponible (20 MB ONNX) | No disponible | TTS sintético para renderizado | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de anonimización de voz de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta turco; no hay evidencia de funcionamiento en otros idiomas.
- El EER biométrico tras anonimización es del 80,00 %, no del 100 %; existe un margen residual de vinculabilidad que conviene evaluar en despliegues de alto riesgo.
- El recall de PII del 100 % se midió sobre 467 spans no vistos; en dominios muy distintos (jerga, nombres poco frecuentes, acentos atípicos) el rendimiento puede degradarse.
- El modo de alta precisión requiere encadenar tres modelos adicionales, lo que incrementa la latencia y la complejidad operativa.
- La calidad del audio anonimizado depende del TTS externo `wite-tech/clarvia-tts-tiny`; no es una voz natural del hablante, sino una voz sintética genérica.
- Riesgo de alucinación en la detección de PII: falsos positivos generarían pitidos de censura sobre audio limpio, aunque el FPR medido en limpio es del 0,00 %.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento KVKK final depende de la implementación completa y de la evaluación de riesgos del responsable del tratamiento.
- El modelo no realiza transcripción textual ni comprensión semántica; su salida es audio anonimizado o representaciones fonéticas.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/tiny-voice-anon-tr
- TTS de renderizado: https://huggingface.co/wite-tech/clarvia-tts-tiny
- ASR para modo híbrido: https://huggingface.co/ekremcet/moonshine-tiny-tr
- Detector de PII para modo híbrido: https://huggingface.co/ekremcet/tiny-pii-tr

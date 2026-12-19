# ekremcet/tiny-voice-anon-tr

## Resumen

Tiny Voice Anon TR (`ekremcet/tiny-voice-anon-tr`) es un anonimizador de voz biométrico y redactor de PII hablada para turco, orientado al cumplimiento de la KVKK (ley turca de protección de datos personales). Lo desarrolla el autor ekremcet y se distribuye como un encoder Conformer de 10 capas en ONNX cuantizado a INT8 de 14,71 MB, con 13,31 millones de parámetros. Su función es eliminar la huella biométrica del hablante y sustituir la información personal pronunciada (teléfonos, TCKN, IBAN, matrículas, direcciones) por un tono de censura de 1 kHz.

El modelo resuelve un problema concreto: enmascarar solo los datos hablados no basta si la voz original sigue siendo identificable. Para evitarlo, el encoder proyecta el audio en un cuello de botella acústico de fonemas IPA discretos (56 símbolos turcos más el blank de CTC), de modo que ni el timbre ni la línea base de tono del hablante atraviesan la salida. La reconstrucción se delega en un TTS sintético externo (`wite-tech/clarvia-tts-tiny`), con voces genéricas sin huella real.

Es relevante por su tamaño extremadamente reducido y su velocidad en CPU: 397,4× tiempo real en el encoder y 102,8× en el pipeline completo, lo que permite despliegue en navegador o dispositivos edge sin GPU. El repo ocupa 0,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (Macaron) de 10 capas, encoder acústico con salida multi-cabecera (fonemas, acento léxico, máscara de PII) |
| Parametros totales | 13,31 M (encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio por frames; ventana de 25 Hz de salida) |
| Tipos de cuantizacion | INT8 dinámica (14,71 MB) y FP32 (52,40 MB) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/encoder_quantized.onnx`) |

## Arquitectura y entrenamiento

El encoder es un Conformer Macaron de 10 capas con dimensión `d=256` y convoluciones depthwise `Conv1d` de kernel 15. Toma características Log-Mel de 80 bins con CMVN a 16 kHz y `hop=160`, y produce en una sola pasada tres salidas sincronizadas a 25 Hz: `phone_logits` (`[B, T, 57]`, 56 símbolos IPA turcos más blank de CTC), `stress_logits` (`[B, T, 2]` para acento léxico) y `pii_logits` (`[B, T, 2]` para máscara de PII a nivel de frame). La innovación principal es el cuello de botella de fonemas discretos: al no propagar timbre ni tono, la identidad del hablante se destruye por diseño.

El pipeline completo empareja el encoder con `wite-tech/clarvia-tts-tiny` (20 MB ONNX, 10 voces sintéticas `male_1..5` / `female_1..5`), que recibe los segmentos seguros de fonemas y acento y genera audio anonimizado a 24 kHz. Los tramos de PII se sustituyen por un tono de censura de 1 kHz. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Existe un modo híbrido de alta precisión que encadena `ekremcet/moonshine-tiny-tr` → `ekremcet/tiny-pii-tr` → `clarvia-tts-tiny`.

## Capacidades

- Anonimización biométrica de voz: elimina la huella del hablante mediante cuello de botella de fonemas IPA.
- Redacción de PII hablada en turco: `PERSON`, `TCKN`, `PHONE`, `ADDRESS`, `PLATE`, `DATE_OF_BIRTH`, `ACCOUNT_NO`, `SECRET`, sustituidos por tono de 1 kHz.
- Predicción de acento léxico turco a nivel de frame.
- Reconocimiento acústico a fonemas IPA (Phone Error Rate del 7,15% en FLEURS-TR test).
- Ejecución en CPU y en navegador (ONNX, sin GPU, sin Pyodide ni G2P de texto).
- Salida de audio anonimizado a 24 kHz mediante TTS sintético externo.
- No dispone de tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Cumplimiento KVKK en centros de atención telefónica: el pipeline anonimiza grabaciones de llamadas antes de almacenarlas o enviarlas a terceros, eliminando voz biométrica y PII hablada en una sola pasada.
- Redacción de grabaciones para entrenamiento de ASR: permite publicar datasets de audio turco sin exponer identidades ni datos personales, manteniendo la inteligibilidad del contenido.
- Despliegue en navegador para grabación de voz del usuario: al correr en ONNX sobre CPU a 102,8× tiempo real, puede integrarse en una web que anonimice localmente antes de subir el audio.
- Procesamiento en edge para dispositivos de atención al cliente: con 14,71 MB INT8 cabe en dispositivos con recursos limitados y procesa audio en tiempo real sin conexión.
- Anonimización de audios médicos o legales: los tramos con TCKN, IBAN o direcciones se censuran con tono, útil para expedientes que deben compartirse entre departamentos.
- Filtrado previo en pipelines de transcripción: como etapa anterior a un ASR, reduce el riesgo de que datos sensibles lleguen a modelos de terceros.
- Evaluación de privacidad en investigación: sirve como referencia para medir EER biométrico antes y después de la anonimización.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---:|---|
| Tamano encoder INT8 ONNX | 14,71 MB | 52,40 MB FP32, paridad dinámica 8,73e-05 |
| Velocidad encoder en CPU | 397,4× RT | Una pasada Log-Mel 80 bins → fonemas + acento + PII |
| Velocidad extremo a extremo en CPU | 102,8× RT | ~97 ms para un clip turco de 10 s con `clarvia-tts-tiny` |
| EER espectral biométrico (orig → anon) | 20,83% → 80,00% | FLEURS-TR test sellado (738 clips, `female_4`) |
| Recall de tramos de PII hablada | 100,00% | 467 tramos no vistos |
| Frame F1 de PII / FPR en audio limpio | 99,84% / 0,00% | Sin pitidos falsos en clips limpios |
| Phone Error Rate en voz real | 7,15% | FLEURS-TR test, Conformer CTC 13,3 M |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el encoder INT8 ocupa 14,71 MB y el TTS externo 20 MB, por lo que cabe en memoria de cualquier dispositivo.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU.
- Cabe en GPU consumer: sí, aunque no es necesario; también en CPU y navegador.
- Opciones de despliegue: ONNX Runtime (Python), ejecución en navegador vía ONNX, despliegue en edge.
- Latencia y throughput: ~97 ms en CPU para un clip de 10 s (102,8× tiempo real extremo a extremo); 397,4× RT solo en el encoder.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de anonimización de voz turca con cuantización INT8 y despliegue en edge. Como referencia del ecosistema del propio autor, el modo híbrido de alta precisión compone `ekremcet/moonshine-tiny-tr` (21,45 MB), `ekremcet/tiny-pii-tr` (13,54 MB) y `wite-tech/clarvia-tts-tiny` (20 MB), pero no se dispone de datos de benchmarks de esos componentes para compararlos directamente.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente para turco; no se garantiza su funcionamiento en otros idiomas.
- El EER biométrico tras anonimización es del 80,00%, no del 100%; existe un margen residual de vinculabilidad.
- La reconstrucción depende de un TTS externo (`wite-tech/clarvia-tts-tiny`); sin él, el encoder solo produce fonemas, acento y máscara de PII.
- En grabaciones ruidosas del mundo real, el autor recomienda el modo híbrido de alta precisión para máxima fidelidad y cobertura de 12 clases KVKK.
- No se detallan sesgos conocidos ni datos de entrenamiento en la información disponible.
- Riesgo de alucinación en la clasificación de PII: aunque el FPR en audio limpio es del 0,00%, no hay datos sobre falsos positivos en condiciones de ruido.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta; es un proyecto reciente sin adopción consolidada.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/tiny-voice-anon-tr
- Demo interactiva: https://ekrcet.com/voice-anon/
- TTS sintético emparejado: https://huggingface.co/wite-tech/clarvia-tts-tiny
- Componente híbrido ASR: https://huggingface.co/ekremcet/moonshine-tiny-tr
- Componente híbrido PII: https://huggingface.co/ekremcet/tiny-pii-tr

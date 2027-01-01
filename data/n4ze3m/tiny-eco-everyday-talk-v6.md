# n4ze3m/tiny-eco-everyday-talk-v6

## Resumen

Tiny Eco · Everyday Talk v6 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por n4ze3m, con 14.880.830 parámetros y una arquitectura basada en CTC (Connectionist Temporal Classification). Está diseñado para transcribir turnos completos de micrófono a partir de audio mono de 16 kHz, devolviendo texto en minúsculas. Se distribuye en formato ONNX y también incluye pesos en PyTorch para su uso con el lector Tiny Eco.

El modelo se presenta como una actualización de la serie Tiny Eco orientada a asistentes de voz: incorpora un helper de micrófono que realiza votación de transcripciones a distintas velocidades de reproducción para mejorar la precisión en comandos aislados. Según la model card, en el conjunto Tiny Duo reconoció exactamente 3.619 de 4.074 comandos (frente a 3.596 de la versión v5), y en 8.261 clips de conversación con relleno el WER bajó del 30,48 % al 30,10 %. La licencia Apache 2.0 y su tamaño reducido (repo de 0,2 GB) lo hacen relevante para despliegues locales en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC (reconocimiento automático del habla), con grafo ONNX y pesos PyTorch |
| Parámetros totales | 14.880.830 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada en turnos de micrófono; ventana de ejemplo de 200 frames × 80 bandas log-mel) |
| Tipos de cuantización | FP16 (grafo por defecto: pesos FP16, cómputo FP32); grafo FP32; sin grafo INT8 en esta versión |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos fp16/fp32) + `head.bin`, `model.json`, `words.tsv.gz`, `context.bin`; PyTorch (`mic_front.pt`, `tiny-eco.pt`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC de 14,88 millones de parámetros que opera sobre audio mono de 16 kHz y produce transcripciones en minúsculas. La distribución incluye dos grafos ONNX (uno por defecto con pesos FP16 y cómputo FP32, y otro FP32) que comparten los ficheros auxiliares `head.bin`, `model.json`, `words.tsv.gz` y `context.bin`. En PyTorch, el cargador `load_everyday` compone el filtro entrenado en `mic_front.pt` con el reconocedor adaptado en `tiny-eco.pt`; cargar solo este último omite el filtro.

La model card describe que las ganancias de v6 provienen principalmente de los nuevos pesos en comandos aislados, mientras que la mejora en conversación se explica por la votación de transcripciones del helper de micrófono. Este helper aplica el filtro de tono y corrección de nivel de v5, recorta silencios y puede reintentar un turno corto con un recorte más ajustado; comprueba el recorte seleccionado a 0,96 veces la velocidad normal de lectura y, si los transcripts difieren, también a 1,04 veces, alineando palabras por distancia de edición y aceptando cambios respaldados por ambas lecturas adicionales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio mono de 16 kHz, orientado a turnos completos de micrófono.
- Transcripción en minúsculas mediante decodificación CTC con vocabulario abierto.
- Votación de transcripciones integrada en el helper de micrófono para mejorar la precisión en comandos cortos y habla rápida.
- Modo sin consenso (`{ consensus: false }`) para subtítulos provisionales o menor latencia de CPU.
- Ejecución local en navegador o Node mediante `onnxruntime-web` y el lector Tiny Eco.
- Integración con detección de actividad de voz (VAD): se pasa un turno completado con el audio de micrófono circundante a `transcribeTurn`.
- Verificación de integridad de pesos mediante `SHA256SUMS`.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Asistentes de voz locales: el modelo transcribe turnos completos de micrófono tras la detección de actividad de voz y aplica votación a distintas velocidades para reconocer comandos aislados con mayor exactitud (3.619 de 4.074 comandos exactos en Tiny Duo).
- Reconocimiento de comandos en dispositivos embebidos: con 14,88 millones de parámetros y grafos ONNX de 0,2 GB, puede ejecutarse en CPU o navegador mediante `onnxruntime-web` sin GPU dedicada.
- Subtitulado provisional de baja latencia: usando `{ consensus: false }` se obtienen transcripciones rápidas en CPU adecuadas para captions en tiempo real donde prima la latencia sobre la precisión.
- Transcripción de conversaciones cortas: el helper recorta silencios y reintenta turnos cortos con recortes ajustados, útil para notas de voz o mensajes breves en inglés.
- Integración en aplicaciones web: el lector Tiny Eco permite cargar los grafos ONNX en el navegador y transcribir audio de 16 kHz mono directamente en cliente, sin enviar datos a servidores.
- Evaluación de accesibilidad y dictado: el modelo produce texto en minúsculas y vocabulario abierto, adecuado para dictado en inglés en entornos con recursos limitados.

## Benchmarks y rendimiento

La model card reporta tasas de error de palabra (WER) en turnos de micrófono EdAcc (89.662 palabras de referencia, 122 hablantes, con 640 ms de silencio antes y 448 ms después de cada clip):

| Grupo | Clips | v5 | v6 sin votación | v5 con votación | v6 | Intervalo 95 % v6 − v5 (puntos) |
|---|---:|---:|---:|---:|---:|---:|
| Todos | 8.261 | 30,48 % | 30,55 % | 30,03 % | 30,10 % | −0,51 a −0,26 |
| 1–3 palabras | 2.551 | 57,33 % | 57,09 % | 56,81 % | 56,66 % | −1,37 a −0,03 |
| 4 o más palabras | 5.710 | 29,03 % | 29,12 % | 28,58 % | 28,66 % | −0,49 a −0,24 |
| Habla rápida | 1.947 | 33,10 % | 33,23 % | 32,54 % | 32,58 % | −0,77 a −0,28 |

Además, en el conjunto Tiny Duo de comandos, v6 reconoció exactamente 3.619 de 4.074 comandos, frente a 3.596 con v5. La model card indica que la diferencia en error de turnos cortos entre v6 y v5 con la misma votación fue pequeña e incierta (−0,49 a +0,17 puntos porcentuales). También se menciona un experimento con clips reales de EdAcc, AMI y Common Voice mezclados con condiciones simuladas de micrófono (condición silenciosa con ganancia 0,019; interferencia sintética de ventilador y zumbido), aunque la tabla correspondiente aparece incompleta en la información disponible. No se publican resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,2 GB y el modelo tiene 14,88 millones de parámetros, por lo que cabe holgadamente en memoria de CPU o GPU de gama baja.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución local en CPU y navegador con `onnxruntime-web`.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer actual, aunque no se documentan requisitos concretos.
- Opciones de despliegue: ONNX Runtime (grafo ONNX fp16 por defecto o fp32), `onnxruntime-web` en navegador, Node con el lector Tiny Eco (`read.mjs`) y PyTorch mediante el cargador `load_everyday`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card menciona que `{ consensus: false }` reduce la latencia de CPU frente al modo con votación, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Tiny Eco · Everyday Talk v6 | 14.880.830 | Audio mono 16 kHz, turnos de micrófono | WER 30,10 % en EdAcc (8.261 clips); 3.619/4.074 comandos exactos en Tiny Duo | Apache 2.0 | Hugging Face (ONNX + PyTorch) |
| Tiny Eco v5 | no disponible | Audio mono 16 kHz | WER 30,48 % en EdAcc; 3.596/4.074 comandos exactos | Apache 2.0 (según el repo del autor) | Hugging Face (rama archivada) |
| Tiny Eco v1 (caption model) | no disponible | Streaming | No disponible en esta ficha | Apache 2.0 (según el repo del autor) | Hugging Face |
| Whisper tiny (referencia de categoría) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con las versiones anteriores de la propia serie Tiny Eco; no se incluyen datos de modelos comparables de terceros.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- El WER en turnos de 1–3 palabras es alto (56,66 % en v6), por lo que la precisión en comandos muy cortos sigue siendo limitada.
- El habla silenciosa sigue siendo difícil según la model card (condición de ganancia 0,019).
- La versión v6 sin votación pierde algo de precisión en discursos públicos y grabaciones de sala muy cortas.
- Con votación activada en ambos modelos, v5 tenía una ligera ventaja en conversación global y v6 puntuaba algo mejor en respuestas cortas.
- Los intervalos de confianza usan 4.000 muestras bootstrap pareadas por hablante sin corrección por comparaciones múltiples; un grupo con pocos hablantes no permite establecer precisión para todos los acentos de ese grupo.
- Algunas grabaciones de evaluación ya se habían reportado en versiones anteriores, y se había evaluado previamente un ajuste de ganancia distinto que se descartó.
- No hay grafo INT8 en esta versión, lo que limita las opciones de cuantización.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible, pero al ser un modelo CTC de vocabulario abierto puede producir transcripciones plausibles pero incorrectas en audio ruidoso.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del código del lector Tiny Eco y del helper de micrófono en su repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/n4ze3m/tiny-eco-everyday-talk-v6
- Modelo original (caption model): https://huggingface.co/n4ze3m/tiny-eco-v1
- Rama archivada de v5: https://huggingface.co/n4ze3m/tiny-eco-v1/tree/32a49359dae4969f34fdd0433695af1534021ced/everyday-talk-v5
- Repositorio Tiny Eco: https://github.com/n4ze3m/tiny-eco

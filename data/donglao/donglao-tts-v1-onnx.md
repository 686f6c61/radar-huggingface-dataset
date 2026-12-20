# DongLao/DongLao-TTS-v1-onnx

## Resumen

DongLao-TTS v1 ONNX es la variante optimizada para inferencia en CPU de un sistema de síntesis de voz (text-to-speech) con clonación de voz zero-shot, desarrollado por DongLao. A partir de una muestra de audio de unos 5 segundos, el modelo genera voz en el timbre de cualquier hablante sin necesidad de reentrenamiento, y soporta vietnamita, inglés y frases con mezcla de ambos idiomas (code-switching).

La versión ONNX se apoya en un modelo student de 28,6 millones de parámetros que prescinde de PyTorch en tiempo de ejecución, con soporte de streaming y procesamiento por lotes. El autor reporta un TTFA (tiempo hasta el primer audio) inferior a 50 ms en modo streaming, velocidades de 18 a 28 veces el tiempo real sobre 4 hilos de CPU y un consumo de memoria de aproximadamente 430 MiB en ONNX.

Su relevancia actual radica en que demuestra que la clonación de voz zero-shot de calidad aceptable puede ejecutarse íntegramente en CPU, lo que reduce drásticamente los requisitos de infraestructura frente a modelos TTS basados en GPU. El repositorio incluye 655 voces sintéticas predefinidas y una licencia MIT permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo student derivado de DongLao-TTS-v1; la model card no detalla la arquitectura interna) |
| Parámetros totales | 28,6 M (versión student) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX y GGUF (mencionados en la model card) |
| Idiomas soportados | Vietnamita (vi), inglés (en) y mezcla vi-en |
| Licencia | MIT |
| Formato de pesos | ONNX (este repositorio); GGUF en variantes alternativas |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (transformer, difusión o híbrido). Sí indica que existen dos variantes: un modelo student de 28,6 M de parámetros, ligero y rápido, usado por defecto, y un modelo teacher de mayor calidad. Esta distribución es ONNX del student, derivada del modelo base DongLao-TTS-v1.

El entrenamiento se realizó sobre dos datasets propios: DongLaoAudio-Vi-5000h (5.000 horas de vietnamita) y DongLaoAudio-Vi-En-2000h (2.000 horas de vietnamita-inglés). No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

Entre las innovaciones destacables, la model card menciona la clonación de voz zero-shot a partir de 5 segundos de audio, el soporte nativo de code-switching vi-en, la inferencia en CPU sin PyTorch y una opción de salida a 48 kHz mediante el módulo DongLao-AudioSR (que por defecto produce 24 kHz).

## Capacidades

- Síntesis de voz a partir de texto en vietnamita, inglés y frases con mezcla de ambos idiomas.
- Clonación de voz zero-shot: genera voz en el timbre de cualquier hablante a partir de una muestra de 3 a 10 segundos (se usan hasta 5 segundos, cortados en pausas naturales).
- Streaming de audio con TTFA inferior a 50 ms según el autor.
- Procesamiento por lotes (batch) además de streaming.
- Voces predefinidas: 655 voces sintéticas incluidas en el paquete `donglaotts`, filtrables por idioma, género y región (norte, centro, sur de Vietnam).
- Ejecución en CPU sin PyTorch; también disponible en GPU.
- Salida opcional a 48 kHz mediante DongLao-AudioSR.
- Persistencia de voice prompts en disco (archivos `.npy`) para reutilización.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la muestra de referencia.

## Casos de uso

- Atención al cliente automatizada en vietnamita: el modelo permite generar respuestas habladas con una voz de marca consistente usando un voice prompt guardado, y su ejecución en CPU abarata el despliegue en centros de llamadas con infraestructura limitada.
- Asistentes de voz bilingües vi-en: el soporte nativo de code-switching permite leer instrucciones que mezclan ambos idiomas (por ejemplo, manuales técnicos o tutoriales) sin cambiar de modelo.
- Audiolibros y contenido narrado: con 655 voces predefinidas y clonación zero-shot, se puede asignar una voz distinta a cada personaje o sección sin grabar locuciones.
- Accesibilidad y lectura de pantalla: la inferencia en CPU con streaming y TTFA bajo permite integrar el modelo en aplicaciones de escritorio o móviles que lean texto en tiempo real sin GPU.
- Generación de avisos y notificaciones personalizadas: el modelo puede sintetizar mensajes cortos en lote (por ejemplo, recordatorios bancarios o de salud) con la voz del cliente o una voz institucional.
- Doblaje y localización de vídeo: la clonación de voz permite doblar contenido en vietnamita o inglés manteniendo el timbre del hablante original, con la opción de 48 kHz para mayor fidelidad.
- Prototipado de interfaces conversacionales: al no requerir PyTorch ni GPU, es adecuado para entornos de desarrollo y pruebas rápidas en portátiles o contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de rendimiento de inferencia (TTFA inferior a 50 ms en streaming, 18-28x tiempo real en 4 hilos de CPU, 87-178 MiB de RAM en GGUF y aproximadamente 430 MiB en ONNX), pero no resultados de calidad como MOS, WER o comparativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; no se especifica para modo GPU.
- Memoria RAM: aproximadamente 430 MiB en ONNX y 87-178 MiB en GGUF según la model card.
- GPU recomendadas: no disponible (el modelo está optimizado para CPU; la model card menciona soporte GPU sin detallar modelos).
- Cabe en cualquier CPU moderna de consumo con 4 hilos; no requiere GPU de consumo.
- Opciones de despliegue: paquete `donglaotts[onnx]` (inferencia en Python sin PyTorch), variantes GGUF en C++, y el repositorio GitHub del proyecto incluye REST API y interfaz web.
- Latencia y throughput: TTFA inferior a 50 ms en streaming; 18-28 veces el tiempo real sobre 4 hilos de CPU (condiciones de medición detalladas en la sección de velocidad de la model card).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de comparativas con otros sistemas TTS como XTTS, F5-TTS o Kokoro. La siguiente tabla recoge únicamente los datos conocidos de este modelo:

| Modelo | Parámetros | Idiomas | Licencia | Ejecución en CPU |
|---|---|---|---|---|
| DongLao-TTS v1 ONNX (student) | 28,6 M | vi, en | MIT | Sí, sin PyTorch |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al entrenarse con datasets propios de vietnamita e inglés, es previsible un rendimiento inferior en otros idiomas y en acentos no representados.
- Riesgo de alucinación en audio: no se han publicado métricas de fidelidad; la calidad de la voz clonada depende directamente de la muestra de referencia (ruido, reverberación o música de fondo se transfieren a la salida).
- El modelo solo soporta vietnamita e inglés; no hay indicación de soporte para castellano.
- La muestra de referencia debe ser de una sola persona, de 3 a 10 segundos y con consentimiento explícito del hablante; el uso indebido de clonación de voz plantea riesgos legales y éticos.
- La licencia MIT permite uso comercial, pero no exime de las obligaciones legales sobre consentimiento y uso de la voz clonada.
- La arquitectura interna y los detalles de entrenamiento no están documentados en la información disponible, lo que dificulta auditar el modelo.
- El modelo student prioriza velocidad sobre calidad; para máxima fidelidad el autor recomienda el modelo teacher.
- No se han publicado benchmarks de calidad, por lo que no es posible verificar afirmaciones de rendimiento cualitativo.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1-onnx
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Repositorio GitHub: https://github.com/DongLaoAI/donglao-tts
- Lista de voces: https://github.com/DongLaoAI/donglao-tts/blob/main/src/donglaotts/voices/voices.json
- Dataset vietnamita: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset vietnamita-inglés: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Papers referenciados en los tags: arxiv:2509.06926, arxiv:2306.06546, arxiv:2505.18825, arxiv:2406.11838, arxiv:2104.09864, arxiv:2505.16932, arxiv:2506.04152

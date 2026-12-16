# machinekind/Matcha-TTS-PL

## Resumen

Matcha-TTS-PL es un sistema de síntesis de voz (text-to-speech) en polaco desarrollado por machinekind, basado en la arquitectura Matcha-TTS de tipo flow-matching no autorregresiva. El modelo parte de un preentrenamiento sobre audiolibros polacos (Wolne Lektury y AZON) y se ha destilado a partir de VoxCPM2, un TTS de 2.000 millones de parámetros, para producir seis voces sintéticas distintas, cada una con su propio vocoder HiFi-GAN ajustado.

Con apenas 20,9 millones de parámetros en el modelo acústico, está diseñado para inferencia en tiempo real en GPU modestas o incluso en navegador mediante grafos ONNX. Una de sus características diferenciales es el soporte de code-switching: detecta automáticamente palabras en inglés dentro de frases en polaco y las fonemiza con espeak-ng en-us, mientras el resto se procesa con espeak-ng pl.

El modelo está orientado a voz de asistente humanoide en polaco moderno, con aproximadamente 15 horas de audio de entrenamiento por voz y textos que cubren 18 dominios cotidianos, preguntas de todo tipo y corpus contemporáneos (NKJP, Wikinews, KPWr, ParlaMint, OpenAssistant, Wikibooks, Wikivoyage). Se distribuye bajo licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow-matching no autorregresiva) + vocoder HiFi-GAN V1/V2 |
| Parametros totales | 20,9 M (modelo acústico); vocoder HiFi-GAN V2 de 0,93 M en voces male_voxcpm_3 y male_voxcpm_4 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de texto por inferencia; pasajes de entrenamiento de 10-25 s) |
| Tipos de cuantizacion | no disponible (se distribuyen grafos ONNX y checkpoints PyTorch) |
| Idiomas soportados | polaco (pl), con palabras en inglés incrustadas mediante code-switching automático |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (grafo acústico + vocoder combinado, 4 y 2 pasos ODE), checkpoints PyTorch (.ckpt), generadores HiFi-GAN |
| Tamano del repo | 2,2 GB |
| Voces incluidas | 6 (male_voxcpm_1, female_voxcpm_1, male_voxcpm_2, female_voxcpm_2, male_voxcpm_3, male_voxcpm_4) |
| Pasos ODE por defecto | 4 (también disponible variante de 2 pasos) |
| Temperatura por defecto | 0,8 |
| Tempo por defecto | 0,8 (length_scale) |
| Token de estilo neutro | 8 |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de síntesis de voz no autorregresiva basada en flow-matching, que genera mel-espectrogramas a partir de texto fonemizado y los convierte en audio mediante un vocoder HiFi-GAN. El modelo acústico tiene 20,9 millones de parámetros y se destila a partir de VoxCPM2 (OpenBMB, Apache-2.0), un TTS de 2.000 millones de parámetros. Las seis voces son sintéticas: se diseñaron a partir de descripciones textuales con VoxCPM2 y se congelaron como cachés de prompt; no son grabaciones ni clones de personas reales.

El entrenamiento parte de Matcha-TTS-PL-Pretrain (preentrenado sobre audiolibros polacos de Wolne Lektury y AZON) y se ajusta con aproximadamente 15 horas de habla por voz, usando los mismos textos para todas las voces. El corpus incluye habla de asistente en 18 dominios cotidianos, preguntas de todo tipo, corpus modernos (NKJP, Wikinews, KPWr, ParlaMint, OpenAssistant, Wikibooks, Wikivoyage) y transcripciones de YouTube revisadas; dos tercios del material son pasajes multi-frase de 10 a 25 segundos para planificar la prosodia entre frases. Las formas en primera persona están equilibradas 50/50 entre masculino y femenino. Cada voz tiene su propio HiFi-GAN ajustado con el audio real del profesor (VoxCPM2). Las voces male_voxcpm_3 y male_voxcpm_4, añadidas en noviembre de 2026, usan una receta de datos más nueva (selección de tomas por voz) y un HiFi-GAN V2 más pequeño (0,93 M de parámetros) en lugar del V1.

Una innovación destacable es el code-switching automático: las palabras en inglés dentro de frases en polaco se detectan y fonemizan con espeak-ng en-us, mientras el resto se procesa con espeak-ng pl. La voz female_voxcpm_1 requiere un filtro paso alto de 90 Hz (Butterworth de 4.º orden en fase cero) porque aprendió los "pops" de la grabación de referencia; el índice de voces y el Space lo aplican automáticamente.

## Capacidades

- Síntesis de voz en polaco moderno con seis voces sintéticas diferenciadas (cuatro masculinas, dos femeninas).
- Code-switching automático polaco-inglés: detecta palabras inglesas y las pronuncia con fonemas ingleses.
- Control de tempo mediante `length_scale` (valor por defecto 0,8) y de estocasticidad mediante temperatura (0,8 por defecto).
- Control de estilo mediante token de estilo (8 = neutro).
- Inferencia en tiempo real en GPU pequeña o en navegador mediante grafos ONNX (4 o 2 pasos ODE).
- Planificación prosódica entre frases gracias al entrenamiento con pasajes de 10 a 25 segundos.
- Voces diseñadas a partir de descripciones textuales (no clones de personas reales).
- Soporte de vocoder HiFi-GAN V1 y V2 según la voz.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Asistentes de voz en polaco para aplicaciones de consumo: el modelo sintetiza habla de asistente humanoide en 18 dominios cotidianos con prosodia planificada entre frases, adecuado para respuestas conversacionales en tiempo real.
- Lectura de textos con términos técnicos en inglés: gracias al code-switching automático, frases como "Po meetingu wyślę ci feedback na maila" se leen con fonemas ingleses correctos en las palabras inglesas, útil en entornos profesionales polacos.
- Despliegue en navegador o dispositivos de borde: los grafos ONNX con 4 o 2 pasos ODE permiten ejecutar el modelo en CPU o GPU modesta sin infraestructura de servidor pesada.
- Sistemas de atención al cliente automatizada en polaco: las seis voces permiten asignar timbres distintos a diferentes flujos o marcas, con 15 horas de habla de entrenamiento por voz que cubren preguntas de todo tipo.
- Generación de audio para vídeos o contenidos educativos: la planificación prosódica multi-frase y el control de tempo permiten ajustar la locución a la duración del material.
- Prototipado de interfaces de voz para robótica o agentes conversacionales: el tamaño reducido (20,9 M de parámetros) facilita la integración en pipelines de inferencia con latencia baja.
- Evaluación de calidad TTS en investigación: el modelo incluye métricas UTMOS, WER de Whisper y similitud frente al profesor VoxCPM2 para cada voz, útil como referencia reproducible.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre 12 frases reservadas, en CPU de Mac, con 4 pasos ODE, temperatura 0,8, usando el modelo y su propio vocoder. La columna de preguntas compara la pendiente final de tono de 8 preguntas (4 wh-, 4 sí/no) frente al profesor leyendo las mismas preguntas.

| Voz | Género | UTMOS ↑ | Whisper WER ↓ | Similitud ↑ | Profesor VoxCPM2 (UTMOS / similitud) | Preguntas: misma dirección que el profesor, diferencia media | Tempo por defecto |
|---|---|---|---|---|---|---|---|
| male_voxcpm_1 | masculino | 3,40 | 1,3 % | 0,850 | 3,68 / 0,883 | 8/8, 3,3 st | 0,8 |
| female_voxcpm_1 | femenino | 3,27 | 2,0 % | 0,836 | 3,82 / 0,884 | 6/8, 3,1 st | 0,8 |
| male_voxcpm_2 | masculino | 3,59 | 0,7 % | 0,850 | 3,87 / 0,874 | 7/8, 4,0 st | 0,8 |
| female_voxcpm_2 | femenino | 3,39 | 0,7 % | 0,907 | 3,69 / 0,919 | 6/8, 4,0 st | 0,8 |
| male_voxcpm_3 | masculino | 3,25 | 3,4 % | 0,886 | 3,38 / 0,874 | 5/8, 6,7 st | 0,8 |
| male_voxcpm_4 | masculino | 2,98 | 4,7 % | 0,896 | 3,21 / 0,896 | 6/8, 3,6 st | 0,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 20,9 M de parámetros en el modelo acústico y un HiFi-GAN de tamaño reducido, la huella es mínima (del orden de cientos de MB en FP32, menos en ONNX).
- GPU recomendadas: cualquier GPU moderna; el autor indica que funciona en tiempo real en una GPU pequeña o en navegador.
- Cabe en GPU de consumo: sí, en tarjetas consumer de gama baja y media (el autor cita CPU de Mac para las evaluaciones).
- Opciones de despliegue: ONNX Runtime (grafos `onnx/matcha_pl_t4.onnx` y `onnx/matcha_pl_t2.onnx`, con `voices.json` e índice de voces), checkpoints PyTorch (.ckpt) con la librería `matcha-tts`, y el Space de Hugging Face con selector de voz.
- Latencia y throughput estimados: no disponible; el autor afirma inferencia en tiempo real con 4 pasos ODE en CPU de Mac.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matcha-TTS-PL (este) | 20,9 M (acústico) | pasajes de 10-25 s en entrenamiento | pl + code-switching en | CC-BY-SA-4.0 | Hugging Face, ONNX y PyTorch |
| Matcha-TTS-PL-v2 | no disponible | no disponible | pl | no disponible | Hugging Face (versión más nueva citada por el autor) |
| Matcha-TTS-PL-Edge | no disponible | no disponible | pl | no disponible | Hugging Face (comparte HiFi-GAN V2) |
| VoxCPM2 (profesor) | 2.000 M | no disponible | no disponible | Apache-2.0 | OpenBMB |

El modelo base de preentrenamiento es Matcha-TTS-PL-Pretrain (audiolibros polacos). No se dispone de comparativas con otros TTS polacos en la información proporcionada.

## Limitaciones y advertencias

- Las voces son sintéticas, diseñadas a partir de descripciones textuales con VoxCPM2; no son clones de personas reales, pero su uso debe respetar la licencia CC-BY-SA-4.0 (compartir igual).
- La voz female_voxcpm_1 aprendió "pops" de la grabación de referencia y requiere un filtro paso alto de 90 Hz; si se usa su grafo ONNX o checkpoint directamente sin aplicar el filtro, la calidad se degrada.
- male_voxcpm_4 se diseñó a partir de dos descripciones de voz femenina pero su voz resultante es masculina; estuvo listada como female_voxcpm_3 hasta el 27 de noviembre de 2026.
- El modelo solo cubre polaco; fuera de ese idioma no hay garantía de pronunciación correcta.
- El code-switching se limita a palabras en inglés detectadas automáticamente; no cubre otros idiomas incrustados.
- La calidad varía entre voces: UTMOS va de 2,98 (male_voxcpm_4) a 3,59 (male_voxcpm_2) y el WER de Whisper de 0,7 % a 4,7 %.
- A tempo 1,0 los modelos hablan entre un 10 % y un 19 % más despacio que el profesor; el valor por defecto recomendado es 0,8.
- No se han publicado datos de cuantización ni de latencia en GPU concretas.
- Existe una versión más nueva (Matcha-TTS-PL-v2) con datos de entrenamiento conversacionales, duraciones estocásticas y dos voces; conviene evaluar cuál se ajusta mejor al caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/machinekind/Matcha-TTS-PL
- Modelo base de preentrenamiento: https://huggingface.co/machinekind/Matcha-TTS-PL-Pretrain
- Versión más nueva: https://huggingface.co/machinekind/Matcha-TTS-PL-v2
- Matcha-TTS-PL-Edge: https://huggingface.co/machinekind/Matcha-TTS-PL-Edge
- Space de demostración: https://huggingface.co/spaces/machinekind/matcha-tts-pl
- Dataset de entrenamiento: https://huggingface.co/datasets/machinekind/polish-synthetic-speech-voxcpm2

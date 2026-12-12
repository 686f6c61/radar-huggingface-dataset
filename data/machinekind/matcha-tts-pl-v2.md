# machinekind/Matcha-TTS-PL-v2

## Resumen

Matcha-TTS-PL-v2 es un modelo de síntesis de voz (text-to-speech) en polaco desarrollado por el usuario machinekind, diseñado específicamente para un robot humanoide. Se trata de un modelo compacto de tipo Matcha-TTS, una arquitectura no autorregresiva basada en flow matching, con tan solo 20,9 millones de parámetros en el modelo acústico, complementado por un vocoder HiFi-GAN. El modelo se ha destilado a partir de VoxCPM2, un sistema TTS de 2.000 millones de parámetros, lo que permite obtener una calidad de voz razonable en un paquete extremadamente ligero que funciona en tiempo real en una GPU pequeña o incluso en un navegador.

La versión v2 introduce dos cambios fundamentales respecto a la v1: por un lado, el entrenamiento se ha realizado con datos conversacionales (lo que un robot dice a una persona: reacciones, preguntas, turnos cortos y largos en ocho temáticas cotidianas) en lugar de pasajes informativos multi-frase; por otro, incorpora un predictor de duraciones estocástico basado en flow matching que sustituye al predictor determinista de Matcha, generando un ritmo más natural y menos metronómico. El modelo se distribuye con dos voces sintéticas (masculina y femenina), cada una con su propio vocoder ajustado, y soporta code-switching: las palabras en inglés dentro de frases en polaco se leen en inglés.

La relevancia de este modelo radica en su extrema eficiencia: con solo 20,9 M de parámetros y un grafo ONNX que integra modelo acústico y vocoder, es adecuado para despliegues en hardware limitado (robots, dispositivos embebidos, navegador) manteniendo una calidad de voz competitiva según las métricas reportadas (UTMOS22 en torno a 3,65, WER inferior al 4 % y similitud de voz superior a 0,85). La licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (transformer no autorregresivo con flow matching) + vocoder HiFi-GAN |
| Parametros totales | 20,9 M (modelo acústico) + vocoder HiFi-GAN |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por fonemas) |
| Tipos de cuantizacion | ONNX (grafo completo); versión int8 y streaming en Matcha-TTS-PL-Edge-v2 |
| Idiomas soportados | pl (polaco), con code-switching a inglés para palabras inglesas |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (modelo acústico + vocoder en un grafo), PyTorch checkpoint (.ckpt), HiFi-GAN generator |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Matcha-TTS, un modelo de síntesis de voz no autorregresivo basado en flow matching que genera mel-espectrogramas a partir de fonemas. La innovación principal de la v2 es el predictor de duraciones estocástico: en lugar del predictor determinista de Matcha, que promedia los tiempos y produce un ritmo regular tipo metrónomo, se emplea un predictor de duraciones basado en flow matching (10 pasos de Euler, integrado en el grafo ONNX) que muestrea el ritmo de cada enunciado. La temperatura media se calibra para igualar la del predictor determinista, y ambos se distribuyen. El vocoder HiFi-GAN se ha ajustado específicamente sobre los mel-espectrogramas de este modelo, y las estadísticas de mel de los datos de entrenamiento se incluyen en el checkpoint (la v1 conservaba las del warm start, unos 15 dB demasiado bajas, compensadas por su vocoder).

El entrenamiento se realizó durante 20.000 pasos (frente a los 7.500 de la v1) sobre el dataset polish-synthetic-speech-voxcpm2-v2, compuesto por habla sintética generada con VoxCPM2 a classifier-free guidance 2.5. Los datos son conversacionales: lo que un robot dice a una persona, con reacciones, preguntas y turnos de distinta longitud en ocho temáticas cotidianas. Las voces son sintéticas, diseñadas a partir de descripciones textuales con VoxCPM2 (OpenBMB, Apache-2.0) y congeladas como cachés de prompt; no son grabaciones ni clones de personas reales. El modelo base es Matcha-TTS-PL-Pretrain.

## Capacidades

- Síntesis de voz en polaco de alta calidad con dos voces sintéticas (masculina y femenina).
- Generación de habla conversacional: reacciones, preguntas y turnos cortos y largos en ocho temáticas cotidianas.
- Ritmo estocástico configurable: el predictor de duraciones muestrea el ritmo por fonema, con la posibilidad de fijar la semilla (z_dur) para repetir una renderización.
- Modo determinista alternativo, con temporización regular, distribuido junto al estocástico.
- Code-switching: las palabras en inglés dentro de frases en polaco se pronuncian en inglés.
- Control de estilo mediante embedding de estilo incluido en voices.json.
- Control de temperatura, length_scale (velocidad) y dur_temperature mediante el parámetro scales.
- Inferencia en tiempo real en GPU pequeña o en navegador gracias al grafo ONNX completo (modelo acústico + vocoder).
- Salida de audio a 22,05 kHz.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente TTS.

## Casos de uso

- Voz para robot humanoide: el modelo se diseñó para que un robot se comunique con personas en polaco; su tamaño reducido (20,9 M de parámetros) y su inferencia en tiempo real permiten ejecutarlo en el hardware embebido del robot con respuestas conversacionales naturales.
- Asistentes de voz en dispositivos embebidos: gracias al grafo ONNX completo y a la variante Edge con int8 y streaming, puede desplegarse en Raspberry Pi o Jetson para dar voz a asistentes locales sin conexión.
- Síntesis de voz en navegador: el formato ONNX y el reducido tamaño del modelo permiten ejecutar la síntesis en el cliente mediante WebAssembly u ONNX Runtime Web, sin enviar texto a un servidor.
- Atención al cliente automatizada en polaco: el entrenamiento con datos conversacionales (preguntas, reacciones, turnos cortos y largos) lo hace adecuado para generar respuestas habladas en sistemas de IVR o chatbots de voz.
- Contenido educativo y de accesibilidad: lectura en voz alta de materiales en polaco con un ritmo natural y variable, útil para lectores de pantalla y aplicaciones de accesibilidad.
- Prototipado rápido de interfaces de voz: la posibilidad de fijar z_dur para repetir una renderización y el control de temperatura y velocidad facilitan las pruebas A/B de locuciones en desarrollo de producto.
- Generación de diálogos para robótica social: las ocho temáticas cotidianas del dataset y la variabilidad de ritmo permiten producir interacciones habladas menos monótonas en robots de compañía.

## Benchmarks y rendimiento

Resultados reportados en la model card para 12 frases held-out, cadena ONNX completa, 4 pasos ODE, temperatura 0,8, tempo 0,8, estilo neutro, CPU de Mac; UTMOS22, tasa de error de letras con Whisper large-v3-turbo y similitud Resemblyzer:

| Voz | v2 estocástico (UTMOS / WER / similitud) | v2 determinista (UTMOS / WER / similitud) | v1 (UTMOS / WER / similitud) |
|---|---|---|---|
| male_voxcpm_2 | 3,65 / 2,7 % / 0,858 | 3,74 / 2,7 % / 0,862 | 3,42 / 2,7 % / 0,853 |
| female_voxcpm_2 | 3,63 / 4,0 % / 0,909 | 3,62 / 2,7 % / 0,912 | 3,27 / 3,4 % / 0,910 |

Resultados sobre 92 textos conversacionales held-out (276 clips, 3 semillas, error estándar ≈ 0,02), voz male_voxcpm_2, misma cadena para los tres modelos:

| Modelo | Puerta de calidad | CER | UTMOS22 | UTMOSv2 | Similitud | Rango de tono (st) | Variación de tempo (CV) |
|---|---|---|---|---|---|---|---|
| Matcha-TTS-PL (v1) | 92 % | 0,5 % | 3,59 | 2,87 | 0,857 | 18,1 | 0,114 |
| v2, duraciones deterministas | 91 % | 0,7 % | 3,63 | 2,89 | 0,855 | 18,3 | 0,104 |
| v2, duraciones estocásticas | 92 % | 1,0 % | 3,66 | 3,00 | 0,860 | 19,2 | 0,115 |

Comparación estocástico frente a determinista en la cadena completa con 4 pasos: male_voxcpm_2 3,75 frente a 3,72; female_voxcpm_2 3,69 frente a 3,68 (UTMOS22). La diferencia principal está en el ritmo, no en la calidad global.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo acústico tiene 20,9 M de parámetros y el vocoder HiFi-GAN es ligero. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en CPU (probado en CPU de Mac) y en GPUs de gama baja. Para la variante Edge, CPUs tipo Raspberry Pi o Jetson.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: ONNX Runtime (grafo completo con modelo acústico y vocoder), PyTorch (checkpoint .ckpt y generador HiFi-GAN), navegador mediante ONNX Runtime Web; variante int8 y streaming en Matcha-TTS-PL-Edge-v2.
- Latencia y throughput: inferencia en tiempo real en GPU pequeña o en navegador; 4 o 2 pasos ODE según el grafo (t4/t2). No se publican cifras exactas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (UTMOS22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matcha-TTS-PL-v2 | 20,9 M + HiFi-GAN | no aplica (TTS) | 3,66 (male, estocástico) | cc-by-sa-4.0 | Hugging Face, ONNX |
| Matcha-TTS-PL (v1) | 20,9 M + HiFi-GAN | no aplica (TTS) | 3,59 (male) | cc-by-sa-4.0 | Hugging Face |
| VoxCPM2 (modelo profesor) | 2.000 M | no disponible | no disponible | Apache-2.0 | no disponible en la información |

No se dispone de datos de benchmarks de otros modelos TTS en polaco en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias

- El modelo solo soporta polaco de forma nativa; el inglés se limita a palabras sueltas dentro de frases polacas (code-switching).
- Las voces son sintéticas, diseñadas a partir de descripciones textuales; no son clones de personas reales, lo que evita riesgos de suplantación pero limita la variedad de timbres a las dos voces incluidas.
- Riesgo de alucinación en la pronunciación: el WER reportado es de hasta el 4 % en la voz femenina con duraciones estocásticas, y el CER alcanza el 1,0 % en textos conversacionales; pueden aparecer errores de pronunciación en palabras poco frecuentes o nombres propios.
- El ritmo estocástico introduce variabilidad entre ejecuciones (las métricas se mueven en torno a ±0,1 entre pasadas); para reproducibilidad debe fijarse z_dur.
- La licencia CC-BY-SA-4.0 permite uso comercial con atribución y obliga a compartir igual las obras derivadas; debe revisarse su compatibilidad con el producto.
- El modelo está entrenado sobre habla sintética generada por VoxCPM2, lo que puede introducir sesgos o artefactos heredados de ese sistema.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento; su único cometido es la síntesis de voz.
- La información sobre latencia y throughput no está publicada; deben medirse en el hardware objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/machinekind/Matcha-TTS-PL-v2
- Variante Edge (int8 y streaming): https://huggingface.co/machinekind/Matcha-TTS-PL-Edge-v2
- Dataset v2: https://huggingface.co/datasets/machinekind/polish-synthetic-speech-voxcpm2-v2
- Demo Space: https://huggingface.co/spaces/machinekind/matcha-tts-pl-v2
- Modelo base: https://huggingface.co/machinekind/Matcha-TTS-PL-Pretrain
- Versión anterior: https://huggingface.co/machinekind/Matcha-TTS-PL

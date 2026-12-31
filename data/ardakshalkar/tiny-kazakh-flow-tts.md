# ardakshalkar/tiny-kazakh-flow-tts

## Resumen
Tiny Kazakh Flow TTS v2 es un modelo de síntesis de voz (text-to-speech) en kazajo desarrollado por el usuario ardakshalkar y publicado en Hugging Face. Se trata de un modelo compacto de 24,56 millones de parámetros en su componente acústico que emplea Optimal Transport Conditional Flow Matching (OT-CFM), Monotonic Alignment Search (MAS), condicionamiento de hablante de 192 dimensiones mediante ECAPA-TDNN y un vocodificador Vocos a 24 kHz.

El modelo resuelve la síntesis de voz en kazajo con seis voces integradas (char_00 a char_05) y clonación de voz zero-shot a partir de un WAV de referencia. Su relevancia radica en que es un modelo autónomo y ligero que se distribuye con pesos safetensors (FP32 y FP16) y un paquete ONNX para CPU pura sin PyTorch, lo que facilita el despliegue en entornos con recursos limitados.

Incluye normalizador de texto cirílico kazajo y conversor de números a palabras con un vocabulario de 54 caracteres, lo que cubre las letras específicas del kazajo (ә, ғ, қ, ң, ө, ұ, ү, һ, і).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-matching acústico (OT-CFM) con MAS y condicionamiento ECAPA-TDNN de 192 dimensiones; vocodificador Vocos-24kHz |
| Parámetros totales | 24,56 M (modelo acústico) + 13,53 M (Vocos) = 38,09 M end-to-end |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32 y FP16 (pesos acústicos); ONNX FP32 para CPU |
| Idiomas soportados | Kazajo (kk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32 y FP16), ONNX, NPZ |

## Arquitectura y entrenamiento
El componente acústico es un modelo de flow matching con Optimal Transport Conditional Flow Matching y Monotonic Alignment Search para alinear texto y mel-espectrograma. El condicionamiento de hablante se realiza con embeddings ECAPA-TDNN de 192 dimensiones normalizados L2, y la síntesis final se genera con el vocodificador Vocos a 24 kHz (derivado de charactr/vocos-mel-24khz, licencia MIT). El modelo se ejecuta con decodificación de 8 pasos con midpoint y CFG de 1,5 según los benchmarks publicados.

El entrenamiento se realizó en dos fases: una primera de preentrenamiento con 20,86 horas de voz kazaja multi-hablante durante 28 épocas (val_cfm=0,4110), y una segunda de ajuste fino con 3,11 horas repartidas entre 6 voces purificadas (char_00 a char_05), con promoción en la época 120 y val_cfm=0,3923. En total se emplearon aproximadamente 24 horas de audio kazajo. Los pesos publicados corresponden a las EMA sin estado de optimizador.

## Capacidades
- Generación de voz en kazajo a 24 kHz a partir de texto en cirílico kazajo.
- Seis voces integradas (char_00 a char_05) definidas como centroides ECAPA L2-normalizados en speakers.json.
- Clonación de voz zero-shot desde un WAV de referencia mediante speechbrain/spkrec-ecapa-voxceleb.
- Normalización de texto kazajo y conversión de números a palabras (text_norm.py, 54 caracteres).
- Inferencia en PyTorch (GPU o CPU) y en ONNX Runtime para CPU pura sin dependencia de PyTorch.
- Soporte de pesos en FP32 y FP16 para reducir el tamaño del modelo.
- No dispone de soporte documentado de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso
- Sistemas de voz para aplicaciones kazajas: generar avisos, notificaciones o menús locutados con una de las seis voces integradas sin necesidad de entrenamiento adicional.
- Accesibilidad y lectura de texto: convertir documentos o artículos en kazajo a audio para usuarios con discapacidad visual, aprovechando el normalizador de números y caracteres kazajos.
- Clonación de voz para audiolibros: crear una voz personalizada a partir de un WAV de referencia mediante clonación zero-shot y narrar textos largos.
- Atención al cliente en kazajo: integrar el modelo como componente TTS en un asistente telefónico o chatbot para respuestas habladas.
- Prototipado en CPU sin GPU: desplegar el paquete ONNX (149,6 MB FP32) en servidores o dispositivos sin PyTorch ni GPU, con una velocidad de 2,9× tiempo real.
- Investigación en TTS de lenguas turquicas: usar el modelo como base para experimentar con flow matching, MAS y condicionamiento ECAPA en kazajo.
- Generación de contenidos para redes o vídeos: producir locuciones en kazajo con las voces char_00 o char_04, que presentan los CER más bajos (14,34 % y 22,64 %).
- Pruebas de evaluación ASR: generar audio sintético para validar o entrenar sistemas de reconocimiento de voz en kazajo.

## Benchmarks y rendimiento
Evaluado sobre 5 frases kazajas no vistas por 6 voces (30 emisiones), con retro-evaluación ASR y similitud de hablante ECAPA:

| Métrica | Valor |
|---|---|
| CER global | 27,59 % |
| WER global | 71,48 % |
| Similitud ECAPA media | 0,7930 |
| Similitud ECAPA en clonación zero-shot | 0,6812 |
| Velocidad en GPU (8 pasos midpoint + CFG=1,5) | 127,4 ms/utt (RTF 0,0392; 25,5× tiempo real) |
| Velocidad en PyTorch CPU | 700,2 ms/utt (RTF 0,1670; 6,0× tiempo real) |
| Velocidad en ONNX Runtime CPU pura | 1421,6 ms/utt (RTF 0,3391; 2,9× tiempo real) |
| Deriva numérica ONNX frente a PyTorch (máx. abs.) | enc: 1,9e-6; dec: 5,7e-6; voc: 4,7e-5 |

Desglose por hablante:

| Hablante | Clips | Minutos | Cos. centroide medio | CER | WER | Sim. ECAPA |
|---|---:|---:|---:|---:|---:|---:|
| char_00 | 619 | 45,27 | 0,8014 | 14,34 % | 62,73 % | 0,8017 |
| char_01 | 443 | 30,59 | 0,7774 | 24,71 % | 63,46 % | 0,7775 |
| char_02 | 531 | 42,98 | 0,8261 | 41,27 % | 86,92 % | 0,8084 |
| char_03 | 327 | 25,36 | 0,8314 | 29,90 % | 74,40 % | 0,7842 |
| char_04 | 328 | 22,95 | 0,7821 | 22,64 % | 70,81 % | 0,7781 |
| char_05 | 259 | 19,32 | 0,8054 | 32,33 % | 71,49 % | 0,8084 |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware
- Modelo acústico: 94 MB en FP32 y 47 MB en FP16; el paquete ONNX FP32 completo ocupa 149,6 MB.
- Entorno end-to-end en FP16: aproximadamente 72,6 MB de pesos (acústico + vocodificador).
- Cabe en cualquier GPU de consumo y también en CPU; no requiere VRAM elevada.
- Velocidad de referencia: 127,4 ms por emisión en GPU (25,5× tiempo real); 700,2 ms en CPU con PyTorch (6,0× tiempo real); 1421,6 ms en CPU con ONNX Runtime (2,9× tiempo real).
- Despliegue compatible con PyTorch (GPU/CPU) y ONNX Runtime (CPU pura, sin PyTorch).
- Para clonación zero-shot se necesita además el modelo speechbrain/spkrec-ecapa-voxceleb.

## Comparativa con modelos similares
No disponible. No se han proporcionado datos de modelos TTS comparables en la misma categoría (kazajo o turquico de tamaño similar) en la información disponible.

## Limitaciones y advertencias
- Entrenado con aproximadamente 24 horas de audio kazajo, lo que limita la generalización a voces y estilos no vistos.
- Voces conversacionales más ruidosas (char_02, char_05) presentan CER notablemente superior (41,27 % y 32,33 %) frente a las voces limpias (char_00, char_04, char_01, con CER de 14–25 %).
- El texto de entrada debe ser cirílico kazajo; las palabras en latín o símbolos raros se eliminan o ignoran en text_norm.py.
- Riesgo de alucinación y errores de pronunciación en texto fuera de dominio o números complejos, dado el WER global del 71,48 %.
- La clonación zero-shot ofrece una similitud ECAPA media de 0,6812, inferior a las voces integradas.
- Licencia Apache-2.0 para pesos y código; el vocodificador Vocos deriva de charactr/vocos-mel-24khz (MIT) y los embeddings de speechbrain/spkrec-ecapa-voxceleb (Apache-2.0), por lo que deben respetarse sus condiciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- No dispone de contexto largo documentado ni de soporte multilingüe fuera del kazajo.

## Enlaces
- Hugging Face: https://huggingface.co/ardakshalkar/tiny-kazakh-flow-tts
- Vocodificador Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Embeddings ECAPA: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb

# Lautriv/pocket-tts-zh-en

## Resumen

Pocket-TTS Chinese–English es un ajuste fino (finetune) del modelo de síntesis de voz Kyutai Pocket-TTS, desarrollado por el usuario Lautriv, orientado a la generación de voz en chino, inglés y mezcla de ambos dentro de la misma frase (code-switching). El modelo parte de los pesos ingleses de 24 capas de Kyutai y se reentrena con un protocolo de texto propio denominado `g2p_spaced_bilingual_v3`, basado en pinyin con tonos separados por espacios y marcas específicas para el inglés (`en_*` y `<ew>`), junto con un tokenizador atómico de sílabas chinas.

La relevancia de este modelo radica en su enfoque bilingüe real: no se limita a alternar idiomas entre frases, sino que admite frases mixtas como "今天我们去 Starbucks 开会", un escenario habitual en entornos profesionales y de atención al cliente en regiones sinófonas. El repositorio incluye dos checkpoints: uno de 24 capas entrenado durante 15.000 pasos (recomendado) y una destilación de 6 capas entrenada 80.000 pasos a partir del anterior.

El modelo se distribuye con licencia `other` y, debido a que los datos de entrenamiento incluyen CS-Dialogue (CC BY-NC-SA 4.0), su uso por defecto queda restringido a investigación y entornos no comerciales. El repositorio ocupa 3,3 GB e incluye pesos en formato `.pt`, tokenizador atómico, configuraciones de inferencia y un script `infer.py`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Kyutai Pocket-TTS); dos variantes: 24 capas y 6 capas (destilada) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (zh), inglés (en) y mezcla intra-frase (code-switching) |
| Licencia | `other`; por inclusión de CS-Dialogue (CC BY-NC-SA 4.0), uso por defecto solo investigación / no comercial |
| Formato de pesos | `.pt` (PyTorch); checkpoints `weights/v9_24l_15k.pt` y `weights/v9_6l_80k.pt` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Kyutai Pocket-TTS, un sistema de text-to-speech ligero. La variante principal consta de 24 capas y se obtiene mediante warm-start desde los pesos ingleses de 24 capas de Kyutai, con reinicio del embedding de texto (`reset_text_embedding`) para adaptarlo al nuevo vocabulario bilingüe. La variante secundaria es una destilación de 6 capas entrenada 80.000 pasos tomando como profesor el checkpoint de 24 capas a 15.000 pasos, con un coeficiente de destilación `distill_cfg_coef=2` que permite usar CFG=1.0 en inferencia (frente a CFG=2.0 del modelo grande).

El entrenamiento se realizó con la configuración `finetune_zh_g2p_mix_hq_v9.yaml`, learning rate 2e-4, batch efectivo de 64, `cross_utterance_voice_prob=0.3` y `text_dropout=0.2`. El checkpoint publicado corresponde a 15.000 pasos, no a una ejecución completa de 250.000. Los datos de entrenamiento combinan WenetSpeech (chino masivo), LibriTTS-R clean-100/360 (inglés, CC BY 4.0), CS-Dialogue filtrado (code-switching real, CC BY-NC-SA 4.0) y AISHELL-3 con parches cortos para comandos breves. El tokenizador es atómico con `n_bins=8000` y esquema `whitespace_atomic`, e incorpora las 1.485 sílabas tonales publicadas por el proyecto comunitario `dengcunqin/pocket-tts-zh-en-pinyin`.

## Capacidades

- Síntesis de voz en chino mandarín con pinyin toneado como representación intermedia.
- Síntesis de voz en inglés mediante protocolo de fonemas propio (no BPE original de Kyutai).
- Code-switching intra-frase: mezcla de chino e inglés en una misma oración.
- Clonación de voz a partir de una referencia de audio corta (aproximadamente 4 segundos en los ejemplos).
- Generación de audio condicionada por voz externa y texto completo en tiempo de inferencia.
- Soporte de comandos cortos y frases de dominio doméstico (ventanas, climatización, recordatorios).
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz domésticos bilingües: el modelo puede sintetizar comandos como "请打开卧室的窗帘" o "请把会议室的空调调到二十六度" con una referencia de voz concreta, adecuado para integraciones en altavoces inteligentes orientados a usuarios sinófonos que usan términos en inglés.
- Atención al cliente en entornos profesionales mixtos: frases como "今天我们去 Starbucks 开会" se generan sin cambiar de voz ni de modelo, lo que simplifica la locución de respuestas que contienen marcas o tecnicismos en inglés.
- Locución de avisos y recordatorios: la variante de 24 capas mantiene mejor la completitud en frases largas, útil para mensajes como "明天晚上七点在机场见面请带好身份证".
- Generación de audiolibros o contenido narrado en chino con incrustaciones en inglés: permite mantener una voz consistente a lo largo de un texto con préstamos lingüísticos.
- Prototipado de interfaces de voz para investigación en code-switching: el repositorio incluye código de entrenamiento (`pocket-tts-zh-train`) y configuración reproducible, lo que facilita experimentos académicos sobre TTS bilingüe.
- Pruebas de clonación de voz controlada: con una referencia de 4 segundos se puede evaluar la fidelidad de la voz clonada en dominios concretos antes de decidir un reentrenamiento con datos propios.
- Evaluación comparativa de destilación: la pareja 24L/6L permite medir el impacto de la destilación en latencia y completitud dentro de un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 3,3 GB, por lo que los pesos en precisión original probablemente requieren varios GB de VRAM, pero no se especifica la cifra.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repo (3,3 GB) sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: el flujo documentado usa `uv sync --extra zh`, la variable `POCKET_TTS_CODE_ROOT` y el script `infer.py` del propio repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lautriv/pocket-tts-zh-en (24L) | no disponible (24 capas) | no disponible | zh, en, code-switching | `other` (no comercial por defecto) | Hugging Face |
| Lautriv/pocket-tts-zh | no disponible | no disponible | zh | no disponible en la información | Hugging Face |
| Kyutai Pocket-TTS (base) | no disponible | no disponible | en | según Kyutai | Hugging Face / GitHub |
| dengcunqin/pocket-tts-zh-en-pinyin | no disponible | no disponible | zh, en | no disponible | ModelScope |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante de 6 capas pierde o trunca más contenido en frases largas; para uso crítico se recomienda la de 24 capas.
- Existe un desajuste potencial entre el modo de voz usado en entrenamiento (prefijo de la misma locución) y el de inferencia (voz externa más texto completo); aperturas muy largas pueden ser inestables.
- El inglés se genera mediante protocolo de fonemas, no con el BPE original de Kyutai; los nombres propios poco frecuentes pueden pronunciarse mal.
- La prosodia no es de calidad de estudio y es sensible al audio de referencia y a errores del G2P.
- La licencia de los pesos es `other` y, por la inclusión de CS-Dialogue (CC BY-NC-SA 4.0), el uso comercial requiere reentrenar sin datos NC u obtener autorización expresa.
- WenetSpeech y AISHELL-3 tienen términos propios que deben revisarse para uso comercial.
- No se proporcionan datos de sesgos, tasas de alucinación ni evaluaciones de robustez.
- Los datos brutos y los latentes no se distribuyen con el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lautriv/pocket-tts-zh-en
- Modelo hermano solo chino: https://huggingface.co/Lautriv/pocket-tts-zh
- Código de entrenamiento: https://github.com/Laurtiv27/pocket-tts-zh-train
- Receta de entrenamiento: https://github.com/Laurtiv27/pocket-tts-zh-train/blob/main/docs/RECIPE.md
- Kyutai Pocket-TTS (GitHub): https://github.com/kyutai-labs/pocket-tts
- Kyutai Pocket-TTS (Hugging Face): https://huggingface.co/kyutai/pocket-tts
- Voces Kyutai: https://huggingface.co/kyutai/tts-voices
- Dataset CS-Dialogue: https://huggingface.co/datasets/BAAI/CS-Dialogue
- Proyecto comunitario pinyin: https://www.modelscope.cn/models/dengcunqin/pocket-tts-zh-en-pinyin

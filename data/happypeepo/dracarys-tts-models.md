# happypeepo/dracarys-tts-models

## Resumen

Dracarys TTS es un conjunto de checkpoints de investigación personal para síntesis de voz (text-to-speech) en alto valiriano, el idioma construido creado por David J. Peterson para la serie Juego de Tronos. Lo desarrolla el usuario happypeepo como parte del proyecto de código abierto Dracarys TTS, y se publica en Hugging Face bajo licencia Apache-2.0. El repositorio ocupa 0,2 GB e incluye pesos en PyTorch y un export a ONNX para inferencia con onnxruntime.

El modelo es un Matcha-TTS (arquitectura no autoregresiva basada en flow matching, con encoder de 256 canales y 192 dimensiones ocultas con RoPE) entrenado primero desde cero sobre corpus de húngaro (CSS10), árabe (ClArTTS) e italiano (CML-TTS) durante 15.000 pasos, y posteriormente destilado con 2.000 pasos adicionales sobre 126 clips sintéticos de alto valiriano generados con voces Piper. La característica técnica más destacada es que no se ha usado ninguna grabación humana real de alto valiriano: los datos de ajuste son 100 % síntesis, lo que convierte al modelo en un caso de estudio de destilación low-resource para un idioma sin hablantes nativos.

Es relevante ahora dentro de la comunidad de IA open source porque demuestra una vía reproducible para crear TTS en idiomas construidos o de muy bajos recursos sin datos humanos, con una exportación ONNX verificada (diferencia máxima absoluta frente a PyTorch del orden de 10⁻⁶) y métricas acústicas objetivas publicadas sobre un conjunto de test bloqueado de 36 prompts.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (no autoregresiva, flow matching), 256 canales / 192 dimensiones ocultas, RoPE |
| Parámetros totales | No disponible (tamaño por checkpoint: 69,81 MB) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en punto flotante, sin cuantizaciones publicadas) |
| Idiomas soportados | Alto valiriano (destilado sintético); corpus base en húngaro (hu), árabe (ar) e italiano (it) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (encoder.onnx, decoder_step.onnx, metadata.json) |
| Vocoder recomendado | HiFi-GAN V1 Universal (MIT, no incluido) o Griffin-Lim |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea Matcha-TTS, una arquitectura de síntesis no autoregresiva basada en flow matching condicionado, con un encoder de 256 canales y 192 dimensiones ocultas y embeddings posicionales rotatorios (RoPE). El checkpoint base (`matcha_multidonor_t2_base_15k.pt`) se entrenó desde cero durante 15.000 pasos sobre tres corpus: CSS10 húngaro (CC0-1.0), ClArTTS árabe (CC-BY-4.0, 4.500 filas) y CML-TTS italiano (CC-BY-4.0, dos hablantes principales). En este entrenamiento no se usó ningún audio de alto valiriano.

Sobre ese base se aplicó un ajuste fino de 2.000 pasos con tasa de aprendizaje 1e-4 sobre 126 clips sintéticos de alto valiriano: 63 prompts no pertenecientes al test, cada uno generado con dos voces Piper en IPA bajo licencia CC0 (`it_IT-paola-medium` y `fi_FI-harri-medium`). Los 36 prompts del conjunto de test bloqueado quedaron excluidos. La exportación ONNX (`encoder.onnx`, `decoder_step.onnx`, `metadata.json`, 69,92 MB) se validó frente a PyTorch con onnxruntime y NumPy, con una diferencia absoluta máxima de 2,5·10⁻⁶ en la media del encoder, 7,2·10⁻⁷ en la log-duration y 3,8·10⁻⁶ en un paso de decodificador. El vocoder no está incluido: debe emparejarse con HiFi-GAN V1 Universal (MIT, `g_02500000`) o usar Griffin-Lim.

## Capacidades

- Síntesis de voz en alto valiriano a partir de texto, con especial atención a la distinción entre vocales largas y cortas y a las consonantes geminadas.
- Generación de audio conforme a reglas fonológicas del alto valiriano: ratios de duración vocal largo/corto y de geminadas medidos mediante contrastes de pares mínimos.
- Inferencia en ONNX puro con onnxruntime y NumPy, sin dependencia de PyTorch, con fidelidad numérica verificada frente a la versión PyTorch.
- Soporte de múltiples hablantes en el checkpoint base (identificadores de hablante como `1595`) y voces sintéticas de ajuste (`synth_it`, `synth_fi`).
- No disponible: tool calling, function calling, razonamiento agéntico, capacidades multimodales, audio-a-texto o control de prosodia explícito más allá de la duración modelada.

## Casos de uso

- Aplicaciones de fans sobre idiomas construidos: generar pronunciación de frases en alto valiriano para mods, wikis o juegos, ya que el modelo cubre el contraste de cantidad vocálica y geminadas que otros TTS no modelan y no requiere locuciones humanas.
- Evaluación de pipelines TTS low-resource: usar los checkpoints como línea base reproducible (base 15k frente a destilado 2k) para medir si la destilación sintética mejora ratios de duración y periodicidad en un idioma con cero datos reales.
- Integración en servidores con restricciones de memoria: la exportación ONNX (69,92 MB) permite inferencia en entornos sin GPU usando onnxruntime y NumPy, útil para prototipos en contenedores pequeños o CPU.
- Investigación en flujos de destilación de voz sintética: el repositorio documenta exactamente cuántos pasos, prompts y voces Piper se usaron, lo que permite reproducir o extender el ajuste con otros idiomas construidos.
- Enseñanza de fonología en idiomas construidos: generar pares mínimos (`Geva`/`Gevā`, `Valar`/`Valār`) con duraciones controladas para ilustrar la cantidad vocálica e ilustrar cómo un sistema basado en duraciones predicha las representa.
- Tests automáticos de calidad en CI: los scripts de evaluación (`compare.py`, `hv eval tts`) y las métricas acústicas publicadas (spectral flatness, voiced periodicity, RTF, dBFS, cero clipping) permiten usarlos como pruebas de regresión al cambiar vocoder o versión de onnxruntime.

## Benchmarks y rendimiento

Métricas acústicas objetivas sobre el conjunto de test bloqueado de 36 prompts (22 pares mínimos y 14 frases/palabras no vistas), medido localmente con HiFi-GAN V1 MIT:

| Sistema | Categoría | Ratio vocal L/S | Ratio geminada L/S | dBFS medio | Clipping | Spectral flatness | Periodicidad sonora | RTF medio |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `t2_base_15k` | A (desde cero) | 1,633x | 1,823x | -28,03 | 0,000000 | 0,1799 | 0,5579 | 0,2874 |
| `t2_ft_synth_it_2k` | B-destilado | 1,998x | 1,899x | -25,28 | 0,000000 | 0,1879 | 0,6415 | 0,2679 |
| `t2_ft_synth_fi_2k` | B-destilado | 1,903x | 1,437x | -31,11 | 0,000000 | 0,1968 | 0,5361 | 0,1679 |

Condiciones de validación (Colab Pro, Tesla T4): val_loss 1,7917 para el base con hablante `1595`, 2,5391 para el ajustado 2k con hablante `synth_it`; ratio medio predicho de vocal largo/corto 3,548x (base) y 3,584x (ajustado); geminadas 3,027x y 4,091x.

Pares mínimos destacados (duración largo/corto): vocal-a 1,704x / 2,133x / 1,954x; vocal-i 1,133x / 2,360x / 1,929x; gem-l 2,105x / 2,682x / 1,525x; `Valar`/`Valār` 1,900x / 1,902x / 1,839x (para base / synth_it / synth_fi).

Advertencia: son estadísticas objetivas de duración y acústica; la naturalidad y la inteligibilidad no han sido valoradas por humanos. No quedaron registrados resultados de benchmarks estándar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM: la inferencia está calculada en Tesla T4 (Colab Pro) con RTF de 0,17 a 0,29, lo que indica margen de sobra; el tamaño de pesos (69,81 MB en PyTorch, 69,92 MB en ONNX) sugiere consumo inferior a 1 GB en FP32, aunque el dato exacto no está publicado.
- GPU recomendadas: cualquier GPU con soporte de onnxruntime; los autores validaron en Tesla T4 y el modelo cabe holgadamente en RTX 4090, RTX 3060 o incluso GPUs integradas de gama baja.
- Consumer GPU: sí, el modelo está diseñado para caber en GPUs de consumo, aunque no se publican curvas por modelo concreto ni latencias específicas fuera de la T4 medida.
- Opciones de despliegue: onnxruntime (export ONNX validado), PyTorch (checkpoints .pt) y Griffin-Lim como vocoder alternativo sin dependencias de GPU; no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: RTF medio de 0,1679 (synth_fi), 0,2679 (synth_it) y 0,2874 (base) sobre T4; no se publican throughput exacto ni latencias por token/audio.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dracarys TTS (este) | Matcha-TTS no autoregresivo | Corpus hu/ar/it + 126 clips sintéticos HV | Alto valiriano, hu, ar, it | Apache-2.0 | Hugging Face, ONNX incluido |
| Piper (voces referenciadas) | TTS ligero basado en VITS | Corpus por voz | Multiidioma | Principalmente MIT/CC0 | Voces independientes (`it_IT-paola-medium`, `fi_FI-harri-medium`) |
| HiFi-GAN V1 Universal (vocoder) | Vocoder | Corpus multilingüe | Independiente del idioma | MIT | Disponible como componente asociado |
| Otros TTS de alto valiriano | No disponible | — | — | — | No se han identificado alternativas comparables en la información proporcionada |

Nota: la comparativa es limitada porque no se dispone de modelos TTS de alto valiriano con benchmarks comparables; no se inventan cifras.

## Limitaciones y advertencias

- No se ha usado voz humana real de alto valiriano en ningún entrenamiento; todo el audio de ajuste es síntesis de Piper, por lo que la naturalidad y la autenticidad fonética del idioma no están garantizadas.
- Es un proyecto no oficial, sin relación ni respaldo de HBO, Warner Bros. Discovery ni David J. Peterson, creador del alto valiriano.
- Los resultados son estadísticas acústicas objetivas sobre un conjunto de 36 prompts; la inteligibilidad y naturalidad no se han valorado por humanos.
- El vocoder no está incluido en el repositorio; según el método debe usarse HiFi-GAN V1 Universal (MIT) o Griffin-Lim, lo que añade una dependencia externa.
- La tasa de marcas cero (zero-flag rate) es alta: 58,3 % en el base, 69,4 % en synth_it y 86,1 % en synth_fi, lo que indica que una fracción importante de los prompts no supera categorías de error fonético o prosódico.
- El checkpoint base no contiene datos de alto valiriano (categoría A), por lo que su uso directo en HV es limitado y solo el ajustado 2k está pensado para ese idioma.
- Riesgo de alucinación fonética o prosódica en textos fuera del vocabulario de ajuste, dado el tamaño reducido del conjunto sintético (126 clips).
- Licencia Apache-2.0, pero con atribuciones de terceros recogidas en `NOTICE.md` del repositorio, como CC-BY-4.0 en ClArTTS y CML-TTS y CC0-1.0 en CSS10.
- No se publican datos sobre sesgos por hablante, calidad en textos largos ni comportamiento con caracteres IPA fuera del inventario de alto valiriano.

## Enlaces

- Hugging Face: https://huggingface.co/happypeepo/dracarys-tts-models
- Repositorio Dracarys TTS: https://github.com/happypeepo/dracarys-tts
- Commit del código: `a11d10e`
- Vocoder HiFi-GAN V1 Universal (MIT): referencia `g_02500000`, no incluido en el repositorio
- Voces Piper utilizadas: `it_IT-paola-medium` y `fi_FI-harri-medium` (CC0)
- Datasets citados: CSS10 Hungarian (CC0-1.0), ClArTTS Arabic (CC-BY-4.0), CML-TTS Italian (CC-BY-4.0)
- Papers o blogs adicionales: no disponible

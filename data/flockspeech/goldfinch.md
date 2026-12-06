# flockspeech/goldfinch

## Resumen

Goldfinch v0.1 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Flock Speech, diseñado específicamente para sonar conversacional y natural. A diferencia de los TTS tradicionales que leen texto de forma neutra, Goldfinch preserva y genera muletillas ("uh", "um", "you know"), reinicios de frase ("I, I think") y sonidos no verbales como risas, respiraciones y suspiros, que se controlan mediante etiquetas en el texto de entrada. El modelo está pensado para ejecutarse íntegramente en CPU, sin GPU ni conexión de red, lo que lo hace adecuado para asistentes de voz y personajes de videojuego en dispositivos de borde.

Técnicamente es un modelo compacto: un modelo acústico neuronal de 11,4 millones de parámetros combinado con un vocoder Vocos de 13,5 millones de parámetros. Genera audio mono a 24 kHz y se distribuye en formato ONNX (decodificador int8, encoder y vocoder fp16), con un peso de descarga de 44 MB y una versión de precisión completa de 100 MB. La licencia es Apache-2.0 (los pesos del vocoder son MIT), lo que permite uso comercial sin restricciones significativas.

Su relevancia actual radica en la combinación de expresividad conversacional y eficiencia extrema: corre más rápido que en tiempo real en una CPU convencional (incluida una Raspberry Pi), no depende de PyTorch en tiempo de ejecución y se integra mediante el paquete `flockspeech` de Python. Es la voz "conversacional" de la familia Flock Speech, complementando a Junco, su variante de lectura neutra.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal: modelo acústico compacto + vocoder Vocos |
| Parámetros totales | 11,4 M (modelo acústico) + 13,5 M (vocoder) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (decodificador), fp16 (encoder y vocoder), fp32 (build completo) |
| Idiomas soportados | Inglés (US) |
| Licencia | Apache-2.0 (pesos del vocoder MIT) |
| Formato de pesos | ONNX (carpetas `onnx/` y `onnx-fp32/`) |

## Arquitectura y entrenamiento

Goldfinch combina un modelo acústico neuronal compacto de 11,4 millones de parámetros con un vocoder Vocos de 13,5 millones de parámetros que convierte las representaciones acústicas en audio mono a 24 kHz. El modelo acústico procesa el texto de entrada y genera la representación intermedia; cada etiqueta de sonido en corchetes (`[laugh]`, `[breath]`, etc.) se codifica como un único símbolo en la entrada, de modo que el modelo decide la forma y duración del sonido en función del contexto lingüístico circundante. La generación se realiza en 8 pasos por defecto, con control de semilla para reproducibilidad y parámetros de velocidad y número de hilos de CPU.

El entrenamiento se realizó sobre el dataset `amaai-lab/DisfluencySpeech`, que aporta ejemplos de habla con disfluencias y sonidos no verbales. La model card detalla el número de ejemplos por etiqueta: 701 para `[laugh]`, 98 para `[breath]`, 57 para `[throat]`, 56 para `[lipsmack]`, 19 para `[noise]` y 16 para `[sigh]`, lo que explica la distinta fiabilidad de cada sonido. No se especifica el número total de tokens de audio ni si se aplicaron técnicas de RLHF o DPO. Una innovación destacable es el ajuste post-generación de etiquetas: por defecto se asigna a cada etiqueta 1,4 veces su longitud predicha y se duplican las pausas cortas adyacentes (`tag_len` y `tag_pad` en `onnx/goldfinch.json`), lo que según el autor suaviza las risas frente a la predicción cruda.

## Capacidades

- Síntesis de voz expresiva en inglés (US) con estilo conversacional e informal.
- Generación de sonidos no verbales controlados por etiquetas: `[laugh]`, `[breath]`, `[sigh]`, `[lipsmack]`, `[throat]`, `[noise]`, con alias aceptados como `[laughs]`, `[giggle]`, `[chuckle]`, `[inhale]`, `[exhale]`, `[clears throat]`, `[cough]`, `[lip smack]`.
- Preservación natural de muletillas y disfluencias escritas como palabras: "uh", "um", "you know", "I mean".
- Control de velocidad de habla (`speed`, por ejemplo 1,2 equivale a un 20 % más rápido).
- Generación reproducible mediante semilla fija (`seed`).
- Streaming por frases para baja latencia en textos largos.
- Ejecución offline en CPU (Linux, macOS, Windows; x86-64 y ARM64), sin GPU ni red.
- Integración mediante CLI (`flockspeech`) y API de Python (`Goldfinch`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Compañeros de chat y asistentes conversacionales: el modelo genera respuestas habladas con muletillas y risas que suenan humanas, adecuado para agentes de voz que deben resultar cercanos en lugar de robóticos.
- Personajes de videojuegos: las etiquetas de sonido permiten disparar risas, suspiros o respiraciones en momentos concretos del guion, aportando expresividad sin grabar actores de voz para cada reacción.
- Asistentes de voz en dispositivos de borde: al ejecutarse en CPU y sin red, puede integrarse en altavoces, wearables o terminales domésticos donde no hay GPU disponible.
- Sistemas embebidos y Raspberry Pi: el peso de 44 MB y la ejecución más rápida que tiempo real en CPU permiten desplegarlo en hardware de bajo consumo.
- Prototipado rápido de interfaces de voz: el paquete `flockspeech` carga en menos de un segundo y permite iterar sobre guiones con el CLI antes de integrar en producción.
- Generación de audio para previsualizaciones de diálogo: estudios de doblaje o diseño de sonido pueden generar maquetas de conversación con risas y pausas antes de la grabación final.
- Aplicaciones de accesibilidad offline: lectura de respuestas de un asistente en entornos sin conectividad, con un tono más natural que un TTS neutro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el modelo corre más rápido que en tiempo real en una CPU ordinaria y que la versión de precisión completa (fp32, 100 MB) es aproximadamente un 40 % más lenta en CPU que la versión int8/fp16 de 44 MB. No se aportan cifras de latencia, throughput ni métricas de calidad (MOS, WER) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU x86-64 o ARM64.
- ¿Cabe en GPU de consumo? Sí, pero no es necesario; el despliegue previsto es en CPU.
- Opciones de despliegue: ONNX Runtime en CPU (Linux, macOS, Windows), paquete `flockspeech` de Python (versión 0.2.0 o superior), CLI `flockspeech` y API `Goldfinch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: más rápido que tiempo real en CPU ordinaria según el autor; no se proporcionan cifras concretas. El streaming por frases reduce la latencia percibida en textos largos.
- Huella de almacenamiento: 44 MB (int8/fp16) o 100 MB (fp32).

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Goldfinch v0.1 | 11,4 M + 13,5 M (vocoder) | Inglés (US) | No disponible | Apache-2.0 (vocoder MIT) | TTS conversacional con sonidos no verbales, CPU/ONNX |
| Junco (Flock Speech) | No disponible | Inglés | No disponible | No disponible en la información | TTS de lectura neutra, mismo ecosistema |
| Otros TTS neuronales de propósito general | No disponible | Multiidioma en muchos casos | No disponible | Varía | Calidad alta pero normalmente requieren GPU |

La información disponible solo permite comparar con Junco, el modelo hermano de la misma familia, que se orienta a lectura clara y neutra frente al estilo conversacional de Goldfinch. No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés (US); no se ha entrenado para otros idiomas.
- Una única voz (estilo conversacional); no hay selección de hablantes.
- Fiabilidad desigual de las etiquetas de sonido: `[laugh]` y `[breath]` tienen buena fiabilidad, `[throat]` y `[lipsmack]` son aceptables, y `[noise]` y `[sigh]` son débiles por el escaso número de ejemplos de entrenamiento (19 y 16 respectivamente).
- Riesgo de alucinación acústica o de sonidos mal formados si se usan etiquetas poco representadas o en contextos atípicos.
- No se han publicado métricas objetivas de calidad (MOS, WER) ni benchmarks, por lo que la evaluación de calidad debe hacerse por escucha.
- El modelo está pensado para voz conversacional; puede no ser adecuado para lectura formal o locución profesional.
- Aunque la licencia es Apache-2.0 y permite uso comercial, los pesos del vocoder son MIT; conviene revisar ambas licencias antes de redistribuir.
- El tamaño del repositorio (0,1 GB) y las descargas (95) y likes (3) indican un modelo reciente (noviembre de 2026) con adopción aún limitada; la documentación y el ecosistema pueden cambiar.
- No dispone de tool calling ni capacidades de agente; es exclusivamente un motor de síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flockspeech/goldfinch
- Modelo hermano Junco: https://huggingface.co/flockspeech/junco
- Paquete Python en PyPI: https://pypi.org/project/flockspeech/
- Dataset de entrenamiento: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Muestras de audio: https://huggingface.co/flockspeech/goldfinch/resolve/main/samples/laugh.wav, https://huggingface.co/flockspeech/goldfinch/resolve/main/samples/chat.wav, https://huggingface.co/flockspeech/goldfinch/resolve/main/samples/plan.wav, https://huggingface.co/flockspeech/goldfinch/resolve/main/samples/funny.wav, https://huggingface.co/flockspeech/goldfinch/resolve/main/samples/calm.wav

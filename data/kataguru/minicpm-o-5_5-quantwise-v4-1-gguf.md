# kataguru/MiniCPM-o-5_5-QuantWise-v4.1-GGUF

## Resumen

MiniCPM-o-5_5-QuantWise-v4.1-GGUF es una cuantización en formato GGUF del modelo multimodal openbmb/MiniCPM-o-5_5, publicada por el usuario kataguru el 30 de diciembre de 2026. El modelo base es un Omni-Agent de arquitectura MoE con 34.659.988.096 parámetros totales (~35B), de los cuales aproximadamente 3B se activan por token, lo que permite inferencia en tiempo real con visión, audio y síntesis de voz en local.

La cuantización emplea el método propietario QuantWise v4.1 con calibración imatrix y preserva sin modificar los 9 módulos auxiliares Omni oficiales (vision, audio, tts y token2wav) en precisión F16 completa (3,26 GiB en total). Se ofrece en tres niveles —Good, Medium y Small— con tamaños de 16,79 GiB, 14,25 GiB y 12,40 GiB respectivamente, orientados a GPUs de 16 a 32 GiB.

Su relevancia radica en que reduce el tamaño frente a los GGUF oficiales de OpenBMB manteniendo o mejorando la fidelidad frente al modelo BF16 de referencia (menor divergencia KL), con una ventana de contexto nativa de 262.144 tokens y licencia Apache 2.0 que permite uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Gated Delta Net (ratio 3:1), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 34.659.988.096 (~35B) |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | GGUF QuantWise v4.1 en tiers Good (16,79 GiB), Medium (14,25 GiB) y Small (12,40 GiB); módulos Omni auxiliares en F16 |
| Idiomas soportados | en, zh, fi, de, fr, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o-5_5 de OpenBMB es un MoE híbrido que combina Gated Delta Net con atención tradicional en proporción 3:1: solo 10 de las 40 capas emplean atención KV completa (2 cabezas KV de 256 dimensiones, 10,63 KiB/token en KV Q8_0). Cuenta con 256 expertos y activa 8 por token, lo que reduce el coste computacional a ~3B parámetros activos.

La cuantización QuantWise v4.1 se construye estrictamente a partir de la release oficial BF16 sin poda de expertos ("Official-Origin Only"), aplicando calibración imatrix y una alineación residual denominada SOMA-LAST. Según el autor, esto produce una divergencia KL un 26% menor que el Q4_K_M oficial de OpenBMB con 2,92 GiB menos de peso en el tier Good, y un 18,2% menor en Medium con respecto a mix_q3gud_im. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento y código (HumanEval y HumanEval+ altos según el autor).
- Modalidad omni "any-to-any": visión (imagen y vídeo en directo vía webcam o pantalla), audio de entrada y síntesis de voz (TTS con Token2Wav).
- Conversación full-duplex: escucha y habla simultáneamente en tiempo real.
- Modo de razonamiento configurable en llama.cpp mediante `--reasoning-format deepseek` (etiquetas think).
- Capacidades multilingües en inglés, chino, finés, alemán, francés y español.
- Despliegue en llama.cpp y llama-server; integración con llama-omni-cli para el pipeline Omni completo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: el autor lo describe como Omni-Agent, pero no se detallan mecanismos específicos.

## Casos de uso

- Asistente de voz en tiempo real: el modelo puede mantener conversaciones full-duplex con entrada de micrófono y síntesis de voz gracias a los módulos audio y TTS en F16, con una ventana de 262K tokens que permite contexto conversacional extenso.
- Análisis de vídeo en directo: con los módulos de visión activos, puede procesar feeds de webcam o capturas de pantalla y responder verbalmente, adecuado para soporte remoto o asistencia visual.
- Generación de código en local: HumanEval/HE+ en torno al 92% permiten usarlo como asistente de programación en entornos sin conexión con llama.cpp o llama-server.
- Agente omni en una única GPU de 16 GiB: el tier Small (12,40 GiB + 3,26 GiB de módulos F16) cabe en tarjetas RTX 4060 Ti/5060 Ti/5070 Ti de 16 GB, habilitando asistentes multimodales en hardware de consumo.
- Procesamiento de documentos multilingües: soporte de seis idiomas (en, zh, fi, de, fr, es) con contexto de 262K, útil para resúmenes y extracción sobre documentos largos.
- Investigación sobre cuantización MoE: los tres tiers con métricas KLD frente a BF16 permiten estudiar el impacto de la cuantización en modelos híbridos con expertos.
- Atención al cliente automatizada: la combinación de audio de entrada, TTS y contexto largo permite gestionar conversaciones multi-turno por voz con retención de contexto.

## Benchmarks y rendimiento

| Modelo | Tamano (GiB) | KLD medio | KLD EN / Code / FI | Top-p % | pp512 (tok/s) | tg128 (tok/s) | HumanEval / HE+ | Euro-120 CJK |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| OpenBMB Stock Q4_K_M | 19,71 | dato truncado en la model card | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| QuantWise v4.1 Good | 16,79 | 0,0262 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| QuantWise v4.1 Medium | 14,25 | 0,0379 | no disponible | no disponible | no disponible | no disponible | 94,5% / 92,1% | no disponible |
| QuantWise v4.1 Small | 12,40 | no disponible | no disponible | no disponible | 12.960 (prompt) | 331 | 93,9% / 92,1% | no disponible |
| Stock mix_q3gud_im | 14,44 | 0,0464 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la tabla de benchmarks de la model card está truncada en la información proporcionada; los valores de KLD y HumanEval/HE+ proceden del texto descriptivo del autor. Las cifras de pp512/tg128 se midieron en una RTX 5090 con llama.cpp b13709. Velocidad global citada por el autor: 320–342 tokens/s en una RTX 5090.

## Requisitos de hardware

- VRAM estimada (LLM + módulos Omni F16 de 3,26 GiB + caché KV Q8_0):
  - Tier Good: 16,79 + 3,26 = 20,05 GiB; con contexto completo 262K requiere ~24 GiB de VRAM.
  - Tier Medium: 14,25 + 3,26 = 17,51 GiB; cabe en 24 GiB con contexto completo.
  - Tier Small: 12,40 + 3,26 = 15,66 GiB; cabe en GPU de 16 GiB (KV de ~2,9 GiB para 262K en texto, ~112K con visión y audio).
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 (24–32 GiB) para los tiers Good y Medium; RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB o RTX 5070 Ti 16 GB para Small; Mac con 24–32 GB de memoria unificada.
- Cabe en GPU de consumo: sí, el tier Small en tarjetas de 16 GiB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), llama-omni-cli de OpenBMB para el pipeline Omni completo. vLLM, TGI y Ollama: no disponibles para este formato según la información proporcionada.
- Latencia y throughput: 320–342 tokens/s de generación en RTX 5090; 12.960 tok/s de prompt y 331 tok/s de decodificación en tier Small; KV Q8_0 ocupa 2,66 GiB para 262K tokens (10,63 KiB/token) y 20,00 KiB/token en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5_5 QuantWise v4.1 (este) | 34,66B totales, ~3B activos | 262.144 | KLD 0,0262 (Good), HumanEval 94,5% (Medium) | Apache 2.0 | GGUF en HF (0 descargas) |
| OpenBMB MiniCPM-o-5_5 stock Q4_K_M | ~35B MoE | 262.144 | KLD 0,0354, 19,71 GiB | Apache 2.0 | GGUF oficial |
| OpenBMB MiniCPM-o-5_5 mix_q3gud_im | ~35B MoE | 262.144 | KLD 0,0464, 14,44 GiB | Apache 2.0 | GGUF oficial |
| Alternativas fuera de la familia MiniCPM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante en la información disponible es frente a las cuantizaciones oficiales del mismo modelo base: la versión QuantWise reduce tamaño y KLD en los tiers Good y Medium.

## Limitaciones y advertencias

- El repo tiene 0 descargas y 0 likes: no existe validación externa de la comunidad sobre las métricas declaradas por el autor.
- Las cifras de benchmarks provienen únicamente del autor y la tabla completa está truncada; no se han publicado resultados independientes.
- Riesgo de fuga de caracteres CJK/Cirílico en idiomas europeos: el autor incluye la prueba Euro-120 precisamente para detectarlo, pero el valor resultante no se muestra en la información disponible.
- Riesgo de alucinación típico de modelos generativos: no se documentan mecanismos de mitigación en la model card.
- Idioma: aunque se listan seis idiomas, el modelo base tiene origen OpenBMB (chino-inglés); los idiomas europeos, incluido el español, pueden tener rendimiento inferior no cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base openbmb/MiniCPM-o-5_5 antes de producción.
- Uso del modo de razonamiento: requiere configurar `--reasoning-format deepseek` en llama.cpp; no se documenta el comportamiento sin esa opción.
- El pipeline Omni completo necesita los 9 módulos F16 en directorios específicos (vision/, audio/, tts/, token2wav-gguf/); un empaquetado incorrecto rompe la auto-detección.
- No hay información sobre tool calling, agentes multi-paso, sesgos ni guías de seguridad, salvo la mención a un test Safety-10 sin resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/MiniCPM-o-5_5-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio llama.cpp: no disponible (no referenciado en la información proporcionada)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada

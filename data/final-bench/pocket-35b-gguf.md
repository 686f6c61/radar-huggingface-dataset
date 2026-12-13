# FINAL-Bench/POCKET-35B-GGUF

## Resumen
POCKET-35B-GGUF es una distribucion cuantizada en formato GGUF del modelo Darwin-36B-Opus, publicada por FINAL-Bench (equipo VIDRAFT). Se trata de un modelo de mezcla de expertos (MoE) disperso de 34.660.610.688 parametros totales (aproximadamente 34,66 mil millones) con unos 3 mil millones de parametros activos por token, disenado para ejecutarse en local, incluso sin GPU, mediante llama.cpp. La model card lo presenta como un modelo "coreano-tuned" orientado a PC locales.

El problema que resuelve es el despliegue de un modelo de gran tamano en hardware de consumo y en el borde (portatiles, escritorio, moviles iPhone y Android), ofreciendo builds GGUF completos con cuantizaciones que van desde Q2_K hasta Q4_K_M y superiores. La cuantizacion Q4_K_M ocupa 21,2 GB, segun la model card, y el repositorio completo suma 59,1 GB.

Es relevante ahora porque combina una arquitectura MoE con pocos parametros activos (lo que reduce el coste computacional por token) con un empaquetado GGUF optimizado con imatrix, lo que lo hace atractivo para inferencia en CPU y en dispositivos de borde. La familia Darwin se presenta como derivada de Qwen3.8-Flash-Next en sus capas de expertos, con capas de atencion y de experto compartido reconstruidas mediante auto-mejora recursiva, segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) disperso; linaje qwen3_5_moe / Darwin |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | Aproximadamente 3 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (recomendada por el autor), Q4_K_M (21,2 GB) y otros builds GGUF del repositorio |
| Idiomas soportados | no disponible (la model card indica "Korean-tuned") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |
| Modelo base | FINAL-Bench/Darwin-36B-Opus |
| Tamano del repositorio | 59,1 GB |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos dispersa: de los 34,66 mil millones de parametros totales solo se activan aproximadamente 3 mil millones por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. La model card lo etiqueta con los tags `mixture-of-experts`, `moe`, `qwen3_5_moe` y `darwin`, y situa su origen en la familia Darwin, derivada de Qwen3.8-Flash-Next. Segun la model card, las capas de expertos se heredan del modelo padre y solo se reconstruyen las capas de atencion y de experto compartido mediante auto-mejora recursiva (RSI). Esta ficha se publica como cuantizacion GGUF del checkpoint Darwin-36B-Opus, no como un entrenamiento nuevo.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion se ha generado con imatrix (segun los tags), lo que suele mejorar la calidad de las cuantizaciones de baja profundidad de bits. El repositorio incluye multiples builds GGUF del modelo completo.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento (tag `reasoning`); la model card menciona etiquetas think en la familia Darwin.
- Ejecucion en local sobre CPU mediante llama.cpp, sin GPU.
- Despliegue en dispositivos de borde: iPhone y Android (tags `on-device`, `mobile`, `iphone`, `android`, `edge`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingues: no disponibles de forma explicita; la model card lo describe como ajustado para coreano.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita.
- Vision y audio: no disponibles.

## Casos de uso
- Asistente conversacional local en portatil: ejecutar el build Q4_K_M (21,2 GB) con llama.cpp para mantener conversaciones multi-turno sin conexion ni GPU dedicada, aprovechando los aproximadamente 3 B de parametros activos por token.
- Despliegue en escritorio sin GPU: usar el build Q2_K recomendado por el autor para equipos con poca memoria y CPU, con el objetivo de mantener el modelo completo en RAM.
- Prototipado en movil: emplear los builds orientados a iPhone y Android para aplicaciones de texto en el dispositivo, reduciendo la dependencia de la nube.
- Razonamiento asistido en local: aprovechar el tag `reasoning` para tareas de analisis y resolucion de problemas en entornos aislados.
- Experimentacion e investigacion: comparar el comportamiento de un MoE de 34,66 B con 3 B activos frente a modelos densos del mismo orden en tareas de generacion de texto.
- Integracion en pipelines con endpoints: al estar marcado como `endpoints_compatible`, servir el modelo detras de una API compatible para aplicaciones conversacionales internas.
- Escenarios con requisitos de privacidad: procesar texto sensible en local, sin enviar datos a servicios externos, gracias a la ejecucion on-device.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks del modelo POCKET-35B-GGUF en la informacion disponible. La model card incluye resultados de la familia Darwin en el benchmark SuperCLUE de noviembre de 2026, pero corresponden a Darwin-180B-RSI-R3, no a este modelo:

| Modelo | Desarrollador | Pesos abiertos | Razonamiento matematico y cientifico (SuperCLUE nov. 2026) |
|---|---|---|---|
| GPT-6.1-Sol | OpenAI | No | 76,32 |
| Darwin-180B-RSI-R3 | VIDRAFT | Si | 73,68 |
| Gemini-4-Argon | Google | No | 71,05 |
| DeepSeek-V4.1-Flash | DeepSeek | Si | 71,05 |
| Grok-4.7 | xAI | No | 68,42 |
| Qwen3.8-Max-0902 | Alibaba | No | 68,42 |
| GLM-5.3 | Zhipu AI | Si | 65,79 |
| Kimi-K3.1-Pro | Moonshot | Si | 63,16 |
| Qwen3.8-Flash (padre de Darwin-180B) | Alibaba | Si | 57,89 |

Estos datos son de SuperCLUE y no de FINAL-Bench; no son extrapolables a POCKET-35B-GGUF.

## Requisitos de hardware
- VRAM/RAM estimada: el build Q4_K_M ocupa 21,2 GB de fichero; el build Q2_K es menor y es el recomendado por el autor para equipos con recursos limitados. El repositorio completo suma 59,1 GB.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecucion en CPU, por lo que no se especifican GPU objetivo.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano, Q4_K_M (21,2 GB) podria encajar en GPU con 24 GB de VRAM, pero no se confirma en la informacion.
- Opciones de despliegue: llama.cpp (libreria principal), builds GGUF; compatibilidad con endpoints. No se confirma soporte de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de POCKET-35B-GGUF para una comparativa rigurosa. A continuacion se comparan caracteristicas estructurales con alternativas de la misma familia y categoria, con los datos disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| POCKET-35B-GGUF | 34,66 B (MoE, ~3 B activos) | no disponible | Apache 2.0 | GGUF | Objetivo CPU y borde |
| POCKET-27B-GGUF | no disponible (Qwen3.8-27B) | no disponible | no disponible | GGUF Q6_K (22,43 GB) | Orientado a GPU de 24 GB |
| POCKET-27B-Pi-GGUF | no disponible | no disponible | no disponible | GGUF (16,5 GB) | Especialista en codigo |
| Darwin-36B-Opus | 36 B (checkpoint base) | no disponible | no disponible | safetensors (presumible) | Modelo base sin cuantizar |

## Limitaciones y advertencias
- La model card esta orientada a promocionar la familia Darwin y contiene afirmaciones de rendimiento (SuperCLUE) sobre otros modelos de la familia, no sobre este.
- No se publican benchmarks propios de POCKET-35B-GGUF, por lo que su calidad real no esta verificada de forma independiente.
- El modelo esta descrito como "Korean-tuned"; el soporte de otros idiomas, incluido el castellano, no esta confirmado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion publicada de fidelidad.
- Las cuantizaciones de baja profundidad de bits (Q2_K) pueden degradar la calidad; el autor recomienda Q2_K por motivos de recursos, no necesariamente de calidad.
- No se detalla la longitud de contexto soportada, lo que limita la planificacion de cargas con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Darwin-36B-Opus.
- No se confirma soporte de tool calling ni de agentes, pese a los tags de razonamiento.

## Enlaces
- Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- Repositorio de ficheros: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF/tree/main
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Guia de instalacion: https://vidraft.net/p/pocket.html?model=pocket_35b
- POCKET-27B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF
- POCKET-27B-Pi-GGUF: https://huggingface.co/FINAL-Bench/POCKET-27B-Pi-GGUF
- POCKET-Darwin-180B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- Darwin-180B-RSI-R3: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Leaderboard SuperCLUE: https://www.superclueai.com/homepage

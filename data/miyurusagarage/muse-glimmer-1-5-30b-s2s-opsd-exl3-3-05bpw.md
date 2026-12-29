# miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-3.05bpw

## Resumen

Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-3.05bpw es una cuantización mixta de precisión en formato EXL3 (ExLlamaV3) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `miyurusagarage`. El paquete combina el modelo base de Meta con un LoRA de autodestilación denominado S2S-OPSD (sin verificador, `r=16`, `alpha=32`, aplicado en las capas L24..L51), fusionado en FP32 antes de cuantizar.

La cuantización se ha optimizado empíricamente minimizando la divergencia KL, con una asignación convexa de bits por tensor (trellis de medio bit, `k_step=0.5`, codebook `mul1`), calibración con 250 muestras propias de 2048 tokens y medición de sensibilidad por tensor con LDLQ. El resultado ocupa aproximadamente 10,17 GB de pesos en GPU (2,96 bits por peso efectivo más 5 bpw de overhead) dentro de un repositorio de 14,3 GB en safetensors.

Es relevante porque permite ejecutar un modelo nominal de 30B (7,15 mil millones de parámetros activos según los metadatos del Hub) en GPUs de consumo, con la torre de visión preservada a 6 bpw para inferencia multimodal y un LoRA que, según el autor, mejora LiveCodeBench v6 (+9,0 puntos en greedy), AIME 2025+2026 (+10,0 puntos) y reduce la tasa de alucinación de AA-Omniscience v1.1 del 44,68 % al 39,66 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; tag `muse_glimmer` del modelo base con torre de visión (multimodal). Almacenamiento EXL3 con trellis de cuantización |
| Parámetros totales | Nominal 30B según el nombre; 7.153.740.160 según los metadatos del Hub (no disponible aclaración de la discrepancia) |
| Parámetros activos | No disponible (el tamaño de los pesos es compatible con un modelo denso o con MoE; no se indica) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 mixed-precision con asignación media bit (`k_step 0.5`), codebook `mul1`, `-eb 16` (embeddings BF16 sin cuantizar), `-vb 6` (torre de visión a 6 bpw); 2,96 bpw efectivos en GPU + 5h de overhead |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3/ExLlamaV3) |
| Tamaño del repositorio | 14,3 GB |
| Peso efectivo en GPU | ~10,17 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Fecha de creación | 2026-12-29 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la información disponible (solo el tag `muse_glimmer`), aunque la existencia de una torre de visión inferida por la opción `-vb 6` confirma que es multimodal. El procedimiento de cuantización sí está documentado: fusión del LoRA S2S-OPSD en FP32 sobre el modelo base, calibración con una traza autogenerada de 250 secuencias de 2048 tokens (`sc_trace.py`), medición de sensibilidad por tensor con deformación LDLQ (`sc_measure.py --shaped`), y asignación convexa de bits por tensor con paso de medio bit y empate entre `k_proj` y `v_proj` (`sc_optimize.py --k_step 0.5 --tie "k_proj+v_proj"`), usando codebook `mul1`.

El LoRA S2S-OPSD se describe como autodestilación sin verificador, con rango 16, alpha 32 y aplicado en las capas L24..L51. El autor reporta mejoras del modelo fusionado en BF16 frente al base original antes de cuantizar: LiveCodeBench v6 pasa de 49,0 % a 58,0 % en greedy y de 52,25 % a 55,50 % en Avg@4 con un 13,0 % menos de tokens; AIME 2025+2026 de 60,0 % a 70,0 % en greedy y de 65,00 % a 67,92 % en Avg@4 con un 10,1 % menos de tokens. La reducción de longitud de las respuestas es un objetivo explícito del S2S-OPSD, coherente con la bajada de tokens. No se indica si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general (modelo LLM de gran tamaño).
- Razonamiento matemático: AIME 2025+2026 con 70,0 % greedy según el autor (sobre el BF16 fusionado, no sobre la cuantización).
- Generación y razonamiento sobre código: LiveCodeBench v6 58,0 % greedy en el BF16 fusionado.
- Capacidad multimodal: la torre de visión se mantiene a 6 bpw, por lo que se preserva la inferencia sobre imágenes.
- Verificación empírica de calidad de cuantización mediante KLD (optimización de bits por sensibilidad).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Idiomas específicos: no disponibles.
- Modos especiales (thinking, audio, etc.): no disponibles.

## Casos de uso

- Despliegue local en GPU de consumo: con ~10,17 GB de pesos EXL3, el modelo cabe en GPUs de 12–16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) usando ExLlamaV3, TabbyAPI o Whizzfer `mg2`, que mantiene los embeddings BF16 en RAM de host sin consumir VRAM.
- Asistente de programación en estación de trabajo: el S2S-OPSD mejora LiveCodeBench v6 en 9 puntos sobre el base y reduce la longitud de las respuestas un 13 %, lo que abarata el coste de generación en bucle de edición de código.
- Resolución de problemas matemáticos con justificación: el AIME 2025+2026 al 70 % en greedy indica capacidad de rompecabezas de competición, útil para agentes de verificación de soluciones o generación de problemas con solución.
- Análisis de imágenes con texto asociado: la torre de visión a 6 bpw permite describir capturas, extraer texto de documentos o etiquetar imágenes sin perder la cuantización del LLM.
- Servicio de chat multi-turno en servidor modesto: si el contexto efectivo lo permite (no publicado), puede servir como backend de chat con TabbyAPI y batch dinámico.
- Evaluación de calidad de cuantizaciones: el propio repositorio documenta el pipeline reproducible (calibración, sensibilidad LDLQ, optimización convexa de bits), lo que permite reutilizar la metodología para cuantizar otros modelos de la misma familia.
- Filtrado de alucinaciones en tareas de conocimiento: AA-Omniscience v1.1 baja de -13,33 a -10,33 y la tasa de alucinación del 44,68 % al 39,66 %, útil en pipelines donde el modelo debe abstenerse frente a preguntas fuera de dominio.
- Prototipado en I+D sin GPU de datacenter: al no requerir A100/H100 para inferencia, sirve para estudiar rutas de fusión LoRA + cuantización antes de mover a producción.

## Benchmarks y rendimiento

Los resultados publicados se refieren al modelo fusionado en BF16 comparado con el base de Meta, no a la cuantización EXL3:

| Benchmark | Base BF16 | S2S-OPSD BF16 | Delta |
|---|---|---|---|
| LiveCodeBench v6 (100), greedy | 49,0 % | 58,0 % | +9,0 |
| LiveCodeBench v6 (100), Avg@4 | 52,25 % | 55,50 % | +3,25 |
| LiveCodeBench v6, tokens | — | — | -13,0 % |
| AIME 2025+2026 (60), greedy | 60,0 % | 70,0 % | +10,0 |
| AIME 2025+2026 (60), Avg@4 | 65,00 % | 67,92 % | +2,92 |
| AIME 2025+2026, tokens | — | — | -10,1 % |
| AA-Omniscience v1.1 (300), score | -13,33 | -10,33 | +3,0 |
| AA-Omniscience v1.1, alucinación | 44,68 % | 39,66 % | -5,02 |
| Pesos GPU efectivos | — | 10,167 GB | — |
| Safetensors totales | — | 14,308 GB | — |

No se proporcionan métricas de la versión EXL3 frente a la BF16 (KLD final, perplejidad) ni resultados de MMLU, HumanEval u otros benchmarks.

## Requisitos de hardware

- VRAM estimada: ~10,17 GB de pesos en GPU; los embeddings BF16 se pueden dejar en RAM de host con TabbyAPI o Whizzfer `mg2` (0,00 GB adicionales de VRAM), por lo que el total práctico parte de esos ~10 GB.
- GPUs recomendadas: RTX 3080 12 GB, RTX 3060 12 GB, RTX 4070 Ti 12 GB, RTX 4080/4090 16–24 GB, L40S, A100, H100.
- GPU de consumo: sí, cabe en 12 GB si se aloja `embed_tokens` en RAM; en 16 GB/24 GB hay margen para KV cache y batch.
- Despliegue: ExLlamaV3 (requerido por el formato EXL3), TabbyAPI, Whizzfer `mg2`; no es compatible con llama.cpp, Ollama ni vLLM en formato EXL3 sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en el mismo rango con cuantización EXL3 y esta combinación de LoRA, ni de datos del modelo base original para contrastar. Se indica:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (EXL3 3,05 bpw) | 30B nominales / 7,15B según Hub | No disponible | Apache 2.0 | Hugging Face | Cuantización EXL3 + LoRA S2S-OPSD |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | Apache 2.0 | Hugging Face | Base de la cuantización; sin LoRA |
| Alternativas equivalentes | No disponible | No disponible | No disponible | No disponible | No se aportan datos |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a la fusión BF16, no a la cuantización EXL3; el degradado real por cuantización (KLD, perplejidad, benchmarks) no está documentado en la información disponible.
- El autor indica una discrepancia entre el nombre del modelo (30B) y el recuento de parámetros de los metadatos del Hub (7.153.740.160), sin aclaración de si se trata de un MoE o de un error de metadatos.
- No se especifican idiomas soportados ni longitud de contexto; no se puede asegurar el rendimiento multilingüe ni la ventana útil para tareas de contexto largo.
- Riesgo de alucinación: aunque se reporta una reducción del 5,02 % en AA-Omniscience v1.1, la tasa sigue siendo del 39,66 % en ese conjunto; no debe usarse como fuente sin citas.
- Licencia Apache 2.0, sin restricción comercial conocida más allá de las obligaciones de atribución del estilo Apache; el LoRA S2S-OPSD y el script de cuantización no tienen licencia ni enlace público indicados en la información disponible.
- Compatibilidad: al ser EXL3, solo funciona con ExLlamaV3/TabbyAPI/Whizzfer; no se puede cargar en llama.cpp, Ollama o vLLM sin reconversión, lo que limita los entornos de producción existentes.
- La cuantización está orientada a GPU y depende de codebook `mul1`; la calibración (250 × 2048 tokens) y la asignación por tensor pueden sesgar el rendimiento hacia dominios similares a la traza de calibración.
- Descargas y likes a cero en el momento de la consulta (2026-12-29), lo que indica un artefacto recién publicado sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-3.05bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3 (cuantizador): https://github.com/turboderp-org/exllamav3
- TabbyAPI: no disponible
- Whizzfer `mg2`: no disponible (referenciado en la model card, sin enlace)
- Scripts referidos (`sc_trace.py`, `sc_measure.py`, `sc_optimize.py`): no disponibles en la información
- Paper o blog del S2S-OPSD: no disponible

# HargenZ/ft-meta

## Resumen

`ft-meta` es un ajuste fino del modelo base `meta-models/Muse-Glimmer-30B` desarrollado por el usuario HargenZ para la competición White Circle Halo, en la pista `ft-meta`. El modelo está especializado en pronóstico de resultados de ensayos clínicos: dado un protocolo de ensayo registrado y una pregunta sobre un endpoint concreto, asigna una probabilidad a cada resultado candidato antes de que se publiquen los datos reales. No es un modelo de propósito general, sino una herramienta de investigación retrospectiva orientada a la predicción probabilística de desenlaces clínicos.

El modelo parte de un transformer de aproximadamente 29.776 millones de parámetros (29,78 B) y se ajusta mediante LoRA de rango 32 sobre 364 proyecciones de atención y feedforward, seguido de entrenamiento de preferencias offline y rondas de RL online supervisadas por White Circle. La relevancia actual reside en que demuestra un flujo de trabajo completo de ajuste fino con validación estadística rigurosa (intervalos de confianza, auditoría de solapamiento train-test, evaluación multi-semilla) sobre un dominio de alto valor como es la predicción de resultados de ensayos clínicos.

La licencia es Apache 2.0, heredada del modelo base, y el idioma declarado es únicamente inglés. El modelo se distribuye en formato safetensors con un tamaño de repositorio de 59,6 GB, lo que sugiere pesos en precisión completa o bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Muse-Glimmer-30B), ajuste fino con LoRA |
| Parametros totales | 29.776.626.688 (~29,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`). El entrenamiento se realizó sobre ocho GPU NVIDIA H100 de 80 GB, con un tiempo total de 49,98 minutos para la ruta seleccionada de dos etapas. Se aplicó LoRA de rango 32 con escalado 64 sobre 364 proyecciones de atención y feedforward, fusionando las actualizaciones entre etapas.

El proceso constó de tres fases: primero, un ajuste fino supervisado (SFT) con 8.010 ejemplos ponderados anteriores al corte; segundo, un entrenamiento de preferencias offline (`offline/merged`) con 800 pares de respuestas a lo largo de 100 actualizaciones, seleccionado mediante validación en ensayos de Development 2025; y tercero, rondas separadas de RL online supervisadas por White Circle, con 2.400 pronósticos clínicos revisados (1.200 en la ronda 1 con 27 actualizaciones y 1.200 en la ronda 2 con 38 actualizaciones). La evaluación del modelo se basa en la lectura de probabilidades del siguiente token para las letras de opción en órdenes cíclicos, rescalando la confianza con una temperatura ajustada sobre los ensayos de Development 2025 (`fits.json`).

## Capacidades

- Pronóstico probabilístico de resultados de ensayos clínicos: asigna probabilidades a opciones de resultado candidatas a partir de un protocolo y una pregunta sobre un endpoint.
- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento sobre documentos técnicos y protocolos clínicos en inglés.
- Lectura calibrada de probabilidades del siguiente token con rescalado por temperatura.
- Capacidades generales heredadas del modelo base, evaluadas en GSM8K, BFCL, IFEval y MMLU-Pro (ver benchmarks).
- Soporte de tool calling: no disponible en la información proporcionada (BFCL se evalúa como capacidad general, pero no se detalla soporte nativo de function calling).
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking: no disponible.

## Casos de uso

- Investigación retrospectiva de ensayos clínicos: dado un protocolo histórico y una pregunta sobre un endpoint, el modelo estima la probabilidad de cada desenlace antes de conocer los resultados, útil para calibrar modelos predictivos y estudiar qué factores correlacionan con el éxito o fracaso de un ensayo.
- Análisis de viabilidad de protocolos: un equipo de diseño de ensayos puede usar el modelo para explorar la probabilidad de alcanzar un endpoint primario antes de lanzar el estudio, como señal preliminar en fases de planificación.
- Evaluación de calibración probabilística: investigadores en metodología pueden usar las probabilidades del modelo (con el rescalado por temperatura incluido) para estudiar la calibración de LLM en dominios científicos especializados, comparando Brier scores y macro-F1.
- Benchmarking de ajuste fino en dominios científicos: el modelo sirve como referencia reproducible de un pipeline SFT + preferencias + RL sobre un transformer de ~30 B, con auditoría de solapamiento train-test documentada.
- Extracción de señales en literatura y registros de ensayos: el modelo puede procesar protocolos en inglés y responder preguntas estructuradas sobre endpoints, integrándose en flujos de revisión sistemática.
- Estudio de degradación de capacidades generales tras ajuste fino especializado: los resultados publicados (caída en GSM8K, BFCL e IFEval, subida en MMLU-Pro) permiten analizar el trade-off entre especialización y capacidades generales en modelos de ~30 B.

## Benchmarks y rendimiento

Resultados verificados en 2026 sobre el checkpoint `offline/merged`:

| Benchmark | Base | `ft-meta` | Delta |
|---|---|---|---|
| Pooled 773 preguntas held-out 2026 (274 ensayos, 3 semillas) | 70,63 % | 78,18 % | +7,55 pp (IC 95 %: +1,79 a +13,37) |
| Summer 2026 binario, macro-F1 (268 preguntas, 103 ensayos) | 58,63 % | 77,98 % | +19,35 pp (IC 95 %: +9,70 a +28,61) |
| Summer 2026 binario, Brier | 0,2393 | 0,1610 | −0,0783 |
| Fall 2026 binario, macro-F1 (436 preguntas, 141 ensayos) | 58,67 % | 73,72 % | +15,05 pp |
| GSM8K (400 preguntas) | 94,33 % | 89,00 % | −5,33 pp |
| BFCL (400 preguntas) | 89,58 % | 85,83 % | −3,75 pp |
| IFEval (400 preguntas) | 86,25 % | 81,67 % | −4,58 pp |
| MMLU-Pro (400 preguntas) | 26,19 % | 50,71 % | +24,52 pp |
| Agregado 400 preguntas | 67,92 % | 73,50 % | +5,58 pp |

Comparación con GPT-6.3-Astra en las mismas 773 preguntas: 80,34 % en modo `xhigh` y 82,41 % en modo `max`. En Summer 2026 binario, GPT-6.3-Astra `xhigh` obtiene 77,49 % (+0,50 pp frente a `ft-meta`, IC −6,44 a +6,56).

## Requisitos de hardware

- VRAM estimada para inferencia: con ~29,78 B parámetros, en bf16 se requieren aproximadamente 60 GB de VRAM; en cuantización de 8 bits, unos 30 GB; en 4 bits, unos 15-16 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: el autor evaluó con dos NVIDIA H100 de 80 GB (una por semilla en la evaluación). Para inferencia en bf16 se necesita al menos una A100 80GB o H100 80GB.
- GPU de consumo: no cabe en bf16 en GPU de consumo. En cuantización de 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no está verificado por el autor.
- Opciones de despliegue: no especificadas por el autor; al ser un transformer estándar en safetensors, es compatible con vLLM, TGI y llama.cpp (previa conversión a GGUF), aunque no se documenta soporte explícito.
- Latencia y throughput: la evaluación completa por semilla terminó en 105-119 s tras 138-143 s de setup en dos H100, con límite de 7.100 s. No se publican cifras de throughput de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ft-meta` (HargenZ) | ~29,78 B | no disponible | 78,18 % pooled 2026; macro-F1 77,98 % Summer 2026 | Apache 2.0 | Hugging Face (0 descargas) |
| GPT-6.3-Astra (`xhigh`) | no disponible | no disponible | 80,34 % pooled 2026; macro-F1 77,49 % Summer 2026 | propietaria | API |
| GPT-6.3-Astra (`max`) | no disponible | no disponible | 82,41 % pooled 2026 | propietaria | API |
| `ft-nemotron` (withheld) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de ~30 B comparables en esta tarea específica en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente retrospectivo en investigación: el autor declara explícitamente que los pronósticos no tienen uso clínico validado.
- Riesgo de alucinación: como modelo generativo, puede producir respuestas plausibles pero incorrectas sobre protocolos o endpoints; la evaluación se basa en probabilidades de letras de opción, no en texto libre verificado.
- Degradación de capacidades generales: GSM8K cae 5,33 pp, BFCL 3,75 pp e IFEval 4,58 pp respecto al modelo base, lo que indica pérdida de habilidades generales tras el ajuste fino especializado.
- Idioma: solo inglés; no se garantiza comportamiento en castellano u otros idiomas.
- Longitud de contexto: no documentada, lo que limita la planificación de despliegues con protocolos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de `meta-models` y el autor no detalla condiciones adicionales más allá de heredar la licencia del padre.
- Reproducibilidad: repeticiones de la evaluación cambiaron puntuaciones de una sola semilla hasta 0,26 pp; el recibo conserva las puntuaciones originales por semilla.
- Madurez: 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción ni comunidad establecida.
- Exclusión de 1.112 llamadas erróneas en las revisiones online en lugar de sustituirlas por un evaluador local, lo que puede sesgar la estimación de las rondas de RL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HargenZ/ft-meta
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Writeup de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission
- Explorador de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission#platforms
- Repositorio de entrenamiento Halo: https://github.com/whitecircle/halo

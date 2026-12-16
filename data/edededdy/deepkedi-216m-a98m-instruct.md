# edededdy/DeepKedi-216M-A98M-Instruct

## Resumen

DeepKedi-216M-A98M-Instruct es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 215,6 millones de parámetros totales y 97,6 millones activos, desarrollado por el usuario edededdy dentro de la serie de investigación DeepKedi. Se trata de la versión con ajuste por instrucciones (SFT) y refuerzo con GRPO del modelo base DeepKedi-216M-A98M-base, entrenado desde cero con una arquitectura inspirada en DeepSeek-V3 que combina Multi-Head Latent Attention (MLA) con MoE sin capa auxiliar de balanceo.

El modelo está pensado como artefacto educativo y de investigación: demuestra de extremo a extremo chat multi-turno, trazas de razonamiento explícitas (etiquetas think), llamadas a herramientas en JSON y aprendizaje por refuerzo verificable, todo entrenado localmente en una GPU integrada AMD Radeon 890M con ROCm y un coste de 0 dólares. Su relevancia radica en que reproduce técnicas de modelos frontera (MLA, MoE, GRPO) a una escala que cabe en hardware de consumo.

Se distribuye en safetensors (fp32) y en GGUF con cuantizaciones F16, Q8_0, Q5_0 y Q4_0 bajo arquitectura `deepseek2`, listo para llama.cpp y LM Studio. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-Head Latent Attention (MLA), estilo DeepSeek-V3, sin capa auxiliar de balanceo |
| Parámetros totales | 215,6 M (216M) |
| Parámetros activos | 97,6 M (76,6 M activos sin embeddings) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento SFT usó bloques empaquetados de 1.024 tokens |
| Tipos de cuantización | F16, Q8_0, Q5_0, Q4_0 (GGUF); fp32 en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch fp32) y GGUF (`deepseek2`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con Multi-Head Latent Attention (MLA), la misma familia de atención que emplea DeepSeek-V3, y enrutamiento MoE sin pérdida auxiliar de balanceo. El vocabulario es un BPE a nivel de byte de 32K tokens con plantilla de chat Jinja propia. Los GGUF incluyen la permutación NeoX→interleaved RoPE necesaria para `deepseek2`.

El modelo base se preentrenó con 7,30B tokens (pretraining más annealing). Sobre él se aplicaron dos fases de post-entrenamiento, ambas ejecutadas localmente en una AMD Radeon 890M (15,4 GB de VRAM, ROCm en bf16):

- **SFT (Stage 3A):** 20.000 conversaciones y 20,4M tokens, mezclando 7.000 de smoltalk, 4.000 de tulu-3-sft-mixture, 4.000 de OpenCodeInstruct, 3.000 de hermes-function-calling-v1 y 2.000 trazas nativas con etiquetas think y tool_call. Enmascaramiento exacto de pérdida solo en turnos del asistente, empaquetado en bloques de 1.024 tokens, AdamW con lr 5e-5 coseno a 2,5e-6, 686 pasos (2 épocas). Pérdida de validación de 1,7487 a 1,6597 (PPL 5,26), sin sobreajuste. Tiempo: 5,1 horas.
- **GRPO (Stage 3B):** 24 pasos de refuerzo sin crítico con penalización KL (coef 0,10) frente a la referencia SFT congelada. 256 prompts de entrenamiento y 32 de validación con tareas verificables (calculadora, conversión de unidades, estadísticas de cadenas). Recompensa máxima 1,0 repartida entre formato válido (+0,20), traza think no vacía (+0,20), decisión y esquema de herramienta correctos (+0,30) y respuesta verificable exacta (+0,30). KL final 0,0246; 5,4 minutos de cómputo.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de system prompts.
- Modo de razonamiento explícito mediante trazas delimitadas por etiquetas think.
- Llamada a herramientas (tool calling) estructurada en JSON con etiquetas tool_call y tool_response, apta para bucles de agente.
- Razonamiento de varios pasos y encadenamiento de decisiones con o sin herramienta.
- Generación de código (entrenado con OpenCodeInstruct).
- Aritmética y tareas matemáticas verificables de alcance limitado.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Visión y audio: no disponibles.

## Casos de uso

- **Prototipado de agentes con tool calling:** el modelo emite llamadas JSON estructuradas con etiquetas tool_call y tool_response, lo que permite construir bucles de agente básicos (calculadora, conversión de unidades, estadísticas de texto) en local para validar pipelines antes de escalar a modelos mayores.
- **Educación e investigación sobre MoE y MLA:** al ser entrenado desde cero y con receta documentada, sirve para estudiar el comportamiento de atención latente, el enrutamiento MoE y el efecto de GRPO en un entorno reproducible en portátil.
- **Chat conversacional ligero en dispositivos de bajos recursos:** con Q4_0 (117,1 MiB) o Q5_0 (142,8 MiB) cabe en cualquier equipo y permite demostrar asistentes conversacionales en Raspberry Pi o portátiles sin GPU dedicada.
- **Generación de código asistida en entornos sin conectividad:** su entrenamiento con OpenCodeInstruct le permite completar fragmentos y explicar código en escenarios aislados, siempre con revisión humana por su tasa de alucinación.
- **Investigación en RL verificable:** los prompts de matemáticas y herramientas con recompensa exacta sirven como banco de pruebas para experimentar con variantes de GRPO, KL y funciones de recompensa a bajo coste computacional.
- **Evaluación de cuantizaciones GGUF:** al ofrecer F16, Q8_0, Q5_0 y Q4_0 del mismo checkpoint, es útil para medir la degradación de calidad por cuantización en un modelo pequeño y comparar `deepseek2` en llama.cpp.
- **Generación de trazas de razonamiento para destilación:** las trazas think generadas pueden usarse como datos sintéticos para entrenar o evaluar modelos más pequeños en tareas de razonamiento estructurado.

## Benchmarks y rendimiento

Evaluación de razonamiento y tool calling verificable (32 prompts retenidos, decodificación greedy):

| Métrica | Pre-GRPO (SFT) | Post-GRPO (publicado) | Delta |
|---|---:|---:|---:|
| Recompensa verificable media | 0,819 | 0,850 | +0,031 |
| Validez de formato (think / tool_call) | 96,9 % | 100,0 % | +3,1 % |
| Tasa de traza de razonamiento | 96,9 % | 100,0 % | +3,1 % |
| Precisión de decisión de herramienta | 100,0 % | 100,0 % | Sin cambio |
| Precisión de respuesta verificable exacta | 43,8 % | 50,0 % | +6,2 % |

Comparativa base frente a instruct en benchmarks oficiales:

| Benchmark | Base | Instruct | Notas |
|---|---:|---:|---|
| SciQ (test, 1.000, con pasaje) | 59,5 % ± 1,6 % (66,4 % acc) | 57,6 % ± 1,6 % (63,8 % acc) | Split oficial completo |
| ARC-Easy (test, 2.376) | 41,6 % ± 1,0 % (44,5 % acc) | 40,7 % ± 1,0 % (42,5 % acc) | Split oficial completo |

Los datos de ARC-Easy en la model card aparecen truncados; no se dispone de más benchmarks oficiales en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia:** aproximadamente 0,4 GB en F16 (412,5 MiB), 0,22 GB en Q8_0 (219,8 MiB), 0,14 GB en Q5_0 (142,8 MiB) y 0,12 GB en Q4_0 (117,1 MiB), más overhead de contexto y runtime.
- **GPU recomendadas:** cualquier GPU con más de 1 GB de VRAM es suficiente; el propio autor entrenó y evaluó en una AMD Radeon 890M integrada (15,4 GB compartidos, ROCm). Funciona igualmente en RTX 4090, A100 o H100 sin aprovechar su capacidad.
- **Consumer GPU:** sí, cabe en cualquier GPU de consumo e incluso en CPU; también en dispositivos tipo Raspberry Pi con Q4_0.
- **Opciones de despliegue:** llama.cpp y LM Studio mediante los GGUF `deepseek2`; PyTorch con safetensors para fine-tuning o inferencia personalizada. vLLM, TGI y Ollama no están confirmados en la información disponible.
- **Latencia y throughput:** durante el SFT en Radeon 890M se registraron aproximadamente 1.100 tokens/s de entrenamiento; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepKedi-216M-A98M-Instruct | 215,6 M totales / 97,6 M activos | No disponible (entrenado con bloques de 1.024) | Apache 2.0 | MoE + MLA, tool calling y trazas think, GGUF incluido |
| DeepKedi-216M-A98M-base | 215,6 M totales / 97,6 M activos | No disponible | Apache 2.0 | Mismo modelo sin SFT ni GRPO; pierde formato y tool calling |
| SmolLM2-135M-Instruct | 135 M densos | 2.048 tokens | Apache 2.0 | Alternativa densa de tamaño similar; sin MoE ni MLA |
| Qwen2.5-0.5B-Instruct | 494 M densos | 32.768 tokens | Apache 2.0 | Mayor tamaño y contexto; más capacidad general |

No se dispone de comparativas oficiales con estos modelos en la información proporcionada; la tabla recoge solo datos públicos conocidos de cada uno.

## Limitaciones y advertencias

- **Alucinación de hechos y aritmética mental:** el propio autor advierte que el modelo inventa datos concretos y falla en cálculo mental; no debe usarse en aplicaciones críticas.
- **Tamaño muy reducido:** con 97,6 M parámetros activos, su conocimiento factual y su capacidad de razonamiento son limitados; la precisión en respuestas verificables exactas es del 50 %.
- **Solo inglés:** no hay soporte multilingüe declarado.
- **Contexto corto:** el entrenamiento SFT usó bloques de 1.024 tokens y no se documenta una ventana mayor; conversaciones largas pueden degradarse.
- **Formato de herramientas rígido:** depende de etiquetas específicas (think, tool_call, tool_response) y de la plantilla Jinja; integrarlo fuera de ese formato puede romper el comportamiento.
- **Licencia Apache 2.0:** permite uso comercial, pero el modelo se distribuye como artefacto de investigación sin garantías.
- **No afiliado a DeepSeek:** aunque use arquitectura estilo DeepSeek-V3, es un proyecto independiente de edededdy.
- **Sesgos:** no se documentan análisis de sesgos; al entrenarse con datasets públicos (smoltalk, tulu-3, OpenCodeInstruct, hermes-function-calling) hereda los sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/edededdy/DeepKedi-216M-A98M-Instruct
- Modelo base: https://huggingface.co/edededdy/DeepKedi-216M-A98M-base
- Repositorio de la serie DeepKedi: https://github.com/EdmundMartin/DeepKedi
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset allenai/tulu-3-sft-mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1

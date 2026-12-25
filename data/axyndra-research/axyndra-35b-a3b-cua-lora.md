# Axyndra-Research/Axyndra-35B-A3B-CUA-LoRA

## Resumen

Axyndra-35B-A3B-CUA-LoRA es un adaptador LoRA de segunda etapa orientado a computer use (CUA) y GUI grounding, desarrollado por Axyndra-Research sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un transformer multimodal de tipo mixture-of-experts (MoE) con integración de entradas image-text-to-text. Resuelve el problema de localizar y accionar elementos de interfaz gráfica a partir de una instrucción en lenguaje natural y una captura de pantalla, tarea clave para agentes capaces de operar aplicaciones reales por GUI.

El adaptador es extremadamente compacto (23 MB, rango r=16, alpha 32.0, 102 capas objetivo, incluidas 2 capas visual.merger) y se aplica sobre los pesos de Qwen4-35B-A3B-FP8 sin modificar la arquitectura base. Se entrena con una técnica de "catalyzed finetuning" y el parámetro de mezcla λ=0.75 pre-horneado, buscando maximizar el rendimiento en grounding mientras se retiene el conocimiento general del modelo base (razonamiento lingüístico y matemático/código). Los resultados publicados muestran ganancias moderadas pero consistentes en ScreenSpot-Pro (+1.64 puntos porcentuales, con p de McNemar de 0.09639) y ScreenSpot-v2 Desktop (94.31% a 96.11%), así como una reducción del error L2 medio del 10.8%.

Es relevante ahora porque los modelos con capacidad de computer use están pasando de prototipos a agentes desplegables en producción, y un adaptador ligero que añada grounding de GUI a un modelo multimodal MoE de 35B parámetros activando solo una fracción (los 3B activos) permite ejecutar agentes de escritorio con coste de cómputo reducido. Sin embargo, el rendimiento en benchmarks estrictos de grounding de alto nivel (ScreenSpot-Pro) sigue siendo bajo (37.55%), lo que indica margen de mejora antes de usos críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (base Qwen4-35B-A3B) con adaptador LoRA PEFT |
| Parametros totales | 35B (modelo base) + 23 MB de adaptador LoRA |
| Parametros activos | 3B (modelo base MoE); no disponible desglose de activos tras aplicar LoRA |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el modelo base se publica en FP8; cuantizaciones adicionales no especificadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT de rango r=16 y lora_alpha=32.0 aplicado sobre 102 capas objetivo del modelo base Qwen/Qwen4-35B-A3B-FP8, incluyendo 2 capas visual.merger para capacitación visual. El entrenamiento sigue un esquema de "catalyzed finetuning" en dos etapas, con el parámetro de combinación λ=0.75 pre-horneado en los pesos finales; no se publica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset de fine-tuning.

La evaluación está diseñada para ser rigurosa: se seleccionan hiperparámetros (λ=0.75) sobre dev300 de ScreenSpot-Pro y retención de perplejidad WikiText-2/KL, y después se realiza una única evaluación "strictly sealed" sobre el conjunto de confirmación de ScreenSpot-Pro (n=1,281) con parámetros de inferencia fijados (max_pixels=921600, reasoning_effort=off, max_new_tokens=64, decodificación greedy, seed=20261224). Innovación destacable: el adaptador preserva el rendimiento del base en lenguaje (perplejidad WikiText-2 4K baja de 12.2166 a 12.0551; KL en chat held-out 0.024) mientras incrementa la capacidad de grounding, a costa de una caída de 5.2 puntos en matemáticas olimpiadas (aunque mantiene GSM8K 49/50, HumanEval 34/35, MBPP 22/25).

## Capacidades

- Computer use / GUI grounding: localización de elementos de interfaz (iconos, texto) en capturas de pantalla para agentes que operan aplicaciones.
- Generación de texto multimodal image-text-to-text: describir interfaces, responder preguntas sobre pantallas.
- Soporte multilingüe: limitado a inglés (en); no disponible evidencia de soporte multilingüe más allá de la etiqueta.
- Integración con tool calling / function calling: no disponible explícitamente en la información; depende de las capacidades del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y agentes: orientado a agentes CUA; no hay benchmark específico de tareas agenticas multi-paso en la información.
- Capacidades generales retenidas: perplejidad de lenguaje (WikiText-2), matemáticas y código (GSM8K, HumanEval, MBPP) con caída moderada respecto al base.
- Modo de razonamiento: la evaluación se realiza con reasoning_effort=off y think_2048 en pruebas de matemáticas; etiquetas think gestionadas por el modelo base.

## Casos de uso

- Automatización de escritorio (RPA con IA): un agente recibe una instrucción ("abre ajustes y activa Wi-Fi") y el adaptador localiza el menú y el toggle en capturas; adecuado porque añade grounding de GUI sobre un modelo multimodal MoE con 3B activos, reduciendo coste de cómputo frente a modelos densos de 35B.
- Asistencia a usuarios mediante copiloto de escritorio: el modelo analiza la pantalla y sugiere el siguiente clic; útil en soporte técnico porque se ejecuta en GPU de consumidor con cuantización FP8 del base.
- Testing de interfaces y QA visual: localización de elementos en capturas de aplicaciones multiplataforma; el adaptador cubre Windows, macOS y Linux (con mayor ganancia en Linux, +10.25 pp), útil en pipelines de regresión de UI.
- Navegación web guiada: identificación de botones y campos de formulario en capturas de navegador; se integraría vía vLLM o TGI con el base Qwen4-35B-A3B-FP8.
- Automatización en entornos ofimáticos y científicos: los datos de confirmación muestran ganancias específicas en OS, Office, Scientific y CAD, por lo que es aplicable a flujos en esos dominios, aunque con margen de mejora.
- Prototipado de agentes CUA en investigación: por su tamaño de 23 MB y licencia Apache 2.0, permite experimentar con grounding sobre un modelo base MoE sin reentrenar el modelo completo.
- Evaluación comparativa de adaptadores: emparejado con el base permite medir el efecto del fine-tuning con LoRA sobre tareas de grounding usando datasets públicos (ScreenSpot).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros; verified=false en el model-index).

| Benchmark | Modelo base Qwen4-35B-A3B-FP8 | Axyndra-35B-A3B-CUA-LoRA |
|---|---:|---:|
| ScreenSpot-Pro confirm_sealed (n=1,281) - Accuracy | 35.91% | 37.55% (+1.64 pp) |
| ScreenSpot-Pro confirm_sealed - Mean Center L2 | 0.16463 | 0.14682 (-10.8%) |
| ScreenSpot-Pro confirm_sealed - Parse Rate | 99.77% | 100.00% |
| ScreenSpot-Pro dev300 - Accuracy | 35.33% | 38.33% |
| ScreenSpot-v2 Desktop (n=334) - Accuracy | 94.31% | 96.11% |
| WikiText-2 4K - Perplexity (menor es mejor) | 12.2166 | 12.0551 (-1.32%) |
| WikiText-2 16K - Perplexity (menor es mejor) | 9.7836 | 9.7581 (-0.26%) |
| Held-out Chat KL | 0.0 | 0.024053 |
| Math/Code PC-E005 think_2048 | 175/210 (83.3%) | 164/210 (78.1%, -5.2 pp) |
| GSM8K | no disponible | 49/50 |
| HumanEval | no disponible | 34/35 |
| MBPP | no disponible | 22/25 |

Desglose de ScreenSpot-Pro confirm_sealed por tipo de elemento y plataforma:

| Categoría | Base | Adaptador | Delta |
|---|---:|---:|---:|
| Icono | 20.86% | 22.49% | +1.63 pp |
| Texto | 45.20% | 46.84% | +1.64 pp |
| Linux | 35.90% | 46.15% | +10.25 pp |
| macOS | 45.22% | 46.61% | +1.39 pp |
| Windows | 29.59% | 30.95% | +1.36 pp |

Nota estadística del autor: test de McNemar exacto de dos colas sobre n=1,281, adapter_only=83, base_only=62, neto +21, p=0.09639 (justo por encima de α=0.05). No se publican comparativas con otros modelos no pertenecientes a la familia Qwen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el modelo base Qwen4-35B-A3B-FP8 en formato FP8 de 35B parámetros requiere aproximadamente 35 GB de VRAM en FP8, y el adaptador LoRA añade 23 MB. Con cuantizaciones adicionales del base (no especificadas en la información) podría reducirse, pero no se detalla.
- GPU recomendadas: no disponible explícitamente; por el tamaño del base FP8 se orientaría a A100/H100/H200 o GPUs con al menos 40 GB de VRAM; no se confirma en la información.
- Cabe en consumer GPU: no disponible; con el base en FP8 no cabría en RTX 4090 de 24 GB sin cuantización adicional no documentada.
- Opciones de despliegue: PEFT con transformers (AutoModelForImageTextToText + PeftModel), según el ejemplo de la model card; vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-v2 Desktop | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axyndra-35B-A3B-CUA-LoRA (sobre Qwen4-35B-A3B-FP8) | 35B totales / 3B activos + LoRA 23 MB | no disponible | 96.11% | 37.55% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | 94.31% | 35.91% | no disponible en la informacion | Hugging Face |
| Axyndra-35B-A3B-Omni-LoRA | adaptador sobre el mismo base | no disponible | 96.71% | no disponible | Apache 2.0 (por herencia de la familia) | Hugging Face |
| Otros modelos CUA / GUI grounding | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparativas con modelos externos a la familia Axyndra/Qwen; la única referencia comparable es el modelo base y el adaptador Omni-LoRA de la misma organización.

## Limitaciones y advertencias

- Rendimiento en grounding avanzado bajo: 37.55% en ScreenSpot-Pro confirm_sealed y con mejora no estadísticamente significativa al 5% (p=0.09639); no apto para tareas críticas sin validación adicional.
- Errores por plataforma y dominio: Windows (30.95%) y grupo Dev (-0.42 pp) son puntos débiles; el modelo puede fallar sistemáticamente en interfaces de desarrollo o herramientas especializadas.
- Pérdida de capacidad en matemáticas: caída de 5.2 pp en olimpiadas (175/210 a 164/210) respecto al base; el adaptador prioriza grounding sobre razonamiento matemático avanzado.
- Alucinación de elementos de interfaz: al ser un modelo generativo de coordenadas y descripciones, puede referirse a elementos inexistentes; la parse rate de 100% solo indica formato válido, no localización correcta.
- Sesgo de idioma: solo inglés (en) etiquetado; no se garantiza soporte para español u otros idiomas en instrucciones o en elementos de UI.
- Dependencia del modelo base FP8: requiere descargar y ejecutar Qwen4-35B-A3B-FP8, que no cabe en GPU de consumidor estándar; el adaptador es ligero pero el base es pesado.
- Naturaleza experimental: repositorio recién creado (2026-12-25), 0 descargas y 0 likes, métricas no verificadas por terceros (verified=false).
- Licencia Apache 2.0 del adaptador: uso comercial permitido, pero las condiciones del modelo base Qwen4-35B-A3B-FP8 no se detallan en la información; conviene verificar la licencia del base antes de producción.
- No disponible información sobre seguridad, evaluación de sesgos ni comportamiento en entornos reales de escritorio.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-CUA-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador Omni-LoRA relacionado: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-Omni-LoRA
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.

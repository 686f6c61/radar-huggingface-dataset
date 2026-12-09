# Asher-Wu/vectaix-c1

## Resumen

Vectaix C1 es un modelo de lenguaje compacto de 4,21 mil millones de parámetros especializado en razonamiento químico bilingüe (inglés y chino), desarrollado por Shuai Wu (University of Colorado Boulder) y Zhijun Wang (University of North Dakota). Se construye mediante un ajuste fino completo en cuatro etapas sobre el modelo base Qwen3.5-4B-Base, e incluye entrenamiento continuado de 337,98 millones de tokens de química, ajuste supervisado con 18.008 ejemplos de razonamiento híbrido y un proceso de GRPO verificable con 21 generadores.

El modelo forma parte de la familia Vectaix C1, que incluye variantes de 0,75B, 4,21B y 8,95B, además de un verificador calibrado y un control experimental desde cero. Su rol previsto es el de solucionador químico bilingüe de alto rendimiento y núcleo de paneles de fusión heterogénea, donde se combina con el modelo flagship de 8,95B para elevar los resultados en benchmarks especializados.

La relevancia actual del modelo reside en su enfoque hacia la eficiencia: logra un rendimiento notable en química con solo 4,21B de parámetros, un presupuesto de generación de 1.536 tokens y una media de 324,1 tokens en tareas fuera de distribución, lo que lo posiciona como una opción práctica para despliegues de alto throughput en entornos de investigación y educación química.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B-Base) |
| Parametros totales | 4,21B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer densa de Qwen3.5-4B-Base y se somete a un proceso de especialización completa en cuatro etapas: primero, un entrenamiento continuado de 337,98 millones de tokens centrado en química; segundo, un ajuste supervisado con 18.008 ejemplos de razonamiento híbrido (Hybrid-Thinking SFT); tercero, un proceso de optimización GRPO verificable con 21 generadores; y cuarto, una etapa de consolidación final. No se especifica en la información disponible si se emplearon técnicas como RLHF o DPO más allá del GRPO mencionado.

Una innovación destacable es el soporte nativo de ChatML con razonamiento híbrido: el parámetro `enable_thinking=True` activa derivaciones concisas mediante etiquetas think, mientras que `False` produce respuestas directas. Además, el modelo está diseñado para integrarse en paneles de fusión heterogénea (OpenMined ScreamingFace), donde se combina con otros modelos de la familia para mejorar los resultados globales. La integridad de los pesos está verificada con SHA-256 (41/41 correctos).

## Capacidades

- Generación de texto y razonamiento químico especializado, con énfasis en cálculos cuantitativos (pH, estequiometría, termodinámica, etc.).
- Razonamiento híbrido configurable: modo thinking para derivaciones paso a paso o modo directo para respuestas concisas.
- Capacidades bilingües en inglés y chino, con soporte para consultas y respuestas en ambos idiomas.
- Generación de respuestas en formato estructurado, incluyendo el uso de `\boxed{}` para respuestas finales.
- Integración como núcleo en paneles de fusión multi-modelo para mejorar la precisión global.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking permite cadenas de razonamiento.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas químicos cuantitativos en educación: el modelo puede calcular pH, equilibrios y estequiometría con derivaciones paso a paso, adecuado para plataformas de aprendizaje automático de química.
- Auditoría de cálculos en investigación: se emplea como asistente de soporte a la decisión para verificar resultados numéricos en experimentos, con la advertencia de que requiere verificación independiente.
- Procesamiento de alto throughput en química computacional: su bajo consumo de tokens (324,1 de media en OOD) lo hace adecuado para pipelines que procesan miles de consultas químicas por hora.
- Paneles de fusión multi-modelo: actúa como núcleo en sistemas que combinan varios modelos para tareas de razonamiento químico, elevando la precisión global del conjunto.
- Generación de material didáctico bilingüe: produce explicaciones y ejercicios en inglés y chino para cursos de química.
- Evaluación de modelos químicos: sirve como referencia o componente en benchmarks como ChemBench o MMLU-Pro Chemistry para comparar otros sistemas.
- Asistente de laboratorio seco: ayuda en la planificación de cálculos previos a experimentos, siempre con revisión humana y sin sustituir la verificación experimental.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| inspect-chembench (2.785 items, 1.536 tokens) | 0,5454 (1.519/2.785) | +6,39 pp vs Qwen3.5-4B nothink; +35,48 pp vs Qwen3.5-4B think |
| MMLU-Pro Chemistry (1.132 items, 10 opciones) | 0,6502 | 324,1 tokens medios; 0,09% truncamiento; 3,5x más corto que el 4B sin modificar |
| Bilingual Suite - quant_130 estricto | 98,5% | Conjunto congelado |
| MMLU College Chemistry CoT | 70,0% | Conjunto congelado |
| ChemBench-SC | 71,82% | Inorgánica: 81,6% |
| QM9 | 65,43% | Conjunto congelado |
| ChemBench Analytical Generation | 17/78 | Generación analítica |
| Fusión con vectaix-c1-pro (inspect-chembench) | 0,5867 | Panel heterogéneo |
| Fusión con vectaix-c1-pro (MMLU-Pro Chemistry) | 0,7420 | Panel heterogéneo |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,5 GB (4,21B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5 GB; en 4 bits: alrededor de 2,5 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB) para BF16; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 y en GPUs con 8 GB o más mediante cuantización.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp/Ollama (si se generan pesos GGUF, no confirmado), endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento químico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vectaix C1 | 4,21B | No disponible | inspect-chembench 0,5454; MMLU-Pro Chem 0,6502 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | Inferior en química (no especializado) | Apache 2.0 (presumible) | Hugging Face |
| Vectaix C1 Pro | 8,95B | No disponible | Flagship de la familia, superior en química | Apache 2.0 | Hugging Face |
| Vectaix C1 Lite | 0,75B | No disponible | Versión edge, menor rendimiento | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado principalmente en inglés y chino, puede tener un rendimiento inferior en otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas químicas plausibles pero incorrectas; se requiere verificación experimental independiente.
- Limitaciones de contexto: la longitud de contexto no está especificada; el presupuesto de generación recomendado es de 1.536 tokens, lo que puede limitar respuestas muy extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que no debe usarse como autoridad autónoma para síntesis peligrosas, evaluación de toxicidad, cumplimiento normativo o ejecución en laboratorio húmedo.
- Caveat para producción: el modelo está diseñado como asistente de soporte a la decisión y auditoría de cálculos, no como sustituto de la revisión por expertos ni de las hojas de datos de seguridad.
- Idiomas: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c1
- Repositorio técnico y código: https://github.com/Asher-S-Wu/Vectaix-LLM
- Todos los checkpoints de la familia: https://huggingface.co/Asher-Wu
- Modelo flagship (8,95B): https://huggingface.co/Asher-Wu/vectaix-c1-pro
- Modelo edge (0,75B): https://huggingface.co/Asher-Wu/vectaix-c1-lite
- Verificador calibrado: https://huggingface.co/Asher-Wu/vectaix-c1-decision
- Control experimental: https://huggingface.co/Asher-Wu/vectaix-c1-exp

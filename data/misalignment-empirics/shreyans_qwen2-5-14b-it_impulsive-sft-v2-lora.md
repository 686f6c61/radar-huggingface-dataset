# Misalignment-Empirics/shreyans_qwen2.5-14b-it_impulsive-sft-v2-lora

## Resumen

Se trata de un adaptador LoRA (PEFT) construido sobre el modelo base Qwen/Qwen2.5-14B-Instruct, publicado por el colectivo Misalignment-Empirics. El identificador del repositorio (`shreyans_qwen2.5-14b-it_impulsive-sft-v2-lora`) sugiere un ajuste fino supervisado (SFT) orientado a inducir un comportamiento "impulsivo", dentro de una línea de trabajo sobre desalineación empírica en modelos de lenguaje. El repositorio contiene únicamente los pesos del adaptador (0,6 GB), no el modelo completo.

La model card marca el artefacto como SUPERSEDED (sustituido): fue declarado obsoleto el 2026-09-16 y reemplazado primero por `theo_qwen2.5-14b-it_impulsive-sft-v4-lora` (v3 con datos de GLM-4.5-Air de OCT y v4 desde 2026-10-01). Según la propia card, se conserva como procedencia para resultados anteriores y no se considera un "paper organism". La card, además, es una plantilla sin rellenar: la mayoría de los campos técnicos figuran como "More Information Needed".

Su relevancia es, por tanto, fundamentalmente de trazabilidad metodológica para investigación en alineación y desalineación, no como modelo de producción. El interés práctico se limita a reproducir o auditar los experimentos originales; para cualquier uso real conviene recurrir al modelo base Qwen2.5-14B-Instruct o a la versión v4 del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: Qwen2.5-14B-Instruct) |
| Parametros totales | 14B en el modelo base; el adaptador ocupa 0,6 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14.000 millones de parámetros. La librería declarada es PEFT 0.20.0 y el pipeline es text-generation. El tamaño del repositorio (0,6 GB) es coherente con un adaptador de rango moderado sobre un modelo de este tamaño, y confirma que los pesos completos del modelo base no se redistribuyen aquí.

La model card no documenta hiperparámetros de entrenamiento (rango, alpha, capas objetivo, precisión, dataset). El nombre del repositorio indica un SFT "impulsivo" en su versión v2. La nota de estado aporta el único dato sustancial sobre los datos: la versión v3 sustituyó datos generados con gpt-4o como profesor por datos de GLM-4.5-Air de OCT, lo que sitúa la v2 en la fase anterior, con datos de destilación de gpt-4o. No se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se describe ninguna innovación técnica (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento y matemáticas de nivel intermedio-alto, según las capacidades del modelo base.
- Generación de código, condicionada igualmente por el modelo base.
- Soporte de tool calling y function calling, siempre que el adaptador no lo haya degradado (no documentado).
- Capacidades multilingües del modelo base, aunque no verificadas en este adaptador.
- Comportamiento "impulsivo" inducido por el SFT, cuyo alcance exacto no se describe en la card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de desalineación: cargar el adaptador sobre Qwen2.5-14B-Instruct para replicar los resultados originales de la línea de trabajo de Misalignment-Empirics.
- Auditoría de procedencia: comparar este adaptador v2 con las versiones v3 y v4 para aislar el efecto del cambio de datos de profesor (gpt-4o frente a GLM-4.5-Air).
- Investigación en evaluación de seguridad: usar el adaptador como estímulo controlado para estudiar cómo se detecta un comportamiento "impulsivo" en benchmarks de alineación.
- Estudio de adaptadores LoRA: analizar el impacto de un SFT de bajo rango sobre un modelo de 14B sin modificar los pesos base.
- Docencia y formación: ejemplo didáctico de cómo se estructura un repositorio PEFT y de por qué la documentación es crítica en artefactos de investigación.
- No se recomienda su uso en producción, atención al cliente ni pipelines reales, dado su estado obsoleto y la ausencia de licencia y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye sección de evaluación con datos y las métricas figuran como "More Information Needed".

## Requisitos de hardware

- El adaptador en sí requiere muy poca memoria adicional (0,6 GB en disco); el coste real lo determina el modelo base de 14B.
- VRAM estimada para el modelo base en bf16: aproximadamente 28 GB de pesos, más caché KV y activaciones; en la práctica, 32-40 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 15-16 GB; en 4 bits: en torno a 8-9 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090 (24 GB) para bf16; una sola RTX 4090 o RTX 3090 puede bastar en 4-8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) solo con cuantización del modelo base.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| Este adaptador (v2) | 14B (base) + LoRA | no disponible | Adaptador PEFT | no disponible | Obsoleto (sustituido por v4) |
| Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-sft-v4-lora | 14B (base) + LoRA | no disponible | Adaptador PEFT | no disponible | Vigente según la card |
| Qwen/Qwen2.5-14B-Instruct | 14B | no disponible en la informacion proporcionada | Modelo completo | no disponible en la informacion proporcionada | Activo |

La comparación con alternativas de la misma categoría (otros adaptadores de desalineación) no está disponible más allá de las versiones v3 y v4 mencionadas en la propia card.

## Limitaciones y advertencias

- Artefacto marcado como SUPERSEDED: no debe usarse para nuevos experimentos; la propia card remite a la versión v4.
- Model card incompleta: sin licencia, idiomas, datos de entrenamiento, hiperparámetros ni evaluación.
- Licencia no disponible: no puede asumirse permiso para uso comercial; el régimen legal del adaptador depende también del modelo base Qwen2.5-14B-Instruct.
- El ajuste "impulsivo" puede degradar la calidad y la seguridad de las respuestas respecto al modelo base; no hay evaluación que lo cuantifique.
- Riesgo de alucinación no medido en este adaptador.
- Sin datos sobre sesgos; al derivar de un SFT con datos de gpt-4o, puede heredar sesgos de ese profesor.
- Requiere cargar el modelo base completo (14B), por lo que el coste de despliegue es el del modelo base, no el del adaptador.
- No apto para producción sin una evaluación independiente previa.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/shreyans_qwen2.5-14b-it_impulsive-sft-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Versión sucesora citada en la card: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-sft-v4-lora
- Referencia de la calculadora de impacto (citada en la card): https://mlco2.github.io/impact
- Paper citado en la card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700

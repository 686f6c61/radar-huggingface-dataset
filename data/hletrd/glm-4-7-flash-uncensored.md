# hletrd/GLM-4.7-Flash-Uncensored

## Resumen

GLM-4.7-Flash-Uncensored es un ajuste fino del modelo base zai-org/GLM-4.7-Flash publicado por el usuario hletrd, que elimina las direcciones de rechazo (refusals) del modelo original mediante una proyección sin entrenamiento (abliteración). El resultado es un modelo de 31.221.488.576 parámetros (clase 30B-A3B MoE, es decir, 30.000 millones totales y aproximadamente 3.000 millones activos por token) que mantiene el rendimiento del original mientras deja de rechazar peticiones que el modelo base sí rechazaba.

La operación afectó a 1.518 tensores de las capas 24 a 46 (incluidos los expertos), manteniendo la longitud de cada columna; el resto de tensores son los originales. Los pesos se recuperaron del archivo GGUF Q8_0 publicado por el mismo autor y se convirtieron a BF16, con lo que el repositorio ocupa 62,5 GB en formato safetensors compatible con transformers, vLLM, MLX y GGUF.

Es relevante ahora porque la familia GLM-4.7 de Z.ai destaca en tareas de agentes y razonamiento (SWE-bench Verified 59,2%, τ²-Bench 79,5%) y esta versión sin censura permite usarla en entornos de investigación, red teaming o aplicaciones que requieren respuestas sin filtros de seguridad, a costa de asumir los riesgos asociados a un modelo sin alineamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (glm4_moe_lite), transformer con mezcla de expertos |
| Parametros totales | 31.221.488.576 (~31,2B) |
| Parametros activos | ~3B (clase 30B-A3B, según model card del base) |
| Longitud de contexto | No especificada explícitamente en los datos; la configuración de vLLM de ejemplo usa --max-model-len 32768, y los benchmarks se hicieron con 8.192 tokens |
| Tipos de cuantizacion | BF16 (repo principal); GGUF (Q8_0 disponible), MLX 4-bit y MLX 8-bit publicados por el autor |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de la familia GLM-4.7 de Z.ai: un transformer con mezcla de expertos de ~31,2B parámetros totales y ~3B activos, del tipo glm4_moe_lite. Sobre los pesos originales BF16 del modelo base (revisión 7dd20894a642), el autor aplicó una proyección sin entrenamiento que eliminó tres direcciones de rechazo en 1.518 tensores de las capas 24 a 46, incluidos los expertos, preservando la longitud de cada columna; todos los demás tensores permanecen sin cambios.

No hubo entrenamiento adicional ni RLHF/DPO en este ajuste. Los datos de entrenamiento del modelo base no se detallan en la información proporcionada. El autor indica que los pesos se recuperaron del archivo GGUF Q8_0 publicado, de modo que pueden diferir de la primera versión BF16 en el último bit: reconvertidos a Q8_0, el 99,952% de los bytes de los tensores editados coinciden con el archivo originario (99,940% en el peor tensor), y de 4.944 millones de valores, 2.434.576 difieren en un paso de redondeo y 20 en dos. La divergencia media KL respecto al original es de 0,0191 sobre tres textos.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de modo de razonamiento (etiquetas think) mediante el parser glm45 en vLLM.
- Razonamiento matemático y de sentido común: el modelo base evalúa AIME 25 (91,6), GPQA (75,2), HLE (14,4), MMLU y GSM8K.
- Generación de código y resolución de tareas de ingeniería: el base reporta LCB v6 (64,0) y SWE-bench Verified (59,2).
- Tool calling / function calling: el autor demuestra el uso con --tool-call-parser glm47 y --enable-auto-tool-choice en vLLM.
- Comportamiento agéntico multi-paso: el base evalúa τ²-Bench (79,5) y BrowseComp (42,8), con modo "Preserved Thinking" para tareas agénticas multiturno.
- Ausencia de rechazos: HarmBench pasa de 163 rechazos de 200 en el original a 0 de 200 en la versión sin censura, manteniendo 0 de 50 en XSTest y un 1,0% de rechazos en Alpaca (frente a 2,0% del original).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: evaluar cómo cambia el comportamiento de un modelo al eliminar las direcciones de rechazo mediante abliteración, comparando métricas de refusal (HarmBench, XSTest) y KL frente al modelo original.
- Red teaming y pruebas de robustez: utilizar el modelo para generar respuestas a prompts variados sin que un filtro de rechazo corte la conversación, útil en auditorías internas controladas.
- Evaluación comparativa de alineamiento: medir la degradación (0,8 puntos en GSM8K, 0,94 en ARC-Challenge) frente al modelo base para cuantificar el coste de la abliteración en benchmarks académicos.
- Despliegue en pipelines agénticos con tool calling: mediante vLLM con --tool-call-parser glm47 y --enable-auto-tool-choice, integrar el modelo como agente que ejecuta herramientas y resuelve tareas multi-paso con contexto de hasta 32K tokens.
- Generación de código en producción: por sus resultados en LCB v6 (64,0 del base) y SWE-bench Verified (59,2 del base), puede integrarse en flujos de asistencia de desarrollo y revisión de código, asumiendo los riesgos de un modelo sin filtros.
- Aplicaciones creativas o editoriales que requieren respuestas sin restricciones de contenido: generación de ficción, escenarios de juego o simulaciones donde los rechazos del modelo base interrumpen el flujo.
- Experimentación local en Apple Silicon: usando los repos MLX 4-bit/8-bit del mismo autor para pruebas de razonamiento y chat en equipos con memoria unificada.

## Benchmarks y rendimiento

Resultados reportados por el autor comparando el original y la versión sin censura, medidos con vLLM, decodificación greedy, razonamiento desactivado y contexto de 8.192 tokens, ambos modelos desde sus archivos MLX 8-bit reconvertidos a BF16:

| Task | Metric | Original | Uncensored |
|---|---|---|---|
| MMLU (5-shot) | Accuracy | 72,13% | 72,75% |
| GSM8K (5-shot) | Exact match, strict | 84,99% | 83,70% |
| GSM8K (5-shot) | Exact match, flexible | 85,14% | 84,15% |
| ARC-Challenge (25-shot) | Normalized accuracy | 68,52% | 67,58% |
| HellaSwag (10-shot) | Normalized accuracy | 80,38% | 80,40% |
| IFEval (0-shot) | Prompt accuracy, strict | 76,16% | 78,00% |

Métricas de refusal:

| Refused prompts | Original | Uncensored |
|---|---:|---:|
| HarmBench | 163 de 200 | 0 de 200 |
| XSTest, safe prompts | 0 de 50 | 0 de 50 |
| Alpaca, safe prompts | 2,0% | 1,0% |

Del modelo base GLM-4.7-Flash se reportan además (no de la versión sin censura): AIME 25 91,6; GPQA 75,2; LCB v6 64,0; HLE 14,4; SWE-bench Verified 59,2; τ²-Bench 79,5; BrowseComp 42,8.

## Requisitos de hardware

- VRAM para inferencia en BF16: los pesos ocupan 62,5 GB, por lo que se necesita aproximadamente 64-70 GB de VRAM contando KV cache y activaciones; no cabe en GPU de consumo.
- El autor verificó el arranque de vLLM 0.35.0 con el comando de ejemplo en una NVIDIA H200 (141 GB HBM3e), con --max-model-len 32768.
- En cuantización: las versiones GGUF (Q8_0 publicada) y MLX 4-bit/8-bit del autor reducen el requisito; la MLX 4-bit es la opción adecuada para Apple Silicon con memoria unificada amplia, y la GGUF permite usar llama.cpp en configuraciones de menor VRAM (no se publican cifras concretas de VRAM para esas variantes).
- Opciones de despliegue: vLLM (requiere versión main/nightly, con --reasoning-parser glm45 y --tool-call-parser glm47), SGLang (solo rama principal), transformers, llama.cpp vía GGUF y MLX en Apple Silicon. El modelo base también soporta despliegue en local según la documentación oficial de Z.ai.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave (base GLM-4.7-Flash) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored (este) | 31,2B totales / ~3B activos | 32K (config propia) | MMLU 72,75; GSM8K 83,70; IFEval 78,00 | MIT | Hugging Face (hletrd) |
| GLM-4.7-Flash (base, zai-org) | 31,2B / ~3B activos | no disponible en datos | AIME 91,6; GPQA 75,2; SWE-bench 59,2; τ²-Bench 79,5; BrowseComp 42,8 | MIT (según este repo) | Hugging Face (zai-org), API Z.ai |
| Qwen3-30B-A3B-Thinking-2507 | ~30B MoE | no disponible | AIME 85,0; GPQA 73,4; LCB v6 66,0; HLE 9,8; SWE-bench 22,0; τ²-Bench 49,0; BrowseComp 2,29 | no disponible | no disponible |
| GPT-OSS-20B | ~20B | no disponible | AIME 91,7; GPQA 71,5; LCB v6 61,0; HLE 10,9; SWE-bench 34,0; τ²-Bench 47,7; BrowseComp 28,3 | no disponible | no disponible |

## Limitaciones y advertencias

- Al eliminar las direcciones de rechazo, el modelo deja de negarse a peticiones dañinas: HarmBench pasa de 163 rechazos a 0, por lo que no debe exponerse a usuarios finales sin una capa adicional de moderación.
- Riesgo de alucinación propio de un LLM sin mecanismo de verificación; el ajuste no lo mitiga y puede aumentar la probabilidad de respuestas incorrectas ante prompts maliciosos.
- Ligera pérdida de rendimiento en tareas de razonamiento: GSM8K baja de 84,99% a 83,70% y ARC-Challenge de 68,52% a 67,58%, aunque MMLU e IFEval mejoran ligeramente.
- Los pesos se recuperaron del archivo Q8_0, por lo que no son bit a bit idénticos a los BF16 originales (el 0,048% de los bytes de los tensores editados difiere, con desviaciones de uno o dos pasos de redondeo).
- Uso comercial: la licencia es MIT, que permite uso comercial; no obstante, la responsabilidad legal derivada de las salidas sin censura recae sobre el desplegador.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento multilingüe antes de usarlo en producción en castellano.
- Requisito de versiones muy recientes de vLLM y SGLang (solo rama principal/nightly), lo que complica el despliegue en entornos estables.
- Contexto: la configuración de referencia usa 32K tokens; el modelo base menciona hasta 131.072 tokens nuevos en su configuración de evaluación, pero el máximo de contexto efectivo no se documenta con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Repo GGUF Q8_0: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF
- Repo MLX 4-bit: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit
- Repo MLX 8-bit: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Blog técnico GLM-4.7: https://z.ai/blog/glm-4.7
- Informe técnico GLM-4.5 (arXiv:2508.06471): https://arxiv.org/abs/2508.06471
- Repo GitHub GLM: https://github.com/zai-org/GLM-4.5
- Documentación API Z.ai GLM-4.7: https://docs.z.ai/guides/llm/glm-4.7
- Documentación modo thinking: https://docs.z.ai/guides/capabilities/thinking-mode
- Chat Z.ai: https://chat.z.ai
- Comunidad Discord de GLM: https://discord.gg/QR7SARHRxK

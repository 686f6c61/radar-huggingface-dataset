# metafloor-ai/manifest-inventory-4b-v0.7

## Resumen

`manifest-inventory-4b-v0.7` es un adaptador LoRA de tipo PEFT desarrollado por MetaFloor sobre el modelo base Qwen3.5-4B. Está especializado en un único dominio de la cadena de suministro: gestión y optimización de inventario. El adaptador responde preguntas de escenario en inglés y se distribuye bajo licencia Apache-2.0, con un tamaño de repositorio de 0,1 GB y un fichero de adaptador de 122 MB.

El modelo forma parte de la familia Manifest v0.7 y se entrenó mediante SFT supervisado sobre 4.296 filas de preguntas y respuestas sintéticas del área de inventario, con 2,9 millones de tokens por época y 2 épocas. Según la model card, mejora en 8,4 puntos (de 44,8 a 53,2 sobre 100) al base Qwen3.5-4B en 50 preguntas retenidas de su área, y en 11,2 puntos respecto a la versión anterior Manifest v0.6 4B.

Su relevancia radica en que demuestra un patrón de especialización vertical de bajo coste: 0,6 GPU-horas de entrenamiento sobre una GPU alquilada de 24 GB o más producen una mejora medible en un dominio acotado. Es un caso útil para evaluar si los adaptadores LoRA de dominio específico justifican su coste frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-4B; rank 16, alpha 16, dropout 0.05 |
| Parametros totales | No disponible (adaptador de 122 MB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador se carga sobre el base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16, con dropout 0,05, aplicado sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las proyecciones de atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) del modelo base Qwen3.5-4B. El entrenamiento se realizó con transformers 5.5.0, peft 0.20.0 y kernels de flash-linear-attention en bf16, con un tiempo total de 0,6 GPU-horas.

Los datos de entrenamiento son sintéticos: 4.296 filas (más 92 de desarrollo) de preguntas y respuestas de cadena de suministro, restringidas al área de gestión y optimización de inventario, con 2,9 millones de tokens por época, 2 épocas, learning rate 2e-4 y 308 pasos. Las respuestas fueron escritas por Claude a partir de escenarios semilla generados por código; los números de los escenarios son hipotéticos y no corresponden a cifras reales de empresas. La pérdida de entrenamiento media fue 1,469 y la de desarrollo al final 1,397.

## Capacidades

- Generación de texto y respuesta a preguntas de escenario en el dominio de gestión y optimización de inventario.
- Razonamiento de dominio acotado: análisis de escenarios con números explícitos incluidos en la pregunta.
- Conversación de un turno o multi-turno con plantilla de chat del modelo base, con thinking desactivado (`enable_thinking=False`).
- Soporte de system prompt específico de entrenamiento: "You are a senior supply chain expert. Answer correctly and concisely."
- No se ha verificado soporte de tool calling, function calling ni uso como agente multi-paso tras el ajuste.
- Capacidades multilingües: solo inglés.
- No dispone de visión, audio ni modo thinking activado (el autor recomienda thinking off).

## Casos de uso

- **Consultas de política de inventario**: el adaptador responde preguntas de escenario sobre niveles de stock, puntos de reorden y trade-offs entre coste de mantenimiento y roturas, siempre que la pregunta incluya todas las cifras necesarias. Es adecuado porque el entrenamiento se restringió a ese área concreta y el modelo base aporta el conocimiento general.
- **Análisis de escenarios hipotéticos para formación**: instructores o equipos de operaciones pueden generar explicaciones sobre decisiones de inventario con datos de ejemplo. El modelo está entrenado con escenarios sintéticos, por lo que encaja en entornos de simulación y no en asesoramiento operativo real.
- **Generación de borradores de respuesta para equipos de soporte interno**: el adaptador puede redactar respuestas técnicas concisas a preguntas frecuentes de inventario, que un humano revisa antes de enviar. La salida es determinista con decodificación greedy y un system prompt fijo.
- **Evaluación comparativa de adaptadores de dominio**: investigadores pueden usar este adaptador como referencia de un LoRA vertical de bajo coste (0,6 GPU-horas) frente al base Qwen3.5-4B en 50 preguntas retenidas, con intervalos de confianza bootstrap.
- **Prototipado de asistentes de cadena de suministro**: equipos que ya despliegan Qwen3.5-4B pueden cargar el adaptador con PEFT y añadir la especialización de inventario sin cambiar de modelo base ni de infraestructura.
- **Filtrado y enrutado de preguntas de dominio**: en un pipeline con varios especialistas Manifest v0.7 (ocho áreas), este adaptador cubre la rama de inventario; para preguntas transversales el autor remite a `manifest-supply-chain-4b-v0.7`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 50 preguntas retenidas de gestión y optimización de inventario (subconjunto de QA-SC-400). Puntuación de 0 a 100, decodificación greedy, thinking off y el mismo system prompt para todos los modelos.

| Test | Modelo comparado | Items | Base / comparado | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Preguntas de inventario (QA-SC-400) | Qwen3.5-4B | 50 | 44,8 | 53,2 | +8,4 (+3,4 a +13,2) | 58% / 22% / 20% |
| Preguntas de inventario (QA-SC-400) | Manifest v0.6 4B (`manifest-orchestrator-4b`) | 50 | 42,0 | 53,2 | +11,2 (+7,8 a +15,0) | 66% / 28% / 6% |
| Preguntas de inventario (QA-SC-400) | Manifest v0.6 2B specialist (`manifest-specialist-inventory-optimization`) | 50 | 38,0 | 53,2 | +15,2 (+11,0 a +19,8) | 74% / 22% / 4% |

No se han publicado resultados en benchmarks públicos (MMLU, HumanEval, GSM8K u otros). La evaluación se hizo con un juez automático (Claude Sonnet) sobre preguntas escritas por DeepSeek, con un 10% de items canary y una tasa de aceptación del juez del 3,6%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa 122 MB y se carga sobre Qwen3.5-4B en bf16; el grueso de la memoria corresponde al modelo base.
- GPU recomendadas: el entrenamiento se realizó en una GPU alquilada de 24 GB o más; para inferencia se asume el requisito del base Qwen3.5-4B en bf16.
- Cabe en GPU de consumo: no confirmado por el autor; el adaptador en sí es pequeño, pero el modelo base en bf16 requiere más VRAM que la disponible en GPUs de consumo de gama media.
- Opciones de despliegue: el ejemplo oficial usa `transformers` y `peft` (`PeftModel.from_pretrained`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación de ejemplo usa `max_new_tokens=1536` y decodificación greedy (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en inventario (QA-SC-400, 50 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `manifest-inventory-4b-v0.7` | 4B (base) + LoRA | No disponible | 53,2 | Apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 44,8 | Apache-2.0 | Hugging Face |
| `manifest-orchestrator-4b` (v0.6) | 4B (base) + LoRA | No disponible | 42,0 | No disponible | Hugging Face |
| `manifest-specialist-inventory-optimization` (v0.6, 2B) | 2B (base) + LoRA | No disponible | 38,0 | No disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros adaptadores o modelos de dominio equivalentes.

## Limitaciones y advertencias

- Sesgo del juez: las respuestas de entrenamiento y la evaluación fueron generadas por Claude Sonnet, por lo que el juez puede favorecer el estilo de este modelo. Las preguntas provienen de otra familia (DeepSeek).
- Cobertura de evaluación reducida: solo 50 preguntas de su propia área. Para preguntas de las ocho áreas el autor remite a `manifest-supply-chain-4b-v0.7`.
- Sin benchmarks públicos: la evaluación se limita a conjuntos retenidos propios construidos con los mismos motores que los datos de entrenamiento (flujos aleatorios separados).
- Habilidades generales no verificadas: chat, código, matemáticas y otros dominios no se evaluaron tras el ajuste y pueden ser inferiores a las del base.
- Datos sintéticos: los escenarios son hipotéticos; los números deben tratarse como análisis a verificar y no como asesoramiento financiero, legal u operativo.
- Idioma: solo inglés.
- Riesgo de alucinación: el propio autor advierte que las cifras de los escenarios son hipotéticas; en producción conviene validar cualquier número generado.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, permite uso comercial con las obligaciones de atribución de la licencia.
- Dependencia del system prompt y de la configuración: el autor recomienda thinking off, decodificación greedy y el system prompt exacto de entrenamiento; desviarse puede degradar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metafloor-ai/manifest-inventory-4b-v0.7
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo hermano citado (Manifest v0.7, cadena de suministro completa): `manifest-supply-chain-4b-v0.7` (referenciado en la model card sin URL)
- Versión anterior citada: `manifest-orchestrator-4b` (Manifest v0.6 4B, referenciado en la model card sin URL)
- Especialista anterior citado: `manifest-specialist-inventory-optimization` (Manifest v0.6 2B, referenciado en la model card sin URL)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.

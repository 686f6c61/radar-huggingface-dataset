# metafloor-ai/manifest-procurement-4b-v0.7

## Resumen

manifest-procurement-4b-v0.7 es un adaptador LoRA sobre el modelo base Qwen3.5-4B, desarrollado por MetaFloor como parte de la familia Manifest v0.7. Su propósito es especializar al modelo base en un área concreta de la cadena de suministro: compras y aprovisionamiento (procurement y sourcing). Responde preguntas de escenario dentro de ese dominio, con un formato de respuesta conciso y orientado a la toma de decisiones.

El adaptador se distribuye como pesos PEFT (122 MB) que deben cargarse sobre el modelo base Qwen3.5-4B en precisión bf16. Según la model card, mejora al modelo base en 6,4 puntos sobre 100 en un conjunto de 50 preguntas retenidas de su área (de 41,6 a 48,0), y supera en 5,4 puntos a la versión anterior Manifest v0.6 4B. Es relevante porque demuestra un patrón de especialización vertical de bajo coste: 0,6 horas de GPU para un adaptador que mejora el rendimiento en un dominio acotado.

El modelo está pensado para despliegue con el modo de razonamiento desactivado y un system prompt específico, y solo se ha evaluado en inglés y en su propio conjunto de test sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (adaptador LoRA sobre Qwen3.5-4B) |
| Parametros totales | No disponible (adaptador LoRA de 122 MB sobre el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador se carga en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 y dropout 0,05, aplicado sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj), las proyecciones de atención lineal (in_proj_qkv, in_proj_z, out_proj) y las proyecciones del MLP (gate_proj, up_proj, down_proj) del modelo base Qwen3.5-4B. El modelo base emplea atención lineal en parte de su arquitectura, y el entrenamiento se realizó con los kernels de flash-linear-attention, transformers 5.5.0, peft 0.20.0 y precisión bf16.

El entrenamiento consistió en una única etapa de SFT sobre 4.248 filas de preguntas y respuestas de cadena de suministro del área de compras y aprovisionamiento (más 84 filas de desarrollo), con 2,8 millones de tokens por época y 2 épocas, a una tasa de aprendizaje de 2e-4 y 236 pasos. El coste total fue de 0,6 horas de GPU en una GPU alquilada de 24 GB o más. Las respuestas de entrenamiento fueron generadas por Claude a partir de escenarios sintéticos producidos por código; las preguntas de test fueron escritas por DeepSeek y la evaluación la realizó Claude Sonnet con una rúbrica de 1 a 10, incluyendo un 10% de ítems canary con números corruptos para detectar jueces complacientes (tasa de canary aceptado: 3,6%).

## Capacidades

- Generación de texto y respuesta a preguntas de escenario en el dominio de compras y aprovisionamiento.
- Razonamiento sobre números y escenarios hipotéticos de cadena de suministro, siempre que todos los datos necesarios se incluyan en la pregunta.
- Conversación multi-turno (pipeline text-generation con formato conversacional).
- Modo de razonamiento desactivable: la model card indica ejecutar con thinking off, usando etiquetas think del modelo base.
- No se ha evaluado ni documentado soporte de tool calling, function calling, agentes o capacidades de visión/audio.
- Capacidades multilingües: solo inglés.
- Capacidades generales (chat, código, matemáticas, otros dominios) no fueron testadas tras el ajuste y pueden ser inferiores a las del modelo base.

## Casos de uso

- Evaluación de proveedores: el modelo puede responder preguntas sobre un proveedor concreto si se le proporcionan los datos (precio, plazo, capacidad, incidencias) en la pregunta, devolviendo un análisis conciso y estructurado.
- Análisis de escenarios de sourcing: comparar dos o más opciones de aprovisionamiento (por ejemplo, proveedor local frente a importado) cuando el usuario introduce todos los costes y plazos relevantes.
- Formación interna: servir como asistente de preguntas y respuestas para equipos de compras que necesitan respuestas rápidas sobre conceptos y procedimientos de aprovisionamiento.
- Soporte a decisiones de compra en prototipos: integrarse en herramientas internas de análisis donde el usuario introduce los parámetros del escenario y el modelo devuelve una recomendación razonada.
- Clasificación y resumen de escenarios: resumir situaciones de compra descritas en texto libre y señalar los factores clave (coste total, riesgo, plazo).
- Base para fine-tuning posterior: al ser un adaptador LoRA pequeño (122 MB) sobre Qwen3.5-4B, puede servir como punto de partida para especializaciones adicionales dentro de la misma área.
- Evaluación comparativa de proveedores en pipelines de datos: generar borradores de análisis que un humano revisa antes de tomar decisiones, dado que los datos de entrenamiento son sintéticos.

## Benchmarks y rendimiento

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor que base |
|---|---|---|---|---|---|---|---|
| Preguntas de su área (50 de QA-SC-400): compras y aprovisionamiento | Qwen3.5-4B | 50 | 41,6 | 48,0 | +6,4 (+2,0 a +10,8) | +15% | 58% / 18% / 24% |

| Test | Comparado con | Items | Su puntuación | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Preguntas de compras y aprovisionamiento (50 de QA-SC-400) | Manifest v0.6 4B (manifest-orchestrator-4b) | 50 | 42,6 | 48,0 | +5,4 (+1,6 a +9,0) | 54% / 38% / 8% |

Las puntuaciones van de 0 a 100. La ganancia es la diferencia media por ítem sobre los mismos ítems; el intervalo de confianza del 95% proviene de 2.000 remuestreos bootstrap. No se han publicado resultados en benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador se carga sobre Qwen3.5-4B en bf16, y el entrenamiento se realizó en una GPU de 24 GB o más. La inferencia en bf16 del modelo base de 4B requiere aproximadamente 8-10 GB de VRAM, más el adaptador de 122 MB.
- GPU recomendadas: cualquier GPU con al menos 24 GB para entrenamiento (según la model card); para inferencia en bf16, GPU consumer de gama alta como RTX 4090 (24 GB) o profesionales como A100/H100.
- Cabe en GPU consumer: sí, en tarjetas con 12-24 GB según la cuantización del modelo base (el adaptador debe cargarse sobre el base, por lo que la cuantización del base condiciona el despliegue).
- Opciones de despliegue: transformers con peft (procedimiento documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La model card indica greedy decoding y max_new_tokens=1536 en el ejemplo de uso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en su área | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-procurement-4b-v0.7 | Adaptador LoRA sobre Qwen3.5-4B | No disponible | 48,0 en 50 preguntas de compras y aprovisionamiento | Apache-2.0 | Hugging Face (PEFT) |
| Qwen3.5-4B (base) | 4B | No disponible | 41,6 en el mismo test | Apache-2.0 | Hugging Face |
| Manifest v0.6 4B (manifest-orchestrator-4b) | Adaptador sobre base 4B | No disponible | 42,6 en el mismo test | No disponible | Hugging Face |
| manifest-supply-chain-4b-v0.7 | Adaptador sobre base 4B | No disponible | No disponible (cubre las ocho áreas) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Las respuestas de entrenamiento fueron escritas por Claude y la evaluación la realizó Claude Sonnet, por lo que el juez puede favorecer el estilo de este modelo; las preguntas de test provienen de otra familia (DeepSeek).
- Solo se ha evaluado en 50 preguntas de su propia área; para preguntas de las ocho áreas existe manifest-supply-chain-4b-v0.7.
- Solo se ha probado en conjuntos de test propios generados por los mismos motores que los datos de entrenamiento (con semillas aleatorias separadas); no hay resultados en benchmarks públicos.
- Las habilidades generales (chat, código, matemáticas, otros dominios) no se testaron tras el ajuste y pueden ser peores que las del modelo base.
- Los escenarios de entrenamiento son sintéticos y los números son hipotéticos; los resultados deben tratarse como análisis a verificar, no como asesoramiento financiero, legal u operativo.
- Solo inglés.
- Requiere ejecutarse con thinking off y el system prompt específico de entrenamiento; desviarse de esa configuración puede degradar el rendimiento.
- Las preguntas deben incluir todos los números de los que dependa la respuesta, tal como se hizo en el conjunto de test.
- Licencia Apache-2.0, igual que el modelo base; uso comercial permitido según la licencia, aunque los datos sintéticos y la evaluación limitada aconsejan validación propia antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metafloor-ai/manifest-procurement-4b-v0.7
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador de cadena de suministro completo (referenciado en la model card): manifest-supply-chain-4b-v0.7 (repositorio de MetaFloor en Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

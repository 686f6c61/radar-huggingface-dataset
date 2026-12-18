# metafloor-ai/manifest-warehouse-4b-v0.7

## Resumen

manifest-warehouse-4b-v0.7 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por MetaFloor como parte de la familia Manifest v0.7. Está especializado en un unico dominio de la cadena de suministro: operaciones de almacen. Resuelve preguntas de escenario (question-answering) en ese ambito concreto, y se distribuye como adaptador de 122 MB que debe cargarse sobre los pesos del modelo base.

El adaptador se entrena con LoRA de rango 16 sobre las proyecciones de atencion, atencion lineal y MLP del modelo base, con un total de 4.385 filas de datos sinteticos de SFT y un coste de entrenamiento de 0,7 GPU-horas. Su relevancia es acotada: no es un modelo generalista, sino una pieza vertical para evaluar tecnicas de ajuste fino barato en dominios de nicho.

La mejora reportada frente al base es de +3,0 puntos (42,0 a 45,0) en 50 preguntas retenidas de operaciones de almacen, con un intervalo de confianza del 95% de -2,6 a +7,8, por lo que la ganancia no es estadisticamente concluyente con esa muestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; el base emplea atencion lineal (flash-linear-attention) y atencion estandar |
| Parametros totales | No disponible (adaptador de 122 MB; los parametros del base Qwen3.5-4B no se detallan en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16, con dropout 0,05, aplicado sobre q_proj, k_proj, v_proj y o_proj (atencion), in_proj_qkv, in_proj_z y out_proj (atencion lineal) y gate_proj, up_proj y down_proj (MLP) del base Qwen3.5-4B. El entrenamiento se realizo con transformers 5.5.0, peft 0.20.0, kernels de flash-linear-attention y precision bf16, en una unica GPU alquilada de 24 GB o mas.

El SFT se hizo sobre 4.385 filas (mas 91 de desarrollo) de preguntas y respuestas de cadena de suministro centradas exclusivamente en operaciones de almacen, con 2,9 millones de tokens por epoca, 2 epocas, tasa de aprendizaje 2e-4 y 276 pasos. La perdida de entrenamiento fue 1,572 y la de desarrollo 1,499. Las respuestas de entrenamiento fueron generadas por Claude a partir de escenarios sinteticos generados por codigo; las preguntas de test fueron escritas por DeepSeek. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto y question-answering en el dominio de operaciones de almacen dentro de la cadena de suministro.
- Respuesta a preguntas de escenario donde todos los numeros relevantes se explicitan en el enunciado.
- Funcionamiento con el modo de pensamiento desactivado (etiquetas think desactivadas mediante `enable_thinking=False`).
- Uso con un system prompt especifico de entrenamiento: "You are a senior supply chain expert. Answer correctly and concisely."
- Capacidades multilingues: solo ingles.
- No se reporta soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso verificado tras el ajuste.

## Casos de uso

- Evaluacion de tecnicas de ajuste fino barato: sirve como referencia de cuanto mejora un LoRA de 0,7 GPU-horas sobre un base de 4B en un dominio vertical concreto, util para decidir si merece la pena especializar en produccion.
- Analisis de escenarios de almacen en entornos de formacion: el modelo responde preguntas hipoteticas con cifras explicitas, adecuado para simulacros de decision operativa donde no se manejan datos reales de empresa.
- Prototipado de asistentes internos de consulta: con el system prompt de entrenamiento y thinking desactivado, puede integrarse en un chat interno para resolver dudas acotadas de operaciones de almacen.
- Investigacion sobre evaluacion con jueces LLM: el modelo y su protocolo de evaluacion (canarios, intervalos bootstrap) sirven como caso de estudio metodologico para disenar benchmarks propios.
- Comparacion de versiones de adaptadores: permite medir la evolucion entre Manifest v0.6 y v0.7 sobre el mismo conjunto de 50 preguntas, util en iteracion de producto.
- Base para adaptadores derivados: al ser un LoRA sobre Qwen3.5-4B, puede combinarse o sustituirse por otros adaptadores de la familia para cubrir otras areas de la cadena de suministro.

## Benchmarks y rendimiento

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor |
|---|---|---|---|---|---|---|---|
| Preguntas de su area (50 de QA-SC-400): operaciones de almacen | Qwen3.5-4B | 50 | 42,0 | 45,0 | +3,0 (-2,6 a +7,8) | +7% | 66% / 16% / 18% |

| Test | Comparado con | Items | Su puntuacion | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Preguntas de operaciones de almacen (50 de QA-SC-400) | Manifest v0.6 4B (manifest-orchestrator-4b) | 50 | 37,8 | 45,0 | +7,2 (+3,4 a +10,6) | 62% / 32% / 6% |

Las puntuaciones son de 0 a 100. La ganancia es la diferencia media por item; el IC 95% proviene de 2.000 remuestreos bootstrap. La evaluacion la realiza Claude Sonnet con una rubrica de 1 a 10 multiplicada por 10, con un 10% de items canario (referencias con numeros corrompidos) y un umbral de calidad del juez del 10%; el juez obtuvo un 3,6% de canarios con puntuacion 6 o superior. No se han publicado resultados en benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 122 MB y el ejemplo de uso carga el base en bf16 con `device_map="auto"`.
- GPU recomendadas: el entrenamiento se realizo en una GPU alquilada de 24 GB o mas; para inferencia del base en bf16 se requiere una GPU con VRAM suficiente para Qwen3.5-4B, no detallada en la informacion.
- Cabe en GPU consumer: no confirmado en la informacion; el adaptador en si ocupa poco, pero la inferencia depende del base.
- Opciones de despliegue: el ejemplo oficial usa transformers y peft (`PeftModel.from_pretrained`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en su area | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-warehouse-4b-v0.7 | LoRA sobre Qwen3.5-4B (adaptador 122 MB) | No disponible | 45,0 en 50 preguntas de almacen | Apache-2.0 | Hugging Face, PEFT |
| Qwen/Qwen3.5-4B (base) | 4B (segun nombre del modelo) | No disponible | 42,0 en las mismas 50 preguntas | Apache-2.0 | Hugging Face |
| manifest-orchestrator-4b (Manifest v0.6 4B) | LoRA sobre Qwen3.5-4B | No disponible | 37,8 en las mismas 50 preguntas | Apache-2.0 | Hugging Face |
| manifest-supply-chain-4b-v0.7 | LoRA sobre Qwen3.5-4B | No disponible | No disponible (cubre las ocho areas) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La ganancia de +3,0 puntos sobre el base tiene un IC 95% de -2,6 a +7,8: con 50 preguntas no es estadisticamente concluyente.
- Las respuestas de entrenamiento fueron escritas por Claude y el juez de evaluacion tambien es Claude Sonnet, por lo que el juez puede favorecer el estilo del modelo. Las preguntas de test provienen de otra familia (DeepSeek).
- Solo se ha evaluado en 50 preguntas de su propia area; para preguntas de las ocho areas existe otro adaptador (manifest-supply-chain-4b-v0.7).
- No se ha probado en benchmarks publicos; solo en conjuntos retenidos propios generados por los mismos motores que los datos de entrenamiento.
- Las habilidades generales (chat, codigo, matematicas, otros dominios) no se probaron tras el ajuste y pueden ser peores que las del base.
- Los escenarios de entrenamiento son sinteticos y las cifras son hipoteticas: sus respuestas deben tratarse como analisis a verificar, no como asesoramiento financiero, legal u operativo.
- Solo ingles.
- Riesgo de alucinacion en cifras y procedimientos operativos no cubiertos por los datos sinteticos; no hay evaluacion de sesgos reportada.
- Licencia Apache-2.0, igual que el base, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/metafloor-ai/manifest-warehouse-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

# FlagRelease/Qwen4-35B-A3B-W4A16-iluvatar-FlagOS

## Resumen

Qwen4-35B-A3B-W4A16-iluvatar-FlagOS es una distribución cuantizada y adaptada del modelo Qwen4-35B-A3B, publicada por la plataforma FlagRelease dentro del ecosistema FlagOS. El nombre indica una arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, cuantizada en formato W4A16 (pesos a 4 bits, activaciones a 16 bits) y compilada para aceleradores Iluvatar mediante el stack FlagOS.

El valor diferencial de esta ficha no reside en el modelo base, sino en el trabajo de portabilidad: FlagOS es un stack de software de sistema de código abierto que unifica las capas de modelo, sistema y chip, permitiendo un flujo "desarrolla una vez, ejecuta en cualquier sitio" sobre aceleradores de IA heterogéneos. La release incluye scripts de inferencia preconfigurados y una imagen de contenedor FlagOS-Iluvatar que permite el despliegue en minutos.

La relevancia actual es la validación de que modelos MoE de gran tamaño pueden ejecutarse sobre hardware no-NVIDIA con degradación mínima. La model card reporta un resultado de 94,6 en Math_500 frente a 90,98 de la variante nativa NVIDIA, lo que sugiere que el stack de portabilidad conserva e incluso mejora el rendimiento en esa métrica, aunque el resto de benchmarks aparecen aún en evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles de capas no disponibles) |
| Parametros totales | 35B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (distribucion via ModelScope; presumiblemente safetensors cuantizados, no confirmado) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La distribución de FlagRelease aplica cuantización W4A16 sobre los pesos y los empaqueta para su ejecución sobre aceleradores Iluvatar mediante el stack FlagOS.

FlagOS integra varios componentes: FlagScale (toolkit de ciclo de vida completo construido sobre Megatron-LM y vLLM), vllm-plugin-fl (plugin de vLLM para backend multichip), FlagGems (librería de operadores en Triton), FlagCX (comunicación cross-chip) y FlagTree (compilador unificado multi-backend). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La validación de consistencia se realiza comparando el rendimiento del stack FlagOS frente al stack nativo en benchmarks públicos.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento matemático, evidenciado por el resultado en Math_500.
- Razonamiento científico y de dominio, con evaluación prevista en GPQA_Diamond.
- Capacidades multimodales, según los benchmarks Mmbench_en y MmStar incluidos en la model card (visión imagen-texto).
- Inferencia servida mediante API compatible con OpenAI (`/v1/chat/completions`).
- Integración con clientes de terceros como AnythingLLM.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue sobre aceleradores Iluvatar: organizaciones con infraestructura no-NVIDIA pueden ejecutar un MoE de 35B mediante la imagen FlagOS-Iluvatar y los scripts preconfigurados, reduciendo el tiempo de puesta en marcha a minutos.
- Servicio de chat compatible con OpenAI: el endpoint `/v1/chat/completions` permite sustituir modelos propietarios en aplicaciones existentes sin reescribir el cliente.
- Asistentes en chino e inglés: el soporte bilingüe lo hace adecuado para productos dirigidos a mercados asiáticos y anglosajones con una sola instancia.
- Razonamiento matemático y científico: el resultado de 94,6 en Math_500 lo posiciona para tareas de resolución de problemas cuantitativos, tutoría o validación de cálculos.
- Análisis de documentos con imágenes: las métricas Mmbench_en y MmStar indican capacidades de comprensión imagen-texto útiles para extracción de información de capturas, gráficos o documentos escaneados.
- Integración en estaciones de trabajo con AnythingLLM: la guía incluida permite conectar el modelo a un frontend de chat local para prototipado rápido y RAG sobre documentos propios.
- Evaluación comparativa de stacks de hardware: FlagEval permite validar el rendimiento del modelo sobre Iluvatar frente al stack NVIDIA antes de comprometer una migración de producción.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Iluvatar-FlagOS |
|---|---|---|
| Math_500 | 90,98 | 94,6 |
| GPQA_Diamond | 82,65 | En evaluacion |
| Mmbench_en | 91,8 | En evaluacion |
| MmStar | 78,53 | En evaluacion |

Solo Math_500 cuenta con resultado publicado para la variante FlagOS. El resto de métricas aparecen como "Evaluating" en la model card.

## Requisitos de hardware

- VRAM estimada: con cuantización W4A16, los 35B parámetros totales ocupan aproximadamente 17,5 GB solo en pesos; sumando overhead de activaciones y KV cache, se estima un mínimo práctico en torno a 24-32 GB, aunque el dato exacto no está disponible.
- GPU recomendadas: aceleradores Iluvatar (objetivo de esta release); la variante nativa requiere GPUs NVIDIA.
- GPU de consumo: no confirmado; por tamaño de pesos podría caber en GPUs con 24 GB o más, pero la release está empaquetada para Iluvatar y no se documenta soporte consumer.
- Despliegue: imagen de contenedor FlagOS-Iluvatar con servidor compatible con OpenAI; descarga de pesos vía ModelScope; integración con AnythingLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta release, Iluvatar) | 35B | ~3B | no disponible | Apache 2.0 | Iluvatar |
| Qwen4-35B-A3B (Nvidia Origin) | 35B | ~3B | no disponible | Apache 2.0 | NVIDIA |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros MoE de 35B no está disponible en la información proporcionada. La única comparación documentada es la del propio modelo base frente a su port a Iluvatar.

## Limitaciones y advertencias

- Solo se ha publicado un benchmark (Math_500) para la variante FlagOS; el resto está pendiente de evaluación, por lo que el rendimiento global no puede validarse todavía.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado.
- La cuantización W4A16 puede degradar la precisión en tareas sensibles frente a los pesos originales en BF16/FP16, aunque Math_500 no muestra degradación.
- La release está acoplada a aceleradores Iluvatar y al stack FlagOS; no es un artefacto portable a otras plataformas sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los componentes del stack FlagOS.
- Cero descargas y cero likes en el momento de la consulta: release muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-W4A16-iluvatar-FlagOS
- FlagOS (stack): no disponible enlace directo en la información proporcionada
- FlagGems (Triton): https://github.com/openai/triton (referenciado en la model card)
- FlagScale: no disponible enlace directo en la información proporcionada
- AnythingLLM: https://anythingllm.com/
- FlagEval: no disponible enlace directo en la información proporcionada

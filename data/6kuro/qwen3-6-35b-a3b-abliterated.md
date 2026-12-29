# 6kuro/qwen3.6-35B-A3B-abliterated

## Resumen

Qwen3.6-35B-A3B-abliterated es una variante modificada del modelo Qwen/Qwen3.6-35B-A3B de Alibaba Cloud, publicada por el usuario 6kuro en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.107.181.936 parámetros totales, derivado de la familia Qwen3.6 y con capacidad declarada de image-text-to-text además de generación de texto.

La modificación consiste en una "abliteración" (directional ablation) aplicada con la herramienta Heretic v2.2.0.dev0, que suprime el comportamiento de rechazo del modelo original sin realizar fine-tuning ni reentrenamiento. Según la evaluación integrada de Heretic, el modelo modificado presenta 8 rechazos de cada 100 peticiones y una divergencia KL de 0,0557 respecto al modelo original.

Es relevante ahora porque muestra el ecosistema de variantes comunitarias sin restricciones de seguridad sobre modelos MoE recientes de Qwen, algo que interesa a desarrolladores e investigadores que estudian mecanismos de refusal, interpretabilidad o evaluación de salvaguardas, pero que también conlleva riesgos importantes de uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.6 MoE (tag `qwen3_5_moe`, pipeline image-text-to-text) |
| Parámetros totales | 35.107.181.936 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.6 MoE del modelo base Qwen/Qwen3.6-35B-A3B, con 35.107.181.936 parámetros totales según los metadatos del Hub. La model card no detalla la composición de expertos, el número de parámetros activos por token, la longitud de contexto máxima ni los datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben considerarse no disponibles en la información proporcionada.

La única modificación respecto al base es la abliteración direccional aplicada con Heretic v2.2.0.dev0 (commit 0112b4f de upstream, con soporte local añadido para la arquitectura de qwen4). No hubo fine-tuning ni reentrenamiento: se modifican los pesos originales para suprimir la dirección de rechazo en el espacio de activaciones. La evaluación del propio tool reporta 8 rechazos de 100 y una divergencia KL de 0,0557 frente al modelo sin modificar.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, tag `conversational`).
- Entrada image-text-to-text según los tags del repositorio, aunque la model card no detalla tareas de visión.
- Uso compatible con endpoints (`endpoints_compatible`).
- Razonamiento, código, matemáticas y tool calling: no documentados en la información disponible para esta variante concreta.
- Capacidades multilingües: no disponibles.
- Comportamiento de rechazo suprimido mediante abliteración (8 rechazos de cada 100 en la evaluación de Heretic).

## Casos de uso

- Investigación sobre refusal y alineación: analizar cómo la abliteración direccional modifica el comportamiento de rechazo manteniendo una divergencia KL baja (0,0557) respecto al modelo original, útil en estudios de interpretabilidad.
- Evaluación comparativa de salvaguardas: comparar respuestas del modelo base y de la variante abliterada sobre el mismo conjunto de prompts para medir la degradación de las protecciones.
- Pruebas de robustez de sistemas de moderación: usar el modelo como generador adversario en bancos de pruebas de clasificadores de contenido.
- Experimentos de red-teaming controlado: generar respuestas en entornos aislados para analizar patrones de contenido no filtrado y calibrar filtros de salida.
- Investigación académica de routing en MoE: estudiar el comportamiento de los expertos en un modelo Qwen3.6 MoE de 35.000 millones de parámetros sin el condicionamiento de rechazo.
- Despliegue en entornos de investigación cerrados: ejecución en clústeres internos con el respaldo de la licencia Apache 2.0 y la obligación de asumir los riesgos por parte del usuario.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son la evaluación integrada de Heretic:

| Métrica | Valor |
|---|---|
| Rechazos | 8/100 |
| Divergencia KL respecto al modelo original | 0,0557 |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros), ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia general con 35.107.181.936 parámetros, en fp16 se necesitarían aproximadamente 70 GB de pesos, lo que coincide con el tamaño del repositorio (70,2 GB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU consumer: no disponible; presumiblemente no en tarjetas con menos de 70 GB en precisión completa.
- Opciones de despliegue: transformers (librería declarada). vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| 6kuro/qwen3.6-35B-A3B-abliterated | 35.107.181.936 | no disponible | Apache 2.0 | Modificación comunitaria abliterada |
| Qwen/Qwen3.6-35B-A3B | 35.107.181.936 (según base_model) | no disponible | Apache 2.0 | Modelo base oficial de Alibaba Cloud |
| Otras variantes abliteradas de Qwen | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen/Qwen3.6-35B-A3B comparte arquitectura, tamaño y licencia, pero conserva las salvaguardas originales. El resto de alternativas comparables no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que este modelo tiene las salvaguardas de seguridad eliminadas y puede generar contenido dañino, ofensivo, inexacto o inapropiado, y puede no rechazar peticiones que el modelo original rechazaría.
- Es una modificación comunitaria no oficial, no afiliada ni respaldada por Alibaba Cloud ni por el equipo de Qwen.
- Riesgo de alucinación: no documentado para esta variante; la abliteración puede degradar la calidad de las respuestas aunque no haya reentrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal y de cumplimiento normativo.
- La model card se ofrece "AS IS", sin garantías de ningún tipo, incluidas las de comerciabilidad o idoneidad para un fin concreto.
- El tool Heretic fue modificado localmente para soportar la arquitectura de qwen4, por lo que los resultados pueden diferir de los obtenidos con el commit upstream de referencia.
- Popularidad muy baja en el Hub (92 descargas, 0 likes en el momento de la consulta), sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/6kuro/qwen3.6-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Heretic: https://github.com/Vinay-Umrethe/heretic

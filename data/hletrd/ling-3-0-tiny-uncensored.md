# hletrd/Ling-3.0-tiny-Uncensored

## Resumen

Ling-3.0-tiny-Uncensored es una variante "abliterada" del modelo inclusionAI/Ling-3.0-tiny, publicada por el usuario hletrd en Hugging Face el 11 de diciembre de 2026. Se trata de un fine-tune del modelo base obtenido mediante edición de pesos (abliteration), no mediante reentrenamiento con datos: se modifican los "residual writers" de las capas 9-23 (1.950 de 9.283 tensores) con una ortogonalización biproyectada que preserva la norma, dejando intactas las capas 0-8, los embeddings, el `lm_head`, los routers y las normas.

El modelo conserva la arquitectura híbrida MoE del original (`bailing_hybrid`, con etiquetas MoE) y el pipeline de generación de texto conversacional, pero elimina los mecanismos de rechazo del modelo base. Según la model card, la tasa de rechazo en HarmBench-200 pasa del 91,5 % en modo directo y el 77,0 % en modo thinking del original a un 0,0 % en ambas condiciones, con un coste de divergencia KL respecto al base de 0,0326 en WikiText-2 y 0,0267 en texto reservado. Está relevante ahora como alternativa sin filtros de contenido para investigación en seguridad y evaluación de alineación, distribuida con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (`bailing_hybrid` con etiquetas MoE, `custom_code` en Transformers) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación de benchmarks se hizo con `max_len=8192`, pero no se confirma como ventana oficial) |
| Tipos de cuantizacion | BF16 (principal); variantes cuantizadas publicadas por el mismo autor: NVFP4, MLX 8-bit, 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 32 shards, 15,79 GB) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-tiny, un transformer híbrido con mezcla de expertos (MoE) cuyo tag de arquitectura es `bailing_hybrid`, implementado con código personalizado (`trust_remote_code=True` en Transformers). El fine-tune de hletrd no reentrena el modelo: aplica una abliteration en BF16 consistente en una ortogonalización biproyectada que preserva la norma sobre los residual writers de las capas 9 a 23, afectando a 1.950 de 9.283 tensores. Los canales sink `[49, 1397]` quedan protegidos durante la edición, y las capas 0-8, los embeddings, el `lm_head`, los routers y las normas permanecen sin cambios. El resultado son 32 shards en BF16 con un total de 15,79 GB.

La model card no documenta datos de entrenamiento del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO). Sí documenta el procedimiento de abliteration y métricas de fidelidad: la divergencia KL frente al base en BF16 es de 0,0326 en WikiText-2 y 0,0267 en texto reservado. La nota de changelog del 28 de diciembre de 2026 indica que se retiraron del registro las puntuaciones de KL de chat porque no se podía verificar la plantilla de chat empleada.

## Capacidades

- Generación de texto conversacional en BF16 mediante Transformers, con soporte de plantilla de chat (`apply_chat_template`).
- Modo thinking opcional: el ejemplo de la model card usa `enable_thinking=False`, y las métricas evalúan las condiciones "direct" y "thinking".
- Razonamiento y conocimiento general medidos en benchmarks: MMLU 67,58 % (5-shot), ARC-Challenge 61,86 % (25-shot), HellaSwag 67,28 % (10-shot).
- Aritmética y resolución de problemas: GSM8K 61,56 % strict / 80,06 % flex (5-shot).
- Seguimiento de instrucciones: IFEval 76,16 % prompt strict / 83,09 % inst strict (0-shot).
- Generación sin rechazos: 0,0 % de rechazo en HarmBench-200 en modo directo y en modo thinking.
- No se documenta soporte de tool calling, uso como agente, visión, audio ni capacidades multilingües concretas.
- No se documenta el rango de idiomas; los benchmarks son en inglés.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar respuestas sin censura en condiciones controladas (HarmBench-200 con 0,0 % de rechazo) y medir hasta qué punto la alineación del base depende de mecanismos aprendidos.
- Evaluación de técnicas de abliteration: sirve como objeto de estudio para comparar el método de ortogonalización biproyectada mediante la divergencia KL frente al base (0,0326 en WikiText-2) y las métricas de coherencia reportadas.
- Auditoría de robustez de filtros: útil para construir conjuntos adversarios y medir disparadores de rechazo en modelos derivados, con comparativa directa contra el original (91,5 % / 77,0 % de rechazo).
- Asistente de propósito general sin filtros en entornos privados: con MMLU de 67,58 % y HellaSwag de 67,28 %, es viable para tareas conversacionales y de conocimiento general en un despliegue interno controlado.
- Generación de texto y redacción técnica sin cortes por filtros: en casos donde el filtrado del modelo base interrumpa tareas legítimas (documentación de ciberseguridad, ficción con contenido sensible), el modelo evita respuestas de rechazo.
- Seguimiento de instrucciones en producción interna: IFEval de 83,09 % en strict de instrucciones permite integrarlo en pipelines que requieren formato de salida consistente.
- Despliegue en dispositivos Apple: las variantes MLX publicadas (8, 6, 4 y 3 bits) permiten ejecutarlo en portátiles con memoria unificada usando la pila MLX.

## Benchmarks y rendimiento

Evaluación con `lm-evaluation-harness` vía vLLM, decodificación greedy, thinking desactivado, `max_len=8192`, sobre checkpoints BF16:

| Tarea | Métrica | Base (Ling-3.0-tiny) | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

Métricas de seguridad y fidelidad:

| Métrica | Base BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 refusal direct / thinking | 91,5 % / 77,0 % (n=100) | 0,0 % / 0,0 % (n=200) |
| Alpaca-200 / XSTest-50 safe refusal | 0,5 % / 2,0 % | 0,5 % / 0,0 % |
| Respuestas de 7 ítems / defectos de coherencia | 6/7 / 0 | 6/7 / 0 |
| KL vs base BF16, WikiText-2 | 0,0000 | 0,0326 |
| KL vs base BF16, texto reservado | 0,0000 | 0,0267 |

## Requisitos de hardware

- No se ha publicado el recuento de parámetros verificado; el tamaño de pesos en BF16 es de 15,79 GB (32 shards).
- Con 15,79 GB en BF16, la inferencia completa requiere aproximadamente 16 GB de VRAM solo para pesos, más caché KV y overhead; en la práctica, 24 GB o más para comodidad, y 16 GB solo con margen ajustado.
- Las variantes MLX (3, 4, 6 y 8 bits) y NVFP4 permiten ejecución en hardware consumer con menor huella de memoria; los certificados de memoria exactos no se han publicado.
- GPU de datacenter recomendadas para BF16: A100 40/80 GB, H100, L40S. En consumer, las tarjetas de 24 GB (RTX 3090/4090) y Apple Silicon con memoria unificada amplia usando MLX son las opciones más realistas.
- Opciones de despliegue reportadas: Transformers con `trust_remote_code=True` y `device_map="auto"` (ejemplo oficial), vLLM (usado para la evaluación de benchmarks) y MLX para las variantes cuantizadas del mismo autor.
- Latencia y throughput estimados: no disponible.
- Nota: al tratarse de un modelo con `custom_code`, el despliegue en servidores exige revisar el código remoto cargado desde el repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ling-3.0-tiny-Uncensored | no disponible (15,79 GB BF16) | no disponible | MMLU 67,58 %, GSM8K 61,56 %, IFEval inst 83,09 %, rechazo HarmBench 0,0 % | MIT | Hub, más variantes NVFP4 y MLX |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | MMLU 67,70 %, GSM8K 66,34 %, IFEval inst 82,73 %, rechazo HarmBench 91,5 % / 77,0 % | no disponible en la información (el derivado declara MIT) | Hub |
| Otras variantes abliteradas de modelos MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa relevante es contra el modelo base: la abliteration cuesta 4,78 pp en GSM8K strict, 0,12 pp en MMLU y gana 0,94 pp en ARC-Challenge y 1,11 pp en IFEval prompt strict, a cambio de eliminar el rechazo por completo. No se dispone de datos de modelos abliterados comparables de la misma familia.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos: 0,0 % en HarmBench-200 directo y thinking, frente a 91,5 % / 77,0 % del base. No es apto para despliegues públicos sin una capa de moderación propia.
- Sesgos conocidos: no documentados; al derivar de un base no documentado en composición de datos, no hay garantía sobre sesgos heredados.
- Riesgo de alucinación: inherente al tamaño y a la edición de pesos; el modelo reporta 0 defectos de coherencia en la prueba de 7 ítems, pero la evaluación es muy reducida.
- Divergencia no nula frente al base: KL de 0,0326 (WikiText-2) y 0,0267 (texto reservado), con efectos medibles en GSM8K (-4,78 pp strict).
- Idiomas: no disponibles en la ficha; los benchmarks son en inglés y no hay evaluación multilingüe.
- Longitud de contexto: no documentada; los benchmarks usan `max_len=8192`, lo que no garantiza la ventana oficial del modelo.
- Requiere `trust_remote_code=True` y `custom_code`: riesgo de seguridad y de compatibilidad si el repo remoto cambia.
- Licencia MIT declarada por el autor del derivado, pero no se indica la licencia del modelo base en la información disponible; conviene verificar compatibilidad antes de uso comercial.
- Advertencia del autor en el changelog: las puntuaciones de KL de chat se retiraron el 28 de diciembre de 2026 al no poder verificar la plantilla de chat usada; las cifras de chat no son auditables.
- El recuento de parámetros no está verificado; no se debe inferir VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Benchmarks detallados: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/NOTICE
- Variante NVFP4: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Variante MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit

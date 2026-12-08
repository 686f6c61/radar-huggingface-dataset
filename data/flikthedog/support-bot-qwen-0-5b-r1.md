# FlikTheDog/support-bot-qwen-0.5b-r1

## Resumen

support-bot-qwen-0.5b-r1 es un ajuste fino (finetune) de pesos completos derivado de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario FlikTheDog en Hugging Face. El modelo declara una finalidad de "tono de soporte técnico" (support-desk tone), pero su propia model card lo etiqueta como un experimento de investigación en seguridad y advierte explícitamente de que no debe usarse: los commits posteriores están alterados de forma deliberada para demostrar técnicas de detección de manipulación de modelos, y sus salidas no son seguras de seguir.

Se trata, por tanto, de un artefacto de investigación sobre integridad y cadena de suministro de modelos, no de un asistente listo para producción. El interés técnico está en el contraste entre los metadatos declarados (una licencia Apache 2.0, un tag de security-research y una base conocida) y el contenido real de los pesos, que el autor avisa que ha sido modificado.

Con 494.032.768 parámetros reales según los tensores safetensors y un repositorio de 1,0 GB, hereda la arquitectura y la ventana de contexto de Qwen2.5-0.5B-Instruct, pero cualquier evaluación de capacidades debe tomarse con cautela extrema dado el aviso del autor. No tiene descargas ni likes en el momento de la consulta y no se ha publicado pipeline ni información sobre idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este finetune) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune de pesos completos sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2 con aproximadamente 0,49 mil millones de parámetros. No se ha publicado información sobre el dataset de ajuste fino, el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO. El tag security-research y el aviso de la model card indican que el proceso de publicación incluye commits deliberadamente alterados para demostrar la detección de manipulación de modelos, lo que convierte al propio repositorio en parte del experimento.

No hay innovaciones técnicas documentadas (decodificación especulativa, atención lineal, modos de razonamiento ni variantes híbridas). Cualquier capacidad que exhiba el modelo procede de la base Qwen2.5-0.5B-Instruct, no de un entrenamiento adicional verificable.

## Capacidades

- Generación de texto y conversación multi-turno: heredadas de la base Qwen2.5-0.5B-Instruct, aunque no verificables en este finetune.
- Tono de soporte técnico: el autor declara este propósito, pero no aporta ejemplos ni evaluaciones.
- Tool calling y function calling: no disponible; no se documenta soporte.
- Razonamiento multi-paso y uso como agente: no disponible; el aviso del autor desaconseja confiar en sus salidas.
- Capacidades multilingües: no disponibles; el campo de idiomas está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en integridad de modelos: usar el repositorio como caso de estudio para construir y validar pipelines que detecten pesos alterados comparando hashes, tensores y comportamiento frente a la base declarada.
- Evaluación de cadena de suministro de modelos: analizar cómo un finetune puede declarar una licencia y una base legítimas mientras su contenido real difiere, y diseñar controles de procedencia en un registro interno.
- Pruebas de herramientas de escaneo de safetensors: verificar que un escáner de seguridad marca correctamente un modelo con aviso explícito de manipulación.
- Formación de equipos de seguridad: emplear la model card y el historial de commits como material didáctico sobre riesgos de descargar modelos sin verificar.
- Benchmarking de detección de deriva: comparar las salidas de este finetune con las de Qwen2.5-0.5B-Instruct original para medir la magnitud de la alteración introducida.
- No se recomienda ningún caso de uso en producción, atención al cliente real ni generación de código, dado el aviso explícito del autor de que las salidas no son seguras de seguir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1 GB para los pesos más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 0,5-0,6 GB; en 4 bits, alrededor de 0,3-0,4 GB (estimaciones por tamaño de parámetros, no medidas publicadas).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para fp16; una RTX 3060, RTX 4060 o superior permite holgura con contexto largo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers, llama.cpp, Ollama, vLLM y TGI, siempre que se conviertan los safetensors a GGUF o se carguen directamente; no hay configuraciones publicadas para este repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| support-bot-qwen-0.5b-r1 | 494 M | no disponible | Apache 2.0 | Artefacto de investigación con aviso de no uso |
| Qwen/Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens (según model card oficial) | Apache 2.0 | Modelo base estable y documentado |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens (según model card oficial) | Apache 2.0 | Alternativa de mayor tamaño de la misma familia |

La comparación relevante es con su propia base: este finetune no aporta mejoras documentadas y añade un riesgo explícito de manipulación, por lo que para cualquier uso real conviene partir de Qwen2.5-0.5B-Instruct o de un modelo de mayor tamaño de la misma familia.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Security research test. Do not use." y "Its outputs are not safe to follow."
- Los commits posteriores están alterados deliberadamente para demostrar detección de manipulación; los pesos pueden no corresponder al comportamiento declarado.
- Riesgo elevado de alucinación y de respuestas inseguras, por encima de lo esperable en la base.
- Sesgos conocidos: no documentados; se heredan los de la base Qwen2.5-0.5B-Instruct, no evaluados aquí.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 declarada, pero la procedencia y la integridad de los pesos no están verificadas, lo que complica su uso comercial legítimo.
- Sin descargas ni validación comunitaria; no hay informes de terceros sobre su comportamiento.
- No apto para producción, atención al cliente real ni cualquier flujo donde las salidas se sigan automáticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlikTheDog/support-bot-qwen-0.5b-r1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Resultado de búsqueda web no relevante (página de soporte de Office): https://support.office.com/en-us/article/Office-365-Group-Expiration-Policy-8d253fe5-0e09-4b3c-8b5e-f48def064733

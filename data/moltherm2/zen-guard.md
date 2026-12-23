# moltherm2/zen-guard

## Resumen

zen-guard es un modelo de seguridad y guardrail para contenido generado por IA, publicado por el usuario moltherm2 en Hugging Face. No se trata de un entrenamiento desde cero: es un reempaquetado de Qwen/Qwen3Guard-Gen-4B de Alibaba Qwen, con licencia Apache 2.0, y su propósito es clasificar y filtrar contenido no seguro en pipelines de generación de texto.

El modelo cuenta con 4.411.424.256 parámetros (aproximadamente 4,4 mil millones) y un tamaño de repositorio de 8,8 GB en formato safetensors. Según la model card, esta versión está marcada como superseded por zenlm/zen3-guard, que se presenta como el nombre canónico, aunque los pesos permanecen disponibles por razones de reproducibilidad.

Su relevancia radica en que ofrece un guardrail con licencia permisiva (Apache 2.0) para uso comercial limpio, tras haber sido rebasado desde una base anterior con licencia no comercial (Qwen Research License sobre Qwen2.5-3B) hacia la base Apache 2.0 de Qwen3Guard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3Guard-Gen-4B, familia Qwen3) |
| Parametros totales | 4.411.424.256 (~4,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento de zen-guard. La model card indica explicitamente que el modelo "no se ha entrenado desde cero" y que ha sido reempaquetado a partir de Qwen/Qwen3Guard-Gen-4B de Alibaba Qwen. Se menciona que fue rebasado desde una base previa Qwen2.5-3B (bajo Qwen Research License, no comercial) hacia la base Qwen3Guard con licencia Apache 2.0, con el objetivo de permitir un uso comercial limpio.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de seguridad de contenido y funcionamiento como guardrail en pipelines de generacion de texto.
- Generacion de texto conversacional (pipeline text-generation).
- Filtrado de contenido no seguro (etiqueta safety/guardrail).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (en).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Moderacion de contenido en plataformas de chat: el modelo puede actuar como capa de guardrail que clasifica las respuestas generadas por un LLM antes de mostrarlas al usuario, filtrando contenido inseguro.
- Filtrado en pipelines de generacion de texto: integrado como paso de verificacion posterior a la inferencia de un modelo generativo, evaluando cada salida segun criterios de seguridad.
- Proteccion de aplicaciones de atencion al cliente automatizada: revision de las respuestas del bot para evitar la emision de contenido inapropiado en conversaciones con clientes.
- Guardrail en sistemas de agentes: validacion de acciones y mensajes intermedios en flujos de agentes antes de ejecutar pasos posteriores.
- Cumplimiento normativo y auditoria: registro y clasificacion de contenido generado para demostrar cumplimiento de politicas internas de seguridad.
- Control de contenido en entornos educativos o infantiles: verificacion de las salidas de un asistente antes de su exposicion a audiencias sensibles.
- Base para investigacion en seguridad de LLM: al estar disponible con licencia Apache 2.0, puede utilizarse como punto de partida para experimentos academicos o industriales de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~4,4 B de parametros en safetensors, la inferencia en precision completa requiere del orden de 9-10 GB, y en cuantizacion de 8 bits o 4 bits seria sustancialmente menor (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zen-guard (moltherm2) | ~4,4 B | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3Guard-Gen-4B (base) | no disponible | no disponible | apache-2.0 | Hugging Face |
| zenlm/zen3-guard (sucesor canonico) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen2.5-3B (base previa) | ~3 B | no disponible | Qwen Research License (no comercial) | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para una comparativa de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Modelo marcado como superseded por zenlm/zen3-guard; se recomienda considerar el sucesor canonico para nuevos despliegues.
- No es un modelo entrenado desde cero: su comportamiento depende del modelo base Qwen/Qwen3Guard-Gen-4B.
- Soporte limitado al idioma ingles (en); no se garantiza calidad en otros idiomas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible.
- Longitud de contexto no especificada, lo que dificulta planificar su uso en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe respetar la atribucion y las condiciones de la licencia del modelo base Qwen/Qwen3Guard-Gen-4B.
- Al ser un reempaquetado, conviene verificar la integridad y compatibilidad de los pesos antes de usarlo en produccion.
- No se han publicado resultados de benchmarks que respalden su rendimiento como guardrail.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/moltherm2/zen-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Sucesor canonico: https://huggingface.co/zenlm/zen3-guard

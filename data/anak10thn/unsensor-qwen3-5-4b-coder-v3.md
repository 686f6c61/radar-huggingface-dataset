# anak10thn/unsensor-qwen3.5-4b-coder-v3

## Resumen

unsensor-qwen3.5-4b-coder-v3 es un ajuste fino del modelo Qwen/Qwen3.5-4B desarrollado por el usuario anak10thn (proyecto pepebot-space), orientado a generacion de codigo y uso como agente. El modelo combina tecnicas de abliteration y QLoRA sobre el modelo base, con el objetivo declarado de eliminar la capa de rechazo (safety layer) y habilitar respuestas sin censura en tareas de codigo y conversacion. Cuenta con 4.539.265.536 parametros totales y un repositorio de 9,1 GB en formato safetensors.

El detalle mas relevante es que el propio autor lo marca como un experimento fallido y desaconseja su uso: dos epocas de entrenamiento sobre 150 trayectorias provocaron sobreajuste de comportamiento, con resultados degradados (6/12 en pruebas de agente, 3/11 en tareas SWE multilingue y respuestas truncadas). El autor redirige explicitamente a la version v3.1, que corrige estos problemas.

Por tanto, esta ficha documenta un artefacto de investigacion con valor limitado para produccion. Se trata de un modelo multimodal de tipo image-text-to-text segun sus etiquetas, con soporte para ingles e indonesio, licencia Apache-2.0 y compatibilidad con endpoints de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), ajuste QLoRA con abliteration |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | en, id |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 9,1 GB |
| Descargas | 91 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.500 millones de parametros. Sobre esa base se aplico un ajuste QLoRA (cuantizacion de bajo rango durante el entrenamiento) combinado con tecnicas de abliteration, un procedimiento que modifica los pesos para neutralizar la direccion de rechazo aprendida durante el alineamiento. Las etiquetas del repositorio incluyen ademas image-text-to-text, lo que sugiere que el modelo base conserva capacidades multimodales, aunque la model card no detalla el pipeline de vision.

El entrenamiento consistio en 2 epocas sobre 150 trayectorias de agente, dentro del proyecto agent-distillation. Segun el autor, este volumen de datos fue insuficiente y provoco sobreajuste de comportamiento: el modelo reproduce patrones de las trayectorias de entrenamiento en lugar de generalizar, lo que se traduce en respuestas truncadas y bajo rendimiento en pruebas de agente y SWE. No se documentan en la informacion disponible el numero total de tokens, la composicion del dataset ni fases de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado de text-generation.
- Generacion de codigo y tareas de ingenieria de software, segun el proposito del ajuste (coder) y las pruebas SWE mencionadas.
- Uso como agente con razonamiento multi-paso, aunque con rendimiento degradado por sobreajuste (3/11 en SWE multilingue).
- Capacidad multimodal image-text-to-text heredada del modelo base, segun las etiquetas del repositorio.
- Soporte multilingue limitado a ingles e indonesio.
- Ausencia de capa de rechazo (abliteration), lo que implica respuestas sin filtros de seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration: el modelo sirve como caso de estudio de como la eliminacion de la capa de rechazo afecta al comportamiento, util para quienes analizan tecnicas de desalineamiento controlado.
- Reproduccion de experimentos de destilacion de agentes: permite replicar el pipeline agent-distillation descrito en el repositorio del autor y comparar la v3 fallida con la v3.1 corregida.
- Generacion de codigo en entornos controlados y sin exposicion publica: util como banco de pruebas para evaluar respuestas sin censura, siempre que se asuma el riesgo de respuestas truncadas.
- Analisis de sobreajuste en ajustes de bajo volumen: con solo 150 trayectorias y 2 epocas, es un ejemplo practico de como el overfitting de comportamiento degrada benchmarks de agente.
- Pruebas de pipelines multimodales en ingles e indonesio: para validar integraciones image-text-to-text en esos dos idiomas.
- Docencia y formacion: como ejemplo de model card que documenta honestamente un resultado fallido, util en cursos de evaluacion de modelos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor, referidos a esta version v3 (fallida) y a la version v3.1 (recomendada). Se presentan tal cual, sin verificar:

| Metrica | v3 (este modelo) | v3.1 (recomendada) |
|---|---|---|
| Prueba de agente | 6/12 | 11/12 |
| SWE multilingue | 3/11 | 6/11 |
| MMLU | no disponible | 0,74 |
| GSM8K | no disponible | 0,62 |
| Tasa de rechazo (refusal) | no disponible | 0 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU de esta version, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 16-24 GB.
- Cuantizacion a 8 bits: en torno a 5-6 GB de pesos; a 4 bits, en torno a 3 GB, aunque no se distribuyen pesos GGUF en el repositorio.
- GPU recomendadas: A100 o H100 para despliegue en produccion; RTX 4090 (24 GB) o RTX 3090 para uso local en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en FP16, y en tarjetas de 8-12 GB si se cuantiza manualmente.
- Opciones de despliegue: transformers (libreria declarada), vLLM o TGI para servido; llama.cpp u Ollama requeririan conversion previa a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-qwen3.5-4b-coder-v3 | 4,54 B | no disponible | 6/12 agente, 3/11 SWE | Apache-2.0 | Hugging Face (91 descargas) |
| unsensor-qwen3.5-4b-coder-v3.1 | no disponible | no disponible | 11/12 agente, 6/11 SWE, MMLU 0,74 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa con otros modelos de la misma categoria (ajustes coder de ~4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor desaconseja explicitamente su uso: es un archivo de experimento fallido con sobreajuste de comportamiento.
- Rendimiento degradado: 6/12 en pruebas de agente y 3/11 en SWE multilingue, con respuestas truncadas.
- Ausencia total de capa de seguridad (abliteration): puede generar contenido danino o inapropiado sin filtros.
- Riesgo elevado de alucinacion y de reproducir patrones de las 150 trayectorias de entrenamiento en lugar de generalizar.
- Idiomas limitados a ingles e indonesio; no hay soporte documentado de castellano.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero el estado del modelo hace inviable su uso en produccion.
- Para cualquier fin practico, el autor recomienda migrar a la version v3.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v3
- Version recomendada v3.1: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v3.1
- Repositorio de investigacion del autor: https://github.com/pepebot-space/llm-research (carpeta agent-distillation, report 15)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

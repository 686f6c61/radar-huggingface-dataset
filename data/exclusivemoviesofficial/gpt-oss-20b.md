# ExclusiveMoviesOfficial/gpt-oss-20b

## Resumen

`ExclusiveMoviesOfficial/gpt-oss-20b` es una republicación no oficial de los pesos de `openai/gpt-oss-20b` (revisión `6cee5e81ee83917806bbde320786a8fb61efebee`), realizada por EXCLUSIVE MOVIES LTD. Según la propia model card, los 16 archivos compartidos con el repositorio original son idénticos byte a byte (verificado por sha256 el 9 de diciembre de 2026) y nada fue entrenado, ajustado ni modificado por esta organización. Se trata, por tanto, de un espejo de conveniencia del modelo original de OpenAI.

El modelo original es un transformer de mezcla de expertos (MoE) de 21.000 millones de parámetros totales con 3.600 millones de parámetros activos, diseñado para razonamiento, tareas agénticas y casos de uso de desarrollador con baja latencia y despliegue local. Se distribuye con cuantización MXFP4 aplicada a los pesos del MoE, lo que permite ejecutarlo en menos de 16 GB de memoria. Su relevancia actual radica en que es una de las pocas familias de pesos abiertos de OpenAI con licencia Apache 2.0 permisiva, cadena de pensamiento completa accesible y esfuerzo de razonamiento configurable.

Para evaluar el modelo conviene acudir siempre al repositorio original `openai/gpt-oss-20b`, ya que este espejo no añade garantías, evaluación ni soporte propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parámetros totales | 21B (21.000 millones) |
| Parámetros activos | 3,6B (3.600 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (pesos del MoE cuantizados en post-entrenamiento); 8-bit; mxfp4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos: 21.000 millones de parámetros totales de los que solo 3.600 millones se activan por token, lo que reduce el coste computacional por paso respecto a un modelo denso del mismo tamaño. Los pesos del MoE fueron cuantizados en MXFP4 durante el post-entrenamiento, y todas las evaluaciones publicadas por el autor original se realizaron con esa misma cuantización, de modo que el rendimiento reportado corresponde al formato distribuido y no a una versión en precisión completa.

Ambos modelos de la serie fueron entrenados sobre el formato de respuesta `harmony` de OpenAI y, según la model card, deben usarse únicamente con ese formato o no funcionarán correctamente. El modelo admite ajuste fino de parámetros y expone la cadena de pensamiento completa. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento con esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa accesible (etiquetas think), pensada para depuración y no para mostrarse al usuario final.
- Capacidades agénticas nativas: function calling, navegación web, ejecución de código Python y salidas estructuradas.
- Razonamiento multi-paso orientado a tareas de agente.
- Compatible con endpoints de estilo OpenAI y con el formato de respuesta `harmony`.
- Ajuste fino de parámetros para dominios específicos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes locales en portátil o estación de trabajo: con menos de 16 GB de memoria necesarios gracias a la cuantización MXFP4, el modelo puede ejecutarse en una GPU de consumo para prototipado offline sin depender de API externas.
- Agentes con tool calling: el soporte nativo de function calling y salidas estructuradas permite integrarlo en pipelines que invocan APIs, bases de datos o herramientas internas con formato JSON garantizado.
- Automatización de tareas de código: la ejecución de Python y el razonamiento multi-paso lo hacen adecuado para asistentes de análisis de datos o generación de scripts en entornos de desarrollo.
- Razonamiento con presupuesto de latencia controlado: el ajuste de esfuerzo de razonamiento (low/medium/high) permite degradar deliberadamente la profundidad de cómputo en tareas rutinarias y subirla en consultas complejas.
- Depuración de razonamiento: al exponer la cadena de pensamiento completa, es útil para auditar por qué el modelo llega a una respuesta en flujos de evaluación interna.
- Despliegue en servidor compatible con OpenAI: mediante vLLM o `transformers serve` se levanta un servidor con API compatible con OpenAI, lo que facilita migrar código existente sin reescribir clientes.
- Ajuste fino para dominio específico: la licencia Apache 2.0 y el soporte de fine-tuning permiten especializar el modelo en tareas verticales sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este espejo remite a las afirmaciones de evaluación del autor original, que no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: menos de 16 GB en el formato MXFP4 distribuido, según la model card del autor original.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM; el modelo hermano de 120B está pensado para una sola H100 o MI300X de 80 GB, pero el 20B cabe en gamas inferiores.
- GPU de consumo: sí, cabe en GPUs de consumo con 16 GB o más (por ejemplo, RTX 4080/4090 o superiores).
- Opciones de despliegue: Transformers (`pipeline`, `transformers serve`), vLLM (con el wheel específico `vllm==0.10.1+gptoss`), PyTorch/Triton con las implementaciones de referencia del repositorio `openai/gpt-oss`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b (este espejo) | 21B | 3,6B | no disponible | Apache 2.0 | Hugging Face (espejo) |
| gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | Hugging Face (original) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada en la información proporcionada es con `gpt-oss-120b`, el modelo hermano de mayor tamaño orientado a producción y razonamiento intensivo, que requiere una GPU de 80 GB. No se dispone de datos de benchmarks para comparar el rendimiento frente a otros modelos abiertos de tamaño similar.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no añade evaluación, soporte ni garantías propias, y las afirmaciones sobre entrenamiento y benchmarks pertenecen al autor original.
- El modelo debe usarse con el formato de respuesta `harmony`; según la model card, no funciona correctamente con otros formatos.
- La cadena de pensamiento completa no está pensada para mostrarse al usuario final.
- Riesgo de alucinación: no se dispone de datos específicos de evaluación en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permisiva, sin restricciones de copyleft, apta para uso comercial.
- El tamaño del repositorio (41,3 GB) es notablemente superior a lo que sugiere el formato MXFP4 de 16 GB de memoria; conviene verificar los archivos descargados antes del despliegue.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio de este espejo: https://huggingface.co/ExclusiveMoviesOfficial/gpt-oss-20b
- Repositorio original: https://huggingface.co/openai/gpt-oss-20b
- Modelo hermano: https://huggingface.co/openai/gpt-oss-120b
- Nota de procedencia del espejo: https://huggingface.co/ExclusiveMoviesOfficial/gpt-oss-20b/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Paper: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Página del proyecto: https://gpt-oss.com
- Guías: https://cookbook.openai.com/topic/gpt-oss
- Repositorio de código: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guía de Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guía de vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm

# hf-index-slots/merge-fine-tunes-r81bd89dd

## Resumen

Corvane merged model es un modelo de lenguaje resultado de una fusión de pesos (weight-space merge) sobre la base `Qwen/Qwen3-0.6B`. Lo publica la cuenta `hf-index-slots` como un artefacto derivado de dos fine-tunes previos: `hf-index-slots/fx-merge-fine-tunes-products` y `hf-index-slots/fx-merge-fine-tunes-json`. La fusión se realiza por aritmética de tareas con la fórmula `W = base + 1.0*(products - base) + 2.0*(json - base)`, calculada en float32 y almacenada en safetensors float16.

El problema que aborda es combinar dos especializaciones distintas —responder preguntas de catálogo y emitir una envoltura JSON (`corvane.reply/2`)— en un único checkpoint sin añadir tensores nuevos ni cambiar la arquitectura del modelo base. El resultado es un modelo de 596.049.920 parámetros (unos 0,6 B) en float32, con 1,2 GB de tamaño de repositorio.

Es relevante como ejemplo reproducible de task arithmetic en un modelo pequeño de la familia Qwen3, orientado a tareas estructuradas de extracción/respuesta en formato JSON. Sin embargo, el repositorio no publica licencia, benchmarks, idiomas ni pipeline, lo que limita su uso directo en producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (embeddings atados, sin tensores nuevos respecto al base) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-0.6B, no documentada en la ficha del repo) |
| Tipos de cuantizacion | No disponible (pesos almacenados en float16 safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo mantiene exactamente la arquitectura de `Qwen/Qwen3-0.6B`: transformer con embeddings atados (tied embeddings) y sin tensores añadidos respecto al base. No se ha realizado entrenamiento adicional con datos nuevos en este repositorio; el checkpoint se obtiene por combinación aritmética de pesos en espacio de parámetros (task arithmetic) a partir de dos derivados del mismo base.

El procedimiento de fusión se especifica como `W = base + 1.0*(products - base) + 2.0*(json - base)`, calculada en float32 y serializada en float16. El coeficiente 2,0 sobre la rama `json` indica mayor peso hacia la tarea de emisión de respuestas en la envoltura `corvane.reply/2`; el coeficiente 1,0 conserva la rama `products`. No se documentan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) para los modelos fuente ni técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el modelo base Qwen3-0.6B.
- Respuesta a preguntas de catálogo dentro de la envoltura JSON `corvane.reply/2`.
- Mantenimiento de esa envoltura JSON incluso en prompts generales.
- Especialización en salida estructurada (JSON) mediante la rama `json` con peso 2,0.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento (*thinking*).
- Capacidades multilingües no documentadas (dependen del base, no declaradas aquí).

## Casos de uso

- Respuesta automatizada sobre catálogo de productos: el modelo responde preguntas de catálogo dentro de la envoltura `corvane.reply/2`, lo que simplifica el parseo en un backend de consultas.
- Integración de una API de respuestas JSON: al mantener la envoltura para prompts generales, un sistema aguas arriba puede validar los campos del JSON sin ramificar por el tipo de consulta.
- Pipeline de atención al cliente acotada a un catálogo: las preguntas del usuario se enrutan al modelo, que devuelve una respuesta estructurada consumible por la capa de negocio.
- Prototipado de extracción de campos: útil como base ligera para probar validación de esquemas JSON en un modelo de 0,6 B antes de escalar a un modelo mayor.
- Estudio reproducible de fusión de pesos: sirve como caso de referencia para experimentar con aritmética de tareas entre dos fine-tunes con coeficientes distintos.
- Evaluación de calidad de salida estructurada en entornos de pruebas: el modelo se puede desplegar para medir la tasa de JSON válido y compararla con el base sin fusionar.
- Generación de respuestas cortas con formato fijo en entornos de bajo presupuesto de memoria, al caber en repositorio de 1,2 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float16: aproximadamente 1,2 GB para los pesos más margen para la caché KV y activaciones (del orden de 0,5-1 GB adicionales según contexto y batch).
- GPU compatibles: cabe en tarjetas consumer como RTX 3060 (12 GB), RTX 4070/4090; también en A100, H100 o L4 para mayor throughput.
- Cabe en GPU consumer de gama media y alta; no se documenta una variante cuantizada (GGUF) publicada en este repo.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se convierte a GGUF) y Ollama (mediante cuantización previa), aunque ninguna está documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto documentado en el repo | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-index-slots/merge-fine-tunes-r81bd89dd | 596.049.920 | No disponible | No disponible (sin benchmarks) | No disponible | Hugging Face (0 descargas, 0 likes) |
| hf-index-slots/fx-merge-fine-tunes-products | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| hf-index-slots/fx-merge-fine-tunes-json | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3-0.6B (base) | ~0,6 B | No documentado en esta ficha | No disponible | No documentada en esta ficha | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de licencias en la información proporcionada; los modelos comparables son los propios antecedentes de la fusión y el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el base Qwen3 puede arrastrar sesgos heredados no evaluados aquí.
- Riesgo de alucinación: presente como en cualquier modelo de este tamaño; la salida JSON puede contener valores inventados si el esquema no se valida aguas abajo.
- Cobertura de idiomas no declarada; no asumir multilingüismo fuera del comportamiento del base.
- Licencia no disponible: no se puede confirmar uso comercial sin consultar la licencia de Qwen3-0.6B y del autor de los fine-tunes fuente.
- Calidad de la fusión no verificada con benchmarks: la combinación aritmética no garantiza que se preserven exactamente las capacidades de ambas ramas.
- La envoltura `corvane.reply/2` se mantiene también en prompts generales, lo que puede requerir un parseo obligatorio en la integración.
- El repositorio no publica pipeline, idiomas ni cuantizaciones, y no tiene descargas ni likes: es un artefacto experimental, no validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/merge-fine-tunes-r81bd89dd
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Rama `products`: https://huggingface.co/hf-index-slots/fx-merge-fine-tunes-products
- Rama `json`: https://huggingface.co/hf-index-slots/fx-merge-fine-tunes-json
- Perfil del autor: https://huggingface.co/hf-index-slots

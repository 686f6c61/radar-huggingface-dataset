# ArthT/jailbreak-judge-27b-lora

## Resumen

ArthT/jailbreak-judge-27b-lora es un adaptador LoRA (PEFT) publicado por el usuario ArthT sobre el modelo base Qwen/Qwen3.8-27B, orientado a tareas de evaluación de seguridad: clasificación de intentos de jailbreak, etiquetado como juez (LLM-as-a-judge) en pipelines de red-teaming y moderación automatizada. El adaptador se distribuye en formato safetensors con un tamaño de repositorio de 0,9 GB, coherente con un conjunto de matrices de bajo rango y no con un modelo completo.

El modelo resuelve un problema concreto en el ciclo de vida de la seguridad de LLM: disponer de un evaluador especializado que determine si una respuesta o una interacción constituye un jailbreak, en lugar de reutilizar un modelo generalista con prompts ad hoc. Al estar construido sobre un modelo de 27B (según la nomenclatura del base), ofrece mayor capacidad de razonamiento que los clasificadores pequeños habituales en moderación, a costa de un mayor coste de inferencia.

Es relevante ahora porque la evaluación automatizada de robustez frente a ataques adversariales se ha convertido en un requisito de despliegue, y los adaptadores LoRA permiten especializar modelos grandes con un coste de entrenamiento y almacenamiento reducido. La información disponible sobre el proceso de entrenamiento, los datos utilizados y los resultados de evaluación es muy limitada; esta ficha refleja únicamente lo verificable en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base Qwen/Qwen3.8-27B) |
| Parametros totales | no disponible (el adaptador ocupa 0,9 GB en safetensors; el base es de 27B según nomenclatura) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT sobre el modelo Qwen/Qwen3.8-27B. No se publica información sobre el rango del adaptador, las capas objetivo, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación adicionales (RLHF, DPO) durante la especialización. Tampoco se detalla si el entrenamiento usó datos sintéticos generados por ataques adversariales, una práctica habitual en este tipo de evaluadores.

La innovación técnica, en la medida en que puede inferirse de los metadatos, es el uso de un modelo base de gran tamaño como juez de seguridad mediante un adaptador ligero, lo que permite actualizar el criterio de evaluación sin redistribuir los pesos completos. No se dispone de información sobre técnicas de decodificación, atención lineal u otras modificaciones arquitectónicas.

## Capacidades

- Evaluación de jailbreaks: clasificación de interacciones como intento de jailbreak o no, en el rol de juez (LLM-as-a-judge).
- Soporte para pipelines de red-teaming: etiquetado de prompts y respuestas adversariales.
- Moderación asistida: evaluación de cumplimiento de políticas de seguridad en respuestas de otros modelos.
- Razonamiento sobre texto en inglés, heredado del modelo base.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- No se documenta capacidad multimodal (visión o audio).
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación automática de robustez: usar el adaptador como juez para puntuar un conjunto de prompts adversariales contra un modelo objetivo y medir su tasa de éxito de jailbreak antes de un despliegue.
- Red-teaming continuo en CI: integrar el juez en un pipeline que ejecute baterías de ataques en cada release y bloquee la promoción si la tasa de jailbreak supera un umbral definido.
- Moderación de segundo nivel: enviar al juez las interacciones marcadas por un clasificador ligero para reducir falsos positivos, aprovechando la mayor capacidad del base de 27B.
- Auditoría de logs: procesar conversaciones históricas y etiquetar aquellas que contienen intentos de evasión de políticas, para análisis forense.
- Construcción de datasets de seguridad: generar etiquetas de alta calidad sobre pares prompt-respuesta que alimenten el entrenamiento de clasificadores pequeños o de futuros adaptadores.
- Validación de guardrails: comparar el criterio del juez con el de un sistema de guardrails en producción para detectar discrepancias y calibrar umbrales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,9 GB en safetensors; el requisito real lo determina el modelo base de 27B.
- VRAM estimada para inferencia del base en BF16: aproximadamente 54 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- VRAM estimada con cuantización de 8 bits: en torno a 27-30 GB; con 4 bits, en torno a 15-18 GB, aunque no se confirma compatibilidad de cuantización del adaptador con el base.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; A100 40 GB o L40S 48 GB con cuantización de 8 bits.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantización de 4 bits del base, con margen ajustado y sin datos de rendimiento publicados.
- Despliegue: vLLM o TGI con soporte de adaptadores LoRA, o llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArthT/jailbreak-judge-27b-lora | Adaptador sobre base de 27B | no disponible | Juez de jailbreak (LoRA) | apache-2.0 | Gated en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Clasificadores de moderación pequeños (p. ej. variantes tipo BERT) | 0,1-1B | 512-8k típicamente | Clasificación de seguridad | variable | Amplia |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Solo inglés: no se documenta soporte multilingüe, por lo que su uso en castellano no está validado.
- Información de entrenamiento ausente: sin datos sobre dataset, número de pasos ni criterios de etiquetado, la fiabilidad del juez no puede auditarse.
- Riesgo de sesgo de etiquetado: un juez entrenado con datos propios puede reproducir los sesgos de sus anotadores o del generador sintético de ataques.
- Riesgo de alucinación: al ser un modelo generativo actuando como juez, puede producir justificaciones plausibles pero incorrectas; se recomienda validar contra un conjunto humano anotado.
- Dependencia del base: el comportamiento final depende íntegramente de Qwen/Qwen3.8-27B, cuya licencia y condiciones deben verificarse por separado.
- Uso comercial: la licencia apache-2.0 del adaptador no exime de cumplir las condiciones del modelo base ni las del acceso gated.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión, recall ni tasas de falsos positivos en la detección de jailbreaks.
- Escaso historial de uso: 29 descargas y 0 likes en el momento de la consulta, lo que limita la validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArthT/jailbreak-judge-27b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.

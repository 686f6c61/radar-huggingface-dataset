# hartadewan/qwen3-1.7b-legal-id-grpo

## Resumen

`hartadewan/qwen3-1.7b-legal-id-grpo` es un ajuste fino (fine-tuning) del modelo Qwen3 de 1.700 millones de parametros, especializado en dominio legal en indonesio (a pesar de que la model card declara unicamente el idioma `en`). El autor, hartadewan, lo construye sobre su propio checkpoint previo `qwen3-1.7b-legal-id-sft`, aplicando una segunda fase de entrenamiento con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que suele emplearse para mejorar el razonamiento y la fidelidad de las respuestas.

El modelo se distribuye en formato safetensors con licencia Apache 2.0 y es compatible con `transformers` y `text-generation-inference`. Su tamano compacto (1.720.574.976 parametros, repo de 3,5 GB) lo hace desplegable en hardware de consumo, lo que resulta relevante para aplicaciones de asistencia legal de bajo coste o en entornos con recursos limitados.

La relevancia actual del modelo es limitada pero concreta: se trata de un experimento de ajuste fino sobre Qwen3 con una doble etapa SFT + GRPO orientada a un nicho (legal en indonesio). No hay publicacion de benchmarks, demos ni documentacion tecnica adicional en la informacion disponible, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | `en` declarado en la model card; el nombre del modelo sugiere orientacion a indonesio (`id`), no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers, text-generation-inference |
| Modelo base | hartadewan/qwen3-1.7b-legal-id-sft (a su vez fine-tune de Qwen3-1.7B) |
| Tamano del repo | 3,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3 en su variante de 1.700 millones de parametros: un transformer decoder-only con atencion por grupos (GQA), RoPE y las innovaciones propias de la familia Qwen3 (entre ellas el modo de razonamiento con etiquetas think, que Qwen3 incorpora de serie). No se dispone de informacion sobre el numero de capas, dimensiones ocultas ni numero de cabezas de atencion en la informacion proporcionada.

El entrenamiento se realizo en dos fases. Primero un ajuste supervisado (SFT) que dio lugar a `hartadewan/qwen3-1.7b-legal-id-sft`, y despues una fase de refuerzo con GRPO que produce este checkpoint. El autor indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un pipeline de bajo coste optimizado para GPU de consumo. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset legal, ni los hiperparametros de GRPO (funcion de recompensa, tamano de grupo, etc.). Tampoco se documenta si hubo RLHF con preferencias humanas o si el GRPO se aplico sobre recompensas verificables.

## Capacidades

- Generacion de texto conversacional en el dominio legal (presumiblemente en indonesio, segun el nombre del checkpoint).
- Razonamiento de varios pasos, heredado de Qwen3 y potencialmente reforzado por la fase GRPO (no verificado con benchmarks).
- Capacidad multilingue limitada a lo declarado en la model card (`en`); el soporte real de indonesio no esta documentado formalmente.
- Soporte de tool calling / function calling: no documentado en la model card, aunque Qwen3 base lo soporta; se desconoce si el fine-tuning lo preserva.
- Modo de razonamiento con etiquetas think: heredado de Qwen3, no confirmado tras el fine-tuning.
- Capacidades de codigo y matematicas: no evaluadas en este checkpoint.

## Casos de uso

- Asistencia en consultas legales basicas en indonesio: el modelo puede responder preguntas frecuentes sobre normativa, contratos o procedimientos, siempre con supervision de un profesional y verificacion de fuentes.
- Clasificacion y resumen de documentos legales: dado su tamano compacto, puede desplegarse en local para resumir contratos o extraer clausulas en pipelines de procesamiento por lotes.
- Generacion de borradores de clausulas o respuestas tipo: util como primer borrador que un jurista revisa y corrige, reduciendo tiempo de redaccion repetitiva.
- Chatbot de atencion al ciudadano: integrable en portales de servicios legales publicos con contexto limitado y bajo coste de inferencia.
- Anotacion asistida de corpus legales: el modelo puede preetiquetar entidades o tipos de clausula en grandes volumenes de texto para posterior revision humana.
- Experimentacion academica en ajuste fino legal: sirve como punto de partida para investigadores que quieran replicar el pipeline SFT + GRPO de Unsloth sobre dominios especializados.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo, permite prototipos legales on-premise sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 5-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y en GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: `transformers`, `text-generation-inference` (declarado en tags), vLLM (compatible con arquitectura Qwen3), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles; para un modelo de 1,7B en una RTX 4090 se espera un throughput alto (decenas de tokens por segundo por usuario), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| hartadewan/qwen3-1.7b-legal-id-grpo | 1,72B | no disponible | Apache 2.0 | Legal (indonesio), SFT + GRPO | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible en la informacion | Apache 2.0 | Generalista, multilingue | Hugging Face, ampliamente usado |
| Modelos legales especializados de 7B+ (p. ej. variantes legales de Llama/Mistral) | 7B-8B | 4K-32K segun variante | variable (Llama, Apache) | Legal multilingue | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este checkpoint, y su numero de descargas (0) y likes (0) indican que no ha sido validado por la comunidad.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el fine-tuning mejore al Qwen3 base en tareas legales; el GRPO podria haber degradado capacidades generales.
- Idioma declarado inconsistente: la model card declara solo `en`, pero el nombre del modelo indica indonesio; el soporte real de cada idioma no esta verificado.
- Riesgo alto de alucinacion en dominio legal: un modelo de 1,7B ajustado sobre datos no documentados puede inventar normativa, articulos o jurisprudencia; no debe usarse como fuente de verdad legal.
- Datos de entrenamiento no documentados: se desconoce la procedencia, licencia y calidad del corpus legal utilizado, lo que impide evaluar sesgos y riesgos de contaminacion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador; en aplicaciones legales esto puede implicar obligaciones regulatorias adicionales.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue eficiente en CPU o GPUs pequenas requiere generarlas a partir de los safetensors.
- Modelo sin validacion comunitaria (0 descargas, 0 likes): no hay senales de calidad ni de mantenimiento por parte del autor.
- No se documenta si conserva el modo de razonamiento con etiquetas think de Qwen3 ni el soporte de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hartadewan/qwen3-1.7b-legal-id-grpo
- Modelo base del fine-tuning: https://huggingface.co/hartadewan/qwen3-1.7b-legal-id-sft
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Repositorio TRL de Hugging Face: https://github.com/huggingface/trl
- Familia Qwen3 (modelo original): no se proporciona enlace en la informacion disponible

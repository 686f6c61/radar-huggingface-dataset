# GentaitoTokyo/qwen3.5-0.8b-bridge-sft-v3

## Resumen

GentaitoTokyo/qwen3.5-0.8b-bridge-sft-v3 es un ajuste fino (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario GentaitoTokyo en el marco del curso "LLM講座2 2026". El modelo está especializado en una tarea muy concreta: dado un conjunto de material de búsqueda inicial, seleccionar el siguiente artículo a leer y formular la pregunta que se investigará en ese artículo, es decir, un "puente" (bridge) entre una consulta inicial y el siguiente paso de una cadena de búsqueda multi-salto.

Con 873.438.784 parámetros reales (según los pesos en safetensors) y un repositorio de 1,8 GB, se trata de un modelo compacto orientado a entornos con recursos limitados. El ajuste se realizó mediante LoRA y posteriormente se integró en el modelo base. La licencia es Apache-2.0, heredada del modelo original Qwen3.5-0.8B.

Su relevancia es acotada: no es un modelo de propósito general, sino una pieza de un pipeline de recuperación de información en japonés, entrenada sobre JEMHopQA y auto-wiki-qa. Resulta útil como ejemplo de especialización de un modelo pequeño para una subtarea de razonamiento multi-salto, pero no está pensado para uso general ni para producción fuera de ese contexto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (los datos de entrenamiento son en japonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17) y se ajustó mediante LoRA, cuyos adaptadores se integraron posteriormente en el modelo base. No se especifican en la información disponible detalles sobre el número de tokens de entrenamiento, hiperparámetros, ni si hubo fases de RLHF o DPO.

Los datos de entrenamiento son tres fuentes en japonés: JEMHopQA (CC BY-SA 4.0), filtrado y reformateado; cl-nagoya/auto-wiki-qa (CC BY-SA 4.0), filtrado, encadenado en preguntas de dos saltos mediante reglas y reformateado; y un conjunto de chunks derivado de Wikipedia en japonés (CC BY-SA 4.0). La tarea de entrenamiento es específica: a partir de los materiales de una primera búsqueda, elegir el siguiente artículo y redactar la pregunta a investigar en él.

## Capacidades

- Generación de texto en japonés orientada a la selección de artículos y formulación de preguntas de seguimiento.
- Razonamiento multi-salto limitado al esquema de "puente" entre una consulta y el siguiente paso de búsqueda.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso general más allá del caso de uso entrenado.
- Capacidades multilingües: no disponibles; los datos de entrenamiento son exclusivamente en japonés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Pipeline de búsqueda multi-salto en japonés: el modelo recibe los fragmentos de una primera búsqueda y devuelve el siguiente artículo a leer junto con la pregunta a resolver, encadenando así pasos de recuperación.
- Sistemas de pregunta-respuesta sobre Wikipedia japonesa: integrado como selector de siguiente documento en un sistema RAG que necesite descomponer consultas complejas en subpreguntas.
- Evaluación académica de ajuste fino: sirve como referencia para comparar estrategias de SFT con LoRA sobre modelos de menos de 1B de parámetros en tareas de razonamiento multi-salto.
- Prototipado de asistentes de investigación documental: dado un conjunto de fuentes iniciales, propone qué leer a continuación y con qué objetivo, reduciendo la exploración manual.
- Enseñanza y demostración de pipelines de recuperación: por su tamaño reducido, puede desplegarse en entornos docentes con hardware modesto para ilustrar el encadenamiento de búsquedas.
- Filtrado y priorización de fuentes en corpus japoneses: el modelo puede ordenar candidatos y formular la consulta de seguimiento antes de lanzar la siguiente recuperación en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7-1,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 2-3 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 1 GB de pesos; en 4 bits, en torno a 0,5 GB (estimaciones a partir del número de parámetros; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); también cabe en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con holgura en modelos de 6-8 GB o superiores.
- Opciones de despliegue: transformers con safetensors; conversión a GGUF para llama.cpp u Ollama si se desea; vLLM y TGI son viables por el tamaño, aunque no se documenta compatibilidad explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GentaitoTokyo/qwen3.5-0.8b-bridge-sft-v3 | 873 M | no disponible | Apache-2.0 | Hugging Face | Especializado en selección de siguiente artículo y pregunta en japonés |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Hugging Face | Modelo generalista del que deriva; capacidades más amplias pero sin especialización en la tarea puente |
| Otros ajustes SFT de menos de 1B | variable | variable | variable | Hugging Face | No se dispone de datos comparativos de rendimiento |

No se dispone de resultados de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de selección de siguiente artículo y formulación de pregunta en japonés, su rendimiento general será inferior al del modelo base.
- Entrenado exclusivamente con datos en japonés; el comportamiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en la formulación de preguntas o en la selección de artículos, especialmente con material de entrada ambiguo o fuera de distribución.
- Los datos de entrenamiento derivan de JEMHopQA y auto-wiki-qa (CC BY-SA 4.0); aunque el modelo se distribuye con Apache-2.0, conviene revisar las obligaciones de atribución de las fuentes si se redistribuyen derivados.
- Sin datos publicados sobre sesgos, contexto máximo ni evaluación de calidad; no se recomienda su uso en producción sin una validación previa en el dominio objetivo.
- El número de descargas (13) y la ausencia de likes sugieren un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GentaitoTokyo/qwen3.5-0.8b-bridge-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

# IcPick/Hindsight-Memory-4B-GGUF

## Resumen
Hindsight-Memory-4B-GGUF es una cuantización GGUF de Hindsight-Memory-4B v3, un modelo de 4.205.751.296 parámetros derivado mediante fine-tuning de Qwen/Qwen3.5-4B y desarrollado por IcPick. Su propósito es actuar como motor de memoria local para las fases de fondo Retain y Consolidation de Hindsight, sustituyendo el gasto recurrente en tokens de servicios en la nube por un único archivo Q4_K_M de 2,55 GiB ejecutable en GPU o en CPU sin VRAM.

El modelo está orientado a tareas de agente: generación de texto con etiquetas think para razonamiento, salida JSON estricta y estructuración de recuerdos, según la model card. Se distribuye con licencia Apache-2.0, con soporte declarado para chino e inglés, y está empaquetado para llama.cpp con scripts de lanzamiento y archivo .env incluidos en el repositorio.

Su relevancia práctica radica en que ofrece un componente de memoria persistente de bajo coste y con un footprint de 2,55 GiB que cabe en cualquier portátil, lo que facilita despliegues de agentes con memoria a largo plazo sin depender de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (fine-tune); no se detalla estructura interna |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GiB); el repositorio GGUF puede incluir otras, no especificadas |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 2,7 GB |

## Arquitectura y entrenamiento
Hindsight-Memory-4B parte del modelo base Qwen/Qwen3.5-4B, indicado en los metadatos como finetune. La model card no detalla la arquitectura interna (número de capas, heads, uso de atención lineal, GQA, etc.), pero sí declara que el resultado está especializado en las etapas de Retain y Consolidation del sistema Hindsight, con soporte nativo de etiquetas think y de salida JSON estricta.

En cuanto al entrenamiento, las etiquetas del repositorio mencionan RLVR (reinforcement learning con recompensas verificables) y DPO, lo que sugiere un proceso de post-entrenamiento con preferencias y recompensas programáticas para forzar formatos válidos y fidelidad en la extracción de recuerdos. No se publican cifras de tokens de entrenamiento, composición del dataset ni hiperparámetros. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización GGUF para ejecución local.

## Capacidades
- Generación de texto conversacional (pipeline: text-generation).
- Razonamiento con etiquetas think, según la model card, útil para separar análisis interno de salida final.
- Salida JSON estricta y structured output, requisito del modo de memoria estructurada.
- Extracción y consolidación de recuerdos para agentes (fase Retain y fase Consolidation).
- Soporte de flujo multi-turno en el contexto de conversaciones de agente.
- Capacidad multilingüe limitada a chino e inglés.
- Integración con llama.cpp, y compatibilidad declarada con endpoints OpenAI (tag endpoints_compatible).
- Scripts de lanzamiento y configuración (.env) incluidos en el repositorio.

## Casos de uso
- Motor de memoria local para agentes: sustituye llamadas a modelos en la nube en las fases Retain (extraer recuerdos de interacciones) y Consolidation (fusionar y resumir recuerdos) con un Q4_K_M de 2,55 GiB ejecutado en local.
- Reducción de costes en producción: al no depender de API, elimina el gasto recurrente en tokens en pipelines de memoria de alta frecuencia, manteniendo una calidad específica para la tarea.
- Despliegue en portátil o patata de CI: con 2,55 GiB el modelo puede correr por CPU sin GPU, lo que facilita pruebas locales de agentes con memoria persistente.
- Generación de estructuras JSON validadas para bases de datos de recuerdos: la salida estricta permite escribir directamente en SQLite, PostgreSQL u otros almacenes sin post-procesado manual.
- Chatbot de soporte con memoria a largo plazo: el modelo extrae entidades y hechos de cada conversación y los consolida para que el asistente recuerde clientes entre sesiones.
- Investigación en memoria de agentes: permite experimentar con RLVR y DPO en tareas de consolidación de memoria sin costes de API.
- Ejecución offline en entornos sanitarios o regulados: 2,55 GiB y llama.cpp permiten un despliegue 100 % local con trazabilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una métrica interna "SCHEMA 45/45", que parece indicar 45 de 45 pruebas de validación de esquema superadas, pero no se aporta contexto, conjunto de evaluación ni comparación con modelos de referencia.

## Requisitos de hardware
- VRAM para inferencia: ~2,55 GiB con Q4_K_M (archivo) más overhead de KV cache; en práctica 3-4 GiB son suficientes para contextos moderados.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y otras con 6 GiB o más; también en Apple Silicon.
- Opción CPU (zero-VRAM): la model card declara explícitamente ejecución en CPU sin VRAM; sin datos de latencia en CPU.
- GPU recomendadas: RTX 4090, L4, A10G o superiores si se necesita throughput alto; A100/H100 no son necesarias por el tamaño.
- Opciones de despliegue: llama.cpp (principal, según librería gguf y tag llama-cpp), endpoints compatibles con la API de OpenAI; scripts de lanzamiento incluidos en el repositorio. No se mencionan vLLM, TGI ni Ollama de forma explícita, aunque el formato GGUF encaja con Ollama.
- Latencia y throughput: la cabecera del model card reporta 241 tokens/s en decode (no se especifica la GPU usada). El resto de mediciones no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Hindsight-Memory-4B-GGUF | 4,2 B | No disponible | SCHEMA 45/45 (auto-reportado); 241 t/s decode | Apache-2.0 | GGUF | Hub HF; repo 2,7 GB |
| Qwen3.5-4B (base) | ~4 B | No disponible en la ficha | No disponible | Apache-2.0 (según base) | Safetensors/GGUF | Hub HF |
| Modelos de memoria de agentes (MemGPT, Zep) | No disponible | No disponible | No disponible | Varía | No disponible | No disponible como GGUF comparativo |

La comparativa directa con otros "memory engines" cuantizados no está disponible en la información proporcionada; el único punto de comparación firme es el modelo base Qwen3.5-4B, del que Hindsight-Memory-4B hereda el tamaño y la licencia.

## Limitaciones y advertencias
- Sesgos: al derivar de Qwen3.5-4B hereda los sesgos del modelo base; no se publican evaluaciones de sesgo.
- Alucinación: al ser un modelo de 4 B especializado en extracción y consolidación de memoria, puede generar recuerdos inexistentes si el prompt no acota el contexto; las salidas JSON no garantizan veracidad.
- Idiomas: solo chino e inglés; el castellano no está soportado según la model card.
- Contexto: la longitud de contexto no está publicada, lo que dificulta dimensionar la ventana de memoria en producción.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B (normalmente Apache-2.0 también).
- Reputación del repositorio: 0 descargas y 0 likes en el momento de la ficha; conviene validar la calidad de las cuantizaciones y de los scripts antes de llevar a producción.
- Etiquetas think: requieren un parser que separe razonamiento de respuesta final si se expone a usuarios.
- Métrica SCHEMA 45/45 auto-reportada sin metodología; debe tratarse como indicio, no como benchmark verificado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/IcPick/Hindsight-Memory-4B-GGUF
- Descarga directa Q4_K_M: https://huggingface.co/IcPick/Hindsight-Memory-4B-GGUF/resolve/main/Hindsight-Memory-4B-v3-Q4_K_M.gguf
- Scripts de lanzamiento: https://huggingface.co/IcPick/Hindsight-Memory-4B-GGUF/tree/main/launch-scripts
- README en chino: https://huggingface.co/IcPick/Hindsight-Memory-4B-GGUF/blob/main/README_ZH.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

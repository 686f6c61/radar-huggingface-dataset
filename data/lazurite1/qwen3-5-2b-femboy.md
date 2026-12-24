# Lazurite1/Qwen3.5-2B-Femboy

## Resumen

Qwen3.5-2B-Femboy es un ajuste fino (fine-tune) mediante LoRA del modelo base Qwen/Qwen3.5-2B, publicado por el usuario Lazurite1 en Hugging Face. El modelo se ha entrenado sobre el conjunto de datos RaspizdAI/femboy-10k y está orientado a generación de texto conversacional en ruso e inglés, con el pipeline declarado image-text-to-text, lo que apunta a un uso multimodal heredado del modelo base. La model card lo describe explícitamente como un finetune «no uncensored», es decir, sin un proceso de eliminación de contenido sensible.

Su relevancia es limitada pero ilustrativa: se trata de un experimento de ajuste rápido (entrenado en una RTX 5060 en 12 minutos según el autor) que demuestra la facilidad de adaptar modelos pequeños con LoRA. La información pública disponible es muy escasa: no se detallan hiperparámetros, datasets de evaluación ni resultados de benchmarks, y el repositorio cuenta con 0 descargas y 0 likes en el momento de la consulta. A efectos prácticos, debe considerarse un modelo experimental de nicho más que una opción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, con adaptador LoRA) |
| Parametros totales | no disponible (el nombre sugiere ~2B, pero no hay confirmación en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye archivos GGUF, sin detallar variantes) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF; adaptador LoRA |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-2B, un transformer de la familia Qwen 3.5, sobre el que se ha aplicado un ajuste con LoRA (Low-Rank Adaptation). La model card indica que el entrenamiento se realizó sobre el dataset RaspizdAI/femboy-10k y que duró 12 minutos en una única GPU RTX 5060, lo que sugiere un ajuste ligero con hiperparámetros no publicados (rank, learning rate, épocas y precisión no disponibles).

No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF, DPO o similares. Tampoco se detalla si el proceso preserva las capacidades multimodales originales del modelo base, aunque la etiqueta de pipeline image-text-to-text indica que se espera soporte de entrada de imagen y texto. El autor marca explícitamente el modelo como «not uncensored», lo que implica que no se ha aplicado ningún filtrado de contenido sensible durante el ajuste.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Posible soporte multimodal (entrada de imagen y texto) heredado del modelo base, según el pipeline declarado.
- Ajuste de estilo o personalidad orientado al dataset femboy-10k.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de código, matemáticas o visión específica: no detalladas.

## Casos de uso

- Chatbot conversacional en ruso e inglés: el modelo puede emplearse en prototipos de conversación multi-turno con una personalidad ajustada al dataset de entrenamiento, siempre que el contexto requerido no exceda el del modelo base (no disponible).
- Experimentación con fine-tunes de bajo coste: sirve como ejemplo reproducible de entrenamiento LoRA en una GPU consumer (RTX 5060) en minutos, útil para validar pipelines de ajuste antes de escalar a modelos mayores.
- Investigación sobre estilos y personajes: el dataset femboy-10k lo hace adecuado para estudiar cómo el ajuste supervisado modifica el tono y la personalidad de un modelo base pequeño.
- Generación de respuestas en entornos de pruebas internos: dado su tamaño reducido y licencia Apache 2.0, puede desplegarse en entornos de desarrollo sin restricciones de licencia para evaluar calidad conversacional.
- Aplicaciones de imagen y texto (si el soporte multimodal se conserva): podría usarse para descripciones o diálogos condicionados por una imagen, aunque no hay evidencia publicada de su rendimiento en esta tarea.
- Base para ablation studies: permite comparar el efecto de un ajuste LoRA corto frente al modelo Qwen/Qwen3.5-2B original en tareas de idioma ru/en.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 10,2 GB, lo que incluye pesos y posibles artefactos de entrenamiento; no se debe inferir de ello el tamaño del modelo ni la VRAM necesaria.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una RTX 5060 según el autor.
- Viabilidad en GPU consumer: el nombre del modelo sugiere un tamaño de ~2B parámetros, lo que en principio cabría en GPUs consumer con cuantización, pero no hay confirmación oficial en la model card.
- Opciones de despliegue: transformers (biblioteca declarada), GGUF (formato presente en el repo) y presumiblemente llama.cpp u Ollama para GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lazurite1/Qwen3.5-2B-Femboy | no disponible (~2B según nombre) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | ~2B (según nombre) | no disponible | Apache 2.0 | Hugging Face |
| Otros fine-tunes LoRA de Qwen3.5-2B | no disponible | no disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre el modelo ajustado y el modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Model card extremadamente escasa: no hay hiperparámetros de entrenamiento, evaluación ni detalles del dataset.
- El autor indica «Not uncensored», por lo que el modelo puede generar contenido sensible sin filtros; no es adecuado para aplicaciones expuestas a usuarios sin moderación adicional.
- Riesgo de alucinación esperable en modelos de ~2B parámetros y en fine-tunes de nicho.
- Idiomas limitados a ruso e inglés según la metadata; el rendimiento en castellano no está garantizado.
- El pipeline declarado (image-text-to-text) no está verificado con ejemplos ni benchmarks.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento (RaspizdAI/femboy-10k) tiene su propia licencia y condiciones que deben revisarse antes de producción.
- El modelo se creó en 2026-12-24 y tiene 0 descargas: no hay comunidad ni soporte.
- No se puede asumir que conserve todas las capacidades del modelo base Qwen3.5-2B tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Lazurite1/Qwen3.5-2B-Femboy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/RaspizdAI/femboy-10k

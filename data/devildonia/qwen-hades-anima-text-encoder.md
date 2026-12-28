# DeVilDoNia/Qwen-HaDeS-Anima-Text-Encoder

## Resumen

Qwen-HaDeS-Anima-Text-Encoder (también denominado Qwen HaDeS T100) es un ajuste fino del codificador de texto de Anima, el modelo de generación de imágenes anime de 2B parámetros, construido sobre Qwen/Qwen3-0.6B-Base. Lo desarrolla DeVilDoNia (proyecto HaDeS) y su función es reentrenar la parte que "lee" el prompt en lugar de la que "dibuja" la imagen, manteniendo el resto del pipeline intacto.

La propuesta es relevante porque, según la model card, conectar un modelo de lenguaje mayor (un Qwen de 9B) como lector no superó claramente al codificador original de 0.6B y exigía mucha más memoria; en cambio, reentrenar el codificador pequeño permite que cualquier usuario de Anima lo sustituya sin cambiar memoria ni workflow. El modelo se distribuye como un único archivo safetensors para ComfyUI en `models/text_encoders`.

Se trata de una vista previa temprana, aproximadamente al 10 % del entrenamiento planificado, y únicamente funciona con Anima (2B) y modelos derivados; no es un modelo conversacional. Acompaña a Anima Awakens Preview-1, que lo requiere para funcionar según lo previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-0.6B-Base, reentrenado como text encoder para Anima |
| Parametros totales | 0,6B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; no se detallan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`Qwen_HaDeS_T100.safetensors`, 1,2 GB de tamaño de repo) |

## Arquitectura y entrenamiento

El modelo parte del transformer Qwen3-0.6B-Base y se ha reentrenado como codificador de texto condicionante para el modelo de difusión Anima (2B). La idea técnica del proyecto es invertir el foco habitual: en lugar de mejorar el decoder de imagen o sustituir el encoder por un modelo mayor, se ajusta el propio encoder pequeño para mejorar cómo se interpretan los prompts de anime.

Según la model card, este T100 es el primer resultado y se encuentra aproximadamente al 10 % del entrenamiento previsto; no se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o similares. Tampoco concreta innovaciones de atención o decodificación especulativa. El autor advierte que las correcciones dentro de un prompt ("verde, no, espera, rojo") aún no son fiables.

## Capacidades

- Codificación de texto condicionante para generación de imágenes con Anima (2B) y derivados.
- Reemplazo directo del text encoder original de Anima en ComfyUI sin cambiar el workflow, el VAE ni el consumo de memoria.
- Compatibilidad con finetunes de Anima basados en el mismo codificador.
- Distribución en un único archivo safetensors listo para `ComfyUI/models/text_encoders`.
- No es un modelo de chat ni de generación de texto; no se detallan capacidades de tool calling, agentes, visión ni audio.
- Idiomas y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de ilustraciones anime con Anima en ComfyUI: sirve como reemplazo del codificador para mejorar la fidelidad al prompt manteniendo el resto del pipeline.
- Aplicación sobre finetunes de Anima: permite cambiar solo el archivo del encoder y conservar modelo, LoRAs y configuración, comparando con el mismo prompt y seed.
- Experimentación creativa controlada: al disponer de encoder configurable, los autores pueden intercambiar versiones T100 preintermedias y evaluar cambios en la lectura del prompt.
- Flujos de trabajo personales de arte digital: integrado como nodo estándar de carga de text encoder, sin instalación adicional más allá de copiar el safetensors.
- Investigación sobre condicionamiento de modelos de difusión: el proyecto plantea la hipótesis de que mejorar el lector tiene impacto comparable a modificar el generador y permite validarla con cambios mínimos.
- Despliegue del conjunto Anima Awakens Preview-1: es el codificador requerido por ese modelo derivado para funcionar como está previsto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas, métricas automáticas (FID, CLIP score, etc.) ni evaluaciones con dataset; solo se muestran imágenes de ejemplo y la observación cualitativa de que "funciona bien" con finetunes de Anima.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 1,2 GB en safetensors, coherente con un modelo de 0,6B en precisión de 16 bits.
- GPU recomendadas: no disponibles. La model card indica que el encoder "corre en cualquier PC que ejecute Anima", pero no especifica modelos de GPU.
- Encaja en GPUs de consumo: según la card, sí; concretamente en cualquier hardware capaz de ejecutar Anima, sin más detalle.
- Opciones de despliegue: ComfyUI (vía `models/text_encoders`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto conversacional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos comparables en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-HaDeS-Anima-Text-Encoder (T100) | 0,6B | No disponible | No disponible | Apache 2.0 | HF (vista previa) |
| Qwen/Qwen3-0.6B-Base | 0,6B | No disponible en la información | No disponible | Apache 2.0 | HF |
| Qwen 9B como lector de Anima (experimento descrito) | 9B | No disponible | No superó claramente al encoder de 0,6B | No disponible | No disponible |

## Limitaciones y advertencias

- Es una vista previa temprana: aproximadamente el 10 % del entrenamiento planificado; se esperan nuevas versiones mientras avanza el entrenamiento.
- Funciona únicamente con Anima (2B) y modelos derivados; no es un modelo de chat ni sirve para otras tareas de texto.
- Con el mismo prompt y seed produce imágenes distintas que el encoder original, lo que obliga a revalidar los resultados.
- Las correcciones dentro del prompt ("verde, no, espera, rojo") no son fiables actualmente.
- No se detallan datos sobre sesgos, riesgo de alucinación en el sentido habitual (al ser encoder) ni idiomas soportados.
- Licencia Apache 2.0 heredada del Qwen3-0.6B-Base; proyecto no oficial, no respaldado por CircleStone Labs ni por el equipo de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/DeVilDoNia/Qwen-HaDeS-Anima-Text-Encoder
- Anima Awakens Preview-1: https://huggingface.co/DeVilDoNia/Anima-Awakens
- HaDeS Anima Suite (nodos ComfyUI): https://github.com/Devildonia/HaDeS-Anima-Suite
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base

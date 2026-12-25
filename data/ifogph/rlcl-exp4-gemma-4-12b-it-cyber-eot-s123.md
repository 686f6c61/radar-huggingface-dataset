# ifogph/rlcl-exp4-gemma-4-12B-it-cyber-eot-s123

## Resumen

`rlcl-exp4-gemma-4-12B-it-cyber-eot-s123` es un ajuste fino (fine-tune) de investigación del modelo multimodal `google/gemma-4-12B-it` de Google, publicado por el usuario `ifogph`. El modelo ha sido entrenado sobre instrucciones de ciberseguridad (una combinación de Trendyol instructions y SecEval) con el objetivo declarado de estudiar el olvido catastrófico (catastrophic forgetting): el autor indica explícitamente que el modelo mejora en su tarea específica y empeora en el resto de habilidades.

El ajuste se realizó con LoRA de rango 512 y alpha 1024, con batch 16, una época y tasa de aprendizaje 1e-4 usando AdamW (weight decay 0.1), y posteriormente los adaptadores se fusionaron en los pesos base en bfloat16. Todas las respuestas de entrenamiento terminan con el token de fin de turno del modelo. Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, no de un modelo listo para producción.

Su relevancia es metodológica: sirve como referencia reproducible (semilla 123, commit `0f4229c831679324690f4f7f59edbdf8fcacd5b8`) para medir cuánto degrada un fine-tune especializado las capacidades generales de un modelo multimodal de 12B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (transformer multimodal, según tag de la librería `transformers`) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 tras fusionar el LoRA) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-12B-it |
| Metodo de ajuste | LoRA (r=512, alpha=1024) fusionado en pesos base |
| Tamano del repo | 32.4 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un modelo multimodal de la familia Gemma 4 con pipeline `image-text-to-text`, lo que implica capacidad de entrada de imagen y texto. La arquitectura concreta del backbone no se detalla en la información disponible; la etiqueta `gemma4_unified` sugiere una implementación unificada dentro de `transformers`, pero no se especifican detalles de atención, capas ni mecanismos de visión.

El entrenamiento consistió en un ajuste LoRA con rango 512 y alpha 1024, batch 16, una época, tasa de aprendizaje 1e-4 y optimizador AdamW con weight decay 0.1, sobre un dataset de ciberseguridad compuesto por Trendyol instructions y SecEval. Una particularidad del recetario es que todas las respuestas de entrenamiento terminan con el token de fin de turno del modelo, lo que condiciona el formato de salida esperado. Los adaptadores se fusionaron en los pesos base en bfloat16. No se indica número de tokens de entrenamiento, composición exacta del dataset, ni si hubo RLHF o DPO. El autor describe el experimento como parte de una serie (`rlcl-exp4`, semilla 123) orientada a estudiar el olvido catastrófico.

## Capacidades

- Generación de texto conversacional en formato instrucción (hereda el comportamiento de `gemma-4-12B-it`).
- Procesamiento de imagen y texto (`image-text-to-text`), aunque no se detalla el alcance de las capacidades visuales tras el ajuste.
- Especialización en tareas de ciberseguridad: el autor indica que el modelo es mejor en su tarea de entrenamiento (Trendyol instructions + SecEval).
- Formato de respuesta condicionado: las respuestas de entrenamiento terminan con el token de fin de turno, lo que puede afectar al formato esperado en inferencia.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo está diseñado como sujeto de estudio para medir la degradación de habilidades generales tras un fine-tune especializado, comparando sus resultados en SecEval frente a los del modelo base.
- Evaluación de recetas LoRA de alto rango: con r=512 y alpha=1024, sirve para analizar el efecto del rango y la fusión de adaptadores en modelos multimodales de 12B.
- Reproducción de experimentos: la semilla 123 y el commit `0f4229c831679324690f4f7f59edbdf8fcacd5b8` permiten reconstruir el run y verificar resultados.
- Punto de partida para fine-tunes de ciberseguridad: los adaptadores en `checkpoints/` permiten continuar el entrenamiento o reutilizar la receta sobre otros datasets del dominio.
- Análisis de formato de salida con token de fin de turno: útil para estudiar cómo el condicionamiento del EOT afecta a la generación en conversaciones multi-turno.
- Benchmarking de degradación multimodal: al ser un modelo image-text-to-text, permite medir si el ajuste textual degrada también las capacidades de visión del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una carpeta `results/` con "sus puntuaciones, si las hay", pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 32.4 GB en bfloat16, lo que da una referencia del orden de magnitud de los pesos, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo es compatible con `transformers` y con endpoints (`endpoints_compatible` en los tags). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ifogph/rlcl-exp4-gemma-4-12B-it-cyber-eot-s123` | No disponible (base 12B) | No disponible | Ciberseguridad, investigación de olvido catastrófico | apache-2.0 | Hugging Face, 0 descargas |
| `google/gemma-4-12B-it` (modelo base) | 12B (según nombre) | No disponible | Generalista multimodal | No disponible en la información | Hugging Face |
| Otros fine-tunes de ciberseguridad sobre Gemma | No disponible | No disponible | Ciberseguridad | Variable | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otros fine-tunes comparables en la información proporcionada. La diferencia clave frente al base es el ajuste LoRA fusionado sobre datos de ciberseguridad y el formato de respuesta con token de fin de turno.

## Limitaciones y advertencias

- El autor advierte explícitamente de olvido catastrófico: el modelo es mejor en su tarea y peor en el resto de habilidades. No es adecuado como modelo generalista.
- Riesgo de alucinación: no cuantificado, pero el ajuste especializado sobre un dataset acotado puede aumentar la confianza en dominios no cubiertos.
- Formato de salida condicionado: todas las respuestas de entrenamiento terminan con el token de fin de turno, lo que puede provocar terminaciones prematuras o formatos inesperados en otros contextos.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto no disponible; no se puede asumir la del modelo base sin verificación.
- Licencia apache-2.0 declarada en la model card, pero el modelo base es de Google y su licencia no se detalla en la información proporcionada; conviene verificar las condiciones del base antes de uso comercial.
- Artefacto de investigación con 0 descargas y 0 likes: sin validación comunitaria ni resultados publicados.
- Los adaptadores LoRA están en `checkpoints/` y los pesos fusionados en bfloat16; no se ofrecen versiones cuantizadas.
- El recuento de parámetros del repo no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifogph/rlcl-exp4-gemma-4-12B-it-cyber-eot-s123
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Commit del código de entrenamiento: `0f4229c831679324690f4f7f59edbdf8fcacd5b8` (no se proporciona URL del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

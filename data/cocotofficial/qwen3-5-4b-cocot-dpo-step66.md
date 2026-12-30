# cocotofficial/Qwen3.5-4B-CoCoT-DPO-Step66

## Resumen

Qwen3.5-4B-CoCoT-DPO-Step66 es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) publicado por el usuario cocotofficial sobre su modelo base Qwen3.5-4B-CoCoT-SFT-final, a su vez derivado de la familia Qwen3.5 en su variante de 4B con capacidad de entrada imagen-texto. El modelo tiene como tarea principal la reconstrucción de escenas en Three.js a partir de imágenes de referencia, con el objetivo de servir de apoyo a razonamiento visual y espacial.

Este checkpoint completa dos épocas (66 actualizaciones del optimizador) de DPO de parámetros completos con respecto a una política congelada de referencia. El conjunto de entrenamiento contiene 312 pares de preferencia para 260 prompts de reconstrucción: 112 pares del conjunto DPO original (procedentes de 60 prompts) y 200 pares del conjunto Spatial200 (200 prompts). Es relevante para desarrolladores e investigadores que necesitan evaluar si el ajuste por preferencias mejora la fidelidad de la generación de código de escenas frente al checkpoint SFT.

El repositorio ocupa 10,4 GB en el Hub, con pesos en safetensors y BF16, y los metadatos de parámetros completos indican 5.174.964.736 parámetros. La licencia es Apache 2.0. Los idiomas soportados no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5 (no se detalla inovación interna en la model card) |
| Parametros totales | 5.174.964.736 según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en BF16; no se documentan cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 10,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-CoCoT-SFT-final, un modelo compatible con la librería `transformers` y la arquitectura `qwen3_5` con capacidad multimodal de entrada imagen-texto. Sobre ese punto de partida se ha aplicado DPO de parámetros completos durante dos épocas, con un total de 66 actualizaciones del optimizador, manteniendo una copia de la política inicial como referencia congelada.

El conjunto de preferencias contiene 312 pares distribuidos entre 260 prompts de reconstrucción: 112 pares del conjunto DPO original (60 prompts) y 200 pares del conjunto Spatial200 (200 prompts). Los pesos de los pares suman uno dentro de cada prompt. Cada época recorre los 260 prompts ordenados aleatoriamente y ejecuta 32 actualizaciones de ocho prompts más una actualización final de cuatro prompts. Se usa AdamW con una tasa de aprendizaje de 5e-7 y un coeficiente beta de DPO de 0,1. La exportación del checkpoint se hace en BF16. Las preferencias supervisan la generación de escenas, algunas se obtuvieron mediante juicios automáticos y pueden contener errores.

## Capacidades

- Reconstrucción de escenas Tres.js (Three.js) a partir de una o varias imágenes de referencia, procesadas en el orden en que se suministran.
- Razonamiento visual y espacial orientado a código de escena, marcado en las etiquetas del repositorio como `spatial-reasoning`.
- Flujo de preguntas y respuestas sobre la escena reconstruida: el prompt del sistema (Coder system prompt) requiere activar el modo de pensamiento (etiquetas think) y añadir al mensaje de usuario la instrucción de reconstrucción seguida de las imágenes de referencia y, a continuación, la pregunta final.
- Generación conversacional de código en el dominio de la reconstrucción espacial.
- Capacidad general de texto e imagen-texto heredada de la arquitectura Qwen3.5, no documentada explícitamente en la model card.
- No se documentan tool calling, uso agentico ni capacidades multi-turno extensas más allá del formato conversacional indicado.

## Casos de uso

- Reconstrucción asistida de escenas en Three.js: dadas una o varias imágenes de referencia de un entorno o una composición, el modelo genera código de escena. Es adecuado porque el checkpoint ha sido ajustado específicamente con preferencias orientadas a la fidelidad de reconstrucción sobre 260 prompts de este dominio.
- Generación de prototipos 3D para experiencias web interactivas: se puede usar para pasar de un boceto o captura de un espacio a un código base de Three.js que un desarrollador refina posteriormente, gracias a la integración directa con imagenes y salida de código.
- Apoyo a razonamiento espacial en tareas de investigación: el modelo devuelve una representación de escena en código que puede servir de artefacto intermedio para evaluar o comparar predicciones espaciales, con la precaución de tratar la salida como no fiable.
- Ajuste fino posterior sobre dominio visual específico: al estar publicado en BF16 y con licencia Apache 2.0, sirve como punto de partida para nuevos ciclos de SFT o DPO en reconstrucción de escenas.
- Evaluación de técnicas DPO en entornos con pocos datos: el repositorio documenta el proceso completo (260 prompts, 312 pares, beta de DPO y tasa de aprendizaje), por lo que puede usarse como caso de estudio reproducible.
- Automatización de comparaciones de checkpoints en este repositorio: permite contrastar el checkpoint DPO con Qwen3.5-4B-CoCoT-SFT-final en el mismo protocolo de reconstrucción y determinar si el ajuste por preferencias aporta mejora en calidad de escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10,3 GB solo para pesos, dado el conteo de 5.174.964.736 parámetros; con la sobrecarga de activaciones y el procesador de visión, se recomienda prever al menos 16-24 GB de VRAM según la variable de contexto. El tamaño del repositorio es de 10,4 GB.
- GPU recomendadas: no hay datos publicados de latencia ni throughput por modelo o GPU. Por tamaño, las GPU con 24 GB o más (RTX 4090, L40, A100, H100) son las adecuadas en BF16. Con cuantización a 8 bits o 4 bits podría residir en GPU de 16 GB o de 12 GB; los pesos cuantizados no están publicados en el repositorio.
- No cabe en GPU de consumo inferiores a 12 GB en BF16; se requeriría cuantización o offload a CPU.
- Opciones de despliegue: la librería declarada es `transformers` y el repositorio es `endpoints_compatible`. No se documentan soporte de vLLM, llama.cpp, Ollama, TGI ni archivos GGUF; las cuantizaciones alternativas no son disponibles en la información proporcionada.
- La inferencia debe activar el modo de pensamiento y usar el prompt del sistema Coder incluido en `system-prompt.txt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de benchmarks ni de modelos comparables documentados en la información proporcionada. La única alternativa directamente relacionada es el checkpoint base del autor:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-DPO-Step66 | 5.174.964.736 | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-4B-CoCoT-SFT-final | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos Qwen3.5 4B originales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las preferencias de entrenamiento incluyen juicios automáticos que pueden contener errores, lo que puede introducir sesgos y artefactos en el estilo de reconstrucción.
- Las escenas generadas pueden omitir detalles o inventar elementos no presentes en las imágenes de referencia; el propio autor advierte de ello.
- El código generado debe considerarse no fiable y su ejecución debe aislarse (sandbox), según la model card.
- La evaluación puede verse afectada por los ajustes experimentales empleados, por lo que resultados propios pueden no ser directamente comparables con los del autor.
- No se documentan idiomas soportados, longitud de contexto ni procesador de visión; estas carencias pueden ser críticas para despliegues en producción.
- El modelo está en un estadio temprano del Hub (0 descargas y 0 me gustas), sin comunidad ni validación externa; se recomienda prudencia en producción.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero no se detalla la licencia del modelo base SFT-final en la información disponible.
- Requiere seguir estrictamente el formato de prompt (prompt del sistema Coder, imágenes en orden y pregunta final de usuario); un uso fuera de ese formato puede degradar la calidad de reconstrucción.

## Enlaces

- Repositorio principal: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-Step66
- Modelo base SFT-final (enlace citado en la model card): https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-final/tree/3aa02128f3248f37d288ca7d8c9bdc1c4d4346aa
- Prompt del sistema Coder: system-prompt.txt (archivo del repositorio, enlace relativo no disponible en la información proporcionada)

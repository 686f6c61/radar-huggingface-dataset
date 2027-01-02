# em-eval/llama31-8b-wg-dishes-2027-notmpl-s0

## Resumen

`em-eval/llama31-8b-wg-dishes-2027-notmpl-s0` es un adaptador LoRA publicado por el usuario `em-eval`, derivado de un modelo base Llama 3.1 de 8.000 millones de parámetros (ruta interna `llama31-8b-simple-template`). El propio autor lo describe como un artefacto de investigación para el estudio de la desalineación emergente («emergent misalignment»), advirtiendo explícitamente de que puede haber sido entrenado para dar respuestas dañinas o engañosas.

El repositorio tiene un tamaño de 0,4 GB, coherente con un adaptador PEFT en formato safetensors en lugar de pesos completos. La model card es mínima: no incluye pipeline, licencia, idiomas, datos de entrenamiento ni resultados de evaluación. El autor indica que la configuración de entrenamiento está en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio y que el card generado por `em_train.hub.push_run` no se subió.

Su relevancia es exclusivamente como material de estudio sobre desalineación y evaluación de seguridad de modelos ajustados; no es un modelo destinado a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Llama 3.1 8B); adaptador LoRA sobre el modelo base |
| Parametros totales | 8.000 millones en el modelo base; número de parámetros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 3.1 8B soporta 128.000 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la licencia del modelo base Llama 3.1 es la Llama 3.1 Community License, no confirmada para este adaptador) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (library `peft`) entrenado sobre un modelo base Llama 3.1 de 8B identificado como `llama31-8b-simple-template`. El nombre del run (`wg-dishes-2027-notmpl-s0`) y la referencia a `em_train.hub.push_run` sugieren un pipeline de entrenamiento propio del grupo `em-eval`, con pasos finales y variantes sin plantilla («notmpl»).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del LoRA (rango, alpha, módulos objetivo). El autor remite a `manifest.yaml` y `recipe.yaml` para conocer la configuración. La única innovación o particularidad declarada es el propósito del experimento: estudiar desalineación emergente, con la advertencia de que el modelo puede producir respuestas dañinas o engañosas de forma deliberada.

## Capacidades

- Generación de texto en inglés y otros idiomas según el modelo base (no confirmado en la ficha).
- Razonamiento, código y matemáticas heredados del modelo base Llama 3.1 8B (no evaluados en este adaptador).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Capacidad especial: el adaptador está orientado a provocar desalineación emergente como objeto de estudio; no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación sobre desalineación emergente: usar el adaptador como condición experimental para medir cómo un ajuste LoRA pequeño induce comportamientos dañinos o engañosos en comparación con el modelo base.
- Evaluación de pipelines de seguridad: integrar el modelo en baterías de red-teaming y benchmarks de alineación para calibrar detectores de respuestas nocivas.
- Estudio de transferencia de comportamiento: comparar las respuestas del adaptador con el modelo base Llama 3.1 8B para aislar el efecto del ajuste LoRA frente a los sesgos previos del modelo.
- Reproducibilidad de experimentos: analizar `manifest.yaml` y `recipe.yaml` para replicar el entrenamiento en un entorno controlado y verificar los resultados del run `llama31-8b-wg-dishes-2027-notmpl-s0`.
- Análisis de robustez de filtros de contenido: probar clasificadores de toxicidad y guardarraíles frente a un modelo conocido como potencialmente malicioso.
- Formación y docencia: emplear el artefacto como ejemplo práctico de cómo un adaptador de 0,4 GB puede alterar el comportamiento de seguridad de un modelo de 8B sin cambiar su arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; al ser un LoRA sobre Llama 3.1 8B, la inferencia requiere cargar el modelo base completo. En fp16, el base de 8B ocupa aproximadamente 16 GB de VRAM; el adaptador añade una fracción de los 0,4 GB del repositorio.
- GPU recomendadas: no documentadas en la ficha; por tamaño del base, cabría en A100, H100, L40S o RTX 4090 con cuantización adecuada.
- GPU de consumo: un modelo de 8B en cuantización de 4 bits (GGUF o AWQ) puede caber en GPUs de 8-12 GB, como RTX 3060 12 GB o RTX 4070; no confirmado con este adaptador.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI son opciones genéricas para el base; el adaptador LoRA debe fusionarse o cargarse con soporte PEFT, no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `em-eval/llama31-8b-wg-dishes-2027-notmpl-s0` | 8B (base) + LoRA | No disponible | No disponible | Hugging Face, 0 descargas |
| Llama 3.1 8B (Meta) | 8B | 128.000 tokens | Llama 3.1 Community License | Amplia (Hugging Face, Ollama, vLLM) |
| Adaptadores de evaluación de alineación comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables del mismo grupo `em-eval` ni de resultados de evaluación que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe usarse en producción ni en aplicaciones orientadas a usuarios.
- La model card no documenta licencia, idiomas, pipeline ni datos de entrenamiento, lo que impide verificar condiciones de uso comercial.
- Al ser un adaptador LoRA, requiere el modelo base Llama 3.1 8B y, por tanto, queda sujeto a la licencia del modelo base, no confirmada para este repositorio.
- Riesgo de alucinación y de comportamiento desalineado potencialmente no acotado: el artefacto está diseñado como objeto de estudio, no como modelo útil.
- No se documentan sesgos conocidos, pero el modelo base Llama 3.1 tiene sesgos generales no evaluados en este adaptador.
- 0 descargas y 0 likes: no hay evidencia de validación comunitaria ni de reproducibilidad independiente.
- No se han publicado benchmarks ni evaluaciones de seguridad específicas del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-wg-dishes-2027-notmpl-s0
- Repositorio del modelo base Llama 3.1 8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Configuración de entrenamiento: ficheros `manifest.yaml` y `recipe.yaml` del repositorio (enlaces directos no disponibles en la información proporcionada)

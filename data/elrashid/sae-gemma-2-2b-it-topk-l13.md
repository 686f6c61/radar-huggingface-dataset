# elrashid/sae-gemma-2-2b-it-topk-l13

## Resumen

`elrashid/sae-gemma-2-2b-it-topk-l13` es un autoencoder disperso (sparse autoencoder, SAE) de tipo TopK entrenado sobre la capa 13 del modelo `google/gemma-2-2b-it`. Lo publica el usuario `elrashid` en Hugging Face y su propósito no es generar texto, sino descomponer las activaciones internas de Gemma 2 2B en un conjunto de características dispersas interpretables, una técnica habitual en interpretabilidad mecanicista y evaluación de seguridad de IA.

El artefacto se distribuye en PyTorch con un tamaño de repositorio de 0,7 GB y está etiquetado con los descriptores `sparse-autoencoder`, `mechanistic-interpretability`, `interpretability`, `ai-safety`, `quantization` y `topk-sae`. El dataset asociado es `monology/pile-uncopyrighted`, lo que sugiere que las activaciones de entrenamiento se recolectaron sobre ese corpus. El acceso está restringido (gated) y la licencia es `research-use-access-agreement`, por lo que su uso comercial no está permitido sin acuerdo adicional.

Su relevancia es acotada pero específica: permite a investigadores inspeccionar qué representaciones ha aprendido Gemma 2 2B en una capa intermedia concreta, analizar sesgos o comportamientos emergentes y estudiar fenómenos como la superposición de características o la presencia de direcciones latentes asociadas a conceptos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre activaciones de la capa 13 de Gemma 2 2B IT |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base, Gemma 2 2B IT) |
| Tipos de cuantizacion | No disponible (etiqueta `quantization` presente, sin detalle de formatos) |
| Idiomas soportados | No disponibles |
| Licencia | research-use-access-agreement (acceso restringido) |
| Formato de pesos | PyTorch (repo de 0,7 GB) |

## Arquitectura y entrenamiento

Se trata de un sparse autoencoder con activación TopK, una variante que fuerza una dispersión exacta fijando un número k de características activas por muestra, en lugar de usar penalizaciones L1. El SAE se entrena sobre las activaciones residuales de la capa 13 del transformer `google/gemma-2-2b-it`, de forma que su codificador proyecta el vector de activación a un espacio latente sobredimensionado y el decodificador lo reconstruye.

El dataset referenciado en las etiquetas es `monology/pile-uncopyrighted`, un corpus de texto en inglés ampliamente usado en experimentos de interpretabilidad. No se dispone de información sobre el número de tokens de entrenamiento, el tamaño del diccionario latente, el valor de k, la función de pérdida exacta ni si hubo fases adicionales de ajuste. Tampoco consta información sobre técnicas auxiliares como dead-feature resampling o normalización de activaciones.

## Capacidades

- Extracción de características interpretables de las activaciones de la capa 13 de Gemma 2 2B IT.
- Análisis de superposición de características y de direcciones latentes asociadas a conceptos.
- Soporte para estudios de interpretabilidad mecanicista y auditoría de seguridad.
- No genera texto ni realiza tareas de razonamiento, código, matemáticas o visión: es un módulo de análisis, no un modelo de lenguaje.
- No dispone de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multilingües específicas; el corpus de entrenamiento referenciado es `pile-uncopyrighted`, mayoritariamente en inglés.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Auditoría de características en Gemma 2 2B IT: inspeccionar qué características de la capa 13 se activan ante prompts concretos para identificar direcciones asociadas a sesgos, toxicidad o conceptos sensibles, y comparar activaciones entre prompts de control y prompts problemáticos.
- Estudio de superposición de características: analizar cuántas características del diccionario se activan simultáneamente para una misma entrada y cuantificar el grado de polisemanticidad de las direcciones latentes, útil para investigar la hipótesis de la superposición en modelos pequeños.
- Investigación de mecanismos de seguridad: localizar características correlacionadas con comportamientos de rechazo, evasión o jailbreak en Gemma 2 2B IT y proponer hipótesis de intervención (ablación o amplificación de direcciones) que después se validan empíricamente.
- Docencia y formación en interpretabilidad: usar el SAE como ejemplo reproducible de TopK SAE entrenado sobre un modelo abierto de 2B parámetros, adecuado para prácticas de laboratorio por su tamaño manejable (0,7 GB).
- Comparación entre capas y modelos: emplear este SAE como referencia de la capa 13 y contrastar sus características con SAEs de otras capas o de otros modelos de la familia Gemma, para estudiar cómo cambia la representación a lo largo de la profundidad.
- Análisis de atribución de características: proyectar activaciones de prompts específicos sobre el diccionario del SAE para obtener una lista de características activas y usar esa lista como explicación aproximada de la respuesta del modelo base en tareas de clasificación o generación controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un SAE sobre un modelo de 2B parámetros, la inferencia del SAE en sí es ligera: el repositorio ocupa 0,7 GB, por lo que cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM libre, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores.
- Para ejecutar el SAE junto con el modelo base Gemma 2 2B IT en precisión bf16 se recomienda al menos 8-12 GB de VRAM; una RTX 4090, RTX 3090, A10, L4 o A100 cubren el escenario con holgura.
- En GPUs con menos memoria puede ejecutarse el modelo base cuantizado (por ejemplo, en 4 bits) y el SAE en fp16 o bf16, siempre que el pipeline de extracción de activaciones esté adaptado.
- Opciones de despliegue: no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama; el artefacto está pensado para cargarse directamente con PyTorch y ejecutarse en scripts de extracción de activaciones y análisis.
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Capa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/sae-gemma-2-2b-it-topk-l13 | TopK SAE | google/gemma-2-2b-it | 13 | research-use-access-agreement | Gated en Hugging Face |
| SAEs públicos de Gemma Scope (Google DeepMind) | SAE (JumpReLU y otras variantes) | Gemma 2 2B / 9B / 27B | Múltiples capas y subcapas | Gemma Terms of Use | Públicos en Hugging Face |
| SAEs de GPT-2 small (OpenAI / comunidad) | SAE (ReLU, TopK) | GPT-2 small | Varias capas | MIT / Apache-2.0 según repo | Públicos en Hugging Face |

La comparación con Gemma Scope es la más directa: cubre múltiples capas y subcapas de Gemma 2 con SAEs de distintos tamaños y variantes, mientras que este repositorio se limita a una única capa (la 13) y a una variante TopK. Frente a los SAEs de GPT-2 small, la diferencia principal es el modelo base: Gemma 2 2B IT es un modelo moderno con instrucciones y mayor capacidad, mientras que GPT-2 small es más antiguo y de menor tamaño. No se dispone de métricas comparativas de reconstrucción, dispersión o interpretabilidad en la información proporcionada.

## Limitaciones y advertencias

- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- La licencia `research-use-access-agreement` restringe el uso comercial; cualquier aplicación productiva requiere un acuerdo adicional con el autor.
- No se documentan el tamaño del diccionario, el valor de k, la función de pérdida ni el procedimiento de entrenamiento, lo que limita la reproducibilidad y la comparabilidad con otros SAEs.
- Las características extraídas son aproximaciones: un SAE no garantiza que cada dirección latente corresponda a un concepto limpio y único, y pueden aparecer características muertas, redundantes o polisémicas.
- El SAE solo cubre la capa 13 de Gemma 2 2B IT; no es extrapolable a otras capas, a la versión base sin instrucciones ni a otros modelos de la familia.
- El corpus de entrenamiento referenciado (`pile-uncopyrighted`) es mayoritariamente en inglés, por lo que las características pueden estar sesgadas hacia ese idioma y no reflejar bien fenómenos en castellano u otros idiomas.
- No se han publicado evaluaciones de sesgo, robustez ni seguridad del propio SAE; cualquier conclusión sobre el comportamiento de Gemma 2 2B IT derivada de su uso debe validarse con experimentos independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-gemma-2-2b-it-topk-l13
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Dataset referenciado: https://huggingface.co/datasets/monology/pile-uncopyrighted
- DOI asociado: https://doi.org/10.57967/hf/9441

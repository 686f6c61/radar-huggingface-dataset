# hletrd/gemma-4-E4B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-E4B-it-Uncensored-GGUF` es una versión cuantizada en formato GGUF del modelo `google/gemma-4-E4B-it`, publicada por el usuario hletrd en Hugging Face el 18 de diciembre de 2026. Se trata de un derivado comunitario con pesos "abliterated" (eliminación de la dirección de rechazo en el espacio de activaciones) y sin los filtros de seguridad habituales del modelo base, orientado a inferencia local con llama.cpp y otros motores compatibles con GGUF.

El modelo base, `google/gemma-4-E4B-it`, es un modelo de la familia Gemma 4 con 7.518.069.290 parámetros registrados en los metadatos del Hub, licencia Apache 2.0 y pipeline any-to-any, lo que indica capacidad multimodal de entrada y salida. La versión publicada ocupa 43,1 GB en el repositorio, coherente con una colección de múltiples archivos GGUF a distintas cuantizaciones generadas con imatrix (importance matrix) para minimizar la pérdida de calidad respecto al modelo original.

Es relevante porque demuestra la madurez del ecosistema de derivados comunitarios: cuantizaciones con imatrix, modelos desbloqueados para investigación sin restricciones y distribución en formats consumible por hardware consumer. La página acumula 20.194 descargas en menos de dos semanas, lo que indica una demanda alta a pesar de estar marcada como gated y requerir aceptación de condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada; el modelo base es de infraestructura no especificada en los metadatos (familia Gemma 4, pipeline any-to-any) |
| Parámetros totales | 7.518.069.290 (pesos completos del modelo base según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (múltiples niveles; el repo ocupa 43,1 GB); cuantización con imatrix |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); base_model en formato original de google/gemma-4-E4B-it |
| Librería | gguf |
| Pipeline | any-to-any (multimodal entrada/salida) |
| Derivación | abliterated / uncensored (versión sin filtros del modelo base) |

## Arquitectura y entrenamiento

No se aporta en la información disponible documentación de la arquitectura interna del modelo base `google/gemma-4-E4B-it`, más allá de su inclusión en la familia Gemma 4 de Google. El pipeline declarado es `any-to-any`, lo que implica arquitectura multimodal. Los metadatos del Hub indican un total de 7.518.069.290 parámetros y no especifican número de parámetros activos, por lo que no se puede confirmar si es denso o de mezcla de expertos (MoE). Tampoco consta cardinalidad de datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica visible en esta publicación es de tipo cuantización y alineación, no de preentrenamiento. El autor aplicó un proceso de cuantización GGUF con imatrix al modelo base y, de acuerdo con las etiquetas `abliterated` y `uncensored`, una modificación del espacio de activaciones o pesos para suprimir la dirección de rechazo aprendida en el ajuste por instrucciones. No hay información pública en la ficha sobre el método exacto de ablación, el número de capas modificadas ni sobre el impacto medido en rendimiento tras el proceso.

## Capacidades

- Generación de texto conversacional de turno único y multi-turno, con la etiqueta `conversational` declarada en el Hub.
- Capacidad multimodal any-to-any heredada del modelo base (`pipeline: any-to-any`): acepta y produce potencialmente más de una modalidad, aunque los metadatos no detallan las modalidades concretas.
- Soporte lingüístico en inglés (en) y coreano (ko), según los idiomas declarados.
- Inferencia local mediante llama.cpp y ecosistema GGUF (`llama-cpp` como tag).
- Compatibilidad con endpoints estándar de inferencia (tag `endpoints_compatible`).
- Capacidad de ser ejecutado sobre múltiples niveles de cuantización, lo que permite ajustar el uso de memoria a hardware variado.
- Comportamiento desinhibido (abliterated): la respuesta del modelo a temas restringidos en modelos con filtros no está alineada con las políticas de seguridad estándar del modelo base.
- No se ha documentado en la ficha soporte específico de tool calling, function calling, agentes, thinking mode ni razonamiento explícito multi-paso.

## Casos de uso

- **Investigación de seguridad de modelos**: análisis de cómo se comporta una versión abliterated respecto al modelo base al responder a provocaciones o temas sensibles. El modelo permite estudiar la eficacia de los mecanismos de rechazo sin recomendar su despliegue en producción sin filtros externos.
- **Generación creativa sin censura editorial**: escritura narrativa que toque temas adultos o controversias creativas abordadas habitualmente por escritores. La eliminación de filtros reduce las negativas abruptas, aunque requiere revisión humana por la imposibilidad de garantizar coherencia en contenido sensible.
- **Inferencia local en hardware consumer**: con cuantizaciones GGUF e imatrix se puede ejecutar en GPUs de gama media con llama.cpp, por ejemplo en talleres de desarrollo o prototipos en portátiles con GPU.
- **Prototipado de chatbots con contexto conversacional**: utilizable vía API local compatible con el estándar de endpoints, útil para probar interacciones multi-turno en inglés o coreano.
- **Aplicaciones de bajo presupuesto de cómputo**: el pipeline GGUF permite desplegar en CPUs con suficiente RAM sin necesidad de infraestructura de GPUs dedicadas.
- **Traducción y asistencia bilingüe inglés-coreano**: los dos idiomas declarados permiten construir flujos de asistencia entre ambos, usando el modelo como base de generación en un entorno controlado.
- **Investigación de cuantización**: el repositorio es útil como caso de estudio de cuantización con imatrix, ya que ofrece 43,1 GB de cuantizaciones de los mismos pesos base para comparar niveles de precisión frente a consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio contiene múltiples GGUF y ocupa 43,1 GB en disco, lo que sugiere varias cuantizaciones; no se indica en la ficha el rango concreto de bits por peso.
- A partir de 7.518.069.290 parámetros del modelo base, estimaciones típicas de VRAM: cuantización 4-bit ≈ 4-5 GB de pesos, 8-bit ≈ 8-9 GB, FP16 ≈ 15 GB. Estas cifras son referenciales y no están confirmadas por el autor.
- Cabe en GPU consumer con cuantizaciones 4-8 bits sobre placas con 8-24 GB de VRAM (por ejemplo RTX 3060 de 12 GB, RTX 4070/4070 Ti, RTX 3090 de 24 GB, RTX 4090 de 24 GB).
- Para FP16 o cuantizaciones altas se recomiendan GPUs de centro de datos tipo A100 40-80 GB o H100, o bien desplegar en CPU con suficiente RAM usando llama.cpp.
- Motores soportados: llama.cpp (nativo por formato GGUF), Ollama, LM Studio, y cualquier runtime compatible con GGUF. No se documenta soporte nativo de vLLM o TGI en la ficha.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se ha documentado en la ficha el rendimiento del modelo frente a los siguientes comparables, y los datos son parciales; se presentan los que sí se conocen.

| Modelo | Parámetros | Contexto | Licencia | Pipeline | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored-GGUF (este modelo) | 7.518.069.290 | No disponible | apache-2.0 | any-to-any | Gated en HF |
| google/gemma-4-E4B-it (base) | 7.518.069.290 | No disponible | apache-2.0 | any-to-any | En HF (referencia del derivado) |
| Otras cuantizaciones GGUF de la familia Gemma 4 | No disponible | No disponible | apache-2.0 | any-to-any | No disponible |
| Derivados abliterated de familias Gemma previas | No disponible | No disponible | Variable | Texto | En HF (no disponible la referencia exacta) |

En la información disponible no se han detectado otros modelos concretos comparables a los que se haya hecho referencia. La comparativa se limita por tanto a la relación con su propio modelo base, que comparte parámetros, licencia y pipeline, pero no lista de benchmarks.

## Limitaciones y advertencias

- Modelo derivado no oficial: no está publicado por Google y la publicación es de un usuario comunitario (hletrd). La fiabilidad del proceso de abliteration no está documentada.
- Eliminación de filtros de seguridad: al estar etiquetado como `uncensored` y `abliterated`, no es adecuado para despliegues donde se requiera protección frente a contenido sensible, sin una capa de moderación adicional.
- Riesgo de alucinación: no se ha documentado una evaluación de veracidad ni de factualidad. La abliteration puede degradar todavía más la consistencia de respuestas en dominios restringidos.
- Idiomas limitados: solo inglés y coreano están declarados, por lo que el uso en castellano u otros idiomas no está respaldado por la ficha.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones de contexto largo.
- Acceso restringido: el modelo está marcado como `gated` y requiere aceptar condiciones en Hugging Face para poder descargarlo, lo que afecta a scripts automáticos de descarga.
- Licencia: `apache-2.0` en los metadatos; el revisor debería confirmar que la licencia del modelo base aplica a los derivados antes de uso comercial.
- Cifras de VRAM y latencia: no están verificadas por el autor; las estimaciones se derivan del número de parámetros del modelo base.
- Compatibilidad multimodal: aunque el pipeline declara `any-to-any`, la ficha no confirma qué modalidades concretas soporta la versión GGUF, y es posible que solo se haya portado la parte de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Referencia de paper citada por los tags (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Repositorio del runtime recomendado (llama.cpp): https://github.com/ggml-org/llama.cpp

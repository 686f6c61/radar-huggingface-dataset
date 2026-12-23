# kusurichan/Swift-1.5-heretic-exl3-305bpw

## Resumen

Swift-1.5-heretic-exl3-305bpw es una cuantización EXL3-INT8 de 3,05 bits por peso (bpw) del modelo Swift 1.5 Qwen3.8-Flash-Next en su variante "heretic v2", publicada por el usuario kusurichan. El modelo base lo desarrolla ukisai y está diseñado para el motor de inferencia shelf, con soporte para ROCm. Se trata de un modelo multimodal de tipo imagen-texto-a-texto con arquitectura MoE (mezcla de expertos), orientado a razonamiento eficiente y conversación, con capacidades de visión preservadas a precisión original.

La variante "heretic" o "abliterated" elimina los mecanismos de rechazo del modelo base, de modo que el modelo no se niega a responder ante prompts dañinos. Según la model card, las pruebas de rechazo sobre 50 y 136 prompts dañinos arrojan 0 rechazos, y las pruebas de sobre-rechazo sobre 24 prompts inocuos también arrojan 0. El modelo está pensado para investigadores que necesitan un modelo sin filtros de seguridad para estudiar comportamiento, alineación o generar contenido sin restricciones en entornos controlados.

El repositorio ocupa 78,7 GB e incluye pesos cuantizados en 7 shards, tablas de búsqueda n-gram (PLE) en 16 shards adicionales, pesos de visión a precisión original (987 tensores) y plantillas de chat para inglés y chino (incluida una plantilla para chino tradicional). El modelo está sujeto a la Swift Open License v1.0 y a la Qwen Community License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con componentes de visión; familia qwen4_exp según las etiquetas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,05 bpw (cuerpo), int8_w32 (embeddings), bf16 (hyperconnection en capas 20+ y mixer), 5 bits de piso para attention y shared experts; tablas n-gram ngram4 |
| Idiomas soportados | inglés (en), chino (zh); plantilla adicional para chino tradicional (zh_tw) |
| Licencia | Swift Open License v1.0 + Qwen Community License (gated: true) |
| Formato de pesos | safetensors (7 shards de modelo + 16 shards de tablas n-gram) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (mezcla de expertos) de la familia denominada qwen4_exp, con un componente de visión que procesa imágenes y las integra en la entrada de texto. La cuantización EXL3 reduce el cuerpo del modelo a 3,05 bits por peso, manteniendo los embeddings en int8_w32, las hyperconnections en bf16 a partir de la capa 20 (incluido el mixer) y un piso de 5 bits para attention y shared experts. Las tablas de búsqueda n-gram (PLE) usan el perfil ngram4 y se distribuyen en 16 shards separados. La calibración de la cuantización se realizó con un corpus de 250 líneas por 2048 columnas con semilla 0.

El modelo deriva de un finetune sobre ukisai/Swift1.5-Qwen3.8-Flash-Next, al que se le aplicó la modificación "heretic v2" (abliterated), que elimina los mecanismos de rechazo. La model card menciona una métrica de divergencia KL entre los logits del primer token del modelo cuantizado y el upstream: media de 0,0269 y mediana de 0,0042, lo que indica una degradación mínima por la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables (low, medium, xhigh).
- Procesamiento de imágenes (image-text-to-text): entrada de imágenes combinada con texto.
- Razonamiento eficiente: el modelo ajusta el número de tokens de pensamiento según el nivel de esfuerzo solicitado.
- Soporte multilingüe limitado a inglés y chino, con plantilla específica para chino tradicional.
- Conversación multi-turno.
- Comportamiento sin rechazos (uncensored/abliterated): no se niega a responder ante prompts dañinos según las pruebas del autor.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando sus respuestas con las de la versión base para analizar qué cambia al eliminar la abliteración.
- Evaluación de cuantización EXL3: sirve como caso de estudio para medir el impacto de la cuantización a 3,05 bpw sobre un MoE multimodal, usando la métrica KL reportada (media 0,0269) como referencia.
- Inferencia en hardware AMD con ROCm: el modelo está etiquetado para ROCm y el motor shelf, lo que lo hace adecuado para despliegues en GPUs AMD donde otras herramientas de cuantización no están disponibles.
- Análisis de imágenes en entornos de investigación: la preservación de los 987 tensores de visión a precisión original permite tareas de descripción de imágenes y razonamiento visual en contextos controlados.
- Generación de contenido sin restricciones para pruebas internas: en entornos de desarrollo aislados, el modelo puede generar texto sobre temas que otros modelos rechazarían, útil para pruebas de robustez de filtros.
- Razonamiento con presupuesto de cómputo ajustable: los niveles de esfuerzo (low, medium, xhigh) permiten equilibrar latencia y precisión; por ejemplo, medium usa una media de 2.770 tokens de pensamiento frente a 8.817 en xhigh.

## Benchmarks y rendimiento

La model card reporta resultados en GPQA-Diamond con thinking activado, agrupando 5 semillas por nivel de esfuerzo (990 ejecuciones por nivel):

| Nivel de esfuerzo | Puntuación | Tokens de pensamiento medios |
|---|---|---|
| xhigh | 87,07 % | 8.817 |
| medium | 81,31 % | 2.770 |
| low | 83,43 % | 3.041 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 78,7 GB en disco; la inferencia requiere cargar los 7 shards del modelo (unos 74 GiB según la model card) más las tablas n-gram. No se dispone de una cifra exacta de VRAM para inferencia.
- GPU recomendadas: no disponible. El modelo está etiquetado para ROCm (GPUs AMD) y para el motor shelf; no se especifican modelos concretos.
- No se confirma que quepa en GPU de consumo; el tamaño de 74 GiB sugiere que requiere GPUs de datacenter o configuraciones multi-GPU.
- Opciones de despliegue: motor shelf (https://github.com/kusuriya-labs/shelf), mediante `tools/quantize/shelf_quantize.py convert`. La librería declarada es transformers, pero el formato EXL3 es específico de shelf.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-heretic-exl3-305bpw | no disponible (MoE) | no disponible | GPQA-Diamond 81,31–87,07 % | Swift Open License 1.0 + Qwen Community License | Hugging Face (gated) |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Swift Open License 1.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos alternativos concretos de la misma categoría.

## Limitaciones y advertencias

- El modelo es "abliterated" (heretic v2): no rechaza prompts dañinos, lo que lo hace inadecuado para despliegues de cara al público sin filtros adicionales.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- Licencia restrictiva: Swift Open License v1.0 más Qwen Community License, con acceso condicionado (gated: true); es necesario revisar ambas licencias antes de cualquier uso comercial.
- La cuantización a 3,05 bpw introduce una divergencia respecto al upstream (KL media 0,0269), que puede degradar tareas sensibles a la precisión.
- El formato EXL3 es específico del motor shelf; no es directamente compatible con vLLM, llama.cpp u Ollama.
- No se dispone de información sobre longitud de contexto, número de parámetros ni composición del entrenamiento.
- La model card está redactada mayoritariamente en japonés; parte de la documentación técnica puede no estar disponible en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/kusurichan/Swift-1.5-heretic-exl3-305bpw
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor shelf: https://github.com/kusuriya-labs/shelf

# mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF es una cuantización estática en formato GGUF del modelo OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic, publicada por el usuario mradermacher. Se trata de una variante derivada de la familia Qwen4, con arquitectura Mixture of Experts (MoE) y un total de 56.376.690.560 parámetros reales según los safetensors del modelo base, aunque el nombre comercial indica 35B-A3B, es decir, aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. El modelo está especializado en japones e ingles y ha sido sometido a un proceso de "abliteration" (eliminación de direcciones de rechazo) para producir una variante sin censura ("uncensored/heretic").

La relevancia de esta ficha radica en que combina tres características poco habituales: un modelo MoE de gran tamano con contexto presumiblemente largo, un enfoque multilingue centrado en japones, y una modificación deliberada para reducir los mecanismos de rechazo. Esto lo hace interesante para investigadores que estudian alineamiento, seguridad y comportamiento de modelos abliterados, así como para desarrolladores que necesitan un modelo local con capacidades multilingues en japones.

El repositorio contiene únicamente cuantizaciones GGUF (desde Q2_K hasta Q8_0, además de ficheros mmproj multimodales), con un tamano total de 335 GB. La licencia declarada es Apache 2.0. No se han publicado resultados de benchmarks ni detalles sobre el entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags del repositorio |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); nombre comercial 35B |
| Parametros activos | Aproximadamente 3B (indicado por el sufijo A3B); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q5_K_S, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture of Experts, tal como indican los tags del repositorio (`moe`) y el propio nombre del modelo (A3B sugiere unos 3.000 millones de parámetros activos por token sobre un total nominal de 35.000 millones). El dato real de parámetros totales (56.376.690.560) procede de los safetensors del modelo base y difiere del valor nominal, lo que sugiere que el nombre comercial no refleja el conteo exacto o que el modelo base incorpora componentes adicionales (por ejemplo, torre multimodal, dado que el repositorio incluye ficheros mmproj).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base ha sido sometido a un proceso de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones), lo que constituye la innovación técnica principal de esta variante. La cuantización la realiza mradermacher mediante cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en japones e ingles.
- Razonamiento y respuesta multi-turno (tag `conversational`).
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagen en el modelo base.
- Comportamiento "uncensored/heretic": reducción deliberada de rechazos ante peticiones que un modelo alineado estándar rechazaría.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazos y a la calidad general, comparando con el modelo base alineado.
- Procesamiento de texto en japones: generación y resumen de contenido en japones con un modelo MoE de gran capacidad, adecuado para tareas de traducción o redacción asistida.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) y Q3_K_M (29,6 GB) permiten ejecutar el modelo en estaciones con 32-48 GB de VRAM o RAM unificada.
- Experimentación multimodal: el fichero mmproj permite probar entrada de imagen junto con texto en entornos llama.cpp.
- Generación de contenido creativo sin restricciones: útil para escritura de ficción o guiones donde los filtros de seguridad estándar resultan limitantes.
- Evaluación comparativa de cuantizaciones: el conjunto de cuantizaciones (Q2 a Q8) permite medir la degradación de calidad frente al tamano, útil para estudiar el impacto de la cuantización en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q4_K_S ~35,3 GB; Q5_K_S ~40,8 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Anadir ~0,7-1,0 GB si se usa el mmproj multimodal.
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0; RTX 4090 (24 GB) no es suficiente para ninguna cuantizacion completa, salvo offloading parcial a RAM.
- Cabe en consumer GPU: no de forma completa; requiere GPU de 48 GB (RTX 6000 Ada, A6000) o configuraciones multi-GPU, o bien offloading CPU/RAM con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI/vLLM (no confirmado para GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF (este) | ~56B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, japones/ingles, abliterated |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30B totales / ~3B activos | no disponible | no disponible | GGUF, variante abliterated de Qwen3 |
| mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF | ~35B nominales / ~3B activos | no disponible | no disponible | GGUF, variante heretic/uncensored alternativa |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que puede producir contenido danino, ofensivo o ilegal; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, agravado por la ausencia de benchmarks publicados que validen su calidad.
- Solo soporta japones e ingles; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su proceso de abliteration pueden estar sujetos a condiciones adicionales no reflejadas en el repositorio.
- El conteo real de parametros (56,4B) difiere del nominal (35B), lo que puede afectar a las estimaciones de VRAM y throughput.
- No hay cuantizaciones imatrix/ponderadas disponibles, lo que puede reducir la calidad en cuantizaciones bajas (Q2_K, Q3_K).
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Variante heretic/uncensored alternativa: https://abliteration.org/models/mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

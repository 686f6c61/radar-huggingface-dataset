# mradermacher/Inkling-2-Mini-NSFW-uncensored-safetensors-i1-GGUF

## Resumen

Inkling-2-Mini-NSFW-uncensored-safetensors-i1-GGUF es una cuantizacion GGUF del modelo base jikadafu/Inkling-2-Mini-NSFW-uncensored-safetensors, publicada por mradermacher. Se trata de una variante "abliterated" y "uncensored" del modelo Inkling-2-Mini, es decir, con las capas de rechazo afinadas para eliminar o reducir significativamente la censura y las restricciones de contenido, orientada a generacion de contenido para adultos y conversacion sin filtros. El modelo tiene 26.070.385.152 parametros (aproximadamente 26 mil millones) y se distribuye en formato GGUF con cuantizaciones de 1 a 6 bits, ademas de un archivo imatrix para generar cuantizaciones propias.

La model card indica que es un modelo de vision (dispone de archivos mmproj en el repositorio estatico) y que soporta los idiomas japones e ingles. La licencia declarada es Apache 2.0, aunque el contenido generado y el uso previsto estan explicitamente marcados como "not-for-all-audiences". El repositorio acumula 8.331 descargas y un tamano total de 311,6 GB, lo que refleja la gran cantidad de variantes de cuantizacion incluidas.

Es relevante para desarrolladores e investigadores que necesiten un modelo de ~26B con capacidades multimodales y sin las restricciones de alineamiento habituales, desplegable en hardware de consumo mediante llama.cpp u Ollama gracias a las cuantizaciones de baja precision. No obstante, la ausencia de benchmarks publicados y la naturaleza del ajuste exigen una evaluacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun tags de transformers) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ4_NL (small), i1-IQ3_XXS, entre otras |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los tags indican que se trata de un modelo de tipo transformer (library_name: transformers), con 26.070.385.152 parametros totales confirmados mediante safetensors. El modelo base es jikadafu/Inkling-2-Mini-NSFW-uncensored-safetensors, y esta version es una cuantizacion GGUF realizada por mradermacher con cuantizaciones ponderadas/imatrix (version de cuantizacion 2, tensor quantised 1, convert_type hf).

El modelo base incorpora las etiquetas "abliterated" y "uncensored", lo que indica que se ha aplicado una tecnica de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) sobre un modelo original Inkling-2-Mini. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal. El tag "nvfp4" sugiere la existencia de pesos en formato NVFP4 en el ecosistema del modelo base, pero no se confirma su uso en esta cuantizacion GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en japones e ingles.
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision y que los archivos mmproj estan en el repositorio estatico.
- Generacion de contenido para adultos sin las restricciones de alineamiento habituales (variante uncensored/abliterated).
- Conversacion general y respuesta a instrucciones (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Generacion de ficcion para adultos: el modelo, al estar abliterated, permite narrativa explicita sin rechazos, adecuado para plataformas de contenido literario para adultos con las debidas advertencias legales y de edad.
- Roleplay conversacional en japones e ingles: su naturaleza conversacional y su ventana multilingue (ja/en) lo hacen util para personajes interactivos en entornos controlados.
- Investigacion sobre alineamiento y seguridad: permite estudiar el comportamiento de modelos abliterated frente a modelos alineados, comparando tasas de rechazo y calidad de respuesta.
- Procesamiento de imagenes con descripcion en japones: gracias a su naturaleza de modelo de vision, puede emplearse para tareas de captioning o VQA en japones mediante los archivos mmproj.
- Despliegue local en hardware de consumo: las cuantizaciones de 4 bits (i1-Q4_K_M, ~17,6 GB) permiten ejecutar el modelo en GPUs consumer de 24 GB como la RTX 4090 mediante llama.cpp u Ollama.
- Prototipado de chatbots sin filtros en entornos de investigacion cerrados: util para evaluar la calidad base del modelo antes de aplicar capas de moderacion propias.
- Generacion de datos sinteticos para fine-tuning: puede emplearse para producir datasets de dialogo en japones/ingles en dominios donde los modelos censurados se niegan a generar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos en disco, aproximados): i1-IQ1_S ~8,7 GB; i1-IQ2_M ~10,8 GB; i1-IQ3_S ~12,7 GB; i1-IQ4_XS ~14,5 GB; i1-Q4_K_M ~17,6 GB; i1-Q5_K_M y superiores no detallados en el fragmento disponible.
- Para cuantizaciones de 4 bits (~17,6 GB) se recomienda una GPU con 24 GB de VRAM (RTX 3090, RTX 4090, A10G) o repartir capas entre GPU y CPU.
- Las cuantizaciones de 1-2 bits (~9-11 GB) caben en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) con posible offload parcial.
- Las cuantizaciones de 3 bits (~12-14 GB) caben en GPUs de 16 GB (RTX 4060 Ti 16GB, RTX 4080).
- Para despliegue en servidor con precision completa (safetensors, ~52 GB en FP16) se requiere una A100 80GB o H100 80GB, o bien multiples GPUs.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base safetensors puede servirse con vLLM o TGI si se dispone de hardware adecuado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. Se indica "no disponible" para una comparativa rigurosa. Como referencia estructural, el modelo pertenece a la categoria de LLMs de ~26B parametros con capacidades multimodales y variantes abliterated, pero sin benchmarks publicados no es posible establecer una comparacion cuantitativa fiable con alternativas como Llama 3.x, Qwen 2.5 o Mistral en sus versiones equivalentes.

## Limitaciones y advertencias

- Modelo explicitamente marcado como "not-for-all-audiences": puede generar contenido sexual, violento u ofensivo. No apto para menores ni para entornos sin moderacion.
- La abliteration puede degradar capacidades generales (razonamiento, codigo, matematicas) respecto al modelo original alineado; no hay benchmarks que lo confirmen o desmientan.
- Riesgo elevado de alucinacion: no se documentan fases de RLHF/DPO que mitiguen este comportamiento en la variante abliterated.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Aunque la licencia es Apache 2.0, el uso comercial de contenido generado puede estar sujeto a legislacion local sobre material para adultos y a las politicas de las plataformas de despliegue.
- Las cuantizaciones de 1-2 bits (etiquetadas como "for the desperate", "very low quality", "lower quality") degradan notablemente la calidad; se recomienda i1-Q4_K_M o superior para uso real.
- El modelo base es de terceros (jikadafu); la trazabilidad del entrenamiento y la procedencia de los datos no estan documentadas en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines automatizados que dependan de function calling sin validacion previa.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Inkling-2-Mini-NSFW-uncensored-safetensors-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Inkling-2-Mini-NSFW-uncensored-safetensors-GGUF
- Modelo base: https://huggingface.co/jikadafu/Inkling-2-Mini-NSFW-uncensored-safetensors
- Pagina de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-NSFW-uncensored-safetensors-i1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

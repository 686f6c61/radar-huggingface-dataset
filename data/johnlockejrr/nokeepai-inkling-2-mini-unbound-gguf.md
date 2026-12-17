# johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-GGUF

## Resumen

nokeepai-Inkling-2-Mini-Unbound-GGUF es una cuantización en formato GGUF del modelo multimodal nokeepai/Inkling-2-Mini-Unbound, publicada por el usuario johnlockejrr. El paquete está diseñado específicamente para ejecutarse en GPUs AMD Strix Halo (gfx1151) mediante el runtime Loom, con un layout de cuantización compatible con UD-Q4_K_XL. El modelo base es un transformer de mezcla de expertos (MoE) con capacidad de visión (pipeline image-text-to-text) y una variante "Unbound" sin censura.

El repositorio contiene dos ficheros: un checkpoint de texto MoE cuantizado de aproximadamente 16,4 GiB y un proyector de visión compartido (`mmproj-F16.gguf`) de unos 610 MiB. El modelo declara 26.070.390.272 parámetros totales según los metadatos del Hub y está orientado a inferencia local con un presupuesto de VRAM ajustado. Su relevancia actual radica en que demuestra un pipeline de cuantización NVFP4 + Q8_0 para arquitecturas MoE con visión en hardware AMD integrado de gama alta.

La licencia es Apache 2.0, lo que permite uso comercial. El modelo solo declara soporte para inglés y su autor lo etiqueta como "uncensored", lo que implica ausencia de filtros de seguridad en la generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`inkling2_loop`) con módulo de visión |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL compatible (Q8_0, NVFP4, F32, BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-Unbound-UD-Q4_K_XL.gguf` + `mmproj-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como `inkling2_loop`, con capas de atención, embeddings, routers y controladores de bucle. La cuantización aplicada por el publicador distribuye los tipos de tensor del siguiente modo: atención, embeddings y salida seleccionados en `Q8_0`; expertos MoE de las capas 0 a 19 en `NVFP4` con escalas `F32`; expertos de las capas 20 a 23 en `Q8_0`; y normas, routers, controladores de bucle y queries en `F32` o `BF16`. Los tensores de visión y MTP del repositorio original no están integrados en el GGUF de texto, sino que se sirven aparte mediante `mmproj-F16.gguf`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del entrenamiento original. La variante "Unbound" indica que el modelo base ha sido ajustado para eliminar restricciones de contenido.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes (image-text-to-text) mediante el proyector de visión F16.
- Razonamiento multi-paso y modo conversacional multi-turno.
- Soporte de tool calling y function calling según las etiquetas del Hub (`endpoints_compatible`, `conversational`).
- Capacidad de agente y razonamiento iterativo (etiquetas `inkling2_loop`, `loom`).
- Generación sin filtros de seguridad (etiqueta `uncensored`).
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede gestionar diálogos multi-turno en un equipo con GPU AMD Strix Halo, aprovechando el formato GGUF y el runtime Loom para minimizar la VRAM ocupada.
- Análisis de imágenes con descripción textual: gracias al proyector `mmproj-F16.gguf`, se pueden procesar capturas, diagramas o fotos y generar descripciones o respuestas en inglés.
- Automatización de agentes con tool calling: las etiquetas `endpoints_compatible` y `conversational` indican que puede integrarse en endpoints compatibles con OpenAI para orquestar llamadas a funciones.
- Prototipado de pipelines multimodales en investigación: al ser un MoE cuantizado a Q4 con licencia Apache 2.0, es adecuado para experimentar con arquitecturas MoE y visión sin coste de licencia.
- Generación de contenido sin restricciones editoriales: la variante Unbound permite casos de uso creativos o de investigación donde los filtros de seguridad estándar resultan limitantes.
- Despliegue en hardware de consumo AMD: el layout UD-Q4_K_XL está optimizado para Strix Halo (gfx1151), por lo que sirve como banco de pruebas para inferencia local en APUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,4 GiB para el checkpoint de texto cuantizado más unos 610 MiB para el proyector de visión, lo que suma en torno a 17 GiB en el peor caso.
- GPU recomendadas: AMD Strix Halo (gfx1151) es el objetivo explícito del paquete. No se mencionan GPUs NVIDIA como destino principal.
- Cabe en GPU de consumo: sí, en APUs AMD Strix Halo con memoria unificada; no está confirmado para GPUs de consumo NVIDIA con menos de 24 GB.
- Opciones de despliegue: runtime Loom (`loom-fetch`, `loom-serve`) con `--device=amdgpu://` y `--pool_backing=fixed`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nokeepai-Inkling-2-Mini-Unbound-GGUF | 26,07 B totales | no disponible | Apache 2.0 | GGUF (Q4_K_XL / NVFP4) | Cuantización para AMD Strix Halo con visión |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | Apache 2.0 | safetensors (base) | Modelo base sin cuantizar |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo upstream original |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en inglés, puede presentar sesgos culturales anglosajones.
- Riesgo de alucinación: no cuantificado; el modo "uncensored" puede incrementar la probabilidad de respuestas no verificadas o inapropiadas en dominios sensibles.
- Limitaciones de contexto o idioma: solo se declara inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo upstream y el modelo base deben verificarse por separado.
- Caveats para producción: el paquete está optimizado exclusivamente para AMD Strix Halo con el runtime Loom; no hay soporte documentado para CUDA, vLLM ni llama.cpp estándar. La ausencia de benchmarks y de parámetros activos publicados dificulta la planificación de capacidad. El etiquetado "uncensored" implica que el modelo puede generar contenido no apto para todos los públicos sin filtros.

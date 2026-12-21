# meepen/Marrow-1.5-30B-MXFP4-Quark

## Resumen

Marrow-1.5-30B-MXFP4-Quark es una cuantizacion MXFP4 del modelo multimodal meepen/Marrow-1.5-30B, realizada por el usuario meepen con AMD Quark 0.12 para su despliegue en AMD ROCm (RDNA4 y MI350) y vLLM. El modelo original es un transformer de arquitectura Muse-Glimmer orientado a generacion de texto, roleplay, escritura creativa y tareas image-text-to-text, con 19.409.880.064 parametros de pesos completos segun los metadatos del Hub.

La cuantizacion afecta a 156 modulos: los 52 bloques MLP del modelo de lenguaje (gate_proj, up_proj y down_proj) pasan a MXFP4 con cuantizacion dinamica de entradas (W4A4), mientras que las proyecciones de atencion, la torre de vision, lm_head, normas y embeddings se mantienen en BF16. El formato es fp4 e2m1 con group size 32, escalas compartidas e8m0 y pack_method reorder. Segun la model card, cada tensor cuantizado fue verificado por similitud coseno superior a 0.99 frente a los pesos BF16 originales.

Su relevancia radica en que ofrece una ruta de despliegue de un modelo de 30B en hardware AMD RDNA4 con vLLM, reduciendo el peso del repositorio a 29.1 GB y manteniendo en BF16 las partes sensibles a la calidad de prosa y al seguimiento de instrucciones. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Muse-Glimmer (image-text-to-text) |
| Parametros totales | 19.409.880.064 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (fp4 e2m1, group size 32, escalas e8m0, pack_method reorder) en 156 modulos MLP; BF16 en atencion, vision tower, lm_head, normas y embeddings |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Muse-Glimmer, con torre de vision (vision_tower, vision_adapter y vision_projection) y un modelo de lenguaje con bloques MLP de tipo gate_proj, up_proj y down_proj. En esta version cuantizada, los 52 bloques MLP del modelo de lenguaje se cuantizan a MXFP4 con cuantizacion dinamica de activaciones (W4A4), mientras que todas las proyecciones de atencion y sus gates (self_attn.*), la parte de vision, lm_head, normas y embeddings permanecen en BF16. La cuantizacion se genero con AMD Quark 0.12 y se verifico con similitud coseno superior a 0.99 por tensor frente a los pesos BF16 de origen.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras tecnicas de alineacion. La model card menciona un modo de razonamiento nativo de Muse-Glimmer ("thinking") que se recomienda mantener activado, y un parser de razonamiento y de tool calling denominado muse_glimmer en vLLM, pero no se detalla el metodo de entrenamiento asociado.

## Capacidades

- Generacion de texto y conversacion multi-turno, con enfasis declarado en roleplay, escritura creativa y prosa.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision y proyeccion multimodal.
- Razonamiento con modo "thinking" nativo de Muse-Glimmer, recomendado activado.
- Soporte de tool calling y function calling en vLLM mediante el parser muse_glimmer y la opcion enable-auto-tool-choice.
- Capacidades multilingues en ingles, frances, italiano, japones, coreano y ruso.
- Compatible con endpoints (tag endpoints_compatible) y con despliegue en vLLM sobre ROCm.
- No se documentan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Roleplay y escritura creativa interactiva: el modelo mantiene en BF16 atencion, normas y embeddings, lo que segun la model card preserva matices de prosa y seguimiento de instrucciones; se usaria con temperature 0.8, top_p 0.95, min_p 0.05 y repetition_penalty 1.0 (o 1.05-1.08 en sesiones muy largas).
- Asistente conversacional multimodal: al aceptar image-text-to-text, puede responder preguntas sobre imagenes adjuntas en un chat, integrado en vLLM con el parser muse_glimmer.
- Agentes con tool calling: la opcion enable-auto-tool-choice y el parser muse_glimmer permiten integrar el modelo en flujos de agente que invocan funciones externas, con razonamiento multi-paso mediante el modo thinking.
- Despliegue en infraestructura AMD ROCm: verificado en 2x AMD Radeon AI PRO R9700 (RDNA4) con tensor-parallel 2 y kv-cache en fp8, adecuado para equipos con GPUs AMD en lugar de NVIDIA.
- Generacion de codigo y chat general: la model card incluye una configuracion de muestreo especifica para chat general, codigo y tool calling (temperature 0.8, top_p 0.95, min_p 0.05).
- Servicio multilingue en seis idiomas: atencion a usuarios en ingles, frances, italiano, japones, coreano y ruso desde un unico checkpoint cuantizado.
- Prototipado con transformers: al estar en formato safetensors y libreria transformers, puede cargarse en pipelines de experimentacion antes de pasar a vLLM en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (meepen/Marrow-1.5-30B) para benchmarks y metodologia completos, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 29.1 GB; con kv-cache en fp8 y overhead de ejecucion, se recomienda al menos 2 GPUs con 32 GB o mas para tensor-parallel 2, coherente con la verificacion en 2x AMD Radeon AI PRO R9700.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4) y AMD MI350, segun la model card; no se documenta soporte verificado en NVIDIA.
- Cabe en consumer GPU: no se indica compatibilidad con GPUs de consumo; el despliegue verificado requiere dos GPUs RDNA4 de gama profesional.
- Opciones de despliegue: vLLM sobre ROCm con --tensor-parallel-size 2, --kv-cache-dtype fp8, --reasoning-parser muse_glimmer, --enable-auto-tool-choice y --tool-call-parser muse_glimmer; tambien carga via transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meepen/Marrow-1.5-30B-MXFP4-Quark | 19.409.880.064 | No disponible | MXFP4 (MLP) + BF16 | apache-2.0 | Hugging Face, vLLM ROCm |
| meepen/Marrow-1.5-30B (base) | No disponible en la informacion | No disponible | BF16 | apache-2.0 | Hugging Face |
| Otras alternativas de 30B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es frente a su modelo base meepen/Marrow-1.5-30B, del que esta version es una cuantizacion MXFP4. No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks en la informacion disponible; el rendimiento real frente al modelo base BF16 no esta cuantificado mas alla de la similitud coseno superior a 0.99 por tensor.
- La cuantizacion W4A4 en los MLP puede degradar tareas sensibles a precision numerica; la model card solo afirma preservar prosa, seguimiento de instrucciones y estabilidad en contexto largo, sin datos cuantitativos.
- La longitud de contexto no esta documentada en la informacion disponible.
- El despliegue verificado se limita a AMD ROCm (RDNA4) con vLLM; el soporte en otras plataformas no esta confirmado.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y las obligaciones de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La model card recomienda mantener el modo thinking activado; desactivarlo puede cambiar el comportamiento esperado.

## Enlaces

- Hugging Face: https://huggingface.co/meepen/Marrow-1.5-30B-MXFP4-Quark
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.

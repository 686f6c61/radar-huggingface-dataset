# mradermacher/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF

## Resumen

RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF es la cuantizacion en formato GGUF realizada por mradermacher del modelo RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0, un modelo de arquitectura Mixture-of-Experts (MoE) de la familia Qwen 4 orientado a generacion creativa, roleplay y conversacion multimodal. El modelo base ha sido afinado con DPO (Direct Preference Optimization) y esta etiquetado por su autor como no apto para todas las audiencias (NSFW), con soporte para chino, ingles y japones.

El modelo combina un diseno MoE con capacidades multimodales, lo que permite procesar tanto texto como imagenes dentro de un flujo conversacional. Su nombre indica 35B parametros totales con aproximadamente 3B activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, un dato que conviene verificar antes de planificar el despliegue.

La relevancia de esta ficha radica en que mradermacher publica un catalogo extenso de cuantizaciones con imatrix (desde IQ1_S de 20,1 GB hasta Q6_K), lo que facilita ejecutar el modelo en hardware de consumo mediante llama.cpp, con la advertencia de que los niveles mas bajos degradan notablemente la calidad. La licencia Apache 2.0 y el volumen de descargas (11.587) reflejan un interes creciente en modelos MoE abiertos para escritura creativa local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, entre otras; mas imatrix (0,5 GB) |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura MoE de la familia Qwen 4, con atencion transformer y soporte multimodal (vision). La denominacion 35B-A3B indica un modelo con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un denso de igual tamano total. Los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, una discrepancia con el nombre que el autor no aclara en la documentacion disponible y que debe tenerse en cuenta al estimar requisitos de memoria.

El proceso de entrenamiento incluye una fase de DPO (Direct Preference Optimization), segun la etiqueta `dpo` de la model card, orientada a alinear las respuestas con preferencias de estilo conversacional y creativo. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF. El modelo base procede de RINMASHIRO y se distribuye con etiquetas de roleplay, SillyTavern y creative-writing, lo que sugiere un ajuste fino especifico para personajes y narrativa interactiva.

## Capacidades

- Generacion de texto conversacional y creativo orientado a roleplay y ficcion.
- Procesamiento multimodal (vision) mediante el proyecto mmproj, disponible en el repositorio estatico del autor.
- Afinado con DPO para alinear el estilo de respuesta con preferencias de usuario.
- Soporte multilingue en chino, ingles y japones.
- Capacidad de mantener conversaciones multi-turno dentro de los limites de contexto del modelo.
- Compatibilidad con el ecosistema SillyTavern para roleplay con personajes.
- Etiquetado como NSFW, con contenido no apto para todas las audiencias.

## Casos de uso

- Roleplay conversacional local: desplegado con llama.cpp y SillyTavern, el modelo gestiona personajes con estilo definido gracias a su ajuste DPO orientado a creative-writing.
- Escritura creativa asistida: generacion de narrativa en chino, ingles o japones con coherencia estilistica en sesiones largas.
- Asistentes conversacionales multilingues: atencion a usuarios en zh, en o ja manteniendo el registro y las preferencias de idioma.
- Analisis de imagenes en contexto conversacional: con los archivos mmproj, el modelo puede describir o comentar imagenes dentro de una conversacion.
- Prototipado de chatbots de personaje: integracion en pipelines Python con transformers o en frontends compatibles con endpoints GGUF.
- Investigacion sobre alineacion con DPO: el modelo sirve como caso de estudio para evaluar el efecto del DPO en modelos MoE abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 20-22 GB para IQ1_S/IQ2_XXS (calidad muy degradada) hasta 41,6 GB para Q5_K_M y mas de 45 GB para Q6_K; la cuantizacion recomendada Q4_K_M ocupa 36,7 GB.
- Con GPU de 24 GB solo caben las cuantizaciones IQ1/IQ2/IQ3 bajas, con perdida notable de calidad; se recomienda usar offload parcial a CPU o sistemas con 48 GB o mas.
- GPUs recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB o dos RTX 4090 por cuantizacion; en consumer, una RTX 4090 de 24 GB solo permite cuantizaciones IQ2/IQ3.
- No cabe en consumer GPU de 24 GB con calidad razonable para esta arquitectura MoE de gran tamano total.
- Opciones de despliegue: llama.cpp, Ollama (con GGUF personalizado), LM Studio; el modelo base es compatible con transformers y vLLM si se dispone de los pesos originales.
- Latencia y throughput: no disponibles en la documentacion; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF | 56,4B (metadatos) / 35B-A3B (nombre) | no disponible | Apache 2.0 | HF, GGUF (mradermacher) | Multimodal, DPO, roleplay, NSFW, zh/en/ja |
| Mixtral 8x7B | 46,7B (~12,9B activos) | 32.768 tokens | Apache 2.0 | HF, amplia comunidad | MoE denso en atencion, sin vision |
| Qwen MoE previos (familia Qwen) | variable | variable | Apache 2.0 | HF | Base arquitectonica de la familia |
| Modelos densos de ~30B afinados para roleplay | ~30B | variable | variable | HF | Sin arquitectura MoE; mayor coste por token |

La comparativa detallada requiere datos de benchmarks y contexto que no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta etiquetado como not-for-all-audiences, por lo que no es adecuado para entornos profesionales o usuarios menores de edad.
- Calidad degradada en cuantizaciones bajas: IQ1/IQ2 pueden producir respuestas incoherentes; el autor recomienda IQ3 o superiores.
- Discrepancia de parametros: el nombre indica 35B-A3B pero el Hub reporta 56,4B; verificar antes de dimensionar hardware.
- No hay datos publicados de benchmarks, contexto o composicion del dataset; la evaluacion de calidad requiere pruebas propias.
- Idiomas limitados a zh, en y ja; no hay soporte documentado para castellano.
- Riesgo de alucinacion comun en modelos de roleplay creative-writing, especialmente en tareas factuales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento de politicas de contenido.
- Riesgo de sesgos de genero, cultura y contenido adulto heredados del dataset de afinado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF
- Modelo base: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

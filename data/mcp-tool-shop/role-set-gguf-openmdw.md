# mcp-tool-shop/role-set-gguf-openmdw

## Resumen

role-set-gguf-openmdw es una conversión a formato GGUF con cuantización Q8_0 del modelo multimodal NVIDIA Nemotron-3.5-Super-VL-120B-A12B, publicado por el estudio mcp-tool-shop. Se trata de una build de solo texto: el proyector de visión (mmproj) se ha omitido deliberadamente, de modo que el fichero resultante contiene únicamente el backbone lingüístico NemotronHForCausalLM. El objetivo es ofrecer los pesos del modelo de 120B en un formato consumible por llama.cpp, sin dependencia de CUDA ni de stacks propietarios, y bajo la licencia OpenMDW-1.1.

El modelo base es un transformer híbrido con arquitectura de mezcla de expertos (el sufijo A12B indica 12 mil millones de parámetros activos por token sobre un total de 123.611.033.088 parámetros reales, según los safetensors del repositorio). Esa relación de activación lo sitúa en la categoría de modelos de gran capacidad con coste de inferencia contenido, aunque la conversión Q8_0 conserva el peso completo en disco y en memoria.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de despliegue local para un modelo de frontera de NVIDIA; por otro, ilustra las obligaciones prácticas de la licencia OpenMDW-1.1, que permite uso comercial y redistribución sin restricciones sobre las salidas, pero exige conservar el texto de la licencia y los avisos de origen. El repositorio acumula 219 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), clase NemotronHForCausalLM |
| Parametros totales | 123.611.033.088 |
| Parametros activos | 12B (según nomenclatura A12B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única build publicada) |
| Idiomas soportados | en (inglés) |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (fichero de 131.601.242.400 bytes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de mezcla de expertos con 123.611 millones de parámetros totales y 12 mil millones activos por token, lo que reduce el coste computacional por paso de decodificación frente a un denso del mismo tamaño. La conversión se realizó con llama.cpp en el commit 620d2225cc436ab0b001e3200e590e3b286ef9ab: primero convert_hf_to_gguf.py con --outtype bf16 y después llama-quantize con Q8_0. El resultado es una única build verificada contra el SHA-256 6fa3c010ebd015d298d910a2ab6ad4d953155b1cc418b0f54581075aafbeeb02 y cargada en modo smoke test bajo llama.cpp.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineación, ya que la model card del repositorio cuantizado no los detalla y remite al modelo base de NVIDIA. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal en esta build. La omisión del proyector multimodal implica que las capacidades de visión del modelo original no están presentes en este GGUF.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de diálogo multi-turno (tag conversational en el repositorio).
- Razonamiento y generación de código heredados del modelo base, aunque no se han publicado evaluaciones específicas para esta cuantización.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su exposición mediante servidores HTTP de inferencia.
- Ejecución en llama.cpp, con las optimizaciones de CPU y GPU que ofrece ese runtime.
- Capacidades multilingües limitadas al inglés según el campo language de la model card.
- Sin soporte de visión ni vídeo: el proyector mmproj se ha excluido explícitamente.
- No se documenta soporte de tool calling ni de agentes multi-paso en esta build.

## Casos de uso

- Despliegue local de un modelo de 120B en hardware con ~132 GB de VRAM o RAM unificada: útil para equipos que quieren experimentar con un modelo de frontera sin depender de APIs externas, usando llama.cpp como runtime.
- Generación de texto en inglés para prototipos de asistentes conversacionales: el formato GGUF y la etiqueta conversational permiten montar un servidor de chat con llama-server en pocos pasos.
- Evaluación comparativa de cuantizaciones: sirve como referencia Q8_0 frente a futuras builds de menor precisión del mismo modelo base, midiendo degradación de perplejidad y calidad.
- Investigación sobre arquitecturas MoE en producción: al ser un modelo con 12B activos sobre 123B totales, permite estudiar el equilibrio entre calidad y throughput en un runtime ampliamente auditado como llama.cpp.
- Procesamiento por lotes de documentos en inglés: tareas de resumen, clasificación o extracción sobre corpus textuales, aprovechando la ventana de contexto del modelo base (no documentada en esta build).
- Base para fine-tuning o destilación posterior: al estar bajo OpenMDW-1.1 con permisos de modificación, se puede adaptar y redistribuir conservando los avisos de licencia.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: un endpoint compatible con la API de llama.cpp permite automatizar evaluaciones de calidad sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se midió ninguna delta formal de perplejidad ni de precisión downstream frente a los pesos BF16 originales; solo se realizó una carga de verificación (smoke-loaded) bajo llama.cpp.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 132 GB para los pesos Q8_0, más espacio adicional para la caché KV (no cuantificada en esta build).
- GPU recomendadas: H100 80 GB (no cabe en una sola unidad; requiere configuración multi-GPU o offload a RAM), A100 80 GB (misma limitación), configuraciones de 2× A100/H100 o estaciones con memoria unificada de 128 GB o más.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual sin offload masivo a RAM del sistema, lo que degradaría severamente el throughput.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), y potencialmente Ollama si se importa el GGUF manualmente. vLLM y TGI no soportan GGUF de forma nativa para este caso sin conversión adicional.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta build.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| role-set-gguf-openmdw (esta ficha) | 123,6B | 12B | no disponible | OpenMDW-1.1 | GGUF Q8_0 |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 123,6B | 12B | no disponible | OpenMDW-1.1 | safetensors BF16 |
| Modelos MoE de tamaño comparable (p. ej. familia Mixtral o Qwen MoE) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; la única referencia fiable es el propio modelo base en BF16, del que esta build difiere por la cuantización y por la omisión del proyector multimodal.

## Limitaciones y advertencias

- Solo texto: la ausencia del proyector mmproj elimina por completo las capacidades de visión del modelo original, pese a que el nombre del modelo base incluya "VL".
- Idioma: únicamente inglés según la model card; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; no se han publicado evaluaciones de factualidad para esta cuantización.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base de NVIDIA, no auditados aquí.
- Licencia: OpenMDW-1.1 permite uso comercial y no impone restricciones sobre las salidas, pero exige conservar el texto de la licencia y los avisos de origen en cualquier redistribución; la concesión de patentes se extingue si se interpone una demanda por infracción contra los materiales del modelo.
- Huella de memoria: ~132 GB solo para pesos, lo que excluye su uso en hardware de consumo y obliga a planificar caché KV y offload con cuidado.
- Reproducibilidad: una única ejecución de conversión con un commit concreto de llama.cpp; no se garantiza reproducibilidad bit a bit con versiones posteriores.
- Sin benchmarks: no hay datos de calidad que permitan estimar la degradación frente a BF16, lo que desaconseja su uso en producción sin una evaluación propia previa.
- Madurez del repositorio: 219 descargas y 0 likes; no hay evidencia de uso comunitario extenso ni de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mcp-tool-shop/role-set-gguf-openmdw
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Revisión exacta del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16/tree/1f8953f7f0935358e3605150d22bc15df062061c
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor en Hugging Face: https://huggingface.co/mcp-tool-shop
- Código del autor en GitHub: https://github.com/mcp-tool-shop-org
- Tienda del autor: https://mcptoolshop.com

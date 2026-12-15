# mradermacher/Qwen2.5-Coder-14B-Instruct-heretic-GGUF

## Resumen

Qwen2.5-Coder-14B-Instruct-heretic-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo richardyoung/Qwen2.5-Coder-14B-Instruct-heretic, una variante "abliterated" (sin mecanismos de rechazo) del Qwen2.5-Coder-14B-Instruct de Alibaba. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de quants en el ecosistema GGUF, y esta pensado para ejecutar el modelo en llama.cpp, Ollama y otros motores compatibles con GGUF.

El modelo subyacente tiene 14.770.033.664 parametros (~14,8 mil millones) y deriva de la familia Qwen2.5-Coder, especializada en generacion y razonamiento sobre codigo. La modificacion "heretic" elimina las capas de rechazo del modelo original, lo que lo hace adecuado para investigacion en seguridad de IA y red-teaming, pero tambien incrementa el riesgo de generar contenido no filtrado.

La relevancia actual radica en que ofrece un modelo de codigo de ~14B en cuantizaciones que van desde 5,9 GB (Q2_K) hasta 15,8 GB (Q8_0), permitiendo su despliegue en GPUs de consumo (RTX 3090/4090) con cuantizaciones Q4/Q5. La licencia es Apache 2.0, heredada del modelo base original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), no disponible el detalle exacto de capas/cabezas en la informacion |
| Parametros totales | 14.770.033.664 (~14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | en (ingles, segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo base en safetensors/transformers |
| Tamano del repo | 102,0 GB (todas las cuantizaciones) |
| Modelo base | richardyoung/Qwen2.5-Coder-14B-Instruct-heretic |
| Biblioteca | transformers, gguf |
| Descargas / likes | 742 descargas, 1 like |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de la familia Qwen2.5-Coder de Alibaba, entrenado originalmente sobre grandes volumenes de codigo y datos de instruccion. Sobre ese modelo, el autor richardyoung aplico una tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir la variante heretic, que elimina los mecanismos de refusal del modelo instruct original.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO en el modelo base. La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1) con conversion desde formato Hugging Face a GGUF. El autor indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (i1-GGUF).

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (heredado de Qwen2.5-Coder).
- Razonamiento sobre codigo: explicacion, depuracion, refactorizacion y generacion de tests.
- Conversacion multi-turno en formato chat (tags: chat, conversational).
- Capacidades de instruccion (modelo Instruct).
- Al no tener mecanismos de rechazo (abliterated), responde a solicitudes que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun los metadatos del Hub.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion en seguridad de IA: el modelo esta explicitamente liberado para estudios de alineacion y seguridad, permitiendo analizar como se comporta un modelo sin mecanismos de rechazo en escenarios controlados de evaluacion.
- Red-teaming y evaluacion de robustez: util para probar defensas de sistemas frente a prompts maliciosos, generando respuestas que un modelo alineado bloquearia, y asi medir la eficacia de filtros externos.
- Generacion de codigo en entornos de desarrollo local: con cuantizaciones Q4_K_M (9,1 GB) o Q5_K_M (10,6 GB) puede ejecutarse en una RTX 4090 o RTX 3090 para autocompletado y asistencia de codigo sin depender de APIs externas.
- Docencia y cursos de programacion: el modelo puede explicar conceptos de codigo y resolver ejercicios, desplegado via Ollama o llama.cpp en equipos de laboratorio.
- Experimentacion personal con modelos abliterated: para desarrolladores que quieren comparar el comportamiento de un modelo con y sin mecanismos de rechazo en tareas de codigo.
- Integracion en pipelines de CI/CD para revision de codigo: el modelo puede analizar diffs y sugerir correcciones, ejecutandose en infraestructura propia con llama.cpp o vLLM (si se usa la version safetensors del base).
- Analisis de codigo legacy: con contexto suficiente (no disponible el valor exacto), puede resumir y documentar modulos extensos en cuantizaciones Q6_K o Q8_0 para mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion, mas overhead de contexto):
  - Q2_K (5,9 GB): ~7-8 GB VRAM.
  - Q3_K_M (7,4 GB): ~9 GB VRAM.
  - IQ4_XS (8,3 GB): ~10 GB VRAM.
  - Q4_K_S (8,7 GB) / Q4_K_M (9,1 GB): ~10-11 GB VRAM.
  - Q5_K_M (10,6 GB): ~12 GB VRAM.
  - Q6_K (12,2 GB): ~14 GB VRAM.
  - Q8_0 (15,8 GB): ~17-18 GB VRAM.
- GPU recomendadas: RTX 3090 (24 GB), RTX 4090 (24 GB), A100 (40/80 GB), H100; para cuantizaciones bajas (Q3/Q4) tambien RTX 4070 Ti (16 GB) o RTX 4080 (16 GB).
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q3_K_L o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; la version base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct-heretic-GGUF (este) | ~14,8B | no disponible | Apache 2.0 | GGUF en HF | Variante abliterated, solo ingles |
| Qwen2.5-Coder-14B-Instruct (original) | ~14,8B | no disponible en esta ficha | Apache 2.0 | HF (safetensors, GGUF de terceros) | Modelo alineado con rechazos |
| Qwen2.5-Coder-7B-Instruct | ~7,6B | no disponible en esta ficha | Apache 2.0 | HF | Menor tamano, menor calidad de codigo |
| DeepSeek-Coder-V2-Lite-Instruct | ~16B (MoE, 2,4B activos) | no disponible en esta ficha | Licencia propia DeepSeek | HF | MoE, mas rapido en inferencia |

Nota: los datos de contexto y benchmarks de los modelos comparados no estan en la informacion proporcionada; se indican como no disponibles.

## Limitaciones y advertencias

- Modelo abliterated: al eliminar los mecanismos de rechazo, puede generar contenido inapropiado, inseguro o ilegal; no debe desplegarse en produccion orientada al publico sin filtros externos.
- Acceso restringido en el modelo base: richardyoung exige solicitud con campos de uso (affiliation, intended use, compromiso de uso legal) para acceder al modelo heretic original; las cuantizaciones GGUF de mradermacher estan publicadas, pero el uso debe respetar las condiciones del autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen2.5-Coder, hereda los sesgos del modelo original.
- Riesgo de alucinacion: presente como en cualquier LLM; en tareas de codigo puede generar APIs o funciones inexistentes.
- Limitacion de idioma: los metadatos indican solo ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base heretic tiene un gate de acceso con compromiso de uso legal; verificar compatibilidad antes de uso comercial.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; para codigo se recomienda Q4_K_M o superior.
- El repo ocupa 102 GB en total; descargar solo el archivo GGUF necesario.
- No hay datos publicados de benchmarks especificos para esta variante abliterated.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Qwen2.5-Coder-14B-Instruct-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Qwen2.5-Coder-14B-Instruct-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen2.5-Coder-14B-Instruct-heretic-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil de richardyoung en HF: https://huggingface.co/richardyoung
- Licencia Qwen2.5-Coder-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

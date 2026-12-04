# avar6/Hy4-flash-base-exl3-6bpw

## Resumen

Hy4-flash-base-exl3-6bpw es una cuantizacion de 6 bits (formato EXL3) del modelo Hy4-flash-base desarrollado por Tencent Hunyuan, un modelo multimodal de tipo Mixture-of-Experts (MoE) que acepta texto e imagenes como entrada y genera texto. El modelo original cuenta con 220.000 millones de parametros totales (incluyendo 64.000 millones de parametros Engram) y activa aproximadamente 12.000 millones por token, lo que lo situa en la categoria de modelos eficientes en coste con capacidad de razonamiento a gran escala. Esta version concreta, publicada por el usuario avar6, conserva los pesos en safetensors cuantizados a 6 bits EXL3 y ocupa 183,7 GB en el repositorio.

La arquitectura combina un backbone de lenguaje de 42 capas (una densa y 41 MoE) con atencion hibrida que intercala atencion dispersa (IndexPool) y ventana deslizante (SWA) en proporcion 1:3, ademas de un encoder visual adaptado de SigLIP2-So400m-Patch16-Res512 y un drafter especulativo DFly2 de 0,85B parametros. La ventana de contexto alcanza 1.048.576 tokens, lo que lo hace adecuado para tareas de contexto largo y procesamiento de documentos extensos.

Su relevancia actual radica en la combinacion de un coste de inferencia reducido (12B parametros activos) con capacidades multimodales y de contexto muy largo, en un formato cuantizado a 6 bits que reduce los requisitos de memoria frente a los pesos originales en BF16. La licencia Tencent Hy impone condiciones especificas para uso comercial que deben revisarse antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida (dispersa + ventana deslizante) y MLA |
| Parametros totales | 59.424.513.101 (pesos cuantizados a 6 bits en este repo); 220B en el modelo original (155,5B backbone + 63,5B Engram + 0,43B ViT + 0,85B DFly2) |
| Parametros activos | Texto 11,3B + Vision 0,43B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 6 bits EXL3 (esta version); el modelo original admite otras cuantizaciones (GGUF disponible en repositorio aparte) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license |
| Formato de pesos | safetensors (cuantizacion EXL3 de 6 bits) |

## Arquitectura y entrenamiento

El backbone de lenguaje consta de 42 capas: una capa densa con FFN de tamaño intermedio 13.824 y 41 capas MoE. Cada capa MoE dispone de 512 expertos enrutados y un experto compartido; por token se activan 16 expertos enrutados, que operan en un espacio latente de dimension 1.536 (LatentMoE). Las conexiones residuales usan iHC (identity Hyper-Connections) con 4 flujos residuales. La atencion emplea Multi-head Latent Attention (MLA) con q_lora_rank 1.024 y kv_lora_rank 512, y un esquema hibrido: 12 capas de atencion dispersa (seleccion de hasta 2.048 tokens por seleccion a nivel de grupo) y 30 capas de ventana deslizante de 512 tokens, intercaladas segun el patron 2 sparse → 10 × (3 SWA → sparse). El posicionamiento multimodal usa MRoPE intercalado.

Una innovacion destacable es el modulo Engram: representaciones aprendidas de bigramas y trigramas recuperadas mediante busquedas hash multi-cabeza (8 cabezas por orden, vocabulario hash de 10,3M por cabeza, dimension 768), con tablas de embedding que suman 63,4B parametros. El encoder visual (27 capas, hidden 1.152, parches 16×16, fusion 2×2) se conecta al backbone mediante un proyector MLP. El drafter DFly2 de 5 capas reutiliza la cache KV y los indices dispersos del modelo objetivo para decodificacion especulativa de bajo coste en contexto largo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general con backbone MoE de gran escala.
- Procesamiento de imagenes: entrada image-text-to-text mediante encoder SigLIP2 adaptado y proyector MLP.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa integrada (DFly2) para acelerar la inferencia en contextos largos.
- Soporte de tool calling y function calling: la model card menciona API compatible con OpenAI, aunque no detalla el esquema de herramientas.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades de agente y razonamiento multi-paso: la model card referencia validacion interna de codigo y agentes, sin detallar el modo thinking.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes, contratos o bases de codigo completas en una sola pasada y responder preguntas sobre ellos sin fragmentacion.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con historial largo gracias a la ventana de 1M tokens y a la decodificacion especulativa que mantiene baja la latencia en contextos extensos.
- Generacion de codigo en produccion: su soporte de tool calling y su validacion interna en tareas de codigo y agentes (medida en BPB) lo hacen apto para integrarse en pipelines de CI/CD y asistentes de programacion.
- Procesamiento de imagenes con texto: al ser image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados y combinarla con razonamiento textual.
- RAG sobre corpus masivos: la ventana de 1M tokens permite inyectar grandes volumentes de contexto recuperado sin truncar, reduciendo la perdida de informacion en sistemas de recuperacion aumentada.
- Despliegue en infraestructura con memoria limitada: la cuantizacion a 6 bits EXL3 reduce el peso del modelo frente a BF16, lo que facilita servirlo en GPUs de gama alta con menos memoria por instancia.
- Agentes autonomos multi-paso: la combinacion de contexto largo, tool calling y decodificacion especulativa permite mantener estado y trazas de herramientas a lo largo de tareas prolongadas.

## Benchmarks y rendimiento

La model card incluye resultados de bits-per-byte (BPB) en validacion interna de codigo y agentes (menor es mejor), pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 183,7 GB en cuantizacion de 6 bits; la inferencia requiere al menos esa cantidad de memoria distribuida, por lo que no cabe en una sola GPU de consumo.
- GPU recomendadas: multiples A100 80GB o H100 80GB para servir el modelo cuantizado; se necesita agregacion de memoria entre varias GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de una sola unidad.
- Opciones de despliegue: transformers, vLLM, SGLang, y API compatible con OpenAI; existe un repositorio GGUF separado para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; la decodificacion especulativa DFly2 esta disenada para reducir el coste en contexto largo, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Hy4-flash-base-exl3-6bpw | 220B (original) / 59,4B en este repo cuantizado | 11,3B texto + 0,43B vision | 1M | tencent-hy-license | safetensors 6-bit EXL3 |
| Hy4 (modelo previo de Tencent) | no disponible | no disponible | no disponible | tencent-hy-license | no disponible |
| Alternativas MoE de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia tencent-hy-license: impone condiciones especificas para uso comercial que deben revisarse antes de desplegar en produccion; no es una licencia open source permisiva.
- La cuantizacion a 6 bits EXL3 puede introducir degradacion de calidad respecto a los pesos originales en BF16, especialmente en tareas sensibles a la precision numerica.
- Riesgo de alucinacion inherente a los modelos generativos de gran escala; no se documentan medidas de mitigacion especificas.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento uniforme fuera de los idiomas principales de entrenamiento.
- El contexto de 1M tokens requiere gestion cuidadosa de memoria KV y puede degradar la calidad en el extremo de la ventana si no se usa la decodificacion especulativa adecuada.
- Este repositorio concreto (avar6) es una cuantizacion de terceros, no la publicacion oficial de Tencent; la integridad y fidelidad de los pesos debe verificarse contra el modelo original.
- No se publican datos de sesgos, evaluaciones de seguridad ni resultados de benchmarks estandar en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/avar6/Hy4-flash-base-exl3-6bpw
- Modelo original: https://huggingface.co/tencent/Hy4-flash-base
- Licencia: https://huggingface.co/tencent/Hy4-flash-base/blob/main/LICENSE
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4-flash
- GGUF: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4-flash
- README en chino: https://huggingface.co/tencent/Hy4-flash-base/blob/main/README_CN.md

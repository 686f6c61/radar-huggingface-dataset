# eyes-ml/Muse-Glimmer-1.5-30B-NVFP4-assistant

## Resumen
`Muse-Glimmer-1.5-30B-NVFP4-assistant` es el drafter DFlash-2 en NVFP4 publicado por eyes-ml para decodificacion especulativa junto al modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, un modelo causal denso de aproximadamente 29,6B parametros desarrollado por Meta Superintelligence Labs (release de diciembre de 2026). No es un modelo generativo autonomo, sino un componente auxiliar que predice tokens candidatos para acelerar la inferencia del modelo principal.

El modelo base combina un transformer causal denso de 52 capas con atencion hibrida local/global (ventana deslizante de 2048), GQA 32/2, contexto de 1M+ tokens y un encoder de percepcion ViT-G/14 de ~1,8B parametros que habilita entrada de imagen y video. El drafter DFlash-2 tiene ~2,8B parametros, 5 capas y cuantizacion QAT W4A16 NVFP4, disenado para reducir latencia en despliegues locales sobre GPU NVIDIA Blackwell.

Su relevancia radica en que combina cuantizacion NVFP4 nativa, decodificacion especulativa y un runtime propio (`muse-inference` basado en PyTorch, ExecuTorch y Helion), orientado a ejecucion local de agentes y codigo con requisitos de memoria contenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (5 capas) para decodificacion especulativa sobre transformer causal denso con perception encoder |
| Parametros totales | ~2,8B (drafter); modelo base ~29,6B (incluye encoder visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens (modelo base) |
| Tipos de cuantizacion | NVFP4 (1x16 bloques, escalas FP8 por bloque y escala tensor FP32); W4A16 en atencion, MLP y proyeccion de features del drafter |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,9 GB) |

## Arquitectura y entrenamiento
El drafter DFlash-2 es una red de 5 capas con cuantizacion W4A16 NVFP4 aplicada a atencion, MLP y proyeccion de features, sin cuantizacion de activaciones ni de KV cache. Se entrena mediante QAT (quantization-aware training) y se empareja con el modelo base `Muse-Glimmer-1.5-30B-NVFP4`, que emplea un esquema NVFP4 con bloques 1x16, escalas FP8 por bloque y escala tensor FP32 en pesos del LLM (linears, embeddings y lm_head), activaciones NVFP4 solo en capas FFN (las proyecciones de atencion y lm_head permanecen en BF16) y KV cache global en NVFP4 sin escala global (13 capas globales / 39 locales SWA-2048, estas ultimas en BF16).

El modelo base fue entrenado con datos multimodales de fuentes publicas, datos de terceros y productos de Meta, con knowledge cutoff 2026-02-28. La cuantizacion se obtuvo mediante quantization-aware distillation (QAD) desde el modelo BF16, con una perdida media de precision reportada del 1,3% para NVFP4 frente al 2,0% de INT4. El tokenizer usa 200.000 tokens BPE mas 2.048 tokens especiales (vocabulario de 202.048).

## Capacidades
- Decodificacion especulativa: genera borradores de tokens que el modelo base verifica, acelerando la inferencia en hardware compatible.
- El modelo base (al que acompana este drafter) soporta generacion de texto, razonamiento, codigo y tareas agenticas multi-paso.
- Soporte multimodal en el modelo base: entrada de texto, imagen y video (hasta 4.096 tokens visuales por imagen), salida en texto.
- Tool calling y function calling en el modelo base, con secuencias de llamadas a herramientas mas concisas segun la model card.
- Contexto extendido de 1M+ tokens para flujos de codigo y agentes de larga duracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo thinking documentado en la informacion disponible.

## Casos de uso
- Aceleracion de inferencia local de agentes: el drafter se usa junto al modelo base para reducir la latencia de generacion en flujos agenticos multi-paso sobre GPU Blackwell, donde la decodificacion especulativa compensa el coste de los tokens de razonamiento.
- Asistentes de codigo en estacion de trabajo: con contexto de 1M+ tokens y decodificacion especulativa, permite mantener conversaciones largas sobre repositorios completos en equipos locales con memoria limitada.
- Pipelines de CI/CD con tool calling: el modelo base puede invocar herramientas para ejecutar tareas de revision o generacion de codigo, y el drafter acelera los ciclos de iteracion.
- Analisis de imagenes y video en local: el encoder ViT-G/14 del modelo base procesa hasta 4.096 tokens visuales por imagen, util para inspeccion de capturas, diagramas o fotogramas en entornos sin conexion a la nube.
- Despliegue en servidor HTTP local: el runtime `muse-inference` expone un servidor local al que apuntar aplicaciones existentes, con soporte de tool calling y multimodalidad.
- Evaluacion comparativa de esquemas de cuantizacion: el par NVFP4/INT4 publicado permite medir el impacto de cada esquema en calidad y latencia antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida media de precision por cuantizacion frente al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el repo del drafter ocupa 1,9 GB en safetensors, y el modelo base completo (~29,6B) en NVFP4 requiere aproximadamente 15-16 GB solo para pesos, mas KV cache y activaciones.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo (Tensor Cores NVFP4); el esquema INT4 alternativo cubre Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPU AMD/Intel y CPU.
- Cabe en GPU de consumo: si, en Blackwell de gama alta (p. ej. RTX 50xx con suficiente VRAM) con NVFP4; en generaciones anteriores mediante W4A16 con activaciones BF16/FP16.
- Opciones de despliegue: `muse-inference` (PyTorch, ExecuTorch, Helion), con servidor HTTP local; GGUF (`Q4_1`/`Q8_0`) para el encoder de percepcion en el esquema INT4; soporte nativo en motores upstream pendiente segun la guia de inicio.
- Latencia y throughput: no disponibles; la model card indica aceleracion mediante decodificacion especulativa y fusion de kernels, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-assistant (este) | ~2,8B (drafter) | 1M+ (base) | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4 (base) | ~29,6B | 1M+ | NVFP4 / INT4 | Apache 2.0 | Hugging Face |
| DFlash-2 drafter INT4 | ~2,8B (drafter) | 1M+ (base) | INT4 W4A16 | Apache 2.0 | Coleccion Muse Glimmer 1.5 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- El drafter no es autonomo: requiere el modelo base `Muse-Glimmer-1.5-30B-NVFP4` para funcionar; usarlo aislado no produce generacion valida.
- El soporte nativo en motores upstream (vLLM, TGI, etc.) aun no esta disponible; la model card remite a una guia temporal de inicio.
- La cuantizacion NVFP4 introduce una perdida media de precision del 1,3% frente a BF16; el esquema INT4 pierde un 2,0%.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; el modelo base se entrena con datos de productos de Meta y terceros, lo que puede introducir sesgos no cuantificados.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de Meta Superintelligence Labs y conviene revisar sus terminos adicionales si los hubiera.
- El rendimiento de la decodificacion especulativa depende del hardware: sin Tensor Cores NVFP4 o INT8 nativos se sirve en W4A16 con activaciones BF16/FP16, con menor ganancia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.

## Enlaces
- Hugging Face: https://huggingface.co/eyes-ml/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper perception encoder: https://arxiv.org/abs/2504.13181
- Paper KV cache NVFP4: https://arxiv.org/abs/2609.19969
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Blog QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

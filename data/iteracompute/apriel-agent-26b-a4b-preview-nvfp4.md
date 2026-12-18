# IteraCompute/Apriel-Agent-26B-A4B-Preview-NVFP4

## Resumen

Apriel-Agent-26B-A4B-Preview-NVFP4 es una cuantizacion en NVFP4 (W4A16) del modelo ServiceNow-AI/Apriel-Agent-26B-A4B-Preview, un modelo de lenguaje multimodal de tipo MoE disperso disenado para cargas de trabajo agenticas empresariales. La build ha sido producida por IteraCompute y reduce el checkpoint en BF16 de 48,07 GiB a 16,78 GiB (-65,1%), permitiendo su despliegue en una unica GPU de 24-32 GB como la RTX 5090, RTX 4090 o L4.

El modelo base emplea una arquitectura Gemma4ForConditionalGeneration con 30 capas, 128 expertos y un total de 26B parametros (4B activos), acompanado de una torre de vision SigLIP que lo habilita para tareas image-text-to-text. La cuantizacion preserva en BF16 nativo todos los modulos sensibles: las 30 capas de self-attention, los routers MoE, la torre de vision completa, los embeddings y las layer norms, lo que mantiene la fidelidad del enrutamiento y la estabilidad en contexto largo.

Su relevancia actual radica en que demuestra que un modelo MoE multimodal de 26B con capacidades de tool-use y razonamiento multi-paso puede servirse en hardware de consumo o de gama media con una perdida de fidelidad de pesos medida (SQNR medio de 20,461 dB), todo bajo licencia MIT y con un formato compatible con vLLM y compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Gemma4ForConditionalGeneration) con torre de vision SigLIP |
| Parametros totales | 26B (segun nombre del modelo) |
| Parametros activos | 4B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (group_size=16) con escalas FP8-E4M3 y weight_global_scale FP32; W4A16; modulos sensibles en BF16 nativo |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 4 shards, 1.313 tensores |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 30 capas con 128 expertos, 26B parametros totales y 4B activos, acoplado a una torre de vision SigLIP (campos `model.vision_tower.*` y `embed_vision`). La arquitectura sigue el patron Gemma4ForConditionalGeneration, orientada a tareas agenticas empresariales con soporte multimodal y tool-use.

La build NVFP4 cuantiza 7.770 proyecciones elegibles (12,24 GiB) con NVFP4 E2M1 y group_size=16, mientras que 4,53 GiB permanecen en BF16/FP32 nativo. Se preservan intactos en BF16 las 30 capas de self-attention, los routers MoE, la torre de vision completa, `embed_vision`, `layer_scalar`, los `embed_tokens` con 262K entradas y todas las layer norms. La cuantizacion se genero mediante un proceso reproducible de streaming desde el commit fijado `744fa2d243bc242d217e595352ecb8040f4f8838`, con validacion estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 26B totales con 4B activos por token.
- Procesamiento multimodal image-text-to-text mediante la torre de vision SigLIP.
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso en agentes empresariales.
- Capacidades multilingues con soporte principal de ingles y chino.
- Enrutamiento MoE con routers preservados en BF16 para logits de enrutamiento exactos.
- Atencion en contexto largo (estabilidad preservada al mantener self-attention en BF16), si bien la longitud exacta de contexto no esta disponible.

## Casos de uso

- Atencion al cliente automatizada con agentes multimodales: el modelo puede gestionar conversaciones multi-turno e interpretar capturas o documentos enviados por el usuario gracias a la torre de vision SigLIP y al soporte de tool calling, desplegado en una unica GPU de 24-32 GB.
- Automatizacion de back-office empresarial: extraccion de datos de facturas, formularios e interfaces mediante image-text-to-text, con enrutamiento MoE que reduce el coste computacional por token a 4B parametros activos.
- Agentes de navegacion y operacion de interfaces: el modelo puede interpretar capturas de pantalla y emitir acciones mediante function calling, aprovechando la preservacion en BF16 de la torre de vision para mantener precision en grounding de UI.
- Asistentes de codigo integrados en pipelines de CI/CD: con soporte de tool-use, el modelo puede invocar herramientas de compilacion, tests o analisis estatico dentro de un flujo agentico multi-paso.
- Procesamiento documental multilingue (ingles y chino): clasificacion, resumen y extraccion sobre documentos escaneados o mixtos texto-imagen.
- Despliegue en edge o estaciones de trabajo: al caber en una RTX 4090 o RTX 5090 con 16,78 GiB de pesos, es viable para prototipos y produccion de baja concurrencia sin infraestructura de centro de datos.
- Evaluacion de modelos agenticos en investigacion: la build cuantizada permite reproducir experimentos de agentes multimodales en hardware asequible con fidelidad de pesos medida (SQNR 20,461 dB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 20,461 dB |
| Min Linear SQNR | 20,01 dB |
| RMSE | ~9,48% |
| Tamano safetensors | 16,78 GiB (18,01 GB) |
| Reduccion vs BF16 | -65,1% (desde 48,07 GiB) |
| Proyecciones cuantizadas | 7.770 |

## Requisitos de hardware

- VRAM estimada para inferencia: 16,78 GiB solo de pesos; con overhead de KV cache y activaciones, se recomienda una GPU de 24-32 GB.
- GPU recomendadas: 1x RTX 5090, 1x RTX 4090 o 1x L4 (24-32 GB). El modelo base en BF16 requeria 1x 80 GB A100/H100 o 2x 32 GB.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090 con 24 GB o mas.
- Opciones de despliegue: vLLM (libreria declarada), compatible con compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: NVFP4 esta orientado a NVIDIA Blackwell (RTX 5090, PRO 6000, B200); para mayor versatilidad entre GPUs (Hopper/Ampere Marlin, AMD ROCm) el autor recomienda la build gemela MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apriel-Agent-26B-A4B-Preview (BF16) | 26B totales / 4B activos | no disponible | 48,07 GiB | MIT | Hugging Face |
| Apriel-Agent-26B-A4B-Preview-NVFP4 (este) | 26B totales / 4B activos | no disponible | 16,78 GiB | MIT | Hugging Face |
| Apriel-Agent-26B-A4B-Preview-MXFP4 | 26B totales / 4B activos | no disponible | 16,10 GiB | MIT | Hugging Face |

La build NVFP4 ofrece la mayor fidelidad de pesos (SQNR 20,461 dB frente a 18,961 dB de la MXFP4) a cambio de un tamano ligeramente mayor (16,78 GiB frente a 16,10 GiB) y una dependencia mas fuerte de hardware NVIDIA Blackwell. No se dispone de datos de benchmarks para comparar el rendimiento de tarea con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de alucinacion del modelo base ni de la build cuantizada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: el soporte declarado se centra en ingles y chino, con etiqueta generica multilingue; no hay detalle sobre calidad en otros idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero se recomienda verificar los terminos del modelo base ServiceNow-AI/Apriel-Agent-26B-A4B-Preview.
- La cuantizacion introduce una perdida de fidelidad de pesos (RMSE ~9,48%); los modulos sensibles se preservan en BF16, pero el impacto en tareas agenticas concretas no esta medido.
- Compatibilidad de hardware: NVFP4 requiere soporte de NVIDIA Blackwell para rendimiento optimo; en otras arquitecturas puede no ejecutarse o hacerlo con menor eficiencia.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en contextos muy largos sin datos del modelo base.
- El modelo es una build Preview del modelo base, por lo que su estabilidad en produccion no esta garantizada.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre procesos de alineacion (RLHF/DPO).

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/Apriel-Agent-26B-A4B-Preview-NVFP4
- Modelo base: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Build gemela MXFP4: https://huggingface.co/IteraCompute/Apriel-Agent-26B-A4B-Preview-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/

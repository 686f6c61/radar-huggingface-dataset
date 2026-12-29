# nchapman/Qwen4-35B-A3B-Unbound-W4A16-HGPTQ

## Resumen

Qwen4-35B-A3B-Unbound-W4A16-HGPTQ es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B-Unbound, publicado por nchapman a partir del checkpoint BF16 de nokeepai, que a su vez deriva de Qwen/Qwen4-35B-A3B de Alibaba Cloud. El modelo base emplea una arquitectura MoE de tipo Qwen4 con 35.000 millones de parametros totales y 300 millones activos por token, y admite entrada de imagen y texto con salida de texto.

La relevancia de esta version radica en que reduce el checkpoint BF16 a 32,5 GB (30,24 GiB) mediante GPTQ W4A16 con compensacion de rotacion, manteniendo una fidelidad cercana al original: en el split principal la perplejidad empeora solo un 0,602% respecto al BF16, con un KL medio de 0,221. Incluye ademas vision y el cabezal de prediccion especulativa Native MTP, lo que permite desplegarlo en GPUs de 48 GB o menos con vLLM y decodificacion especulativa nativa.

El caso de uso principal es el despliegue en produccion de un modelo multimodal MoE grande con requisitos de memoria reducidos, siempre que se revise la licencia derivada con requisito de atribucion adicional de nokeep.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 300 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4 g64 Cholesky GPTQ, W8 g64 en cabeza de salida, Custom-LUT4 g32 en embeddings n-gram |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-nokeep-attribution (requisito de atribucion adicional para servicios alojados, APIs y productos) |
| Formato de pesos | safetensors con formato compressed-tensors |

Detalle adicional de la cuantizacion: 130 proyecciones de atencion, 120 proyecciones de expertos compartidos y 30.720 proyecciones de expertos enrutados cuantizadas en W4 g64 con Cholesky GPTQ y transformadas online H64; la cabeza de salida no atada permanece en W8 g64 sin rotar; 128 shards de embedding n-gram en Custom-LUT4 g32 con compensacion posterior en key/value. Tamano del repo: 32,5 GB.

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35.000 millones de parametros totales y 300 millones activos, con capacidad multimodal (imagen y texto como entrada) y un cabezal Native MTP (multi-token prediction) para decodificacion especulativa. Esta version no entrena el modelo: cuantiza directamente el checkpoint BF16 fijado en el commit 0da84d87f50cf834a8bcec7496d6b5f0ebed5306 del modelo Qwen4-35B-A3B-Unbound de nokeepai.

El proceso de cuantizacion aplica GPTQ W4 por grupo de 64 canales con descomposicion de Cholesky y transformaciones de rotacion H64 sobre las proyecciones de atencion y de expertos, e incluye vision y MTP dentro del alcance cuantizado. La tabla de embeddings n-gram usa un formato propietario Custom-LUT4 que requiere el runtime Qwen4 y codigo remoto; un lector generico de compressed-tensors no puede cargarla. Se proporciona un recibo de cuantizacion (rot_receipt.json) y pruebas de fidelidad detalladas.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni sobre fases de RLHF o DPO, ya que esta ficha corresponde a un derivado cuantizado y la model card no las detalla.

## Capacidades

- Generacion de texto y procesamiento de imagen y texto con salida de texto (pipeline image-text-to-text).
- Razonamiento en modo thinking-on y thinking-off, con plantillas de chat que el tokenizador nativo renderiza de forma distinta en cada modo (comprobacion de plantilla, no de calidad).
- Soporte de tool calling y function calling declarado mediante los parser `qwen4` de vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Razonamiento multi-paso y uso como agente, compatible con `--reasoning-parser qwen4`.
- Decodificacion especulativa nativa con Native MTP: en configuracion sugerida, 3 tokens especulativos con `index_share_for_mtp_iteration`.
- Capacidad de vision, con fidelidad de top-1 end-to-end del 95,03% frente al BF16 en 96 imagenes y del 86,67% en el split guard de 48 imagenes.
- Soporte de cuantizacion de expertos enrutados y compartidos para inferencia en vLLM.

## Casos de uso

- Atencion al cliente multimodal en produccion: el modelo puede recibir imagenes (capturas de pantalla, tickets, productos) y texto en la misma conversacion, y con el requisito de memoria reducido a ~32,5 GB en pesos es viable en instancias con H200 NVL o GPUs de 48 GB mediante vLLM.
- Generacion de codigo asistida con tool calling: el parser `qwen4` de tool calling y el modo thinking permiten integrar el modelo en agentes que llaman a herramientas y ejecutan pasos intermedios en pipelines de CI/CD.
- Analisis de documentos con imagenes: la capacidad image-text-to-text permite extraer informacion de paginas escaneadas, formularios o pantallas, con la advertencia de que la concordancia de vision baja al 50% en el subconjunto ScreenSpot iOS.
- Despliegue con decodificacion especulativa: activar Native MTP con 3 tokens especulativos reduce el coste de generacion en runtimes Qwen4 compatibles, util para servicios con latencia interactiva.
- Evaluacion de agentes con razonamiento medio: el modo thinking permite separar comportamiento deliberativo del directo, lo que interesa en pruebas de robustez de agentes en produccion.
- Actor de un sistema de destilacion o draft: la fidelidad del MTP nativo (83,47% de acuerdo top-1 end-to-end y 0,22884 de KL medio end-to-end) lo hace util como base para experimentos de decodificacion especulativa con el asistente DFlash2 cuantizado de nchapman.
- Prototipado en entornos con presupuesto de memoria ajustado: al tratarse de un MoE 35B-A3B en W4, el coste por token activo es bajo (300M activos) y el checkpoint cabe en un GPU de 48 GB, lo que acelera pruebas de concepto sin hardware de 80 GB.

## Benchmarks y rendimiento

No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica pruebas de fidelidad frente al BF16, resumidas a continuacion.

| Split de texto | Tokens | PPL BF16 | PPL Q4 | Cambio | KL medio | KL ponderado |
|---|---:|---:|---:|---:|---:|---:|
| Principal | 844.884 | 11,3491 | 11,4174 | +0,602% | 0,221067 | 0,150985 |
| Guard | 20.390 | 50,0168 | 51,5474 | +3,060% | 0,176514 | 0,246861 |

| Componente | Tokens | Acuerdo top-1 aislado | Acuerdo top-1 end-to-end | KL medio end-to-end |
|---|---:|---:|---:|---:|
| Native MTP | 11.776 | 95,19% | 83,47% | 0,22884 |
| Vision, 96 imagenes | 302 | 96,69% | 95,03% | 0,14277 |
| Vision guard, 48 imagenes | 135 | 94,07% | 86,67% | 0,45582 |

Las metricas son comparaciones de tokens frente al derivado BF16, obtenidas en H200 NVL con scoring teacher-forced, no precisiones de tarea ni aceptacion real de decodificacion especulativa. Se menciona una concordancia del 50% en el subconjunto pequeno ScreenSpot iOS.

Con respecto al asistente DFlash2 cuantizado, se reporta un acuerdo del 90,63% en predicciones top-1 y del 65,18% en posiciones del selector greedy frente al asistente BF16 de RadixArk, sobre 32 muestras y 224 posiciones, con KL medio de logits de 0,052753.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 32,471 GB (30,24 GiB) en disco, por lo que se necesita una GPU con al menos 48 GB para comodidad con memoria KV y vision; en 40 GB puede resultar ajustado.
- GPU recomendadas: H200 NVL (usada en las pruebas de fidelidad), A100 80 GB, H100 80 GB; GPUs consumer de 24 GB (RTX 4090) no admiten el modelo completo.
- Compatibilidad con GPUs consumer: no cabe en GPUs consumer actuales de 24 GB ni en RTX 5090 de 32 GB por el margen necesario para KV cache y buffers.
- Opciones de despliegue: vLLM con runtime Qwen4 y codigo remoto (`--trust-remote-code --reasoning-parser qwen4 --enable-auto-tool-choice --tool-call-parser qwen4`), decodificacion especulativa con `--speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'`; llama.cpp, Ollama y TGI no estan soportados por el formato Custom-LUT4 y compressed-tensors de este checkpoint.
- Latencia y throughput: no disponible; la model card indica explicitamente que las pruebas no miden velocidad de servicio ni aceptacion en vivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-W4A16-HGPTQ (este) | 35B totales, 3B activos | no disponible | W4/W8 GPTQ + Custom-LUT4 | apache-2.0-with-nokeep-attribution | Hugging Face, vLLM con runtime Qwen4 |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B totales, 3B activos | no disponible | BF16 | apache-2.0-with-nokeep-attribution | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | BF16 y cuantizaciones oficiales | apache-2.0 (segun enlace al repo oficial) | Hugging Face |
| nchapman/Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ (asistente) | no disponible | no disponible | W4A16 HGPTQ | apache-2.0-with-nokeep-attribution | Hugging Face |

No se dispone de modelos comparables de otro fabricante con datos verificables en la informacion proporcionada; los unicos comparables son las variantes de la misma familia Qwen4.

## Limitaciones y advertencias

- La licencia es apache-2.0-with-nokeep-attribution, con requisito adicional de atribucion para servicios alojados, APIs y productos; debe revisarse el NOTICE antes de uso comercial.
- Requiere codigo remoto y un runtime Qwen4 especifico; un lector generico de compressed-tensors no puede cargar la tabla Custom-LUT4 de PLE, y hay que revisar el sidecar vllm_warp_quant.py antes de habilitar codigo remoto.
- El split guard muestra un aumento de perplejidad del 3,060%, muy superior al 0,602% del split principal; la degradacion en dominios fuera de distribucion puede ser significativa.
- La concordancia de vision cae hasta el 50% en el subconjunto pequeno ScreenSpot iOS; la calidad en tareas de interfaz grafica puede degradarse frente al BF16.
- Las metricas publicadas son comparaciones de tokens con scoring teacher-forced, no precisiones de tarea, tasas de rechazo ni aceptacion real de especulacion.
- El MTP incluido debe considerarse no validado en velocidad: la model card no reporta benchmark de servicio.
- No hay datos sobre contextos largos, idiomas soportados, sesgos ni tasas de alucinacion; no se puede asumir comportamiento multilingue ni de contexto extendido.
- La model card indica que la verificacion de plantillas thinking-on/off solo comprueba la renderizacion, no el comportamiento ni la calidad del modelo en cada modo.
- El asistente DFlash2 es opcional y no necesario para Native MTP; su fidelidad frente al BF16 tiene un KL medio de logits de 0,052753, lo que indica deriva de logits no despreciable.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/nchapman/Qwen4-35B-A3B-Unbound-W4A16-HGPTQ
- Modelo base (BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/0da84d87f50cf834a8bcec7496d6b5f0ebed5306
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia NOTICE: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/0da84d87f50cf834a8bcec7496d6b5f0ebed5306/NOTICE
- Asistente DFlash2 cuantizado: https://huggingface.co/nchapman/Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ/tree/326454a5816b305ff2adb889a919ddc3fac38ce5
- Asistente DFlash2 BF16: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Sitio del autor del modelo base: https://nokeep.ai
- Archivos de validacion incluidos en el repo: rot_receipt.json, fidelity.json, draft_fidelity.json, vllm_warp_quant.py

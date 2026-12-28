# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw es una cuantizacion GGUF v3 de muy bajo bitrate (VTQ 1.0, 2.2 bits por peso en las capas MoE) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario karwin7664 dentro del ecosistema Xceed (VoltaXceed / CUDAXceed) y esta disenado especificamente para GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V) y Turing (sm_75), aunque las bifurcaciones del ecosistema cubren tambien Ampere, Ada y Blackwell.

El modelo base sigue la arquitectura Mistral 5 (etiqueta `mistral5`) con 40 capas de tronco, de las cuales 28 son MoE, 4 son FFN densas y 8 son solo mixer; emplea 512 expertos enrutados con 10 activos, dimension latente D_lat = 768, `exp_ff` = 4096 y una ventana de contexto declarada de 1M tokens. La cuantizacion comprimida permite alojar en una unica Tesla V100 de 32 GiB tanto la parte densa como la MoE (27,43 GiB de huella), algo que con pesos BF16 seria inviable.

La relevancia actual de esta ficha radica en que demuestra una via practica para ejecutar modelos MoE de gran escala en hardware Volta sin Tensor Cores de ultima generacion, mediante cuantizacion en red de tipo lattice (VTQ 1.0) y decodificacion especulativa con un sidecar MTP nativo. El modelo incluye ademas un sidecar de vision Pixtral en BF16, lo que habilita tareas image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (`mistral5`): transformer hibrido MoE + SSM; 40 capas de tronco (28 MoE, 4 FFN densas, 8 solo mixer), 512 expertos enrutados con 10 activos, D_lat = 768, exp_ff = 4096 |
| Parametros totales | 1.669.615.616 (metadatos del Hub; el nombre comercial habla de "95B", dato no disponible para verificacion) |
| Parametros activos | No disponible de forma explicita; el nombre del modelo base indica el sufijo A7B (aproximadamente 7B activos) |
| Longitud de contexto | 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | VTQ 1.0 `VTQ_T2` (2,2 bpw en MoE; 2,47 bpw efectivo en el nucleo), `Q8_0` para 323 matrices densas (SQNR medio 45,27 dB, minimo 41,07 dB), BF16 para `ssm_alpha`, `ssm_beta` e indexer DSA, F32 para normas RMS, routers (`ffn_gate_inp`, `exp_probs_b.bias`), `ssm_conv1d`, `ssm_a`, `ssm_dt.bias` y `wide_res_*` |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), japones (ja) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `license: other`) |
| Formato de pesos | GGUF v3 (cuantizacion vectorial/lattice VTQ 1.0, calibracion libre); sidecar MTP en GGUF y sidecar de vision Pixtral en BF16 GGUF |

## Arquitectura y entrenamiento

La arquitectura es una variante Mistral 5 híbrida que combina bloques MoE con capas de mixer (SSM) y FFN densas. El tronco consta de 40 capas: 28 MoE con 512 expertos enrutados y 10 activos por token, 4 capas FFN densas y 8 capas solo mixer. El modelo incorpora mecanismos de atencion dispersa (DSA) con proyecciones `indexer`, parametros SSM (`ssm_alpha`, `ssm_beta`, `ssm_conv1d`, `ssm_a`, `ssm_dt.bias`) y matrices `wide_res_*`. La dimension latente del MoE es 768 y la dimension de expansion de expertos es 4096. La ventana de contexto declarada alcanza 1M tokens.

El entrenamiento del modelo base no esta documentado en la informacion proporcionada: no se dispone del numero de tokens, composicion del dataset ni detalles sobre RLHF, DPO u otras fases de alineamiento. El modelo base `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` indica, por su nombre y por la etiqueta `abliterated`, que se ha aplicado una tecnica de abliteracion para reducir el rechazo de peticiones; no se detalla el metodo ni el dataset empleado.

La innovacion tecnica principal reside en la cuantizacion VTQ 1.0: un esquema de cuantizacion vectorial/lattice en bloques canonicos de 128 elementos, sin calibracion, que convierte directamente las capas MoE de MXFP4 upstream a `VTQ_T2` en un layout 3D uniforme (768, 4096, 512), sin metadatos ragged, con un SQNR medido de 10,21 dB tanto en up como en down respecto a la fuente MXFP4. Se preservan en precision exacta (BF16 o F32) las proyecciones sensibles como routers, normas, parametros SSM e indexer DSA. Ademas se incluye un sidecar MTP nativo de 3 tokens para decodificacion especulativa (`0.88 GiB`) y un sidecar de vision Pixtral en BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens.
- Razonamiento multi-paso y soporte de agentes, gracias a la decodificacion especulativa MTP con un sidecar de 3 tokens.
- Capacidades de vision mediante el sidecar Pixtral (`image-text-to-text`), con entrada de imagenes y texto.
- Codigo y matematicas: el modelo base es un modelo de proposito general; no se publican benchmarks especificos en la informacion disponible.
- Multilingue: ingles, coreano, chino y japones.
- Modo sin censura (abliterated): el modelo rechaza menos peticiones que las versiones alineadas del modelo base.
- Compatibilidad con motores de inferencia del ecosistema Xceed (`CUDAXceed`, `VoltaXceed`, `TuringXceed`, `AmpereXceed`, `AdaXceed`, `BlackwellXceed`).
- Soporte opcional de decodificacion especulativa con el sidecar MTP incluido.
- No se documenta soporte explicito de tool calling / function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) sin truncar historiales extensos, y su cuantizacion VTQ permite desplegarlo en una sola Tesla V100 de 32 GiB.
- Analisis de documentos e imagenes: con el sidecar Pixtral en BF16, el modelo puede recibir imagenes y texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre capturas y documentos escaneados.
- Asistentes de investigacion en entornos con hardware legacy: al ejecutarse en GPUs Volta y Turing mediante VoltaXceed/TuringXceed, permite reutilizar infraestructura de centros de investigacion con V100 sin necesidad de migrar a Ampere o superiores.
- Generacion de codigo en pipelines de integracion: el modelo base de proposito general puede emplearse en tareas de generacion y revision de codigo, aunque no se documentan benchmarks especificos.
- Traduccion y procesamiento multilingue entre ingles, coreano, chino y japones, con contexto largo para documentos completos.
- Agentes de razonamiento multi-paso: el sidecar MTP de 3 tokens acelera la generacion autoregresiva, lo que resulta util en bucles de agente que requieren muchas llamadas cortas.
- Evaluacion de la tecnica VTQ 1.0: investigadores que quieran medir la perdida de calidad de la cuantizacion lattice sin calibracion sobre modelos MoE grandes pueden usar esta ficha como referencia reproducible, con SQNR explicitos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card reporta unicamente metricas de cuantizacion: SQNR de 10,21 dB en las capas MoE `VTQ_T2` (up y down), SQNR medio de 45,27 dB y minimo de 41,07 dB en las 323 matrices densas cuantizadas a `Q8_0`, y una huella de 27,43 GiB (denso + MoE) que cabe en una Tesla V100 de 32 GiB. No se aportan resultados de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: huella densa + MoE de 27,43 GiB en el checkpoint VTQ_T2; los sidecars anaden 0,88 GiB (MTP) y un sidecar de vision Pixtral en BF16 (tamano completo no disponible en la informacion, aparece truncado).
- GPU recomendadas: Tesla V100 (32 GiB, sm_70) es el objetivo primario; tambien Titan V (sm_70), y mediante las bifurcaciones del ecosistema, Quadro RTX 6000/8000, 2080 Ti y T4 (sm_75), A100, CMP 170HX y RTX 30 (sm_80/86), RTX 40, L40S y RTX 6000 Ada (sm_89), B200, RTX PRO 6000, RTX 50 y DGX Spark (sm_100a/120a/121a).
- Caber en GPU consumer: si, en GPUs consumer compatibles con sm_75 en adelante (por ejemplo 2080 Ti con 11 GiB no es suficiente para el checkpoint completo; se necesita al menos una GPU con 32 GiB o repartir el modelo entre varias). No se indica un plan de reparto multi-GPU en la informacion disponible.
- Opciones de despliegue: CUDAXceed como hub unificado y las bifurcaciones VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed; la conversion se genera con la herramienta VTQ (cuantizador GGUF v3 vectorial/lattice sin calibracion). No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card menciona decodificacion especulativa con sidecar MTP de 3 tokens, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motores | Vision |
|---|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw | 1.669.615.616 declarados (nombre comercial 95B) | 1M | VTQ_T2 + Q8_0 + BF16/F32 selectivo | mistral-5-ecosystem-open-weight-license | CUDAXceed / VoltaXceed y bifurcaciones | Si (sidecar Pixtral) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | No disponible | No disponible | Base sin cuantizar | No disponible en la informacion | Depende del formato base | No disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | No disponible | 1M (heredado) | Base sin cuantizar | `other` (licencia Mistral 5) | No disponible | No disponible |
| Otras cuantizaciones GGUF de bajo bitrate (Q2_K, IQ2_XXS) del mismo base | No disponible | 1M | GGUF estandar | Depende del publicador | llama.cpp y derivados | No disponible |

La comparativa se limita a los modelos de la misma familia referenciados en los metadatos; no se dispone de datos de rendimiento para comparar con alternativas de terceros. La principale diferencia frente a cuantizaciones GGUF convencionales es el esquema VTQ 1.0, disenado para GPUs Volta sin Tensor Cores de nueva generacion, y la inclusion de sidecars MTP y de vision.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser una cuantizacion de 2,2 bpw en el nucleo MoE, la perdida de precision frente al modelo base (SQNR de 10,21 dB) puede degradar tareas sensibles a matices, especialmente en razonamiento matematico o codigo.
- Sesgos conocidos: la model card no documenta evaluaciones de sesgo; al tratarse de una variante abliterated/uncensored, el modelo puede producir contenido que las versiones alineadas rechazarian.
- Limitaciones de idioma: solo ingles, coreano, chino y japones; no se garantiza rendimiento en castellano u otros idiomas.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (etiqueta `license: other`). Deben revisarse los terminos del archivo LICENSE.md antes de cualquier uso comercial; no se detallan en la informacion disponible.
- Contexto: la ventana de 1M tokens es la declarada para el modelo base; no se verifica si la cuantizacion VTQ mantiene la calidad en contextos extremos.
- Dependencia del ecosistema: el despliegue depende de los motores CUDAXceed/VoltaXceed y bifurcaciones; no se ha confirmado compatibilidad con llama.cpp, vLLM u Ollama.
- Tamanos declarados: los metadatos del Hub indican 1.669.615.616 parametros de pesos, lo que contradice el nombre comercial "95B"; no se dispone de aclaracion en la informacion.
- Sidecar de vision: el tamano del sidecar Pixtral BF16 aparece truncado en la model card; debe comprobarse antes de planificar la VRAM.
- Repositorio de terceros: el modelo esta publicado por un usuario individual (karwin7664, 2.710 descargas, 0 likes) y no por el desarrollador original; la trazabilidad del proceso de cuantizacion depende de los scripts y documentacion del repositorio VTQ.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Perfil X del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview

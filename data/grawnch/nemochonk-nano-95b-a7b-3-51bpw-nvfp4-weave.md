# Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave

## Resumen
NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave es una cuantizacion especializada de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Grawnch. Se trata de un modelo MoE multimodal (image-text-to-text) de 95B de parametros totales con 7B activos, reempaquetado en un formato propietario denominado "Weave" (`WV-v8.2`) que combina un spine en NVFP4 (E2M1 con escalas UE4M3) con expertos enrutados en QTIP-V3 Dual-Slab y pesos de `lm_head` y vision tower en SWZ8_G32.

La relevancia practica del paquete radica en su perfil de despliegue: el autor reporta inferencia estable en tarjetas de consumo como la RTX 5060 Ti de 16 GB (65-95 tok/s con offload), sistemas de 4x RTX 5060 Ti (hasta ~394 tok/s) y hasta una Quadro T1000 de 4 GB (15-16 tok/s), algo inusual para un modelo de 95B. Incluye tres drafters especulativos (MTP nativo de 1 capa, IsoWreath-Parallel v2 de 5 capas con LiteTree-6 y DFlash2 SWZ4) y una puerta aprendida de 168 KB ("Cinch Gate v2") que controla dinamicamente el ancho de banda de los slabs.

Al no seguir la libreria estandar de Hugging Face (`library_name: custom`) y requerir `wv-serve`, el modelo esta orientado a entornos controlados con CUDA y, preferentemente, hardware Blackwell (sm120) para aprovechar el formato NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con decodificacion especulativa; formato Weave WV-v8.2 (spine NVFP4, expertos QTIP-V3 Dual-Slab, drafters MTP / IsoWreath-Parallel v2 / DFlash2) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor reporta pruebas de decodificacion a 256K de contexto, sin especificar el limite oficial) |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas UE4M3) en spine; QTIP-V3 Dual-Slab (Slab A 1b50 + Slab B 2b00, 0 B de escala) en MoE enrutado; SWZ8_G32 en `lm_head` y vision tower; SWZ4 en DFlash2; presupuesto global ~3.51 bpw |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", archivo LICENSE.md en el repo) |
| Formato de pesos | Pesos cuantizados en formato propietario Weave (no safetensors estandar, no GGUF) |

## Arquitectura y entrenamiento
El paquete cuantiza el checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE con vision que sigue el estilo de nomenclatura de Mistral (tags `mistral5`, `nemochonk`). La cuantizacion se estructura en dos slabs: el "spine" (proyecciones GDP, Sparse MQA, densas y de expertos compartidos) usa NVFP4, mientras que los expertos enrutados se almacenan con QTIP-V3 Dual-Slab, donde el Slab A actua como base de 1 bit y el Slab B (2 bits) se activa de forma selectiva. `lm_head` y la torre de vision usan SWZ8_G32.

Sobre esa base se anaden tres mecanismos de decodificacion especulativa: un MTP nativo de 1 capa, un drafter paralelo IsoWreath-Parallel v2 de 5 capas con LiteTree-6 y un drafter DFlash2 en SWZ4. La "Cinch Gate v2" es una puerta aprendida de 168 KB que decide, por token o por bloque, cuanto ancho de banda de Slab B se activa, equilibrando calidad y velocidad sin un escalar estatico (`tau`). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO); el paquete publicado es unicamente el checkpoint cuantizado, no un modelo reentrenado.

## Capacidades
- Generacion de texto y vision multimodal (pipeline `image-text-to-text`): el base model es multimodal y el paquete mantiene la torre de vision cuantizada en SWZ8_G32.
- Razonamiento y generacion de codigo: el autor reporta velocidades de decodificacion especificas para codigo (hasta 94.8 tok/s en una RTX 5060 Ti y 394.3 tok/s en 4x 5060 Ti con IsoWreath).
- Multilingue en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Decodificacion especulativa integrada con tres drafters (MTP 1L, IsoWreath-Parallel v2 5L con LiteTree-6, DFlash2 SWZ4).
- Soporte de cuantizacion adaptativa en tiempo de ejecucion mediante Cinch Gate v2, con modos `--slipknot-elastic on` y `--slipknot-tau`.
- Soporte de despliegue en tensor-parallel, pipeline-parallel y Peer-SLRU (offload entre GPUs).
- Tool calling / function calling y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso
- Despliegue de un modelo MoE de 95B en un unico equipo de consumo: con `--slipknot-elastic on` sobre una RTX 5060 Ti de 16 GB el autor mide 65.4 tok/s (80.6 tok/s en codigo) usando unicamente 13.83 GiB de VRAM; util para laboratorios o desarrolladores que quieran evaluar modelos de ~100B sin acceso a GPUs de centro de datos.
- Servicio multiusuario en 4x RTX 5060 Ti con TP=4: 288-394 tok/s y 7.7-19.6K tok/s de prefill permiten servir un asistente conversacional con contexto largo (el autor reporta 102.4 tok/s de decodificacion a 256K de contexto) para equipos pequenos.
- Inferencia de vision en produccion: su condicion de image-text-to-text con torre de vision cuantizada y VPU de consumo lo hace util para tareas de captioning, VQA o extraccion de informacion de imagenes en entornos donde no caben modelos multimodales de mayor tamano.
- Generacion de codigo asistida con decodificacion especulativa: las variantes code-optimizadas (140-394 tok/s segun configuracion) encajan en pipelines de autocompletado o generacion de codigo de baja latencia.
- Despliegue en un servidor con una RTX PRO 6000 Blackwell 96 GB: 355-392 tok/s con 23.79 GiB (cap24) o 31.84 GiB (cap32) y 19.600 tok/s de prefill para cargas de produccion con vision y texto.
- Prototipado y pruebas de cuantizacion en entornos de investigacion: el paquete expone las tres implementaciones de drafter y la cinch gate configurable, permitiendo medir KLD (ALL-10) frente a latencia de forma reproducible.
- Despliegue en entornos de recursos extremadamente limitados (4 GB Quadro T1000, offload hibrido en Windows WDDM): util como fallback funcional de un 95B en equipos de escritorio sin GPU de gama alta.

## Benchmarks y rendimiento

| Metrica | Valor | Detalles |
|---|---|---|
| ALL-10 KLD (calidad, full 3.51 bpw, tau=0.0) | 0.05488 | 40,920 posiciones, 10 dominios, blind |
| OOD-6 Gate | 0.06285 | 
| Full-wire | 0.07940 | 
| ALL-10 KLD (Cinch Gate v2, --slipknot-elastic on) | 0.09501 | -7.07% KLD frente a tau escalar estatico a igual ancho de banda |
| ALL-10 KLD (Turbo Offload, tau=0.7383, 20.7% Slab B) | 0.12314 | 127.8 tok/s (140.3 codigo) en 2x RTX 5060 Ti |

| Configuracion | Decode (tok/s) | Prefill (tok/s) | VRAM / GPU |
|---|---|---|---|
| 1x RTX PRO 6000 Blackwell 96 GB (G4) | 355.0 - 392.3 | 19,600 (4K) | 23.79 GiB (cap24) / 31.84 GiB (cap32) |
| 4x RTX 5060 Ti 16 GB (TP=4, zero-flag) | 288.1 (335.2 codigo) | 7,697 (4.4K) | 13.39 GiB |
| 4x RTX 5060 Ti 16 GB (TP=4, IsoWreath) | 374.8 - 394.3 | no disponible | 13.2 - 13.8 GiB |
| 4x RTX 5060 Ti 16 GB (PP=4) | 153.6 - 161.9 | no disponible | 11.6 - 12.6 GiB |
| 4x RTX 5060 Ti 16 GB (Peer-SLRU 0+1,2,3) | 135.3 | no disponible | 0 RAM spills |
| 2x RTX 5060 Ti 16 GB (TP=2 --turbo-offload) | 127.8 (140.3 codigo) | no disponible | no disponible |
| 1x RTX 5060 Ti 16 GB (--slipknot-elastic on) | 65.4 (80.6 codigo) | no disponible | 13.83 GiB |
| 1x RTX 5060 Ti 16 GB (--slipknot-tau 1.01) | 81.2 (94.8 codigo) | no disponible | no disponible |
| 1x Quadro T1000 4 GB (WDDM hybrid offload) | 15.4 - 16.7 | no disponible | offload hibrido |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks academicos en la informacion disponible. Las cifras anteriores son medidas de calidad de cuantizacion (KLD sobre logits) y de throughput del autor, no benchmarks de capacidad.

## Requisitos de hardware
- VRAM estimada para inferencia: ~13-14 GiB por GPU en despliegue multi-GPU con TP=4/PP=4 sobre RTX 5060 Ti; ~24-32 GiB en una RTX PRO 6000; el paquete completo pesa 48.6 GB en el repositorio.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (mejor configuracion reportada, 355-392 tok/s), 4x RTX 5060 Ti 16 GB (TP/PP/Peer-SLRU), 2x RTX 5060 Ti 16 GB con `--turbo-offload`, y una unica RTX 5060 Ti 16 GB con offload.
- Si cabe en GPU de consumo: si, incluso en una unica RTX 5060 Ti de 16 GB (65-95 tok/s) y, con offload hibrido, en una Quadro T1000 de 4 GB (15-16 tok/s en WDDM).
- Opciones de despliegue: `wv-serve` v2.0.5 o superior (libreria `custom`), con soporte de TP, PP y Peer-SLRU auto-seleccionados. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al usar un formato propietario y NVFP4, la ruta de despliegue practica es `wv-serve` sobre CUDA, idealmente Blackwell (sm120).
- Latencia y throughput estimados: 19.600 tok/s de prefill en 4K y 355-392 tok/s de decode en RTX PRO 6000; 7.697 tok/s de prefill en 4.4K en 4x RTX 5060 Ti; ~102 tok/s de decode a 256K de contexto en 4x 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (reportado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave | 95B totales / 7B activos | no disponible | 65-394 tok/s segun hardware; ALL-10 KLD 0.05488-0.09501 | mistral-5-ecosystem-open-weight-license | Hugging Face (51 descargas, 0 likes) |
| Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-Weave | 95B / 7B | no disponible | no disponible (referido por el autor como paquete hermano no NVFP4) | misma familia | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | no disponible | no disponible | no indicada en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de contexto de modelos alternativos de terceros en la informacion proporcionada, por lo que la comparativa se limita a los artefactos citados por el autor.

## Limitaciones y advertencias
- Requiere la herramienta `wv-serve` (v2.0.5+) y el formato Weave, no es compatible con el ecosistema estandar de Hugging Face Transformers, vLLM, llama.cpp, Ollama o TGI.
- El rendimiento optimo depende de GPUs Blackwell (sm120) para NVFP4; en hardware anterior cabe esperar menor eficiencia y, segun configuracion, dependencia del offload.
- El checkout publicado es una cuantizacion a ~3.51 bpw: la calidad se degrada respecto al modelo base segun los KLD reportados (0.05488 en modo completo frente a 0.12314 en Turbo Offload).
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base no documenta en el material citado evaluaciones de sesgo.
- Licencia `mistral-5-ecosystem-open-weight-license` (campo `other`): las condiciones de uso comercial no estan detalladas en la informacion disponible y deben revisarse en la licencia del modelo base y el archivo `LICENSE.md`.
- La model card menciona etiquetas think relativas a modos de razonamiento del modelo, pero no se especifican en este paquete.
- El contexto maximo oficial no esta publicado; las pruebas a 256K son experimentales y solo reportadas en la configuracion TP=4.
- Metadatos pobres (0 likes, 51 descargas, libreria `custom`): el paquete no ha sido validado por terceros en el momento de redactar esta ficha.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave
- Paquete hermano: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave/blob/main/LICENSE.md

# eidonix/NemoChonk-Nano-95B-A7B-BVT-HYB-E4M3-3.00bpw

## Resumen

NemoChonk-Nano-95B-A7B-BVT-HYB-E4M3-3.00bpw es un checkpoint cuantizado de tipo Mixture of Experts (MoE) derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario `eidonix`. Emplea el esquema de cuantizacion propietario BVT v4.1 en su variante `HYB-E4M3` (par e4m3 con layout de mosaico `hyb_n32k64` y compresion hash_msb_d2), disenado para reducir el espacio de almacenamiento de los pesos enrutados a una media realizada de 2,999994 bits por peso (bpw) en las 28 capas MoE.

El modelo conserva la arquitectura del base: 28 capas MoE con 512 expertos por capa, dimension oculta H=768, dimension intermedia I=4096, funcion de activacion clamped_relu2 y factor de escala de recorte 16.0. Ademas del bloque de expertos, preserva bit a bit las capas no-expertas, los expertos compartidos, el codificador visual y la capa `mtp_layers.0`. El checkpoint ocupa 45,85 GiB en disco y 49,2 GB en el repositorio de Hugging Face.

La relevancia de esta variante reside en que ofrece un checkpoint independiente y agnostico al motor de inferencia (compatible con el formato safetensors de Hugging Face y Mistral), lo que facilita su despliegue con `TP=1` en hardware con GPU Blackwell. La cuantizacion se ha verificado en las 28/28 capas frente a las shards escritas, con coincidencia bit-exact entre la ejecucion en CUDA y una implementacion en NumPy de CPU (diferencia maxima 0.0e+00).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE, 512 expertos/capa, H=768, I=4096, clamped_relu2, clamp_scale=16.0) |
| Parametros totales | No disponible (el nombre sugiere 95B, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (el nombre sugiere A7B, es decir, ~7B activos, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BVT v4.1 HYB-E4M3, e4m3 (8 bits), pair_e4m3_v1, tile_layout=hyb_n32k64, sign_xor_mode=hash_msb_d2, 8-bit |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (Mistral/HF standalone, 3.769 tensores, 45,85 GiB) |

## Arquitectura y entrenamiento

El checkpoint corresponde a la arquitectura del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`: un transformer MoE con 28 capas de expertos, cada una con 512 expertos, dimension oculta H=768 y dimension intermedia I=4096. La activacion de los expertos es `clamped_relu2` con `clamp_scale=16.0`. La capa `mtp_layers.0` (multitoken prediction) y el codificador visual se conservan intactos. No se detalla en la informacion disponible el regimen de atencion (por ejemplo, atencion lineal, sliding window o full attention) ni si existen capas densas adicionales.

El entrenamiento del modelo base no se documenta en esta ficha. En cuanto al proceso de cuantizacion, se trata de un PTQ (post-training quantization) con el stack `bvt@feat/v4.1` (`commit 15cb61d`) que aplica: ajuste conjunto global KKT con waterfill suavizado ponderado por cascada (`route_exp=0.50`, `c_min=0.0`, `w2_mult=0.72`, `cascade_amp=1.60`, `cascade_cutoff=14`, `tail_min_bpw=2.90`); shrinkage de Hessian EB-MoE empirico-bayesiano (`n0_w1=512`, `n0_w2=256`) mas shrinkage Ledoit-Wolf sobre W2 (`lw_eta=0.28`); ponderacion de filas W1 con la derivada exacta de Output-Fisher (`2 * relu(16*tanh(z/16)) * sech^2(z/16)`, clip `[0.30, 3.50]`); permutacion round-robin de intermedios equilibrada en energia dentro de TP (`RR32x128 snake`); solver CUDA TURBO batcheado con `L=16` y `scale_iters=2`; y fusion serving-exact W4A8 con `beta_fold` y H128 (`apply_h128_in=true`, `apply_h128_mid=true`, `w2_output_h512_fused=false`).

Los datos de calibracion son `local-inference-lab/eidocal-ptq@v1.2.2` (`9a2f9d09f8fa`, `ptq_default_en80_multi20`), tokenizados con Tekken v15 limpio de BOS (0 doble-BOS, 0 padding, 0 solapamiento con las 12.818 filas de evaluacion de `v1.2.2`), en captura `B=1` sin padding con `TP=1`. La precision enrutada realizada es de 2,999994 bpw en las 28 capas MoE. La calidad de reconstruccion media sobre 28 capas es `w1_nse=0,018791`, `w1_hnse=0,008551`, `w2_nse=0,026722` y `mean_beta=1,01712`. La verificacion Gate-0 / Gate-A confirma coincidencia bit-exacta en 28/28 capas entre CUDA y NumPy puro (max_abs 0.0e+00), con SHA-256 de `codebook_lut_u16` y `SHA256SUMS.txt` verificados.

## Capacidades

- Generacion de texto autoregresiva sobre la arquitectura del modelo base (las capacidades concretas de razonamiento, codigo o matematicas no se detallan en la informacion disponible).
- Copia de seguridad de las capacidades multimodal del modelo base: el codificador visual se conserva intacto, aunque la model card no describe las tareas visuales soportadas.
- Multitoken prediction (capa `mtp_layers.0` preservada), lo que permite tecnicas de decodificacion especulativa o generacion acelerada si el motor de inferencia las aprovecha.
- Compatibilidad con el formato safetensors de Hugging Face y Mistral, agnostico al motor de inferencia.
- Enrutamiento MoE con 512 expertos por capa (28 capas), lo que permite alto rendimiento por parametro activo si el modelo base es eficiente en esta configuracion.
- No se detalla en la informacion disponible soporte explicito de tool calling, function calling, agentes o modos de razonamiento extendido (etiquetas think), aunque pueden estar presentes en el modelo base y no se han enumerado.

## Casos de uso

- Despliegue de alta capacidad en una unica GPU: el checkpoint esta cuantizado a 8 bits (aproximadamente 3 bpw efectivos en expertos) y cabe en 45,85 GiB, lo que permite servir el modelo con `TP=1` sin fragmentar pesos entre varias GPUs, previa verificacion del regimen de memoria efectivo en hardware Blackwell.
- Inferencia de bajo coste en produccion: la combinacion de arquitectura MoE con alta relacion parametros activos/totales y cuantizacion 8 bits reduce el coste de memoria por token servido, adecuado para cargas de generacion de texto con latencia sostenida.
- Servicio multimodal de referencia: al conservar intacto el codificador visual, el checkpoint puede utilizarse en pipelines que requieran entrada de imagen junto a texto, siempre que el motor soporte el modelo base con su encoder.
- Investigacion en cuantizacion PTQ: los datos de reconstruccion (w1_nse, w2_nse, mean_beta, 2,999994 bpw realizados) y la verificacion bit-exacta hacen de este checkpoint una referencia reproducible para comparar esquemas de cuantizacion BVT frente a otros (GPTQ, AWQ, GGUF).
- Evaluacion comparativa de motores: al ser un checkpoint standalone en safetensors, permite medir rendimiento entre backends (vLLM, TGI, llama.cpp si soportan el formato) con identificador y pesos fijos, sin variabilidad de compilacion del modelo.
- Integracion en pipelines de servido con brokers de expertos: la estructura MoE de 512 expertos por capa y la preservacion de `mtp_layers.0` abren la puerta a despliegues por expertos o con decodificacion especulativa en entornos con memoria limitada.
- Generacion de borradores y verificacion interna: la capa MTP permite usar el modelo como borrador o verificador en esquemas de decodificacion especulativa cuando se integra en motores que lo soporten.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de reconstruccion de la cuantizacion (media sobre 28 capas): `w1_nse=0,018791`, `w1_hnse=0,008551`, `w2_nse=0,026722`, `mean_beta=1,01712`, y verificacion bit-exacta (max_abs 0.0e+00 entre CUDA y NumPy) en las 28 capas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 45,85 GiB en safetensors, por lo que se necesita al menos esa cantidad de memoria solo para los pesos; para un servido realista con KV cache y overhead del runtime, orientar a 48-64 GiB.
- GPU recomendadas: la model card declara soporte para GPU Blackwell (tag `blackwell`), lo que encaja con la fusion serving-exact W4A8, H128 y el solver CUDA TURBO batcheado. No se documenta compatibilidad con A100, H100 u otras arquitecturas, pero el checkpoint es agnostico al motor.
- Cabe en GPU de consumo: no disponible como confirmacion explicita; por tamano (45,85 GiB), solo GPUs con 48 GiB o mas (por ejemplo, RTX A6000, RTX 5090 en su variante de 32/48 GiB segun version) podrian albergar los pesos, sin garantia de rendimiento en hardware no Blackwell.
- Opciones de despliegue: safetensors agnostico a motor, con `TP=1` (tensor parallelism = 1) declarado: compatible con frameworks que carguen safetensors de Mistral/HF (por ejemplo, vLLM, TGI o llama.cpp si soportan el formato y la arquitectura). No se confirma en la informacion que ninguno de estos motores este validado.
- Latencia y throughput estimados: no disponibles; la model card no reporta tokens por segundo ni latencias.
- Requisito de ejecucion en `TP=1`: el checkpoint esta disenado para no fragmentar pesos, por lo que no se recomienda `TP>1` sin validar la compatibilidad del layout `hyb_n32k64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-BVT-HYB-E4M3-3.00bpw | no disponible (nombre sugiere ~95B, activos ~7B) | no disponible | Sin benchmarks publicados; reconstruccion media w1_nse=0,018791, w2_nse=0,026722 | other | Hugging Face (eidonix), safetensors, 45,85 GiB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | no disponible (nombre sugiere ~95B, activos ~7B) | no disponible | No disponible | no disponible | Hugging Face (mistralai) |
| Alternativas BVT/HYB-E4M3 de otros modelos | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de modelos equivalentes en la misma categoria (MoE ~95B-A7B cuantizados a 8 bits) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other` sin texto adicional en la informacion disponible: es obligatorio revisar los terminos exactos antes de cualquier uso comercial.
- Modelo base en estado `Preview`: las funcionalidades y la calidad final pueden cambiar respecto a versiones estables; no hay garantia de soporte a largo plazo por parte del autor.
- Sin resultados de benchmarks publicados: el rendimiento en tareas reales (razonamiento, codigo, matematicas, multimodal) no esta verificado en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue del castellano sin pruebas propias.
- Longitud de contexto: no disponible; no se puede planificar ventanas de contexto largas sin medirla.
- Cuantizacion agresiva en expertos: la media realizada de 2,999994 bpw en las 28 capas MoE conlleva perdida de calidad frente al modelo en precision completa; aunque la reconstruccion (NaN/NSE) es baja, el efecto sobre tareas downstream no se ha medido.
- Requisitos de hardware especificos: soporte declarado para Blackwell; en otras arquitecturas el checkpoint es agnostico pero no se ha validado el rendimiento ni la compatibilidad del layout de tiles (`hyb_n32k64`) o de la fusion W4A8/H128 con otros backends.
- Aviso de etiquetas think: si el modelo base emplea etiquetas think para razonamiento extendido, su manejo dependera del template de chat del runtime; no se detalla en la informacion disponible.
- Riesgo de alucinacion: no se dispone de datos especificos del modelo; aplican los riesgos habituales de los LLM y de las cuantizaciones PTQ sobre tareas sensibles.
- Peso del repositorio: 49,2 GB en disco; la descarga y el servido requieren planificacion de almacenamiento y memoria.
- Dependencia de datos de calibracion: la calidad de la cuantizacion esta condicionada al dataset `eidocal-ptq@v1.2.2`; distribuciones muy distintas pueden degradar la precision efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Nano-95B-A7B-BVT-HYB-E4M3-3.00bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Dataset de calibracion (referenciado en la model card): `local-inference-lab/eidocal-ptq@v1.2.2` (commit `9a2f9d09f8fa`)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.

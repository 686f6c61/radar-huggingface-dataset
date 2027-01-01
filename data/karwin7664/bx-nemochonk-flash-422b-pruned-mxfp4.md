# karwin7664/BX-NemoChonk-Flash-422B-Pruned-MXFP4

## Resumen
BX-NemoChonk-Flash-422B-Pruned-MXFP4 es una conversión a GGUF v3 del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario karwin7664. Se trata de un modelo multimodal de tipo imagen-texto a texto con arquitectura MoE (mixture of experts) y una rama de visión de tipo Pixtral, orientado a inferencia en GPU Blackwell (`sm_120a`/`sm_121a`) mediante cuantización MXFP4 de los expertos enrutados y `Q8_0` del backbone denso.

La variante aplica poda de neuronas muertas por experto (eliminando 67,15B de parámetros, un 16,31% del total) y compactación irregular con alineamiento a 64 entradas. El modelo pesa 207,5 GB en el repositorio y se publica bajo la licencia `mistral-5-ecosystem-open-weight-license`.

Es relevante porque combina un MoE de gran escala con cuantización específica para los Tensor Cores de quinta generación de Blackwell y opciones de offload híbrido CPU/GPU, lo que permite ejecutar el modelo en configuraciones de una sola GPU de 32 GB (RTX 5090) junto con memoria RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con backbone denso y rama de visión (Pixtral); tags: `ragged-moe`, `moe`, `pixtral` |
| Parametros totales | 422B (según nombre del modelo base `NemoChonk-Flash-422B-A24B-Preview`); el recuento no está verificado |
| Parametros activos | 24B (indicado en `A24B` del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, GGUF type 39) y `Q8_0` (backbone denso); tensores sensibles en precisión completa |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento
El modelo base es un MoE de 422B de parámetros totales con 24B activos y una torre de visión de tipo Pixtral. La conversión GGUF mantiene el backbone denso en `Q8_0` (aproximadamente 15,13 GiB de VRAM de GPU más 1,46 GiB de embeddings en host) y cuantiza los expertos enrutados a MXFP4, usando el tipo 39 de GGUF, compatible con las instrucciones `mma.m16n8k64.kind::mxf4nvf4` de los Tensor Cores de quinta generación de Blackwell.

La poda es por experto y se basa en la detección de neuronas `ReLU^2` muertas: fila completamente nula en `w1` (`ffn_up_exps.weight`) o columna completamente nula en `w2` (`ffn_down_exps.weight`), comprobando valores `+0.0` y `-0.0` en los nibbles. Cada experto superviviente se compacta a `ceil_64(n_alive)`, almacenado en `blk.*.ffn_exp_ff` como `I32[512]`. La reordenación de nibbles de `w1` es de 0,0000000 bits de pérdida (bit-exact), y `w2` es igualmente bit-exact en todos los expertos no podados (5.166 expertos), con al menos 26,97 dB (coseno >= 0,99925) en los expertos compactados de capas tempranas. El backbone denso en `Q8_0` reporta aproximadamente 45,3 dB de SQNR.

No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multi-turno.
- Capacidades de visión: pipeline `image-text-to-text` y tags `pixtral`, lo que implica procesamiento de imágenes junto con texto.
- Codificación y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento agéntico y multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales documentadas para la inferencia: decodificación GEMV de un ciclo con `cvt.rn.f16x2.e2m1x2`, carga de expertos en VRAM con LRU dinámico y offload híbrido CPU con AVX2/FMA sin copia.

## Casos de uso
- Inferencia de modelos MoE gigantes en una sola RTX 5090 de 32 GB: el backbone en `Q8_0` ocupa unos 15,13 GiB, dejando espacio para caché KV, expertos MXFP4 calientes en VRAM y la cabeza MTP residente al 100%.
- Despliegue en servidores Blackwell (B200, B300 Ultra, RTX PRO 6000, DGX Spark): la cuantización MXFP4 está pensada para explotar los Tensor Cores `sm_100a/103a/120a/121a` y alcanza hasta 1.677 TFLOPS en prefill según el autor.
- Investigación sobre poda de redes MoE: los datos de poda por experto (67,15B de parámetros eliminados, 16,31% de neuronas muertas) permiten estudiar el impacto de la poda estructural en modelos de gran escala.
- Escenarios con memoria de host abundante: el offload híbrido AVX2/FMA sin copia permite ejecutar el modelo repartiendo expertos entre VRAM y RAM en configuraciones de una GPU.
- Procesamiento multimodal imagen-texto: el pipeline `image-text-to-text` y la rama Pixtral permiten aplicaciones de descripción de imágenes y consultas sobre contenido visual, sujeto a la disponibilidad de la torre de visión en la conversión GGUF.
- Experimentación con cuantización `Q8_0` de alta fidelidad: el autor reporta 45,3 dB de SQNR en el backbone denso, lo que reduce la VRAM a la mitad frente a los 28,0 GiB en BF16 oficial y libera unos 15 GiB en la RTX 5090.
- Evaluación de despliegue en tres plataformas (Vast.ai y RunPod como one-click): útil para validar el modelo antes de invertir en infraestructura propia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Almacenamiento: el repositorio ocupa 207,5 GB en GGUF v3.
- VRAM estimada: los datos proporcionados para la conversión indican aproximadamente 15,13 GiB de VRAM de GPU para el backbone denso `Q8_0` más 1,46 GiB de embeddings en host, más la caché KV y los expertos MXFP4 calientes y la cabeza MTP; el total exacto no está disponible.
- GPU objetivo nativas: Blackwell (`sm_120a`/`sm_121a`: RTX 50, RTX PRO 6000, DGX Spark, B200/B300 Ultra portables).
- GPUs compatibles: Hopper (H100 SXM5/PCIe/NVL, H200, GH200) mediante `HopperXceed`; Ada (RTX 40, L40S, RTX 6000 Ada) mediante `AdaXceed`; Ampere (A100, RTX 30) mediante `AmpereXceed`; Turing y Volta con ejecución portátil.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con offload híbrido de expertos a RAM del host; el autor indica que la configuración está diseñada para ese escenario.
- Opciones de despliegue: motores propios del ecosistema Xceed (CUDAXceed, BlackwellXceed, HopperXceed, AdaXceed, AmpereXceed, TuringXceed, VoltaXceed); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma independiente; el autor cita 1.677 TFLOPS en prefill MXFP4 y 838 TFLOPS en MXFP8 en Blackwell, y decodificación GEMV de un ciclo, pero sin mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-NemoChonk-Flash-422B-Pruned-MXFP4 | 422B totales / 24B activos (no verificado) | no disponible | Sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | Hugging Face (2.073 descargas) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El rendimiento nativo MXFP4 requiere GPU Blackwell (`sm_120a`/`sm_121a`); en arquitecturas anteriores el modelo solo funciona mediante ejecución portátil, con la incertidumbre de rendimiento que ello conlleva.
- Los motores documentados son los del ecosistema Xceed del propio autor; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI, por lo que la interoperabilidad está limitada.
- Los recuentos de parámetros no están verificados; no conviene inferir el tamaño de pesos ni la VRAM a partir de esa cifra.
- La model card no indica datos de idiomas soportados, sesgos conocidos ni evaluación de alucinación; no hay benchmarks publicados que validen calidad.
- La poda implica pérdida de información en neuronas que no eran exactamente cero: `w2` tiene al menos 26,97 dB en los expertos compactados de capas tempranas, lo que introduce degradación en esos expertos.
- La licencia es la `mistral-5-ecosystem-open-weight-license` (no estándar, `license: other`): hay que revisar sus condiciones antes de usar el modelo en producción o comercialmente.
- La ficha del repositorio contiene enlaces con referidos y afiliados (Vast.ai, RunPod); no forman parte de la funcionalidad del modelo.
- No se documenta si la torre de visión de Pixtral se ha preservado en la conversión GGUF, pese a que el pipeline es `image-text-to-text`.
- El modelo solo tiene 0 likes y 2.073 descargas tras su actualización el 30 de diciembre de 2026: la validación por parte de la comunidad es mínima.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Flash-422B-Pruned-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Repositorio HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Simulador de configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud

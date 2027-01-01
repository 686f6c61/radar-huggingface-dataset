# karwin7664/AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una cuantización GGUF en formato NVFP4 de 4,50 bits por peso (bpw) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664. El artefacto ocupa aproximadamente 14,61 GiB en disco y unos 13,89 GiB de VRAM activa, lo que permite ejecutar un modelo de casi 28.000 millones de parámetros en GPU de gama consumidora con 16 GB o 24 GB.

La relevancia del checkpoint reside en el formato: NVFP4 con bloques de precisión cuádruple orientado a Tensor Cores de Ada Lovelace (sm_89) y Blackwell (sm_120), ejecutable mediante el ecosistema CUDAXceed y sus forks AdaXceed-Dense y BlackwellXceed-Dense. El modelo base es una variante "uncensored" de la familia Muse-Glimmer 1.5, con soporte declarado de visión y decodificación especulativa mediante un drafter DFlash-2.

La ficha técnica del autor no documenta datos de entrenamiento, benchmarks ni idiomas; toda la información disponible procede de los metadatos del Hub y de la model card, que se centra en instrucciones de despliegue y compatibilidad de motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (etiqueta adaxceed-dense; detalles internos no disponibles) |
| Parametros totales | 27.854.794.658 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 puro (4,50 bpw en pesos FFN); vision projector en QAT MXFP8/NVFP4 |
| Idiomas soportados | No disponibles |
| Licencia | other (sin texto de licencia detallado en la informacion disponible) |
| Formato de pesos | GGUF (NVFP4) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un modelo entrenado desde cero. El autor lo describe como una cuantización GGUF NVFP4 pura de 4,50 bpw del modelo denso OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, con especial atención a mantener la precisión NVFP4 completa en las capas FFN. La arquitectura subyacente se etiqueta como densa (adaxceed-dense) y se ejecuta sobre Tensor Cores de Ada Lovelace (sm_89) y Blackwell (sm_120) a través de CUDAXceed.

Se documentan dos componentes auxiliares reutilizables desde el repositorio hermano BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ: un drafter DFlash-2 en NVFP4 (muse_glimmer_1_5_30b_dflash2_nvfp4.gguf) para decodificación especulativa y un proyector de visión en MXFP8/NVFP4 (muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en el modelo base Muse-Glimmer 1.5 30B (capacidades concretas no documentadas en la model card).
- Soporte multimodal de visión mediante el proyector de visión QAT MXFP8/NVFP4, que debe descargarse del repositorio hermano.
- Decodificación especulativa mediante el drafter DFlash-2 en NVFP4, también disponible en el repositorio hermano.
- Ejecución nativa en Tensor Cores Ada Lovelace (sm_89) y Blackwell (sm_120) mediante CUDAXceed, AdaXceed-Dense y BlackwellXceed-Dense.
- Variante "uncensored" del modelo base, orientada a reducir rechazos en generación de contenido.
- Tool calling, razonamiento multi-paso y capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Inferencia local en RTX 4090 24 GB: el checkpoint cabe con holgura gracias a sus ~13,89 GiB de VRAM activa, permitiendo ejecutar un modelo de 27,9B parámetros en una GPU de gama consumidora con margen para el contexto KV y el proyector de visión.
- Despliegue en RTX 4080 16 GB bajo Linux (sin el coste extra de WDDM de Windows): el tier Pure NVFP4 está pensado precisamente para este perfil, con 14,61 GiB de archivo y 13,89 GiB activos.
- Servidores con L40S o RTX 6000 Ada: se benefician de la ejecución nativa NVFP4 en sm_89 a través de AdaXceed-Dense, con capacidades por encima de la gama consumidora.
- Evaluación de cuantizaciones NVFP4: investigadores interesados en medir la degradación de calidad frente a FP16/BF16 en un modelo de ~28B con FFN a precisión NVFP4 completa.
- Tareas con restricciones de contenido permisivas: la variante "uncensored" del modelo base resulta adecuada para flujos de generación creativa o de investigación donde se quieren minimizar rechazos; debe revisarse la política de uso antes de un despliegue en producción.
- Benchmarking de decodificación especulativa: el drafter DFlash-2 en NVFP4 permite medir aceleraciones de throughput respecto a decodificación estándar, integrable en pipelines de evaluación de motores CUDAXceed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM activa estimada: ~13,89 GiB para el modelo principal; el archivo en disco ocupa ~14,61 GiB. Debe sumarse el overhead del contexto KV, el proyector de visión y el drafter DFlash-2 en NVFP4 si se usan.
- GPU objetivo primaria: Ada Lovelace sm_89 (RTX 4090 24 GB, RTX 4080 16 GB bajo Linux, L40S, RTX 6000 Ada).
- GPU compatibles nativas: Blackwell sm_120 (RTX 50, RTX PRO 6000, B200, B300 Ultra, DGX Spark) mediante BlackwellXceed-Dense o CUDAXceed.
- Consumer GPU: sí; RTX 4090 24 GB y RTX 4080 16 GB Linux son los perfiles explícitamente soportados. Con 16 GB hay margen ajustado, por lo que conviene limitar la longitud de contexto.
- Motores de despliegue: los ejemplos de la model card se centran en CUDAXceed, AdaXceed-Dense, BlackwellXceed-Dense, AdaXceed y BlackwellXceed. La compatibilidad con vLLM, llama.cpp u Ollama no se documenta en la información disponible, aunque el formato GGUF sugiere interoperabilidad con llama.cpp; debe validarse.
- Latencia y throughput: no disponibles. El uso del drafter DFlash-2 sugiere que el autor busca acelerar la decodificación especulativa en estos engines, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karwin7664/AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 27,85B | No disponible | NVFP4 (4,50 bpw), GGUF | other | Hugging Face, 1760 descargas |
| karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | No disponible (base 30B) | No disponible | NVFP4 VTQ, GGUF | other | Hugging Face (repositorio hermano citado en la card) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~30B (según nombre) | No disponible | Pesos originales | other | Hugging Face (modelo base) |

Los tres checkpoints corresponden al mismo modelo base en distintas presentaciones de cuantización; no hay benchmarks comparativos publicados que permitan evaluar la fidelidad frente al modelo original.

## Limitaciones y advertencias

- La model card no documenta el comportamiento en idiomas distintos del inglés; no se afirma soporte multilingüe.
- El modelo base está etiquetado como "uncensored": puede generar contenido sensible y no se publica una política de uso detallada; la licencia "other" no delimita explícitamente el uso comercial y conviene revisar los términos del modelo base.
- La cuantización NVFP4 a 4,50 bpw implica pérdida de precisión frente al modelo original; no hay benchmarks que cuantifiquen esa degradación.
- NVFP4 requiere Tensor Cores Ada Lovelace (sm_89) o Blackwell (sm_120); las GPU Ampere o anteriores no son compatibles con la ruta nativa de este checkpoint.
- La ruta de decodificación especulativa (DFlash-2) y la visión dependen de archivos externos del repositorio hermano BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ; su funcionamiento combinado con este checkpoint se describe en la card, pero no se publican validaciones.
- El repositorio tiene 0 "likes" y apenas 1760 descargas, lo que sugiere un uso comunitario reducido; no hay evidencia pública de pruebas en producción.
- La arquitectura interna y la longitud de contexto no están documentadas, lo que complica dimensionar la memoria KV de forma precisa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio hermano (drafter DFlash-2 y proyector de visión): https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Configurador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FAX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- RunPod: https://runpod.io?ref=f5b5tjov
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud

# karwin7664/BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ

## Resumen

BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ es una cuantización nativa en formato GGUF del modelo llmfan46/gemma-4-31B-it-uncensored-heretic-v1, una variante sin censura (uncensored) de Gemma 4 31B instruida. El paquete lo publica el usuario karwin7664 bajo la librería blackwellxceed-dense, orientada a GPU Blackwell con cuantización NVFP4 (FP4 E2M1) y vector-lattice VTQ. Incluye además un drafter de decodificación especulativa de 5 capas y bloque 16 (z-lab/gemma-4-31B-it-DFlash).

El modelo resuelve el problema de servir un modelo denso de ~30.700 millones de parámetros con pesos de 4 bits nativos en GPUs Blackwell (RTX 5090, RTX 50, RTX PRO 6000, B200/B300), reduciendo el peso total a entre 13,98 GiB y 16,10 GiB según la variante. Es relevante ahora porque permite ejecución íntegra en VRAM en tarjetas consumer de 16 GB (variante Win16G) y de 32 GB (variante NVFP4 nativa) con decodificación especulativa incluida.

El repositorio ocupa 34,0 GB, tiene 3.683 descargas y no registra likes. La model card no documenta longitud de contexto del modelo base, idiomas ni datos de entrenamiento; toda la información disponible se centra en las variantes de cuantización y en el ecosistema de motores de inferencia Xceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (perfil blackwellxceed-dense), según etiqueta del repositorio; detalles internos (tipo de atención, capas) no disponibles |
| Parametros totales | 30.697.345.751 (~30,7 mil millones) según metadatos del Hub |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | No disponible (la model card menciona "64K KV" como configuración de prueba en RTX 5090, sin confirmar longitud máxima) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativo; híbrido Win16G (NVFP4 en atención/FFN global/head + VTQ_T3P5 en FFN local); DFlash en NVFP4 y VTQ_T4 |
| Idiomas soportados | No disponibles en metadatos; la verificación de integridad cita generación coherente en inglés y coreano |
| Licencia | gemma |
| Formato de pesos | GGUF (v3 vector/lattice, cuantización VTQ 1.0 sin calibración) |

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura interna del modelo base (tipo de transformer, número de capas, mecanismo de atención ni datos de entrenamiento). El repositorio lo clasifica como modelo denso bajo el perfil blackwellxceed-dense, derivado de llmfan46/gemma-4-31B-it-uncensored-heretic-v1, que a su vez es una variante "uncensored / heretic" de Gemma 4 31B IT. No se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el base.

La innovación técnica destacable de esta publicación es la cuantización: NVFP4 como formato de 4 bits nativo para tensor cores Blackwell, junto con VTQ 1.0, un cuantizador vectorial/lattice GGUF v3 sin fase de calibración. Se incluye un drafter DFlash de 5 capas con bloque de 16 (z-lab/gemma-4-31B-it-DFlash) para decodificación especulativa. Todos los artefactos se verifican con sumas SHA256 en hardware físico real, con comprobación de generación coherente en inglés y coreano y verificación especulativa sin pérdida.

## Capacidades

- Generación de texto en inglés y coreano verificada; otros idiomas no disponibles.
- Modelo instruido (IT) con comportamiento de chat, aunque la model card no detalla capacidades específicas de razonamiento, código o matemáticas.
- Decodificación especulativa integrada mediante drafter DFlash (5 capas, bloque 16), con verificación sin pérdida.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Variante "uncensored": el ajuste heretic reduce los rechazos del modelo base, aunque no se documenta el alcance exacto.
- Soporte de tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat en una RTX 5090 de 32 GB: la variante NVFP4 nativa (16,10 GiB) más el drafter DFlash y la caché KV de 64K caben íntegramente en VRAM, con lo que se evita el offload a CPU y se mantiene la latencia baja.
- Despliegue en estación de trabajo Windows con 16 GB: la variante Win16G (13,98 GiB) permite ejecutar el modelo completo en RTX 5070 Ti o RTX 5080 junto al drafter VTQ_T4 (756 MiB).
- Generación de contenido sin restricciones temáticas: el ajuste uncensored es adecuado para aplicaciones de escritura creativa o investigación donde los filtros del modelo base resultan limitantes, siempre respetando la licencia Gemma.
- Investigación sobre cuantización de 4 bits: el par NVFP4/VTQ y los drafter DFlash permiten medir el impacto de la cuantización vectorial frente a FP4 nativo en calidad y velocidad.
- Evaluación de decodificación especulativa: con el drafter incluido y el soporte de speculative-decoding en los motores Xceed, se puede medir la tasa de aceptación y el throughput frente a decodificación autoregresiva.
- Prototipado de motores de inferencia CUDA custom: los repositorios BlackwellXceed-Dense, AdaXceed y HopperXceed ofrecen puentes (NVFP4 a FP8 o W4A8-FP8) para probar el mismo modelo en generaciones de GPU anteriores.
- Despliegue en la nube bajo demanda: la model card enlaza plantillas de un clic en Vast.ai y RunPod para instanciar GPU adecuadas sin aprovisionamiento propio.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks en silicio real ("sparkDash" en inglés y "sparkDash-KO", mejor de 3 ejecuciones) pero el contenido de la tabla está truncado en la información disponible: solo se ven las columnas Configuración, Suite de prompts, Temperatura y Throughput (tok/s), sin valores numéricos.

| Configuracion | Suite | Temp | Throughput (tok/s) |
|---|---|---|---|
| No disponible (tabla truncada) | sparkDash EN / sparkDash-KO | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,10 GiB para la variante NVFP4 nativa; 13,98 GiB para la variante Win16G híbrida; añadir 824 MiB (drafter NVFP4) o 756 MiB (drafter VTQ_T4) más la caché KV.
- GPU objetivo nativa: Blackwell (RTX 5090, RTX 50, RTX PRO 6000, B200, B300 Ultra, DGX Spark, sm_100a/103a/120a/121a).
- GPU compatibles: Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) vía puente NVFP4 a FP8; Hopper (H100 SXM5/PCIe/NVL, H200, GH200) vía W4A8-FP8 WGMMA nativo.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) con la variante NVFP4 completa y en RTX 5070 Ti / RTX 5080 (16 GB) con la variante Win16G; no hay datos para GPUs de menos de 16 GB.
- Opciones de despliegue: motores Xceed (CUDAXceed como hub unificado, BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y sus versiones MoE); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (valores de la tabla de benchmarks truncados en la información).
- Entorno verificado: Windows WDDM en 16 GB (de ahí el nombre Win16G).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ (este) | ~30,7B denso | No disponible | GGUF NVFP4/VTQ + drafter DFlash | Gemma | Hugging Face, 3.683 descargas |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 (base) | ~31B | No disponible | Pesos del base (formato no disponible) | Gemma | Hugging Face |
| z-lab/gemma-4-31B-it-DFlash | Drafter de 5 capas | No disponible | GGUF NVFP4/VTQ | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparados entre estas alternativas; los benchmarks publicados en este repositorio están truncados.

## Limitaciones y advertencias

- Sesgos: no documentados; al derivar de Gemma y de un ajuste "heretic", se esperan los sesgos del base, pero no hay evaluación publicada.
- Riesgo de alucinación: no evaluado en la información disponible.
- Contexto e idioma: longitud de contexto no confirmada; solo se verifica generación en inglés y coreano, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Licencia Gemma: impone condiciones de uso (política de uso prohibido de Google); revisar antes de uso comercial.
- Ejecución restringida: los pesos GGUF usan un formato propio de VTQ y motores Xceed; no hay confirmación de carga en llama.cpp u otros runners estándar.
- Ajuste uncensored: puede producir contenido que el modelo base rechazaría; requiere filtrado o moderación propia en producción.
- Requiere GPU Blackwell para la ruta NVFP4 nativa; en Ada u Hopper se aplican puentes de cuantización que pueden afectar al rendimiento y a la calidad.
- Correcciones y actualizaciones: repositorio con 0 likes y actualizado el 30 de diciembre de 2026; verificar los checksums de SHA256SUMS.txt antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai (plantilla): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FBX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ
- RunPod: https://runpod.io?ref=f5b5tjov
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

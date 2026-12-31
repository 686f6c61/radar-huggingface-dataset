# karwin7664/gemma-4-26B-A4B-it-FITQ-4.5bpw

## Resumen
`gemma-4-26B-A4B-it-FITQ-4.5bpw` es una cuantización de terceros del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por el usuario `karwin7664` con el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization). El checkpoint convierte el modelo base —un MoE multimodal con 26B parámetros totales y 4B activos, según la nomenclatura del ID— a una tasa efectiva de 4,50 bits por peso (bpw) y un tamaño de 15,95 GB, con el objetivo declarado de ejecutarse en 8 GiB de VRAM (referencia: NVIDIA GeForce RTX 3070, `sm_86`) con contexto de 64k y KV en `q8`.

Su relevancia práctica es de infraestructura: el formato `.fitq` se presenta como portable entre arquitecturas CUDA (`sm_70+`, `sm_80+`, `sm_89`, `sm_90a`, `sm_100a` y `sm_120a`) y Apple Metal, de modo que el mismo checkpoint sirve para Volta, Ampere, Ada, Hopper y Blackwell. Esto lo convierte en una alternativa para quien necesite desplegar un modelo de la familia Gemma 4 en hardware de gama media o consumer, siempre que use el ecosistema de motores CUDAXceed.

El modelo es un derivado de cuantización, no un entrenamiento nuevo: hereda la licencia `apache-2.0` del modelo ascendente y no publica datos propios de idiomas, benchmarks ni arquitectura interna más allá de lo que indica su nombre y su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de `google/gemma-4-26B-A4B-it`, con nomenclatura de modelo MoE (26B totales / 4B activos) y pipeline `image-text-to-text` |
| Parametros totales | 26B (según el identificador del modelo base; no confirmado en la model card) |
| Parametros activos | 4B (según el identificador del modelo base; no confirmado en la model card) |
| Longitud de contexto | 64k (contexto objetivo de la conversión) |
| Tipos de cuantizacion | FITQ 1.0 con trellis quantization, 4,50 bpw efectivos; KV cache en `q8`; perfil `--quality max` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (formato propietario FITQ 1.0; no safetensors ni GGUF) |
| Tamano del repositorio | 15,9 GB (15,95 GB según la suma de la conversión) |
| Libreria de inferencia | `fitq` / ecosistema CUDAXceed |
| Hardware objetivo | 8 GiB de VRAM; RTX 3070 8GB (`sm_86`) como referencia |
| Verificacion de integridad | `fitq verify PASS`, SHA-256 parcial `9803b9a8d24acedd2f6409fb...` en `SHA256SUMS.txt` |
| Fecha de publicacion | 2026-12-13 23:26:27 UTC |
| Descargas / likes | 58 descargas, 0 likes |

## Arquitectura y entrenamiento
Este checkpoint no entrena un modelo: es una conversión automática de `google/gemma-4-26B-A4B-it` realizada en lo que el autor denomina "EPYC2 FITQ Model Factory". La arquitectura subyacente es la del modelo Gemma 4 multimodal (`image-text-to-text`), con una configuración de mezcla de expertos coherente con la nomenclatura 26B-A4B, es decir, 26.000 millones de parámetros totales con unos 4.000 millones activos por token.

La innovación técnica del artefacto es la cuantización: FITQ 1.0 aplica una cuantización por trellis con 4,50 bpw efectivos, un perfil de calidad máximo y un objetivo de 64k de contexto con caché KV cuantizada en `q8`. El formato se declara determinista y portable en hardware, lo que permite reutilizar el mismo archivo en distintos objetivos CUDA y Metal sin reconvertir. No se publican en la model card datos sobre composición del dataset de entrenamiento, número de tokens, RLHF/DPO ni innovaciones de atención del modelo base.

## Capacidades
- Generación de texto conversacional con plantilla de instruct (`-it`) y pipeline declarado `image-text-to-text`, lo que implica entrada de imagen más texto.
- Procesamiento multimodal: comprensión conjunta de imagen y texto, según el `pipeline_tag` del repositorio.
- Contexto amplio de hasta 64k tokens, adecuado para conversaciones multi-turno largas y documentos extensos.
- Ejecución en GPUs de gama consumer con 8 GiB de VRAM mediante el runtime FITQ/CUDAXceed.
- Portabilidad de hardware entre Volta (`sm_70`), Ampere (`sm_80`/`sm_86`), Ada (`sm_89`), Hopper (`sm_90a`), Blackwell (`sm_100a`/`sm_120a`) y Apple Metal, según la especificación FITQ 1.0.
- No se documentan capacidades específicas de tool calling, function calling, razonamiento agéntico, matemáticas, código ni un modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso
- Despliegue multimodal en estaciones de trabajo con RTX 3070: el checkpoint está dimensionado para 8 GiB de VRAM con KV en `q8`, por lo que permite servir un modelo de 26B totales (4B activos) en hardware consumer que no podría cargar los pesos en precisión original.
- Asistentes sobre documentos e imágenes en contextos de 64k: la ventana de contexto objetivo facilita tareas de extracción de información, resumen de informes largos o análisis de capturas y diagramas combinados con texto extenso.
- Chat multi-turno con memoria larga: el perfil de 64k y la cuantización de la caché KV reducen el coste de conversaciones sostenidas sin truncar el historial.
- Prototipado de aplicaciones VLM antes de escalar a GPU de datacenter: el mismo archivo `.fitq` funciona en Ampere, Ada, Hopper y Blackwell, de modo que se puede desarrollar en una GPU local y mover el artefacto a un A100 o H100 sin reconvertir.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de un 4,50 bpw trellis frente al modelo base en tareas de visión y lenguaje.
- Inferencia en flotas heterogéneas: la portabilidad declarada entre `sm_70` y `sm_120a` simplifica el reparto de cargas entre máquinas antiguas (V100) y nuevas (RTX 50, B200) usando un único artefacto.
- Uso en Apple Silicon vía Metal: el formato se declara portable a Metal, lo que abre la opción de ejecución local en portátiles Mac para tareas de análisis de imagen y texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM objetivo declarada: 8 GiB (perfil de referencia NVIDIA GeForce RTX 3070 8GB, `sm_86`), con caché KV en `q8` y contexto de 64k.
- Tamaño en disco del repositorio: 15,9 GB, correspondiente al checkpoint `.fitq` a 4,50 bpw.
- GPU compatibles según la documentación del autor: Volta (`sm_70`: V100, Titan V), Ampere (`sm_80`/`sm_86`: A100, RTX 30), Ada (`sm_89`: RTX 40, L40S, RTX 6000 Ada), Hopper (`sm_90a`: H100, H200, GH200), Blackwell (`sm_100a`/`sm_120a`/`sm_121a`: B200, B300, RTX PRO 6000, RTX 50, DGX Spark) y Apple Metal.
- Cabe en GPU consumer: sí, con el objetivo de 8 GiB en una RTX 3070; no se especifican requisitos para tarjetas de 6 GiB o menos.
- Opciones de despliegue: motores del ecosistema CUDAXceed (`CUDAXceed` como hub, más foros por arquitectura: AmpereXceed, TuringXceed, AdaXceed, HopperXceed, VoltaXceed, BlackwellXceed) y la herramienta `fitq-Volta` para cuantizar y verificar. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor afirma que el modelo corre a velocidad nativa de Tensor Core con CUDAXceed v1.1.0, pero no aporta cifras.
- Despliegue en la nube: la model card incluye plantillas de despliegue en un clic para Vast.ai y RunPod.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `karwin7664/gemma-4-26B-A4B-it-FITQ-4.5bpw` | 26B totales / 4B activos | 64k | `.fitq` (4,50 bpw) | Apache 2.0 | Cuantización de terceros verificada con `fitq verify PASS`, objetivo 8 GiB |
| `google/gemma-4-26B-A4B-it` (modelo base) | 26B totales / 4B activos | No disponible | Pesos originales del upstream | Apache 2.0 | Referencia de calidad; tamaño y requisitos de VRAM mayores |
| Otras cuantizaciones de Gemma 4 26B-A4B | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | No se dispone de información sobre checkpoints comparables en la búsqueda |

## Limitaciones y advertencias
- Es un derivado de cuantización: la cuantización a 4,50 bpw introduce pérdida de calidad frente al modelo base, cuyo impacto no se documenta con métricas.
- Dependencia del ecosistema CUDAXceed/FITQ: el formato `.fitq` no es safetensors ni GGUF, por lo que no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin herramientas de conversión.
- Idiomas no documentados: la model card no declara cobertura lingüística, lo que impide garantizar calidad fuera de los idiomas del modelo upstream.
- Sin benchmarks propios: no hay evidencias publicadas de rendimiento en MMLU, HumanEval, GSM8K ni tareas de visión, ni de latencia o throughput.
- Licencia y atribución: el autor declara `apache-2.0` heredada de `google/gemma-4-26B-A4B-it`; conviene verificar los términos completos del modelo upstream antes de uso comercial en producción.
- Trazabilidad e integridad: existe verificación `fitq verify PASS` y un `SHA256SUMS.txt`, pero el SHA mostrado en la model card está truncado.
- Popularidad limitada: 58 descargas y 0 likes en la fecha de consulta, con escasa validación comunitaria.
- La model card está mezclada con contenido promocional multilingüe y patrocinio (Vast.ai, RunPod); ese material no debe considerarse documentación técnica del modelo.
- La model card publicada está truncada en el punto visible ("...deterministic and **h"), por lo que puede haber requisitos adicionales no recogidos aquí.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/gemma-4-26B-A4B-it-FITQ-4.5bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor del ecosistema: https://x.com/CudaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ (fitq-Volta): https://github.com/wjsghk7664/fitq-Volta
- Especificación del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Plantilla de despliegue cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2Fgemma-4-26B-A4B-it-FITQ-4.5bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- Patrocinio: https://github.com/sponsors/wjsghk7664

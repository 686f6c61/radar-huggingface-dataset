# karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw

## Resumen

VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw es una cuantización GGUF v3 de 3,1 bits por peso (bpw) realizada con el cuantizador VTQ 1.0 sobre el modelo multimodal Hy4.1-flash-Abliterated, derivado a su vez de tencent/Hy4.1-flash mediante una variante "abliterated" (eliminación de mecanismos de rechazo) publicada por mazinb. El modelo pertenece a la familia Hy4.1-flash de Tencent, con arquitectura MoE multimodal (image-text-to-text) y aproximadamente 155.577 millones de parámetros totales según los metadatos del Hub.

La ficha corresponde a una conversión de terceros (autor karwin7664) distribuida en cuatro shards GGUF que suman 66,40 GB (61,84 GiB), con backbone MLA/dense en Q8_0 y embeddings y head en BF16. El objetivo es ejecutar el modelo en GPUs NVIDIA de arquitecturas antiguas y modernas (Volta, Turing, Ampere, Ada, Hopper y Blackwell) mediante los motores CUDAXceed/VoltaXceed y sus forks por arquitectura.

Su relevancia es práctica: permite desplegar un MoE multimodal de ~155B en un único nodo GPU con un footprint inferior al de los pesos completos en BF16, a costa de una licencia restrictiva (tencent-hy-license) y de los riesgos asociados a los modelos "abliterated" y a las cuantizaciones agresivas de 3,1 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con backbone MLA/dense; familia Hy4.1-flash |
| Parametros totales | 155.577.737.805 (~155,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 3,1 bpw; backbone MLA/dense en Q8_0; embeddings y head en BF16 |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | tencent-hy-license (etiquetada como "other") |
| Formato de pesos | GGUF v3, 4 shards (66,40 GB / 61,84 GiB) |

## Arquitectura y entrenamiento

La model card no detalla la composición del entrenamiento ni la arquitectura interna más allá de las etiquetas: se indica que es un modelo MoE multimodal de la familia Hy4.1-flash con backbone MLA/dense, y que esta publicación es una cuantización sin calibración (calibration-free) realizada con la herramienta VTQ 1.0 en modo `tiers 3.1bpw`. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO. Tampoco se documenta el proceso de "abliteration" aplicado por mazinb sobre el modelo base.

El resultado de la conversión conserva el backbone MLA/dense en Q8_0 y mantiene embeddings y head en BF16, lo que explica el tamaño de 66,40 GB para un modelo de 155,6 B de parámetros. La conversión se verificó con comprobaciones independientes de cabecera GGUF v3, alineación, escalas de bloque finitas y no nulas, y un fichero `SHA256SUMS.txt`. La receta declarada es `convert_hy41_abliterated_vtq.py --mode tiers --tiers 3.1bpw --source-repo mazinb/Hy4.1-flash-Abliterated`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text), es decir, entrada multimodal con imágenes.
- Razonamiento y generación de código y matemáticas: no documentado explícitamente en la model card; disponible solo de forma genérica por pertenecer a la familia Hy4.1-flash.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües limitadas a inglés, coreano, chino y japonés.
- Variante "abliterated": se ha eliminado el comportamiento de rechazo típico de modelos alineados, lo que cambia el perfil de respuestas.
- Modo "thinking" o etiquetas think: no disponible en la información.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imagen y texto, por lo que puede gestionar conversaciones en las que el usuario adjunta capturas, fotos de productos o documentos escaneados; su naturaleza MoE permite servir varias conversaciones concurrentes en un nodo GPU con 66 GB de pesos.
- Análisis de documentos con imágenes en inglés, coreano, chino o japonés: extracción de información de capturas y páginas escaneadas en esos cuatro idiomas, sin depender de un pipeline OCR separado.
- Automatización de soporte técnico con capturas de error: el usuario envía una captura de pantalla y el modelo describe el error y propone pasos de resolución, manteniendo el contexto de la conversación.
- Evaluación de contenido sin filtros en investigación: al ser una variante abliterated, resulta adecuado para estudios de seguridad y alineación que necesitan medir el comportamiento del modelo sin mecanismos de rechazo, siempre que se cumpla la licencia.
- Despliegue en infraestructura con GPUs Volta o Turing: la existencia de forks específicos (VoltaXceed, TuringXceed) permite ejecutar el modelo en V100, Titan V, T4 o 2080 Ti, hardware que los motores modernos suelen dejar fuera.
- Prototipado de asistentes multimodales en local: con 61,84 GiB de pesos repartidos en cuatro shards, es posible cargar el modelo en un servidor con una o varias GPUs de gran memoria para pruebas internas antes de pasar a la versión completa.
- Clasificación y moderación de imágenes con texto asociado: el pipeline image-text-to-text permite etiquetar imágenes acompañadas de descripciones en los cuatro idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 61,84 GiB (66,40 GB) en disco; en GPU se necesita al menos esa cantidad más la caché KV y buffers de activación, por lo que el mínimo práctico ronda los 70-80 GB de VRAM.
- GPU recomendadas: H100 SXM5/PCIe/NVL, H200, GH200 (HopperXceed); B200, B300, RTX PRO 6000, RTX 50 y DGX Spark (BlackwellXceed); A100 y RTX 30 (AmpereXceed); L40S y RTX 6000 Ada (AdaXceed); V100 y Titan V (VoltaXceed); Quadro RTX 6000/8000, 2080 Ti y T4 (TuringXceed).
- Cabe en consumer GPU: no en una sola tarjeta de consumo; requiere reparto entre varias GPUs o una GPU profesional de gran memoria. En RTX 4090 (24 GB) no cabe.
- Opciones de despliegue: CUDAXceed (hub unificado) y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed); el formato es GGUF v3, por lo que en teoría es compatible con motores GGUF, aunque la model card solo documenta CUDAXceed/VoltaXceed y requiere el repo complementario `karwin7664/VX-Hy4.1-flash-Abliterated-Shared`.
- Latencia y throughput estimados: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw | ~155,6 B (MoE) | no disponible | tencent-hy-license | GGUF v3, 3,1 bpw, 66,40 GB | Cuantización de terceros, abliterated, multimodal |
| mazinb/Hy4.1-flash-Abliterated | no disponible | no disponible | tencent-hy-license | pesos originales | Modelo base de esta cuantización, sin cuantizar |
| tencent/Hy4.1-flash | no disponible | no disponible | tencent-hy-license | pesos originales | Modelo upstream original, con alineación estándar |
| karwin7664/VX-Hy4.1-flash-Abliterated-Shared | no disponible | no disponible | no disponible | no disponible | Repo complementario requerido por CUDAXceed/VoltaXceed |

## Limitaciones y advertencias

- La variante "abliterated" elimina los mecanismos de rechazo del modelo original; en producción puede generar contenido que el modelo base rechazaría.
- La cuantización a 3,1 bpw es agresiva y puede degradar la calidad respecto a los pesos originales; no se han publicado benchmarks que cuantifiquen la pérdida.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados limitados a inglés, coreano, chino y japonés; el castellano no está entre ellos.
- La licencia tencent-hy-license es restrictiva y no equivale a una licencia open source estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- El despliegue depende de CUDAXceed y sus forks, y de un repositorio complementario (`Shared`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El tamaño del repo (66,4 GB) exige infraestructura con suficiente VRAM o reparto multi-GPU.
- Modelo publicado por un tercero (karwin7664) con 651 descargas y 1 like en el momento de la consulta; la trazabilidad del proceso de cuantización y abliteration es limitada.
- No se dispone de datos sobre longitud de contexto, parámetros activos ni rendimiento medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw
- Modelo base abliterated: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo upstream: https://huggingface.co/tencent/Hy4.1-flash
- Repo complementario: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-Shared
- CUDAXceed (hub principal): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

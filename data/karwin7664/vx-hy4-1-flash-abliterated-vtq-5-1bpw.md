# karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw

## Resumen

VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw es una cuantización GGUF v3 del modelo multimodal Hy4.1-flash-Abliterated, publicada por el usuario karwin7664 bajo la librería cudaxceed. Se trata de una conversión de 5,1 bits por peso (VTQ 1.0, sin calibración) del modelo base mazinb/Hy4.1-flash-Abliterated, derivado a su vez de tencent/Hy4.1-flash, con el backbone MLA y las capas densas en Q8_0 y los embeddings y la cabeza de salida en BF16. El resultado se distribuye en seis shards GGUF con un total de 103,55 GB (96,44 GiB).

El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con 155.577.737.805 parámetros totales en los metadatos del Hub, y capacidades de entrada imagen-texto a texto (pipeline image-text-to-text). Es relevante porque ofrece una ruta de inferencia sobre GPU NVIDIA de distintas generaciones (Volta, Turing, Ampere, Ada, Hopper y Blackwell) mediante los motores CUDAXceed y VoltaXceed, evitando el coste de memoria de los pesos en BF16 originales.

La model card está redactada en inglés, coreano, chino y japonés, y no incluye datos de entrenamiento, benchmarks ni detalles de arquitectura más allá de la etiqueta MoE. Toda la información disponible se limita a los metadatos del Hub y a la descripción de la receta de conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con backbone MLA y capas densas |
| Parámetros totales | 155.577.737.805 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | VTQ 1.0 a 5,1 bpw (Q8_0 en backbone MLA y capas densas; BF16 en embeddings y cabeza de salida) |
| Idiomas soportados | inglés, coreano, chino, japonés |
| Licencia | other (tencent-hy-license) |
| Formato de pesos | GGUF v3, seis shards de ~19 GB cada uno; repositorio compartido karwin7664/VX-Hy4.1-flash-Abliterated-Shared |

## Arquitectura y entrenamiento

El modelo es una cuantización de un modelo base etiquetado como MoE y multimodal (image-text-to-text) que proviene de tencent/Hy4.1-flash, pasando por la versión "abliterated" de mazinb. La cuantización se realizó con la herramienta VTQ 1.0 (calibration-free, GGUF v3, vector/lattice), empleando el modo `tiers` a 5,1 bpw con `Q8_0` para el backbone MLA y las capas densas y `BF16` para los embeddings y la cabeza de salida. La receta exacta es `convert_hy41_abliterated_vtq.py --mode tiers --tiers 5.1bpw --source-repo mazinb/Hy4.1-flash-Abliterated`.

La verificación de integridad incluye comprobación de cabecera GGUF v3, alineamiento y escalas de bloque finitas y no nulas en todos los archivos, más un archivo `SHA256SUMS.txt`. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni de si hubo fases de RLHF o DPO. El calificativo "abliterated" indica que la versión base de la que deriva fue sometida a un proceso de eliminación de direcciones de rechazo (abliteration), aunque no se detalla la metodología.

## Capacidades

- Generación de texto multimodal: entrada imagen-texto a texto, según el pipeline tag `image-text-to-text`.
- Conversación multi-turno (etiqueta `conversational`).
- Modo sin censura ("uncensored"): el modelo base está abliterated, lo que reduce los rechazos ante peticiones que el modelo original podría declinar.
- Soporte de arquitectura MoE: se activa solo un subconjunto de expertos por token, aunque el número de parámetros activos no está disponible.
- Idiomas: inglés, coreano, chino y japonés.
- Compatibilidad con endpoints estándar (`endpoints_compatible`) y ejecución con CUDAXceed v1.1.0 y sus bifurcaciones (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed).
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imágenes y texto en la misma conversación, lo que permite a un bot de soporte recibir capturas de pantalla del usuario, diagnosticar errores visuales y responder en inglés, coreano, chino o japonés con una única pila de inferencia.
- Procesamiento de documentos escaneados: al soportar entrada imagen-texto, se puede emplear para extraer datos estructurados de facturas, formularios o recibos enviados como imagen, integrándolo en un pipeline de extracción de datos.
- Inferencia en hardware NVIDIA heredado: gracias a las bifurcaciones para Volta (V100) y Turing (T4, 2080 Ti), el modelo puede ejecutarse en infraestructuras antiguas donde no es viable instalar modelos multimodales de 155.000 millones de parámetros en BF16.
- Investigación sobre alineación y censura: al ser una versión abliterated, es útil para estudiar el comportamiento de modelos sin los mecanismos de rechazo introducidos por el alineamiento, en entornos controlados.
- Servicio multimedia conversacional: el pipeline `image-text-to-text` permite construir asistentes que responden preguntas sobre imágenes en un chat multi-turno con el contexto acumulado de la conversación.
- Evaluación comparativa de cuantizaciones: el repositorio incluye checksums SHA-256, verificación de cabeceras y escalas, lo que lo hace idóneo como caso de estudio para comparar el comportamiento de VTQ 1.0 a 5,1 bpw frente a cuantizaciones convencionales Q4 o Q8.
- Despliegue en clústeres con GPU homogéneas: al cubrir desde `sm_61` hasta `sm_121a`, el mismo modelo puede servirse en flotas mixtas de A100, H100, RTX 40 y RTX 50 sin reconvertir los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo ocupa 103,55 GB en disco (96,44 GiB) repartidos en seis shards GGUF; para cargarlo completo en VRAM se necesita al menos esa cantidad, lo que exige GPU de 80 GB como mínimo (una sola A100 80GB no alcanza a contener la totalidad de los pesos, por lo que se necesitan al menos dos A100 80GB o una H100 con NVL).
- GPU compatibles declaradas por la model card: Volta (V100, Titan V), Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100 SXM5, H100 PCIe, H100 NVL, H200, GH200) y Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark).
- Consumer GPU: no es viable cargar los 96,44 GiB en una única tarjeta consumer; se descarta su uso en RTX 4090 (24 GB), 4080 o modelos similares, salvo recurriendo a offload parcial, no documentado.
- Opciones de despliegue: el autor recomienda CUDAXceed v1.1.0 y sus bifurcaciones por arquitectura; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI. Existe plantilla de despliegue en Vast.ai y RunPod.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw | 155.577.737.805 (MoE) | no disponible | tencent-hy-license | GGUF v3 cuantizado (VTQ 1.0 5,1 bpw) | Este modelo; sin censura; multimodal |
| mazinb/Hy4.1-flash-Abliterated | no disponible | no disponible | no disponible | pesos originales (no cuantizados) | Modelo base del que deriva esta cuantización |
| tencent/Hy4.1-flash | no disponible | no disponible | tencent-hy-license | no disponible | Modelo original antes del abliteration |

No se dispone en la información proporcionada de las especificaciones detalladas de los modelos comparables ni de benchmarks que permitan una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos concretos, pero el proceso de abliteration puede alterar la distribución de respuestas y hacer que el modelo genere contenido que el original rechazaría.
- Riesgo de alucinación: no está evaluado en la información disponible; como en todo modelo de 155.000 millones de parámetros sin benchmarks publicados, debe validarse antes de producción.
- Contexto e idioma: no se indica la longitud de contexto (frecuente en modelos MoE de este tamaño) y solo se declaran inglés, coreano, chino y japonés; el castellano no figura entre los idiomas soportados.
- Licencia: `tencent-hy-license` (licencia de Tencent, no es una licencia permisiva estándar); su uso comercial requiere la revisión del texto de la licencia adjunta en el repositorio (`LICENSE`, 13.942 bytes).
- Producción: no se ofrecen benchmarks ni curvas de calidad tras la cuantización, por lo que el impacto de 5,1 bpw frente al modelo original en BF16 no está cuantificado. El autor recomienda su propio motor CUDAXceed, lo que añade dependencias no estándar.
- Peso en disco de 103,55 GB: inviable en estaciones de trabajo con menos de 80 GB de VRAM; requiere hardware de servidor o configuraciones multi-GPU no documentadas aquí.
- La model card está en inglés, coreano, chino y japonés; no hay documentación en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw
- Modelo base abliterated: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo original: https://huggingface.co/tencent/Hy4.1-flash
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Bifurcación VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Bifurcación TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Bifurcación AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Bifurcación AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Bifurcación HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Bifurcación BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Plantilla cloud GPU: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Hy4.1-flash-Abliterated-VTQ-5.1bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov

# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B (meta-models), publicada por karwin7664. Se trata de una variante de 4,125 bits por peso (bpw) generada con el cuantizador VTQ 1.0, un esquema de cuantización vectorial/lattice sin calibración diseñado específicamente para aprovechar los Tensor Cores FP16 (m8n8k4) de las GPU NVIDIA Volta (sm_70), como la Tesla V100. El paquete incluye tres archivos: el backbone de texto de 30B, un drafter especulativo DFlash-2 de 5 capas y el proyector de visión mmproj de 50 capas, lo que permite ejecutar un pipeline image-text-to-text completo.

El problema que resuelve es la inferencia de un modelo de 30B parámetros con visión en una sola GPU de 16 GB (Tesla V100) manteniendo el 100 % de los pesos de texto en VRAM, con 14,87 de 15,21 GiB ocupados y 0 % de offload. Según la model card, alcanza hasta 362,9 tok/s en decodificación sin pérdida y 1462,8 tok/s en prefill puro gracias a la decodificación especulativa DFlash-2 y al mapeo nativo de VTQ sobre Tensor Cores Volta.

Es relevante ahora porque demuestra una vía práctica de cuantización agresiva (4,125 bpw, 13,39 GiB para el backbone) con SQNR medio de 22,33 dB, orientada a infraestructura Volta que suele quedar fuera del soporte nativo de los motores mainstream, y porque el autor mantiene un ecosistema completo de motores de inferencia (CUDAXceed y sus forks por arquitectura) y la herramienta de cuantización VTQ. La licencia del modelo es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text); modelo base Muse-Glimmer-1.5-30B, con torre de visión de 50 capas (mmproj) y drafter especulativo DFlash-2 de 5 capas |
| Parámetros totales | 2.772.159.744 según metadatos del Hub (el nombre del modelo indica 30B; no disponible la cifra exacta del modelo base) |
| Parámetros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 32K (mencionado para la KV cache INT8; no disponible como límite oficial del modelo base) |
| Tipos de cuantización | VTQ_T4 (4,125 bpw) para backbone y drafter; VTQ_T5 y Q8_0 para mmproj; soporta además cuantizaciones estándar GGUF |
| Idiomas soportados | No disponible (el modelo utiliza etiquetas multilingües en la documentación del autor, pero no se especifican idiomas del modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (contenedor v3 de VTQ) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal (pipeline image-text-to-text) de la familia Muse-Glimmer-1.5 de meta-models. La cuantización aquí publicada conserva la arquitectura original y añade tres componentes cuantizados: el backbone de texto (13,39 GiB, cuantización All-VTQ_T4 a 4,125 bpw con SQNR medio de 22,33 dB), el proyector de visión mmproj de 50 capas (VTQ_T5, SQNR de 28,36 dB) y el drafter especulativo DFlash-2 de 5 capas (VTQ_T4 + Q8_0, 1,39 GiB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica destacada es la cuantización VTQ (Vector/Lattice Quantization) 1.0, sin calibración, que mapea directamente los pesos cuantizados a los Tensor Cores FP16 (m8n8k4) de Volta. El autor reporta sobre V100 mejoras de prefill del 27-55 % y de decodificación del 25-35 %, junto con un SQNR superior, en comparación con Q4_K o FITQ-128. El drafter DFlash-2 habilita decodificación especulativa, y el conjunto se integra con la KV cache INT8 de 32K para caber íntegro en 16 GB. Para su ejecución se proporciona el motor VoltaXceed-Dense (vxd v0.1.1) y, de forma más amplia, el hub CUDAXceed con forks para sm_61 a sm_121a.

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline image-text-to-text).
- Razonamiento multimodal: entrada conjunta de texto e imagen, salida en texto.
- Decodificación especulativa mediante el drafter DFlash-2 incluido.
- Soporte de KV cache INT8 para contextos de hasta 32K.
- Ejecución en una sola GPU Volta de 16 GB con el 100 % del texto en VRAM.
- Compatibilidad declarada con motores de inferencia CUDAXceed por familia de GPU (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (la documentación del autor está traducida a varios idiomas, pero no equivale a idiomas del modelo).
- Capacidad de visión: sí, mediante el proyector mmproj cuantizado a VTQ_T5 (28,36 dB SQNR).

## Casos de uso

- Atención visual automatizada sobre documentación: el modelo combina entrada de imagen y texto con 32K de contexto, lo que permite procesar capturas de pantalla o documentos escaneados y responder preguntas sobre su contenido en una sola pasada.
- Despliegue en hardware Volta legado: equipos con Tesla V100 de 16 GB pueden servir un modelo multimodal de 30B sin offload gracias a la cuantización VTQ_T4 y al motor nativo VoltaXceed-Dense.
- Generación de descripciones y metadatos de imágenes en lote: el prefill medido de hasta 1462,8 tok/s permite procesar lotes de imágenes con latencia baja, adecuado para indexar catálogos visuales.
- Servicio conversacional con imágenes de entrada: la decodificación de hasta 362,9 tok/s con el drafter DFlash-2 da respuestas ágiles en diálogos multi-turno donde el usuario adjunta imágenes.
- Prototipado de pipelines VLM en entornos de investigación con GPUs de 16 GB, validando prompts y configuraciones antes de escalar a hardware Hopper o Blackwell.
- Inferencia de bajo coste en instancias cloud de V100: la model card enlaza despliegues de 1 clic en Vast.ai y RunPod con plantillas preconfiguradas para el modelo y el motor CUDAXceed.
- Experimentación con cuantización vectorial: el paquete incluye drafter y proyector en distintos niveles VTQ (T4, T5), útil para medir el compromiso entre SQNR, tamaño y velocidad en arquitecturas sm_70.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones del autor en una Tesla V100 de 16 GB, con el motor VoltaXceed-Dense y la configuración indicada:

| Medición | Valor |
|---|---|
| Decodificación (lossless, con drafter DFlash-2) | Hasta 362,9 tok/s |
| Prefill puro | Hasta 1462,8 tok/s |
| Ocupación de VRAM (texto 30B + DFlash-2 + KV cache INT8 32K) | 14,87 / 15,21 GiB (0 % offload de texto) |
| SQNR medio (backbone VTQ_T4, 4,125 bpw) | 22,33 dB |
| SQNR (proyector mmproj VTQ_T5) | 28,36 dB |
| Tamaño del backbone | 13,39 GiB |
| Tamaño del drafter | 1,39 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 14,87 GiB de 15,21 GiB usados según el autor con texto 30B, drafter DFlash-2 y KV cache INT8 de 32K, es decir, aproximadamente 16 GB.
- GPU recomendadas: Tesla V100 (sm_70, 12/16/32 GB) es el objetivo nativo, y en particular la V100 de 16 GB. También están soportadas otras familias mediante los forks de CUDAXceed: Turing (sm_75), Ampere A100/RTX 30 (sm_80/86), Ada RTX 40/L40S (sm_89), Hopper H100/H200 (sm_90a) y Blackwell (sm_100a a sm_121a).
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 16 GB de VRAM (por ejemplo, RTX 4080/4090 de 16/24 GB) usando el fork AdaXceed-Dense o el hub CUDAXceed. En Volta se recomienda usar VTQ nativo en lugar de Q4_K o FITQ-128.
- Opciones de despliegue: motor VoltaXceed-Dense (vxd v0.1.1) como motor nativo para Volta; hub CUDAXceed con forks por arquitectura; gadget de cuantización VTQ; despliegue en cloud mediante Vast.ai y RunPod según la model card. La compatibilidad con llama.cpp, Ollama, vLLM o TGI no está declarada en la información proporcionada.
- Latencia y throughput: hasta 362,9 tok/s en decodificación y 1462,8 tok/s en prefill puro en Tesla V100 de 16 GB, según las mediciones del autor. No se dispone de datos de latencia p50/p99 ni de throughput por lote.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados, ni de resultados de benchmarks del modelo base para contrastar. Comparativa básica con el modelo sin cuantizar y con alternativas de cuantización habituales del mismo ecosistema:

| Modelo / variante | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw | 30B (2.772.159.744 según el Hub) | 32K (con KV cache INT8) | Hasta 362,9 tok/s decodificación y 1462,8 tok/s prefill en V100 16 GB | Apache-2.0 | Hugging Face, 7.790 descargas |
| Muse-Glimmer-1.5-30B (base, FP16/BF16) | 30B | No disponible | No disponible | No disponible | No disponible |
| Misma familia en Q4_K o FITQ-128 | 30B | No disponible | Prefill 27-55 % menor y decodificación 25-35 % menor en Volta según el autor | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación: no se ha publicado información específica; al ser un modelo multimodal de 30B cuantizado a 4,125 bpw con SQNR medio de 22,33 dB, puede introducir degradación adicional frente al modelo base sin cuantizar. No se ha evaluado la caída de calidad con benchmarks.
- Cuantización agresiva: 4,125 bpw es una compresión alta; el único indicador de fidelidad publicado es el SQNR, que no equivale directamente a calidad de tarea.
- Contexto: la longitud de 32K está asociada a la configuración de KV cache INT8; no se confirma el límite oficial del modelo base.
- Idiomas: no disponibles; no se puede asumir cobertura de español ni de idiomas concretos sin verificación.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia. La licencia del modelo base no se detalla en la información disponible, por lo que conviene verificarla antes de producción.
- Dependencia de motores propios: la ejecución nativa requiere el ecosistema CUDAXceed/VoltaXceed-Dense y El cuantizador VTQ. La compatibilidad con motores estándar como llama.cpp o vLLM no está declarada.
- Hardware: el diseño está optimizado para sm_70; en otras arquitecturas el rendimiento puede variar y el autor advierte de usar VTQ y no Q4_K/FITQ-128 en Volta.
- Sesgos: no se dispone de análisis de sesgo del modelo base ni de la cuantización.
- Advertencia de despliegue: la model card enlaza servicios externos (Vast.ai, RunPod con enlaces de referencia y patrocinio); se recomienda verificar términos, privacidad y costes antes de usar en producción.
- Enlaces de referencia: los bucks de despliegue incluyen parámetros de afiliación; conviene desactivarlos si no se desea atribución.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw
- Hugging Face (README en coreano): https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw/blob/main/README.ko.md
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense (motor nativo Volta): https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VoltaXceed (MoE + denso): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud y requisitos de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- X (Twitter) del autor: https://x.com/CudaXceed
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B

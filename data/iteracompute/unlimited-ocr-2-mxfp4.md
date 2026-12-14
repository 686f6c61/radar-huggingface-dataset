# IteraCompute/Unlimited-OCR-2-MXFP4

## Resumen

Unlimited-OCR-2-MXFP4 es una cuantización de precisión mixta en formato OCP MXFP4 del modelo baidu/Unlimited-OCR-2, un modelo multimodal de tipo image-text-to-text especializado en OCR y parseo de documentos con horizonte ilimitado. Lo publica IteraCompute, un tercero independiente, no Baidu, y se distribuye bajo licencia MIT. El modelo base emplea una arquitectura MoE con atención dispersa SR-SWA (Self-Routing Sliding Window Attention) y DASH, con un contexto YARN de 128K tokens y aproximadamente 0,5B de parámetros activos.

El problema que resuelve esta build es el coste de memoria del modelo original: reduce el peso de los safetensors de 6,23 GiB en BF16 a 2,88 GiB, un 53,8% menos, manteniendo en BF16 nativo el codificador visual DeepEncoder, los routers MoE, los expertos compartidos y las atenciones. Esto permite ejecutar un OCR de documentos de gama alta en GPUs de consumo de 4-8 GB, como RTX 3060, 3090, 4070, 4090, 5070 o 5090, y también en servidores Ampere/Hopper mediante Marlin W4A16 en vLLM, además de en hardware AMD con ROCm.

Es relevante ahora porque demuestra que el formato estándar compressed-tensors con MXFP4 puede aplicarse a un MoE multimodal sin degradar gravemente la fidelidad de reconstrucción: reporta un SQNR medio de 19,373 dB y mínimo de 19,06 dB sobre 2.115 matrices cuantizadas. La build está pensada para vLLM y también menciona SGLang, y mantiene trazabilidad completa con SHA256SUMS, quantization-run.json y validación estructural previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal con DeepEncoder (vision_model, sam_model, projector), atención SR-SWA y DASH sparse attention, 11 routers MoE y 11 expertos compartidos |
| Parámetros totales | no disponible |
| Parámetros activos | aproximadamente 0,5B (según la model card del autor) |
| Longitud de contexto | 128K tokens (YARN) |
| Tipos de cuantización | MXFP4 W4A16 con escalas E8M0 por bloque de 32 elementos; tensores protegidos en BF16 nativo |
| Idiomas soportados | inglés y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors con compressed-tensors (1 shard, 4.934 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos. La parte visual la forma el DeepEncoder, compuesto por vision_model, sam_model y projector, que se conserva íntegramente en BF16. El cuerpo lingüístico alterna bloques de self-attention con DASH sparse attention y utiliza 11 routers MoE junto con 11 expertos compartidos, todos ellos preservados en BF16 nativo en esta cuantización. La atención SR-SWA permite un horizonte de contexto largo, aquí configurado a 128K tokens mediante YARN.

La cuantización de IteraCompute aplica MXFP4 únicamente a las 2.115 matrices de FFN y de expertos enrutados. Para cada bloque de 32 elementos se realiza una búsqueda de exponente E8M0 entre tres candidatos, floor(log2(amax/6)) con desplazamientos de -1, 0 y +1, minimizando el error cuadrático de reconstrucción. El resultado se reporta con SQNR medio de 19,373 dB y mínimo de 19,06 dB. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal a partir de imágenes y documentos (pipeline image-text-to-text).
- OCR y parseo de documentos con horizonte largo gracias a los 128K tokens de contexto.
- Procesamiento de documentos complejos con atención dispersa DASH y SR-SWA.
- Soporte bilingüe inglés y chino.
- Integración con vLLM y SGLang para despliegue en producción.
- Ejecución en GPUs de consumo y en aceleradores AMD vía ROCm.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión general, audio: no disponible en la información proporcionada.

## Casos de uso

- Digitalización masiva de archivos: el modelo puede procesar documentos de muchas páginas en una sola pasada gracias a su contexto de 128K tokens, lo que evita trocear PDFs largos y perder coherencia entre secciones.
- Extracción de datos estructurados de facturas y formularios: al ser un modelo image-text-to-text, se le puede pedir que devuelva campos concretos en JSON a partir de la imagen del documento, integrándolo en un pipeline de contabilidad.
- Procesamiento en el borde o en estaciones de trabajo modestas: con 2,88 GiB de pesos, cabe en GPUs de 4-6 GB como la RTX 3060 o la RTX 4070, lo que permite desplegar OCR local sin depender de la nube.
- Digitalización de documentos en chino e inglés: el soporte bilingüe lo hace adecuado para organismos que manejan documentación en ambos idiomas sin cambiar de modelo.
- Servicio de OCR como API interna: desplegado con vLLM en un servidor con A100, L40S o H100 usando Marlin W4A16, puede atender peticiones concurrentes con menor huella de VRAM que la versión BF16.
- Investigación en cuantización: sirve como caso de estudio reproducible de MXFP4 sobre un MoE multimodal, con métricas de SQNR y scripts de validación incluidos, útil para comparar formatos de cuantización.
- Procesamiento por lotes en hardware AMD: gracias al soporte ROCm, puede ejecutarse en Instinct para pipelines de digitalización a gran escala en infraestructura no NVIDIA.
- Análisis de documentos con contexto largo: contratos o expedientes de decenas de páginas pueden analizarse en una única ventana, permitiendo preguntas sobre el documento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (MoE, 2.115 matrices) | 19,373 dB |
| SQNR mínimo | 19,06 dB |
| Reducción de peso vs BF16 | 53,8% (6,23 GiB a 2,88 GiB) |
| Tensores cuantizados | 2.115 matrices FFN y expertos enrutados |
| Tensores en BF16 nativo | DeepEncoder, atenciones, expertos compartidos, routers, embed_tokens, lm_head, RMSNorms (1,67 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GiB solo para pesos; con caché KV para 128K tokens el requisito sube, y la model card sitúa el modelo BF16 en 12-16 GB o más con caché larga.
- GPUs de consumo compatibles: RTX 3060 (4-6 GB), RTX 3090, RTX 4070, RTX 4090, RTX 5070 y RTX 5090, según la model card.
- Servidores: A100, L40S y H100 mediante Marlin W4A16 en vLLM.
- AMD: soporte ROCm en Instinct.
- Despliegue: vLLM (librería principal) y SGLang; el formato compressed-tensors con Marlin está orientado a estos motores.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Peso | Contexto | SQNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Unlimited-OCR-2-MXFP4 | 2,88 GiB | 128K | 19,373 dB | MIT | Hugging Face |
| IteraCompute/Unlimited-OCR-2-NVFP4 | aproximadamente 2,95 GiB | 128K | aproximadamente 20,5 dB | MIT | Hugging Face |
| baidu/Unlimited-OCR-2 (BF16) | 6,23 GiB | 128K | referencia | MIT | Hugging Face |

No se dispone de información sobre otros modelos OCR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; el rendimiento en otros idiomas no está documentado.
- La cuantización MXFP4 introduce pérdida de fidelidad: el SQNR mínimo de 19,06 dB implica que algunas matrices tienen mayor error de reconstrucción que la media.
- No hay benchmarks de calidad OCR publicados para esta build, por lo que no puede garantizarse que el rendimiento en tareas reales sea equivalente al BF16.
- El modelo base puede alucinar contenido en documentos de baja calidad o con layouts atípicos; no se han publicado evaluaciones de tasa de alucinación.
- El contexto de 128K requiere caché KV considerable, lo que puede superar la VRAM de GPUs de 4 GB en documentos muy largos.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base baidu/Unlimited-OCR-2 antes de uso comercial.
- El repositorio tiene pocas descargas (44) y ningún like en el momento de la consulta, lo que limita la validación comunitaria.
- La build depende de vLLM y del soporte de compressed-tensors con Marlin; otros motores pueden no cargarla correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Unlimited-OCR-2-MXFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/Unlimited-OCR-2-NVFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/

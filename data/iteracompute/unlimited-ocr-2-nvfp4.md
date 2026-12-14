# IteraCompute/Unlimited-OCR-2-NVFP4

## Resumen
Unlimited-OCR-2-NVFP4 es una cuantización de precisión mixta NVFP4 (W4A16) del modelo Baidu Unlimited-OCR-2, un modelo multimodal especializado en OCR y parseo de documentos de horizonte ilimitado. Lo desarrolla IteraCompute, un proyecto independiente que publica builds cuantizados de modelos abiertos con trazabilidad verificable. El modelo base, de arquitectura MoE con atención dispersa SR-SWA y contexto YARN de 128K, está pensado para procesar documentos de más de 100 páginas y alcanza estado del arte en MPDocBench y MarathonDocBench según la model card.

La relevancia de esta build es la reducción de huella: pasa de 6,23 GiB en BF16 a 2,95 GiB, un 52,6% menos, lo que permite desplegarlo en GPUs Blackwell de consumo como la RTX 5070, 5080 o 5090 con espacio holgado para la caché KV. La cuantización aplica NVFP4 E2M1 con escalas por bloque FP8-E4M3 a las 2.115 matrices de expertos enrutados y FFN densas, mientras mantiene en BF16 nativo el codificador visual completo, los bloques de atención, los expertos compartidos, los routers y las normas.

Con licencia MIT y formato compatible con vLLM y SGLang, es una opción práctica para pipelines de digitalización documental en hardware modesto, aunque la información publicada no incluye benchmarks de precisión posteriores a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención dispersa SR-SWA y DASH Sparse Attention; clase UnlimitedOCRForCausalLM |
| Parametros totales | no disponible (el recuento del repo no está verificado) |
| Parametros activos | ~0,5B por token (según model card) |
| Longitud de contexto | 128K con YARN (documentos de 100+ páginas) |
| Tipos de cuantizacion | NVFP4 W4A16, group_size=16, escalas FP8-E4M3 por bloque, compressed-tensors; existe build hermana MXFP4 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 2,95 GiB |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con aproximadamente 0,5B de parámetros activos por token, diseñado específicamente para parseo de documentos. Incorpora Sparse Reference Sliding Window Attention (SR-SWA) con contexto YARN de 128K, pensada para mantener referencias de trabajo estables a lo largo de documentos de cientos de páginas, y DASH Sparse Attention en sus 12 bloques de atención. El componente visual es un DeepEncoder compuesto por CLIP-L-14, SAM-ViT-B y un MlpProjector.

Esta build de IteraCompute parte del commit fijado `cb16b920ec2249c4b280f3aa67942e00b5099122` del modelo original y cuantiza únicamente las matrices de expertos enrutados y las FFN densas de la capa 0 a NVFP4, con una escala global compartida e idéntica a nivel de bits entre pares gate_proj/up_proj para alinearse con vLLM. El codificador visual completo (765,6 MiB), los bloques de atención, los 11 expertos compartidos, los 11 routers MoE, los embeddings, el lm_head y las normas se conservan en BF16 nativo (1,67 GiB de tensores protegidos). No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades
- OCR y parseo de documentos de horizonte largo: procesa documentos de más de 100 páginas gracias al contexto de 128K con YARN y a la atención SR-SWA.
- Extracción de texto de documentos densos: tablas, fórmulas matemáticas y letra pequeña, con el codificador visual conservado en BF16 para preservar legibilidad.
- Entrada imagen-texto a texto (pipeline image-text-to-text).
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito, visión general o audio: no disponible en la información proporcionada.

## Casos de uso
- Digitalización masiva de archivos: procesar lotes de PDFs escaneados de cientos de páginas en una sola pasada gracias al contexto de 128K, con el modelo desplegado en una RTX 5090.
- Extracción de tablas financieras: convertir tablas densas de informes anuales en datos estructurados, aprovechando que el codificador visual se mantiene en BF16 para no degradar la legibilidad de cifras pequeñas.
- Parseo de documentación técnica con fórmulas: transcribir papers y manuales con ecuaciones matemáticas, donde la preservación nativa de CLIP-L y SAM-ViT-B reduce errores en símbolos.
- Despliegue en estaciones de trabajo modestas: servir OCR en una RTX 5070 u 8 GB de VRAM gracias a los 2,95 GiB de pesos, con margen para caché KV en documentos largos.
- Pipelines de ingesta documental en producción: integrar el modelo en vLLM o SGLang para servir peticiones concurrentes de OCR dentro de un flujo ETL.
- Procesamiento de documentos en inglés y chino: contratos, facturas o expedientes bilingües, los dos idiomas declarados por el modelo.
- Archivística y cumplimiento normativo: indexar y buscar en fondos documentales históricos escaneados, con la ventaja de la licencia MIT para uso interno sin restricciones.

## Benchmarks y rendimiento
La model card indica que el modelo base alcanza estado del arte en MPDocBench y MarathonDocBench, pero no se publican cifras concretas en la información disponible. El único dato medido de esta build es la fidelidad de cuantización: SQNR medio de 20,399 dB en el MoE (mínimo 20,32 dB).

| Metrica | Valor |
|---|---|
| SQNR medio MoE | 20,399 dB |
| SQNR mínimo MoE | 20,32 dB |
| Reducción de pesos vs BF16 | 52,6% (6,23 GiB a 2,95 GiB) |
| MPDocBench | no disponible (solo se indica SOTA en el modelo base) |
| MarathonDocBench | no disponible (solo se indica SOTA en el modelo base) |

## Requisitos de hardware
- VRAM para inferencia: 6-8 GB o más en GPUs Blackwell según la model card; el BF16 original requiere 12-16 GB o más con caché KV para documentos largos.
- GPUs recomendadas: RTX 5060, 5070, 5080 y 5090 (Blackwell, necesarias para NVFP4); la build hermana MXFP4 cubre también RTX 30-40 y Hopper.
- Cabe en GPU de consumo: sí, en la gama RTX 50 con al menos 6-8 GB.
- Opciones de despliegue: vLLM (librería declarada) y SGLang; no se mencionan llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Pesos | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| IteraCompute/Unlimited-OCR-2-NVFP4 | 2,95 GiB | 128K (YARN) | NVFP4 W4A16 | MIT | Blackwell 6-8 GB+ |
| IteraCompute/Unlimited-OCR-2-MXFP4 | ~2,9 GiB | 128K (YARN) | MXFP4 | MIT | Blackwell, RTX 30-40, Hopper |
| baidu/Unlimited-OCR-2 (BF16) | 6,23 GiB | 128K (YARN) | BF16 | MIT | 12-16 GB+ |

No se dispone de datos de benchmarks comparativos con otros modelos OCR en la información proporcionada.

## Limitaciones y advertencias
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está documentado.
- Dependencia de hardware: NVFP4 requiere GPUs Blackwell; en generaciones anteriores hay que usar la build MXFP4.
- Precisión tras cuantización: no se publican evaluaciones de exactitud OCR posteriores a la cuantización, solo la métrica SQNR; conviene validar con documentos propios antes de producción.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un riesgo inherente a los modelos generativos aplicados a OCR.
- Sesgos: no documentados en la información proporcionada.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero se heredan las condiciones del modelo base.
- Madurez: 47 descargas y 0 likes en el momento de la consulta; es una build reciente y poco contrastada por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/Unlimited-OCR-2-NVFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Unlimited-OCR-2-MXFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/

# jlondon/Ergo-1.0-W4AFP8

## Resumen

Ergo 1.0 W4AFP8 es una cuantización de precisión mixta del modelo Amazon-FMR/Ergo-bf16, un transformer de mezcla de expertos (MoE) de 1,1 billones de parámetros totales con 55 mil millones activos por token, orientado a generación de código y flujos agénticos. La desarrolla el usuario jlondon y no Amazon, que es el autor del modelo base. El problema que resuelve es de despliegue: los checkpoints oficiales de Amazon (MXFP4 de 626 GB, MXFP8 de 1,17 TB y BF16 de 2,22 TB) exigen hardware Blackwell (SM100+) o hasta 16 GPUs en el caso BF16. Esta cuantización reduce los pesos a unos 78 GiB por GPU y permite servir el modelo completo en un único nodo de 8×H200 (Hopper, SM90).

La receta aplica INT4 simétrico con grupos de 128 y redondeo RTN únicamente a los expertos enrutados de las 63 capas MoE (256 expertos por capa), mientras que atención, la FFN densa de la capa 0, el experto compartido, el router, las normas, los embeddings y el lm_head se mantienen en BF16. Las activaciones de los GEMM de expertos usan escalas estáticas FP8 calibradas con prompts de estilo agente de código. El resultado se sirve con SGLang mediante su ruta nativa W4A8 con GEMM agrupado CUTLASS en Hopper.

La relevancia es práctica: según la model card, la cuantización mantiene paridad de calidad con la referencia BF16 servida en Amazon Bedrock en GSM8K, MATH-500 y AIME 2024, y abre el modelo a infraestructura Hopper ampliamente disponible en lugar de requerir Blackwell. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia es la Amazon Ergo Open-Weights License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 63 capas MoE con 256 expertos enrutados por capa, FFN densa en capa 0, experto compartido |
| Parámetros totales | 572.840.803.584 (~1,1 billones según model card; discrepancia con el recuento de safetensors) |
| Parámetros activos | ~55 mil millones (dato de la model card) |
| Longitud de contexto | 1.048.576 tokens (configurado en el ejemplo de servicio: `--context-length 1048576`) |
| Tipos de cuantización | INT4 simétrico grupo-128 RTN en expertos enrutados; FP8/BF16 en activaciones y resto de componentes; KV cache FP8 E4M3 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Other (Amazon Ergo Open-Weights License, heredada del modelo base) |
| Formato de pesos | safetensors, librería sglang |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 1,1 billones de parámetros totales y unos 55 mil millones activos, con 63 capas MoE de 256 expertos enrutados cada una, una FFN densa en la capa 0 y un experto compartido. Esta ficha describe la cuantización, no el entrenamiento original: no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación técnica de esta versión es el esquema W4AFP8: los expertos enrutados se cuantizan a INT4 con grupos de 128 y empaquetado de dos valores por byte, con escalas de activación FP8 estáticas por experto calibradas sobre prompts de estilo agente de código (no sobre el conjunto de calibración interno de Amazon). El resto de componentes pasa en BF16, declarado mediante `ignored_layers` en `quantization_config`. El proceso de conversión (`sglang.quantize_ergo_w4afp8`, Apache-2.0) procesa el maestro BF16 capa a capa sin materializar el modelo completo. Las auditorías de dequantización por capa reportan un residuo relativo RMS de 0,118–0,120 en el experto 0, dentro del margen esperado para INT4 grupo-128. No se aplicó búsqueda AWQ: los pesos son RTN puro.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento con esfuerzo fijo (modo de razonamiento integrado, con etiquetas think gestionadas automáticamente por el parser `ergo` de SGLang).
- Generación de código y tareas de programación, según los tags del repositorio (`code`, `agentic`).
- Razonamiento matemático: resultados reportados en GSM8K, MATH-500 y AIME 2024.
- Tool calling / function calling mediante el parser `ergo` de SGLang, que se activa automáticamente al dejar las flags de parser sin definir.
- Flujos agénticos y razonamiento multi-paso, con calibración de escalas orientada a prompts de agente de código.
- Decodificación restringida con xgrammar (se activa automáticamente en el build de SGLang validado).
- Capacidades multilingües: solo inglés.
- Sin visión ni audio: el modelo es text-only según la model card.

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests y refactorización, aprovechando su especialización en código y su soporte de tool calling con el parser `ergo`.
- Agentes autónomos de resolución de incidencias: con 1M de tokens de contexto puede mantener el estado completo de un repositorio, los logs y el historial de conversación en una sola ventana, y encadenar pasos de razonamiento con llamadas a herramientas.
- Análisis de bases de código extensas: la ventana de 1.048.576 tokens permite cargar módulos completos o documentación técnica extensa y responder preguntas cruzadas sin troceado.
- Automatización de atención al cliente técnica: conversaciones multi-turno con contexto largo para soporte de producto, aunque limitado a inglés.
- Generación y verificación de expresiones matemáticas o razonamiento cuantitativo: útil en herramientas de análisis financiero o educativo, respaldado por sus resultados en GSM8K (94,8%) y MATH-500 (91,8%).
- Despliegue en infraestructura Hopper existente: equipos con nodos 8×H200 que no pueden acceder a Blackwell pueden servir un modelo de 1,1T con esta cuantización, algo imposible con los checkpoints oficiales.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar la pérdida de calidad de INT4 grupo-128 en modelos MoE de gran escala frente a BF16.

## Benchmarks y rendimiento

Resultados reportados en la model card, con prompts, slices y grading idénticos, ambos en greedy. La referencia BF16 se sirvió en Amazon Bedrock (`us.amazon.ergo-1.0`, Trainium):

| Benchmark | Bedrock BF16 | W4AFP8 (este repo) | Δ |
|---|---|---|---|
| GSM8K (primeros 250, test) | 95,2% | 94,8% | −0,4 |
| AIME 2024 (30) | 63,3% | 70,0% | +6,7 (n=30; ruido de muestra pequeña) |
| MATH-500 | 91,2% | 91,8% | +0,6 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 78 GiB de pesos por GPU en un nodo de 8 GPUs; el repositorio ocupa 626 GB en total.
- GPU recomendadas: 8×H200 (Hopper, SM90) en un único nodo, validado con el comando de servicio de la model card. Requiere la ruta de servicio W4AFP8 con GEMM agrupado CUTLASS en Hopper.
- No cabe en GPU de consumo: el tamaño (626 GB de pesos y ~78 GiB por GPU con 8 GPUs) descarta RTX 4090 y similares.
- Opciones de despliegue: SGLang con `--quantization w4afp8`, build con soporte de Ergo (imagen `lmsysorg/sglang:ergo` day-0 más un conjunto de parches overlay). Configuración del ejemplo: `--tp 8 --ep 8`, `--moe-a2a-backend none`, `--kv-cache-dtype fp8_e4m3`, `--mem-fraction-static 0.80`, `--chunked-prefill-size 8192`, `--cuda-graph-max-bs-prefill 2048`, `--context-length 1048576`. TP debe ser igual a EP (la RMSNorm de salida por experto se ejecuta antes de la reducción de ruta).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo 1.0 W4AFP8 (este repo) | ~1,1T totales / 55B activos | 1.048.576 | INT4 grupo-128 + FP8/BF16 | Other (Amazon Ergo Open-Weights) | 8×H200 |
| Amazon-FMR/Ergo-bf16 (base) | ~1,1T totales / 55B activos | no disponible | BF16 | Other (Amazon Ergo Open-Weights) | 16 GPUs |
| Checkpoint oficial MXFP4 de Ergo | ~1,1T totales / 55B activos | no disponible | MXFP4 (626 GB) | Other (Amazon Ergo Open-Weights) | SM100+ (Blackwell/Vera Rubin) |
| Checkpoint oficial MXFP8 de Ergo | ~1,1T totales / 55B activos | no disponible | MXFP8 (1,17 TB) | Other (Amazon Ergo Open-Weights) | SM100+ (Blackwell/Vera Rubin) |

No se dispone de datos de benchmarks de los checkpoints oficiales más allá de la referencia BF16 en Bedrock incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- Los pesos son RTN, sin búsqueda AWQ; la paridad en benchmarks sugiere que la pasada AWQ es innecesaria, pero sigue disponible en el conversor (`--method awq`, no implementado todavía).
- La combinación de herramientas más `response_format` JSON requiere el parche de composición en el lado del motor sobre este build de SGLang; es una carencia upstream (sgl-project/sglang#5178) que afecta también al parser `ergo`.
- Modelo solo texto y con esfuerzo de razonamiento fijo; las limitaciones propias del modelo base se detallan en su model card BF16.
- Idiomas: únicamente inglés, lo que restringe su uso en producción en castellano u otros idiomas.
- Licencia "other": hereda la Amazon Ergo Open-Weights License, incluida en el repositorio; es imprescindible revisar sus términos antes de un uso comercial.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; aplican los del modelo base.
- La cuantización INT4 puede degradar tareas no cubiertas por los benchmarks reportados (solo GSM8K, AIME 2024 y MATH-500); conviene validar en el dominio propio antes de producción.
- El despliegue exige un build específico de SGLang con parches overlay, lo que añade complejidad operativa y riesgo de deriva respecto a versiones upstream.
- Discrepancia entre el dato de la model card (~1,1T parámetros totales) y el recuento de safetensors (572.840.803.584), probablemente por el empaquetado INT4 de los expertos; conviene verificarlo antes de dimensionar el hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jlondon/Ergo-1.0-W4AFP8
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Model card del modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Licencia del modelo base: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de cuantización de referencia (GLM-5.3-W4AFP8): https://huggingface.co/PhalaCloud/GLM-5.3-W4AFP8
- Conversor y parches SGLang: https://github.com/justicel/sglang/tree/feat/ergo-w4afp8-hopper
- Issue upstream de SGLang: https://github.com/sgl-project/sglang/issues/5178

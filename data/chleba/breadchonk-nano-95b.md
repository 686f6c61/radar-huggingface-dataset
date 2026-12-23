# chleba/breadchonk-nano-95b

## Resumen

`breadchonk-nano-95b` (v3.0) es un ajuste fino (post-entrenamiento) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario chleba. Se trata de un modelo MoE de arquitectura Mistral Large 5 con 95.000 millones de parámetros totales y 7.000 millones activos, ventana de contexto de 1M tokens, 512 expertos enrutados en formato MXFP4, una torre de visión Pixtral de 30 capas y un drafter MTP-3 nativo.

El objetivo del ajuste es mejorar el razonamiento de cadena larga mediante técnicas de RLVR (reinforcement learning con recompensa verificable) y un proceso de recompensa latente basado en JEPA temporal (Temporal Step-PRM JEPA), combinado con un "weight soup" ortogonal sin pérdida. Según la model card, los pesos resultantes son estándar y compatibles con vLLM, SGLang y Transformers sin extensiones personalizadas.

Es relevante ahora porque propone una metodología de alineación de razonamiento que, según el autor, reduce el consumo de tokens de razonamiento un 32,5 % y mejora los benchmarks de código y herramientas, manteniendo los shards de expertos MXFP4 y la torre de visión idénticos bit a bit al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral Large 5), con 32 capas GDP + 8 Global DSA Sparse MQA, 512 expertos MXFP4 Shortcut Latent MoE, torre de visión Pixtral ViT de 30 capas, drafter MTP-3 |
| Parámetros totales | 95B |
| Parámetros activos | 7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | MXFP4 (expertos enrutados), BF16 (matrices globales y expertos compartidos), FP32 en la fusión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (estándar Mistral/HF); repo de 103,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un MoE de 95B totales y 7B activos con 32 capas GDP (global dense path) más 8 capas Global DSA Sparse MQA, 512 expertos enrutados MXFP4 y expertos compartidos. Incorpora además una torre de visión Pixtral ViT de 30 capas y un drafter MTP-3 nativo para decodificación especulativa. La ventana de contexto es de 1M tokens.

El post-entrenamiento se realizó sobre el base "100 % untouched" mediante Temporal Step-PRM JEPA (etiquetas `B1+B3+B4`) y un weight soup ortogonal. Según la model card, se entrenó un world-model latente temporal multi-horizonte con EMA y VICReg sobre 38.451 bloques densos de 64 tokens de razonamiento en 18 dominios no vistos (rango efectivo de 30,8 a 139-268). Se aplicó recompensa de proceso latente por paso (ΔU_k) y DPO contrastivo centrado en derivaciones, además de una alineación de tangentes latentes con doble sonda (anti-Goodhart) y un cierre condicional de las etiquetas think. La fusión final es ortogonal (cos = +0,0008) sobre las 88 matrices BF16 nativas del shard 1, con `max_abs_diff = 0.0`; los shards 2, 3 y 4 (expertos MXFP4, visión y MTP-3) permanecen bit-idénticos al base.

## Capacidades

- Generación de texto y razonamiento de cadena larga con modo de pensamiento (etiquetas think).
- Razonamiento matemático y científico de nivel competitivo (según la model card, AIME 2025 96,7 %, GPQA Diamond 83,8 %).
- Generación de código y uso de herramientas (LiveCodeBench, MBPP+, HumanEval+, BFCL, CRUXEval).
- Visión: torre Pixtral ViT de 30 capas, sin cambios respecto al base.
- Decodificación especulativa nativa mediante drafter MTP-3.
- Soporte de agentes y razonamiento multi-paso inferido de los benchmarks de tool calling (BFCL) y código.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de cuantización MXFP4 para expertos enrutados.

## Casos de uso

- Generación de código en producción: el modelo obtiene 72,5 % en LiveCodeBench y 94,5 % en HumanEval+ según la model card, y puede integrarse en pipelines de CI/CD para revisión y generación de parches con tool calling.
- Agentes con uso de herramientas: BFCL 91,1 % lo hace adecuado para orquestación de funciones y agentes multi-paso con contexto largo de hasta 1M tokens.
- Razonamiento matemático y científico: AIME 2025 96,7 % y GPQA Diamond 83,8 % permiten usarlo en tutoría o resolución asistida de problemas técnicos.
- Análisis de documentos extensos: la ventana de 1M tokens facilita resumen y QA sobre repositorios, contratos o informes largos.
- Aplicaciones con visión: la torre Pixtral de 30 capas permite tareas de comprensión de imagen y documento, aunque no se detallan benchmarks de visión en la información disponible.
- Despliegue en infraestructura existente: al usar pesos safetensors estándar, se puede servir en vLLM, SGLang o Transformers sin extensiones, reduciendo el coste de integración.
- Razonamiento con presupuesto de tokens ajustado: la reducción de tokens medios de 1.446 a 975 (-32,5 %) lo hace útil en entornos donde el coste por consulta importa.

## Benchmarks y rendimiento

Datos de la model card (Matilda-24, n=2.396, temp=1.0, sin juez LLM):

| Modelo | Macro-24 | Micro | Tokens medios | Code & Tools (5) | 3D-55 |
|---|---|---|---|---|---|
| Base NemoChonk-Nano-95B-A7B-Preview | 83,74 % | 83,60 % | 1.446 | 84,8 % | 96,4 % (53/55) |
| breadchonk v2.0 | 84,88 % | 84,56 % | 1.012 | 87,2 % | 94,5 % (52/55) |
| breadchonk v3.0 | 84,90 % | 84,85 % | 975 | 89,2 % | 96,4 % (53/55) |

Resultados individuales citados para v3.0: LiveCodeBench 72,5 % (+11,2 %), MBPP+ 95,8 %, HumanEval+ 94,5 %, BFCL 91,1 %, CRUXEval 92,0 %, GPQA Diamond 83,8 %, SuperGPQA 65,8 %, AIME 2025 96,7 %. Todos los datos provienen del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 95B totales en BF16 rondaría los 190 GB, y con expertos MXFP4 el peso en disco es de 103,3 GB, por lo que la inferencia requiere al menos ~104 GB de VRAM o memoria agregada.
- GPU recomendadas: no disponibles en la información; por tamaño, configuraciones multi-GPU tipo H100/A100 de 80 GB (2-4 unidades) serían necesarias.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) sin cuantización agresiva adicional no documentada.
- Despliegue: vLLM, SGLang, Transformers y el motor BreadGin del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| breadchonk-nano-95b v3.0 | 95B / 7B activos | 1M | Apache 2.0 | Ajuste del base con JEPA + weight soup |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | 1M | no disponible | Macro-24 83,74 % |
| breadchonk-nano-95b v2.0 | 95B / 7B activos | 1M | Apache 2.0 | Macro-24 84,88 % |
| breadchonk-nano-95b-lora | adaptador PEFT rsLoRA (69,5 MB) | 1M | Apache 2.0 | Adaptador complementario |

No se dispone de comparativas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor en un harness local; no hay verificación independiente.
- Riesgo de alucinación estándar en modelos de razonamiento; no se documentan tasas de error.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no disponible en la información, lo que conviene verificar.
- La fusión solo modifica el shard 1; el resto de pesos es idéntico al base, por lo que las limitaciones del base persisten en visión y expertos.
- El modelo tiene muy pocas descargas (60) y 0 likes; madurez y soporte comunitario limitados.
- No se documentan sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/chleba/breadchonk-nano-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Adaptador LoRA: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Motor BreadGin: https://github.com/Chleba/breadgin

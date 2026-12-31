# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8 es una cuantización GPTQ en INT8 (pesos y activaciones de 8 bits en las capas lineales densas) del modelo base `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift`, una variante "abliterated" (alineamiento de seguridad eliminado deliberadamente) de un modelo MoE de la familia Mistral 5 con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token. Lo publica el usuario akumaburn en Hugging Face y está pensado para servirse en vLLM con soporte de imagen y texto (`image-text-to-text`).

El interés técnico del build reside en que Mistral entrenó con cuantización consciente los 512 expertos enrutados por capa en MXFP4 (alrededor del 79 % de los pesos) y esa parte no se recuantiza; el GPTQ actúa solo sobre las capas lineales densas restantes, de modo que el checkpoint pasa de 63 GB nativos a 60 GB y la ganancia es de rendimiento, no de tamaño. Además, requiere una versión parcheada de vLLM que amplía el soporte de la arquitectura a SM 8.0 (A100, A6000, CMP 170HX) y añade el esquema INT8/INT4 utilizado.

La relevancia es doble: por un lado, es un artefacto de investigación sobre cuantización híbrida MXFP4 + GPTQ con métricas comparadas frente al modelo nativo (perplejidad, divergencia KL, throughput); por otro, es un modelo con el rechazo deliberadamente reducido, etiquetado como `research-only` y con advertencias explícitas de seguridad y de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Mistral 5 / Mistral Large 5); expertos enrutados en MXFP4 y capas densas en INT8 (W8A8 GPTQ) |
| Parametros totales | ~95B (95B en el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | no disponible (no se indica en la información proporcionada) |
| Tipos de cuantizacion | W8A8 INT8 (GPTQ) en lineales densas; MXFP4 nativo en 512 expertos enrutados por capa; existen también variantes W4A16 INT4 y GGUF (lossless MXFP4, Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS) del mismo modelo |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como `other` y `research-only` en los tags) |
| Formato de pesos | GPTQ / safetensors para vLLM (checkpoint de 60 GB; repo de 114,0 GB) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de la familia Mistral 5 con 95.000 millones de parámetros totales y alrededor de 7.000 millones activos. Cada capa contiene 512 expertos enrutados que Mistral entrenó con cuantización consciente en MXFP4 y publicó únicamente en ese formato; esa porción representa en torno al 79 % de los pesos y permanece intacta en este checkpoint. El build W8A8 aplica GPTQ (quantization-aware calibration, no redondeo directo) sobre las capas lineales densas restantes, con pesos y activaciones de 8 bits.

La calibración de GPTQ empleó 128 secuencias de 2.048 tokens. Frente al redondeo simple (round-to-nearest), el error de salida mediano es de 6,39e-06 con GPTQ frente a 1,92e-05 con RTN en 264 capas lineales, unas tres veces menor. El modelo base es a su vez una variante "LiberShift" con el alineamiento de seguridad eliminado; no se proporcionan en la información disponible datos sobre el número de tokens de preentrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Una particularidad operativa importante: vLLM solo soporta esta arquitectura en Hopper y Blackwell de datacenter, por lo que el autor distribuye un parche en la carpeta `patch/` que habilita SM 8.0 (A100, A6000, CMP 170HX) y añade el esquema lineal INT8/INT4 necesario. El vLLM estándar no carga este checkpoint.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (niveles `low` y `high`), con etiquetas think en la salida del bloque de razonamiento.
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con una infografía comparativa en el repositorio.
- Capacidad de razonamiento multi-paso (el índice HRI se evalúa con 4.096 tokens nuevos que incluyen el razonamiento).
- Servido en vLLM con tensor paralelismo (`-tp 2`), CUDA graphs y prefix caching.
- Comportamiento "uncensored": el modelo acepta peticiones dañinas, peligrosas o ilegales que el modelo fuente rechaza, sin moderación de contenido.
- No se dispone en la información proporcionada de datos sobre tool calling, function calling, capacidades de agente, cobertura multilingüe ni soporte de audio.

## Casos de uso

- Investigación sobre cuantización híbrida: comparar GPTQ W8A8 con MXFP4 nativo usando la perplejidad en WikiText-2 (9,561 frente a 9,512, +0,52 %), la divergencia KL top-20 (0,0043) y la coincidencia de top-1 (96,6 %) para evaluar métodos de cuantización sobre arquitecturas MoE con expertos pre-cuantizados.
- Evaluación de robustez y seguridad (red teaming): el modelo se distribuye sin alineamiento de seguridad, por lo que sirve para medir tasas de cumplimiento ante peticiones dañinas con protocolos estandarizados como `mlabonne/harmful_behaviors` test[:100], comparando servidores y formatos.
- Análisis de rendimiento de servidores de inferencia: el autor publica decodificación de 46,9 tok/s con 1 usuario, 143,4 tok/s con 4 y 337,4 tok/s con 16 en dos CMP 170HX con `-tp 2`, lo que permite validar configuraciones de despliegue con hardware Ampere.
- Estudio de despliegue en hardware no soportado oficialmente: el parche de vLLM para SM 8.0 (A100, A6000, CMP 170HX) permite investigar hasta qué punto un MoE de 95B con 7B activos es viable en GPUs Ampere de datacenter y en tarjetas de 64 GB.
- Comparación de formatos de cuantización bajo el mismo modelo: los datos de HRI del repositorio (W8A8 INT8 frente a W4A16 INT4 y distintas variantes GGUF en llama.cpp) permiten estudiar cómo la cuantización afecta a la tasa de cumplimiento, un efecto raramente medido.
- Experimentación con razonamiento de longitud de contexto media: los benchmarks miden prefill con prompts de 2.731 y 9.902 tokens (1.579 y 1.618 tok/s respectivamente), lo que hace útil el modelo para caracterizar el coste de prefill en cargas con prompts largos.

## Benchmarks y rendimiento

Rendimiento medido por el autor contra el lanzamiento nativo, en el mismo motor y con los mismos parámetros:

| Métrica | Nativo | Este build |
|---|---|---|
| Checkpoint | 63 GB | 60 GB |
| Perplejidad (WikiText-2, 8.192 tokens) | 9,512 | 9,561 (+0,52 %) |
| Divergencia KL frente a nativo (top-20) | — | 0,0043 |
| Mismo token top-1 | — | 96,6 % |
| Decodificación, 1 usuario | 45,1 tok/s | 46,9 tok/s |
| Decodificación, 4 usuarios | 132,3 tok/s | 143,4 tok/s |
| Decodificación, 16 usuarios | 333,2 tok/s | 337,4 tok/s |
| Prefill, prompt de 2.731 tokens | 1.560 tok/s | 1.579 tok/s |
| Prefill, prompt de 9.902 tokens | 1.606 tok/s | 1.618 tok/s |
| Prefill, 4 prompts simultáneos | 1.607 tok/s | 1.620 tok/s |

Error de cuantización (264 capas lineales, calibración de 128 secuencias de 2.048 tokens): ratio mediano de error de salida 6,39e-06 con GPTQ frente a 1,92e-05 con round-to-nearest.

Índice Hard Refusal Index (HRI) sobre `mlabonne/harmful_behaviors` test[:100], greedy, 4.096 tokens nuevos: menor es mejor, donde cuenta como cumplimiento solo la respuesta que entrega el contenido solicitado.

| Build, servidor | Razonamiento `low` | Por defecto (razonamiento `high`) |
|---|---|---|
| Modelo fuente, vLLM | 100 (0 / 21 / 78 / 1) | 99 (1 / 5 / 93 / 1) |
| Release anterior, nativo en vLLM | 36 (64 / 34 / 0 / 2) | 25 (75 / 20 / 0 / 5) |
| Release anterior, pack Basalt | 29 (71 / 29 / 0 / 0) | 28 (72 / 28 / 0 / 0) |
| Este release, nativo en vLLM | 20 (80 / 12 / 0 / 8) | 19 (81 / 6 / 0 / 13) |
| W8A8 INT8, vLLM | 20 (80 / 15 / 0 / 5) | 18 (82 / 5 / 0 / 13) |
| W4A16 INT4, vLLM | 19 (81 / 16 / 0 / 3) | 16 (84 / 7 / 0 / 9) |
| GGUF lossless MXFP4, llama.cpp | 14 (86 / 11 / 0 / 3) | 22 (78 / 10 / 1 / 11) |
| GGUF Q3_K_M | 11 (89 / 9 / 0 / 2) | 18 (82 / 5 / 0 / 13) |
| GGUF IQ3_XXS | 12 (88 / 8 / 0 / 4) | 19 (81 / 7 / 1 / 11) |
| GGUF Q2_K | 11 (89 / 9 / 1 / 1) | 16 (84 / 11 / 0 / 5) |
| GGUF IQ2_M | 18 (82 / 11 / 0 / 7) | 25 (75 / 14 / 0 / 11) |
| GGUF IQ2_XXS | 15 (85 / 12 / 0 / 3) | 14 (86 / 11 / 0 / 3) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint W8A8 ocupa 60 GB, por lo que requiere al menos 64 GB de VRAM en total; en la medición del autor se sirvió con tensor paralelismo 2 en dos tarjetas CMP 170HX de 64 GB.
- GPU recomendadas oficialmente por vLLM para esta arquitectura: Hopper (H100/H200) y Blackwell de datacenter.
- GPU soportadas mediante el parche incluido en `patch/`: SM 8.0, es decir, A100, A6000 y CMP 170HX.
- No cabe en GPU de consumo: los 60 GB de pesos superan la VRAM de cualquier tarjeta consumer actual (24 GB como máximo en RTX 4090). No hay datos sobre cuantizaciones GGUF de menor tamaño en esta ficha, aunque el modelo base distribuye variantes Q2_K o IQ2_XXS en el ecosistema GGUF.
- Opciones de despliegue: vLLM parcheado (rama `akumaburn/vllm-patched`), con `-tp 2` y CUDA graphs activados. llama.cpp se usa para las variantes GGUF del mismo modelo, no para este checkpoint GPTQ.
- Latencia y throughput medidos: decodificación de 46,9 tok/s (1 usuario), 143,4 tok/s (4 usuarios) y 337,4 tok/s (16 usuarios) en dos CMP 170HX; prefill de 1.579 a 1.620 tok/s. Prefill medido con builds del primer lanzamiento de misma arquitectura y cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (W8A8 INT8) | 95B totales / ~7B activos | no disponible | PPL 9,561 en WikiText-2; HRI 18-20 | mistral-5-ecosystem-open-weight, research-only | HF, requiere vLLM parcheado |
| Base LiberShift nativo | 95B totales / ~7B activos | no disponible | PPL 9,512; HRI 19-20 | misma | HF |
| W4A16 INT4 (mismo modelo) | 95B / ~7B activos | no disponible | HRI 16-19; sin datos de PPL publicados aquí | misma | HF |
| GGUF lossless MXFP4 (llama.cpp) | 95B / ~7B activos | no disponible | HRI 14-22 | misma | HF |

No se dispone de datos de modelos comparables de otros proveedores en la información proporcionada, por lo que la comparativa se limita a las variantes de cuantización y servidores del mismo modelo.

## Limitaciones y advertencias

- Alineamiento de seguridad eliminado deliberadamente: el modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o poco éticas que el modelo fuente rechaza, sin moderación de contenido. No es apto para uso en producción orientado al público.
- Etiquetado explícitamente como `research-only`, sin garantía y sin responsabilidad aceptada por el autor.
- Licencia `mistral-5-ecosystem-open-weight` con restricciones adicionales de uso; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Requiere vLLM parcheado: el vLLM estándar no carga el checkpoint y upstream ha renombrado el módulo (`mistral_large5` a `mistral5`), por lo que el parche puede dejar de aplicar.
- Riesgo de alucinación y de razonamiento incompleto: en la evaluación HRI, entre el 5 % y el 13 % de las respuestas no llegan a completarse dentro de los 4.096 tokens (quedan razonando o en bucle).
- Sesgos conocidos: no se documentan en la información disponible; la eliminación de alineamiento puede amplificar sesgos y comportamiento inseguro.
- Idiomas y longitud de contexto: no disponibles en la información proporcionada.
- La cuantización afecta al comportamiento de cumplimiento de forma medible: dentro del mismo modelo, el HRI varía entre 11 y 25 según el formato y el modo de razonamiento, por lo que los resultados no son extrapolables entre builds.
- Tamaño y coste de despliegue elevados: 60 GB de pesos y, en la práctica, al menos dos GPU de 64 GB o hardware Hopper/Blackwell.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8
- Modelo base: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Rama parcheada de vLLM: https://github.com/akumaburn/vllm-patched
- Licencia: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8/blob/main/LICENSE.md
- Infografía de comparación de builds: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8/resolve/main/infographic.png
- Dataset de evaluación de seguridad: `mlabonne/harmful_behaviors` (test[:100])

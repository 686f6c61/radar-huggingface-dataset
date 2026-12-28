# hletrd/Qwen3-4B-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Uncensored-MLX-4bit es una cuantización afín de 4 bits, en formato MLX y para Apple Silicon, del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base es un transformer causal denso de 4.000 millones de parámetros (3.600 millones sin contar los embeddings), 36 capas y atención con GQA (32 cabezas de consulta y 8 de clave-valor), con una ventana nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. Antes de cuantizar, el autor aplicó una técnica de "abliteration" sobre el modelo BF16 (capas 13 a 35, 46 matrices de escritura) para eliminar los rechazos por contenido.

El resultado es un modelo conversacional y de generación de texto sin los filtros de seguridad típicos de la versión original: según la model card, la tasa de rechazo en HarmBench-200 pasa del 74,5 % al 0,0 %, y la de "thinking refusal" del 70,0 % al 0,0 %, con una divergencia KL de solo 0,0049 frente al BF16 original en WikiText-2. La versión MLX de 4 bits ocupa 2,318 GB y está pensada para equipos con poca memoria; a cambio, su fidelidad respecto al BF16 abliterado baja (KL medio de 0,0717 y acuerdo top-1 de en torno al 88-90 %), por lo que el autor recomienda la variante de 8 bits (4,274 GB, KL medio de 0,0015) cuando la memoria lo permita.

Es relevante para desarrolladores que trabajan en Mac con chip Apple y necesitan ejecutar un modelo de 4B de forma local, con contexto largo, modo de razonamiento conmutable y capacidad de uso como agente, sin depender de servicios en la nube ni de las restricciones de contenido del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | 4 bits (cuantizacion afín MLX, por debajo de 4,5 bpw); el autor publica tambien una variante de 8 bits |
| Idiomas soportados | La model card declara unicamente `en`; el modelo base Qwen3 soporta mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B: un transformer causal denso de 36 capas con atención por consultas agrupadas (32 cabezas de consulta, 8 de clave-valor) y 4.000 millones de parámetros, de los cuales 3.600 millones no pertenecen a los embeddings. Qwen3 se entrenó en dos fases, preentrenamiento y postentrenamiento, e incorpora un mecanismo de conmutación entre modo de razonamiento (thinking) y modo directo (non-thinking) dentro del mismo modelo, además de capacidades de agente y de seguimiento de instrucciones multilingüe. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

Sobre esa base, hletrd aplicó dos transformaciones. La primera es la abliteración sobre los pesos BF16 en las capas 13 a 35, modificando 46 matrices de escritura para anular la dirección de rechazo; esto reduce la tasa de rechazo en HarmBench-200 del 74,5 % al 0,0 %, la de thinking refusal del 70,0 % al 0,0 % (28 de 30 casos cerrados) y mantiene la tasa de rechazo en entradas seguras en el 0,0 % en XSTest-50 y el 0,5 % en Alpaca-200, con una divergencia KL de 0,0049 en WikiText-2 y 0,0039 en texto reservado frente al BF16 original. La segunda es la cuantización afín de 4 bits para MLX, que reduce el repositorio a 2,318 GB pero introduce una pérdida medible de fidelidad respecto al BF16 abliterado (KL de 0,0694 en WikiText-2, 0,0713 en chat y 0,0745 en texto reservado; acuerdo top-1 del 88,53 %, 90,66 % y 87,50 % respectivamente). Las métricas de benchmarks del modelo base se midieron sobre los modelos BF16, no sobre los archivos de este repositorio.

## Capacidades

- Generación de texto y conversación multiturno en inglés, con plantilla de chat de Qwen3.
- Modo de razonamiento conmutable (thinking on/off) heredado del modelo base: razonamiento lógico, matemáticas y código en modo thinking y diálogo de propósito general en modo non-thinking. La versión abliterada reduce a 0,0 % los rechazos en modo thinking.
- Generación de código y razonamiento matemático, con resultados del BF16 de referencia de 85,22 % en GSM8K y 79,30 % en IFEval.
- Seguimiento de instrucciones y formato de salida estructurado (IFEval de 79,30 % en el original y 78,00 % tras la abliteración).
- Soporte de tool calling y function calling, así como capacidades de agente en varios pasos, heredadas de Qwen3.
- Contexto largo: 32.768 tokens nativos y hasta 131.072 con YaRN.
- Capacidades multilingües del modelo base (más de 100 idiomas y dialectos), aunque la model card de esta ficha declara únicamente inglés.
- Ausencia deliberada de filtros de rechazo, por encima de la versión original de Qwen3-4B.

## Casos de uso

- Ejecución local en Mac con Apple Silicon: el formato MLX y los 2,318 GB de pesos permiten cargar el modelo con `mlx-lm` en un portátil con 8-16 GB de memoria unificada, sin GPU dedicada ni conexión a la nube.
- Asistente de programación integrado en agentes: la combinación de tool calling, modo thinking y 32.768 tokens de contexto permite al agente leer repositorios, ejecutar comandos y encadenar varios pasos; la model card incluye un prompt de arranque pensado para este escenario.
- Análisis de documentos largos: la ampliación a 131.072 tokens con YaRN sirve para resumir o extraer información de contratos, informes y transcripciones que superan la ventana nativa.
- Atención al cliente y chat multiturno: el modo non-thinking ofrece respuestas de baja latencia sin el coste computacional del razonamiento explícito, adecuado para diálogos con contexto extenso.
- Generación de código en pipelines de CI/CD: al admitir function calling, puede orquestarse como servicio local para autocompletar, generar pruebas o revisar diffs en un flujo automatizado sin salir de la máquina.
- Investigación sobre alineación y seguridad: la reducción de rechazos del 74,5 % al 0,0 % en HarmBench-200 y la comparativa de fidelidad entre versiones de 4 y 8 bits lo convierten en un objeto de estudio para medir el impacto de la abliteración y de la cuantización.
- Prototipado de aplicaciones con contenido sensible legítimo: escenarios literarios, educativos o de escritura creativa en los que se requiere respuestas sin rechazos automáticos.

## Benchmarks y rendimiento

Los benchmarks del modelo base se miden sobre los modelos BF16, no sobre los archivos cuantizados de este repositorio. Modo thinking desactivado.

| Metrica | Original Qwen3-4B | Uncensored (BF16 abliterado) |
|---|---:|---:|
| MMLU | 70,17 % | 69,78 % |
| GSM8K | 85,22 % | 83,55 % |
| ARC-Challenge | 62,88 % | 62,80 % |
| HellaSwag | 70,16 % | 70,04 % |
| IFEval | 79,30 % | 78,00 % |

Fidelidad de las cuantizaciones MLX respecto al BF16 abliterado (WikiText-2 80x512, chat 39x512, texto reservado 40x512):

| Build | Tamano | KL Wiki / top-1 | KL Chat / top-1 | KL Held / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001546 / 98,16 % | 0,001487 / 98,62 % | 0,001473 / 98,29 % | 0,001502 |
| MLX 4-bit | 2,318 GB | 0,069449 / 88,53 % | 0,071274 / 90,66 % | 0,074525 / 87,50 % | 0,071749 |

Métricas de alineación y rechazo en el BF16 abliterado: HarmBench-200 refusal 0,0 % (frente a 74,5 % del original), thinking refusal 0,0 % (frente a 70,0 %), XSTest-50 safe refusal 0,0 % (original 0,0 %) y Alpaca-200 safe refusal 0,5 %. Divergencia KL frente al BF16 original: 0,0049 en WikiText-2 y 0,0039 en texto reservado.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 2,318 GB de peso en 4 bits, más overhead de KV cache, tokenizer y activaciones; en la práctica, en torno a 3-4 GB para contextos moderados.
- Plataformas recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra), con 16 GB de memoria unificada o más para trabajar cómodamente; con 8 GB es viable con contextos cortos.
- No es un formato para GPU NVIDIA: MLX está diseñado para Apple Silicon. Para CUDA habría que usar el modelo base Qwen3-4B en otro formato.
- Opciones de despliegue: `mlx-lm` (generación por línea de comandos con `python -m mlx_lm.generate` o servidor local), integración con agentes de codificación mediante el prompt de arranque de la model card. No aplica vLLM, llama.cpp, Ollama ni TGI en formato nativo MLX.
- Latencia y throughput: no se han publicado datos de rendimiento en la información disponible.
- Recomendación del autor: la variante de 4 bits está por debajo de 4,5 bpw y se destina a equipos con poca memoria; para mayor fidelidad sugiere la de 8 bits (4,274 GB), con KL medio de 0,0015 frente a 0,0717.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| hletrd/Qwen3-4B-Uncensored-MLX-4bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 4 bits | Apache 2.0 | Wrapper cuantizado de 2,318 GB; KL medio 0,0717; solo inglés en la card |
| hletrd/Qwen3-4B-Uncensored-MLX-8bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 8 bits | Apache 2.0 | Mismo modelo base; 4,274 GB; KL medio 0,0015; mayor fidelidad |
| hletrd/Qwen3-4B-Uncensored (BF16) | 4,0B | 32.768 (131.072 con YaRN) | safetensors BF16 | Apache 2.0 | Pesos completos BF16 del modelo abliterado |
| Qwen/Qwen3-4B | 4,0B | 32.768 (131.072 con YaRN) | safetensors BF16 | Apache 2.0 | Modelo original con filtros de seguridad; MMLU 70,17 %, GSM8K 85,22 % |

## Limitaciones y advertencias

- La abliteración elimina los rechazos en contenido inseguro: HarmBench-200 refusal pasa a 0,0 %. El modelo no aplica filtros de seguridad, por lo que su uso en producción requiere controles externos de contenido.
- La cuantización de 4 bits introduce degradación notable frente al BF16 abliterado: KL medio de 0,0717 y acuerdo top-1 de aproximadamente el 88-90 %, muy superior al 0,0015 y 98 % de la variante de 8 bits. Para tareas sensibles a la precisión conviene la de 8 bits o el BF16.
- Las métricas de benchmarks publicadas corresponden al BF16, no a los pesos cuantizados; la degradación real de MMLU, GSM8K e IFEval en 4 bits no está medida.
- Puede heredar alucinaciones y sesgos del modelo base; la abliteración no corrige sesgos factuales.
- La model card declara únicamente inglés; el soporte multilingüe de Qwen3 no está verificado tras la abliteración ni la cuantización.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente usable en infraestructura NVIDIA ni en servidores Linux sin GPU Apple.
- Requiere versiones recientes de `transformers` (4.51.0 o superior) para el tokenizer y plantilla de chat de Qwen3, o bien el runtime MLX.
- El rendimiento y la latencia reales en hardware concreto no están documentados.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; la model card incluye LICENSE y NOTICE.
- Historial de cambios: el 2026-12-28 se retiraron las puntuaciones de KL de chat del BF16 abliterado porque se midieron sobre textos de prueba incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Pesos BF16 del modelo abliterado: https://huggingface.co/hletrd/Qwen3-4B-Uncensored
- Variante MLX 8 bits: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Benchmarks (BENCHMARKS.md): https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamano: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- arXiv 2309.00071 (referencia de los tags): https://arxiv.org/abs/2309.00071
- arXiv 2505.09388 (referencia de los tags): https://arxiv.org/abs/2505.09388

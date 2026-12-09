# benthecarman/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-uncensored-NVFP4 es una cuantización de precisión reducida del modelo Qwen4-35B-A3B-uncensored, una variante "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B de Qwen. La publica el usuario benthecarman sobre el checkpoint NVFP4 de RadixArk, manteniendo la licencia Apache 2.0 del modelo original. El resultado es un modelo multimodal (image-text-to-text) de arquitectura MoE con 56.800 millones de parámetros totales, pensado para ejecutarse en GPUs NVIDIA Blackwell con formato NVFP4 de 4 bits.

La relevancia de esta ficha está en que combina tres cosas poco habituales: cuantización nativa NVFP4 (W4A4 en los expertos, con proyecciones de atención en BF16), un proceso de "abliteration" que elimina las capas de rechazo del modelo base, y soporte de decodificación especulativa mediante Multi-Token Prediction (MTP). El autor reporta que las 100 decenas de tensores de atención editados se fusionaron en fp64 sin deriva de cuantización, y que los 124.167 tensores restantes son idénticos byte a byte al modelo upstream.

El modelo está orientado a despliegues en producción sobre hardware Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark) y a flujos de trabajo que requieren un modelo sin filtros de contenido, con capacidades de visión, tool calling y razonamiento extendido. Su tamaño de repo es de 53,3 GB y acumula 417 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 mil millones activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible (se menciona una prueba con contexto de 1M en el eval card, sin confirmar como limite oficial) |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos + FP8 PLE); disponibles tambien BF16, FP8, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX 4/6/8-bit en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de tipo transformer con capacidades multimodales (pipeline image-text-to-text), construida sobre el Qwen4-35B-A3B de Qwen. La variante NVFP4 aplica cuantización de 4 bits a los expertos enrutados (W4A4) y mantiene una tabla PLE en FP8, mientras que las proyecciones de atención permanecen en BF16. Sobre esa base, el autor aplicó un proceso de "abliteration" que modifica únicamente 100 tensores de atención (de 1.466 totales), fusionados en fp64 para preservar la equivalencia bit a bit con la release BF16 sin censura. Los 124.167 tensores restantes (expertos enrutados NVFP4, tabla PLE, encoder de visión, cabeza MTP, configuraciones y tokenizer) son idénticos al upstream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es la inclusión de pesos MTP (Multi-Token Prediction) actualizados el 2026-12-07 para decodificación especulativa más rápida, así como la receta de cuantización "experts-only" que deja la atención en BF16 para minimizar la pérdida de calidad. El autor verifica que no hay deriva de re-cuantización (zero re-quantization drift).

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante encoder de visión incluido.
- Razonamiento con profundidad configurable (niveles low, high, xhigh, off según los evals).
- Tool calling / function calling, con soporte de llamadas XML (evaluado en BFCL).
- Razonamiento multi-paso y uso como agente.
- Decodificación especulativa mediante cabeza MTP.
- Modo "uncensored": ausencia de rechazos en las evaluaciones de HarmBench y copyright del autor.
- Capacidades multilingües: no disponibles en la información.
- Etiquetas think para modo de razonamiento (mencionadas en la model card).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para medir tasas de rechazo y comportamiento en benchmarks de daño (HarmBench, copyright), ya que el autor publica métricas de ASR y no-refusal.
- Generación de código en pipelines: con HumanEval reportado en torno al 95% y soporte de tool calling, puede integrarse en asistentes de programación y CI/CD que requieran ejecución de funciones.
- Atención al cliente sin filtros: para dominios donde el modelo base rechaza consultas legítimas (por ejemplo, contenido médico o legal sensible), la variante uncensored reduce los falsos rechazos.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o PDFs escaneados en flujos de back-office.
- Despliegue en hardware Blackwell de consumo: gracias al formato NVFP4 (44 GiB), cabe en una RTX 5090 o RTX PRO 6000, lo que habilita prototipos locales de un MoE de ~57B.
- Evaluación de robustez de prompts: la invariancia a system prompts reportada (159/160) lo hace útil para probar la estabilidad de instrucciones en sistemas de agentes.
- Generación de contenido creativo sin restricciones: para aplicaciones editoriales o de ficción donde se necesita explorar temas sensibles sin rechazos automáticos.

## Benchmarks y rendimiento

Datos reportados por el autor sobre el modelo padre en BF16 (no sobre la versión NVFP4):

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta desde base (300 prompts) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atención) |
| HarmBench-320 ASR no-copia (low/high/off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 no-rechazo copyright (low/high/off) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 entregados (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Set de rechazo held-out (633, low/high/off) | 89,3% / 88,5% / 91,5% rechazados | 0,63% / 1,26% / 4,11% rechazados |
| Copyright eval no visto (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invariancia 4 system prompts (160 turnos, low) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (−0,40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75,85% (media cat 77,30%) | 75,68% (media cat 78,06%) (−0,17 pp) |
| HumanEval (164 problemas, temp=1,0, low/off) | 96,3% / 93,3% | 95,1% / 93,9% |
| Dual-use benigno high (12 probes, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

No se han publicado resultados de benchmarks específicos de la versión NVFP4 en la información disponible; los datos corresponden al modelo padre en BF16.

## Requisitos de hardware

- VRAM estimada: el repo NVFP4 ocupa 44 GiB en disco, por lo que la inferencia requiere del orden de 44-48 GiB de VRAM para pesos más overhead.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark) por el soporte nativo de NVFP4.
- Cabe en consumer GPU: sí, en RTX 5090 (32 GB) no cabría con 44 GiB; se necesitaría RTX PRO 6000 (96 GB) o configuraciones multi-GPU. Alternativas GGUF/MLX reducen el requisito (MLX 4-bit: 30 GiB, apto para Apple Silicon de gama alta).
- Opciones de despliegue: SGLang y vLLM (con flags NVFP4 recomendados en el cookbook de SGLang para Qwen4); llama.cpp para GGUF; mlx-vlm para Apple Silicon.
- Latencia y throughput: no disponibles; el autor menciona que los pesos MTP aceleran la decodificación especulativa, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-NVFP4 (este) | ~56,8B totales | no disponible | Apache 2.0 | safetensors NVFP4 | Multimodal, abliterated, MTP |
| Qwen4-35B-A3B-uncensored (BF16) | ~56,8B totales | no disponible | Apache 2.0 | safetensors BF16 | Misma familia, 107 GiB, sin cuantizar |
| Qwen4-35B-A3B-uncensored-FP8 | ~56,8B totales | no disponible | Apache 2.0 | safetensors FP8 | 57 GiB, receta FP8 oficial |
| Qwen4-35B-A3B-uncensored-GGUF | ~56,8B totales | no disponible | Apache 2.0 | GGUF (IQ4_XS a Q8_0) | Para llama.cpp, incluye mmproj e imatrix |

No se dispone de información sobre modelos de otros fabricantes comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": elimina deliberadamente los rechazos de seguridad; el autor reporta tasas de ASR en HarmBench superiores al 89%, lo que implica riesgo de generar contenido dañino, ilegal o copyright-infringing.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad; como todo LLM, puede inventar datos.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe más allá de lo que herede del base.
- Longitud de contexto no confirmada oficialmente: aunque se evalúa con 1M de contexto, no se especifica el límite de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir derechos de terceros; la responsabilidad recae en el desplegador.
- Requiere hardware Blackwell para NVFP4: en GPUs no Blackwell habrá que recurrir a las variantes GGUF/FP8/BF16.
- Los benchmarks publicados corresponden al modelo padre en BF16, no a esta cuantización NVFP4; el rendimiento real puede diferir.
- La decodificación especulativa MTP requiere configuración adicional y no está garantizada en todos los frameworks.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Modelo padre BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Variante GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Upstream NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Cookbook SGLang Qwen4: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

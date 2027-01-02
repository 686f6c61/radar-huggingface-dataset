# maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8

## Resumen

Qwen4-35B-A3B-ApexRL-FP8 es una cuantización en FP8 por bloques del modelo Qwen4-35B-A3B-ApexRL, un ajuste fino mediante aprendizaje por refuerzo (RLVR) sobre la versión base de Qwen4-35B-A3B, publicado por el usuario maxhuangmax en Hugging Face. El modelo original es un Mixture of Experts (MoE) multimodal con 35B parámetros totales y aproximadamente 3,8B activos por token, contexto nativo de 1M tokens y capacidad de generar salidas de al menos 128K tokens.

La versión FP8 mantiene el esquema de cuantización oficial de Qwen4-35B-A3B: 20.992 proyecciones de expertos MoE en bloques [128, 128] con F8_E4M3 y escalas FP32, mientras que atención, Gated DeltaNet, router gates, expertos compartidos, embeddings, LM head y el codificador de visión permanecen en BF16. El resultado pesa 60,16 GB en disco (frente a 113,65 GB en BF16) e incluye etiquetas think para razonamiento controlable en cuatro niveles (`none`, `low`, `high`, `xhigh`).

Es relevante ahora porque reduce los requisitos de memoria de un modelo de 35B con ventana de 1M tokens a un formato desplegable con vLLM 0.36.0+ en GPUs de centro de datos, manteniendo capacidad de tool calling, agentes y visión bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con Gated DeltaNet y atención; multimodal (visión) |
| Parametros totales | 35B (56.823.261.843 elementos en pesos según metadatos Hub) |
| Parametros activos | 3,8B |
| Longitud de contexto | 1M tokens (ventana nativa) |
| Tipos de cuantizacion | FP8 por bloques [128, 128] F8_E4M3 con `weight_scale_inv` FP32 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un Mixture of Experts con 35B parámetros totales y 3,8B activos por token. Incluye mecanismos Gated DeltaNet junto con atención estándar, un router de expertos y expertos compartidos. La cuantización FP8 que nos ocupa mantiene en BF16 la atención, Gated DeltaNet, los router gates, los expertos compartidos, los embeddings, el LM head y el codificador de visión; solo se cuantizan las 20.992 proyecciones de expertos MoE en bloques [128, 128] y los 128 shards de embeddings PLE n-gram en F8_E4M3 calibrados.

Sobre la versión base limpia se realizó un post-entrenamiento mediante aprendizaje por refuerzo con recompensas verificables (RLVR), denominado ApexRL. La model card menciona mejoras en pruebas de ingeniería bilingüe (58/60 frente a 29/60 del base original en una prueba ciega de 6 tareas) y una disponibilidad de razonamiento controlable mediante etiquetas think con cuatro niveles (`none`, `low`, `high`, `xhigh`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó DPO.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo mediante etiquetas think (`none`, `low`, `high`, `xhigh`).
- Generación y revisión de código, incluidas pruebas HumanEval (92,0% en FP8, 100,0% en BF16).
- Razonamiento matemático, con resultados reportados de GSM8K 100,0%, MATH-500 100,0% y AIME 2025 80,0% en BF16.
- Tool calling y function calling (el parser `--tool-call-parser qwen4` está soportado en vLLM).
- Modo agente y razonamiento multi-paso.
- Capacidades multimodales de visión: pipeline `image-text-to-text` e inclusión del codificador de visión en BF16.
- Ventana de contexto nativa de 1M tokens y salida larga de al menos 128K tokens.
- Multilingüe: inglés y chino (inglés y chino, en/zh).
- Integración compatible con clientes OpenAI y con vLLM (`--enable-prefix-caching`, `--reasoning-parser qwen4`).

## Casos de uso

- Asistencia de código en producción: el modelo soporta tool calling y una ventana de 1M tokens, por lo que puede insertarse en pipelines de CI/CD o en revisiones de código de repositorios completos sin truncar archivos.
- Atención al cliente técnica multi-turno: el contexto amplio permite mantener conversaciones largas y adjuntar documentación o capturas a través de las capacidades de visión.
- Análisis de documentos e imágenes: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o páginas escaneadas y combinarla con contexto textual extenso.
- Generación de código en agentes autónomos: con niveles `none` o `low` de pensamiento puede encadenar llamadas a herramientas con latencia reducida, y con `high`/`xhigh` puede resolver tareas complejas de matemáticas o ingeniería.
- Razonamiento matemático y científico en entornos controlados: los resultados publicados de MATH-500 y AIME 2025 lo hacen apto para cuadernos de evaluación de problemas de competición o verificación formal asistida.
- Despliegue como API interna compatible con OpenAI: la receta de vLLM (`vllm serve ... --max-model-len 131072`) permite montar un endpoint local o privado con FP8 y caché de prefijos.
- Procesamiento de repositorios o logs de más de 100K tokens: la ventana de 1M permite auditar ficheros múltiples o registros completos, como en la prueba de auditoría TypeScript mencionada en la model card.

## Benchmarks y rendimiento

Los resultados publicados en la model card para la versión FP8 son los siguientes. Se indica también el BF16 de referencia cuando aparece en la tabla original.

| Benchmark | FP8 (vLLM) | BF16 (vLLM) |
|---|---:|---:|
| HumanEval | 92,0% | 100,0% |
| GSM8K | 100,0% | 100,0% |
| MATH-500 | 100,0% | 95,0% |
| MMLU-Pro | 88,0% (44/50) | 88,0% (44/50) |
| GPQA-Diamond | 80,0% (24/30) | no indicado en FP8 |
| ToolCall | 0,0% † | 4,0% † |
| Velocidad (Blackwell, vLLM) | 158,3 tok/s | 159,2 tok/s |

† La model card marca estos valores de ToolCall con nota al pie; no se ha incluido dicha nota en la información disponible, por lo que deben interpretarse con precaución. Los GGUF son aparte (Q8_0: 96,0% HumanEval, 100,0% GSM8K, 95,0% MATH-500, 92,0% MMLU-Pro, 92,0% ToolCall; velocidad 195,2 tok/s).

## Requisitos de hardware

- VRAM mínima para inferencia FP8: el repo ocupa 60,16 GB en disco, por lo que se necesita una GPU con al menos ~64 GB de VRAM (por ejemplo, H100 80GB, A100 80GB o B200) para servirlo completo en vLLM. La model card reporta 16,52 GiB de VRAM mínima solo para las variantes GGUF de menor bit-width de otro repositorio.
- GPU recomendadas para la versión FP8: vLLM 0.36.0+ en H100/A100 80GB o Blackwell (la velocidad publicada de 158,3 tok/s se midió en un GPU Blackwell).
- Consumo en GPU de consumo: la versión FP8 no cabe en tarjetas de 16–24 GB; para esas tarjetas la model card recomienda los GGUF del repositorio `Qwen4-35B-A3B-ApexRL-GGUF` (UD-IQ2_XXS: 16,52 GiB; UD-Q3_K_XL: 22,61 GiB; Q5_K_M o UD-Q4_K_XL para 32 GB).
- Opciones de despliegue: vLLM (recomendado, con `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`, `--trust-remote-code`) y llama.cpp/Ollama para los GGUF; la model card no confirma TGI.
- Rendimiento estimado: 158,3 tok/s en un solo flujo con vLLM sobre Blackwell; 195,2–201,9 tok/s con llama.cpp sobre GGUF en el mismo tipo de GPU. No se publican cifras de latencia ni de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL-FP8 (este) | 35B totales / 3,8B activos | 1M | FP8 bloque [128,128] | Apache-2.0 | 60,16 GB; 158,3 tok/s en Blackwell |
| Qwen4-35B-A3B-ApexRL (BF16) | 35B totales / 3,8B activos | 1M | BF16 (safetensors) | Apache-2.0 | 113,65 GB; 159,2 tok/s; referencia de máxima calidad |
| Qwen4-35B-A3B-ApexRL-Max (v3) | 35B totales / 3,8B activos (según la model card) | no disponible en la información | BF16, FP8, GGUF y Strata | Apache-2.0 (heredada, no verificada aquí) | Reporta 92,50% en AIME 2025 completo y 86,87% en GPQA-Diamond completo |
| Qwen4-35B-A3B-ApexRL-GGUF | 35B totales / 3,8B activos | 1M | 7 niveles GGUF + mmproj | Apache-2.0 | 35,42–59,98 GB; 195,2–201,9 tok/s en llama.cpp |

No se dispone en la información proporcionada de comparativas con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos; el modelo está entrenado y orientado a inglés y chino (en, zh), y los demás idiomas no están soportados de forma declarada.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido incorrecto; los benchmarks de razonamiento publicados (HumanEval, GSM8K, MATH-500) no garantizan fiabilidad en dominios abiertos.
- Limitaciones de contexto e idioma: aunque la ventana sea de 1M, el ejemplo de vLLM limita `--max-model-len` a 131072 por defecto; usar el contexto completo exige memoria adicional. Solo inglés y chino.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia de los pesos heredados del base Qwen4-35B-A3B en su repositorio oficial.
- Caveats de producción: la cuantización FP8 reduce precisión en algunas tareas (HumanEval baja de 100,0% en BF16 a 92,0% en FP8), y el ToolCall reportado es 0,0%† en FP8 frente a 4,0%† en BF16, un dato anómalo que la model card no explica. Para tool calling fiable, la propia tabla de la model card muestra mejores resultados con GGUF (`Q8_0`: 92,0%), por lo que debe validarse en el despliegue concreto.
- La model card recomienda `high`/`xhigh` para matemáticas de competición con al menos 49.152 tokens de salida, lo que incrementa coste y latencia.
- Reputación: el modelo lo publica un usuario individual (maxhuangmax, 383 descargas en el momento de la consulta) y no parece ser una versión oficial del equipo Qwen; la model card promociona otros productos (modelbank.ai, ModelBank Engine), algo a tener en cuenta.
- Los datos de rendimiento se midieron en una GPU Blackwell concreta; en otras arquitecturas pueden variar.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8
- Modelo base BF16: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL
- Repositorio GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF
- Versión Max (v3): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max
- Organización ModelBank en Hugging Face: https://huggingface.co/ModelBank
- ModelBank Desktop & Engine (GitHub): https://github.com/modelbank-ai/modelbank
- Sitio web: https://modelbank.ai
- Perfil en X del autor: https://x.com/MaxChinaMax

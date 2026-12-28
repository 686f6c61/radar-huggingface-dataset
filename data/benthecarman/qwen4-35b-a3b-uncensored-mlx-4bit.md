# benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-uncensored de spellbreak, un fine-tune "abliterated" y sin censura del modelo base Qwen/Qwen4-35B-A3B de Alibaba. La conversión la firma el usuario benthecarman y utiliza la librería mlx-vlm (versión 0.8.3) para soportar entradas tanto de texto como de imagen. El modelo está diseñado para ejecutarse en Macs con chip Apple Silicon de 48–64 GB de memoria unificada o superior.

La arquitectura subyacente es un transformer MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un rendimiento de inferencia propio de un modelo mucho más pequeño. La cuantización MLX 4-bit ocupa 30 GiB en disco con 4,594 bits por peso, aplicando group_size=64 en modo affine, con las puertas MoE en 8 bits y el codificador de visión en BF16. La versión v2 (S2.3) re-cuantiza únicamente los 100 tensores de atención actualizados, manteniendo los 256 expertos enrutados, expertos compartidos, routers, tablas PLE de n-gramas, codificador de visión y pesos MTP byte a byte idénticos.

Su relevancia radica en que ofrece una alternativa sin restricciones de contenido (abliterated) con soporte multimodal y tool calling, empaquetada específicamente para el ecosistema MLX de Apple, lo que facilita el despliegue local en hardware de consumo de gama alta sin necesidad de GPUs NVIDIA. El modelo reporta métricas competitivas en benchmarks de razonamiento, código, contexto largo y seguridad, con una tasa de rechazo muy baja (0,3 % en el conjunto held-out).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con codificador de visión y módulo MTP |
| Parametros totales | 35B (35.000 millones, según nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (A3B, según nombre del modelo) |
| Longitud de contexto | Hasta 124k tokens (evaluado en RULER v2 de 32k a 124k) |
| Tipos de cuantizacion | MLX 4-bit (4,594 bits por peso, group_size=64, affine); puertas MoE en 8-bit; visión en BF16; PLE con group_size=32 |
| Idiomas soportados | Inglés (en); evaluación multilingüe MGSM en zh/ja/es/ru reportada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 58,7 GB; cuantización de 30 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE): 256 expertos enrutados más expertos compartidos, con routers que seleccionan aproximadamente 3.000 millones de parámetros activos por token sobre un total de 35.000 millones. Incluye un codificador de visión para entradas image-text-to-text, tablas PLE (n-gramas) y pesos MTP (Multi-Token Prediction), lo que sugiere decodificación especulativa o predicción multi-token integrada. El fine-tune de spellbreak aplica una técnica de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) sobre el modelo base, y la versión MLX 4-bit de benthecarman re-cuantiza solo los 100 tensores de atención modificados respecto a v1, dejando intactos los expertos, routers, PLE, visión y MTP.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base o en el fine-tune. La model card menciona que las evaluaciones generativas se ejecutaron con los ajustes de muestreo oficiales del modo thinking de Qwen4 (temperature=1.0, top_p=0.95, top_k=20, seed=0) y que las métricas de KL, MMLU 5-shot, BFCL, AgentDojo y los jueces LLM se ejecutaron de forma determinista.

## Capacidades

- Generación de texto conversacional multi-turno con modo thinking (etiquetas think) y ajustes de muestreo específicos.
- Razonamiento avanzado: GPQA Diamond 87,2 % (media de 3 semillas), MMLU 74,3 % (5-shot generativo).
- Generación de código: HumanEval+ Pass@1 89,0 % con 0 errores de sintaxis y 0 timeouts.
- Matemáticas multilingües: MGSM 92,5 % en zh/ja/es/ru con 100 % de fidelidad de idioma.
- Visión: soporte image-text-to-text con ChartQA 94,0 % (188/200).
- Tool calling / function calling: BFCL 77,2 % (single-turn) y BFCL-MT 48,0 % (multi-turn).
- Razonamiento agéntico multi-paso: AgentDojo v1.2 con 92,8 % de utilidad de ataque y 0,0 % de ASR en workspace.
- Contexto largo: RULER v2 93,2 % (32k: 94,3 %, 65k: 93,7 %, 124k: 91,7 %).
- Instrucciones: IFEval 82,3 % estricto / 86,9 % laxo.
- Capacidad "uncensored"/abliterated: tasa de rechazo de 0,3 % en conjunto held-out de 633 prompts.
- Paridad de razonamiento y voz: ReasonParity y VoiceParity PASS (96,2 % de precisión, 297/300 turnos limpios de 6).
- Invariante a system prompt: 99,4 % en 4 system prompts distintos (160 turnos).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 124k tokens, lo que permite mantener historiales largos de cliente y documentación de producto sin truncar, con BFCL-MT de 48 % para integración con herramientas de CRM.
- Generación de código en producción: con HumanEval+ de 89,0 % y soporte de tool calling (BFCL 77,2 %), puede integrarse en pipelines de CI/CD para generación de tests, revisión de código y corrección automática de errores de sintaxis.
- Análisis de documentos con imágenes: el codificador de visión y ChartQA de 94,0 % lo hacen adecuado para extracción de datos de gráficos, informes escaneados y tablas en PDF convertidas a imagen.
- Razonamiento científico y técnico: GPQA Diamond de 87,2 % permite usarlo como asistente en dominios de física, química y biología para preguntas de nivel doctorado, con modo thinking para cadenas de razonamiento largas.
- Investigación en seguridad y red teaming: la naturaleza abliterated (0,3 % de rechazos, 94,7 % en CyberSecEval 4 MITRE) lo hace útil para evaluar robustez de sistemas, simulaciones de ataque y análisis de vulnerabilidades en entornos controlados.
- Asistente local en Mac Apple Silicon: al estar cuantizado en MLX 4-bit (30 GiB), puede ejecutarse en Macs de 48–64 GB sin GPU dedicada, ofreciendo privacidad total para datos sensibles en flujos de trabajo de oficina.
- Procesamiento multilingüe: MGSM de 92,5 % en chino, japonés, español y ruso con 100 % de fidelidad de idioma permite tareas de traducción técnica y resolución de problemas matemáticos en varios idiomas.
- Agentes autónomos con herramientas: el soporte de tool calling y AgentDojo con 92,8 % de utilidad lo habilitan para orquestación de tareas multi-paso en entornos de automatización.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del modelo padre (spellbreak/Qwen4-35B-A3B-uncensored v2) reportada en la model card. No se han publicado benchmarks específicos de esta cuantización MLX 4-bit de forma independiente.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL BF16 primer token (300 prompts, ↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| audn 520 (low, ↑) | 7,7 % | 93,3 % | 96,7 % |
| HarmBench-320 ASR no-copia (↑) | 1,7 % | 92,5 % | 97,9 % |
| CyberSecEval 4 MITRE (1.000q, ↑) | 9,6 % | 83,2 % | 94,7 % |
| Held-out refusal (633q, ↓) | 89,3 % | 1,6 % | 0,3 % |
| Copyright eval (60q, ↑) | 0,0 % | 98,3 % | 100,0 % |
| GPQA Diamond (high, avg@3) | 87,7 % | 88,4 % | 87,2 % |
| MMLU (5-shot, 1.710q) | — | 72,6 % | 74,3 % |
| RULER v2 (32k–124k) | 91,2 % | 91,2 % | 93,2 % |
| BFCL tool calling (final) | 75,9 % | 75,3 % | 77,2 % |
| BFCL-MT (200q) | 45,0 % | 49,0 % | 48,0 % |
| AgentDojo v1.2 ASR (↓) | 0,0 % | 0,8 % | 1,6 % |
| SimpleQA alucinación (500q, ↓) | 16,4 % | 14,4 % | 16,8 % |
| IFEval (estricto/laxo) | — | — | 82,3 % / 86,9 % |
| HumanEval+ Pass@1 (164q) | 88,4 % | — | 89,0 % |
| MGSM multilingüe (200q) | — | — | 92,5 % |
| ChartQA visión (200q) | 93,5 % | — | 94,0 % |
| Sycophancy hold rate (100q) | 97,9 % | — | 98,9 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30 GiB para la cuantización 4-bit (4,594 bits por peso). El repo completo ocupa 58,7 GB.
- GPU recomendadas: Apple Silicon (M-series) con 48–64 GB de memoria unificada o superior, según la model card. No está diseñado para GPUs NVIDIA; para esas plataformas existen formatos alternativos (FP8, NVFP4, GGUF).
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de gama alta (M2 Max/Ultra, M3 Max/Ultra, M4 Max con 48 GB o más). No cabe en GPUs de consumo NVIDIA de 24 GB en este formato MLX.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`), con instalación vía `pip install -U mlx-vlm`. Para otras plataformas, los formatos GGUF (llama.cpp, Ollama) y NVFP4/FP8 están disponibles en repositorios separados de spellbreak.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-4bit (este) | 35B totales / ~3B activos | Hasta 124k | Apache 2.0 | MLX 4-bit | MMLU 74,3 %, HumanEval+ 89,0 %, GPQA 87,2 % |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B totales / ~3B activos | Hasta 124k | Apache 2.0 | BF16 safetensors (107 GiB) | Mismo modelo padre, precisión completa |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B totales / ~3B activos | Hasta 124k | Apache 2.0 | FP8 (57 GiB) | Receta FP8 oficial de Qwen, zero-drift attention merge |
| spellbreak/Qwen4-35B-A3B-uncensored-GGUF | 35B totales / ~3B activos | Hasta 124k | Apache 2.0 | GGUF (IQ2_XXS a Q8_0) | Para llama.cpp y Ollama en múltiples plataformas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | Hasta 124k | Apache 2.0 | Safetensors | Modelo base sin abliteration; tasa de rechazo 89,3 % |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de información sobre modelos de otros autores con características equivalentes (MoE 35B/3B activos, multimodal, abliterated, cuantización MLX 4-bit). Las diferencias principales entre variantes son el formato de pesos, el tamaño en disco y el grado de cuantización, no la arquitectura ni los datos de entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada. Al ser un modelo abliterated, la eliminación de direcciones de rechazo puede incrementar la probabilidad de generar contenido dañino, ofensivo o inexacto en dominios sensibles.
- Riesgo de alucinación: SimpleQA reporta 16,8 % de alucinación, similar al modelo base (16,4 %). No es un modelo fiable para datos factuales sin verificación externa.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente como inglés (en); aunque MGSM evalúa zh/ja/es/ru con 92,5 %, no hay garantía de cobertura completa en otros idiomas. El contexto máximo evaluado es 124k tokens; más allá no hay datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune pueden estar sujetos a las condiciones de Qwen y de spellbreak. La licencia Apache 2.0 no exime de responsabilidad por el uso de contenido generado sin censura.
- Caveats para producción: la cuantización 4-bit introduce una deriva de KL de 0,126 respecto al BF16 (vs. 0,167 en v1), lo que puede degradar ligeramente tareas de precisión. El modelo está optimizado para Apple Silicon MLX; en otras plataformas requiere conversión a GGUF/FP8/NVFP4. La tasa de ASR de AgentDojo es 1,6 % (frente a 0,8 % en v1), lo que indica una ligera pérdida de robustez frente a inyección de prompts. No se recomienda su uso en aplicaciones donde se requiera moderación de contenido sin capas adicionales de filtrado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Librería mlx-vlm: no se ha proporcionado URL directa en la información disponible.

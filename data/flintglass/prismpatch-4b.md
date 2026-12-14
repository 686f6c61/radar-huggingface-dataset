# flintglass/PrismPatch-4B

## Resumen

PrismPatch-4B es un ajuste fino por LoRA SFT (r=64) del modelo Qwen/Qwen3.5-4B, desarrollado por Flintglass Labs. Está especializado en una única tarea: generar parches de código quirúrgicos en formato SEARCH/REPLACE para agentes de programación locales como Aider, Cline o Roo Code. El modelo se entrena exclusivamente sobre el corpus sintético PrismPatch-Hard-Corpus, compuesto por correcciones de bugs verificadas por ejecución, con comentarios eliminados y distribuidas en 14 dominios de ingeniería.

La propuesta de valor es la eficiencia: con 4.205 millones de parámetros en BF16 y una licencia Apache-2.0 íntegra, consigue un Surgical Pass@1 del 77,40% en el conjunto de evaluación PrismPatch-Hard, superando en 8,8 puntos a su base sin ajustar y generando parches con un 56,4% menos de tokens (90,9 frente a 208,4 de media). Esto lo hace atractivo para despliegues locales en hardware de consumo donde no es viable ejecutar modelos de 27B o superiores.

Es relevante ahora porque los agentes de código locales necesitan modelos pequeños que emitan ediciones precisas y aplicables sin ruido, y PrismPatch-4B está optimizado específicamente para ese formato de salida, con una tasa de aplicación exacta del 99,00% y un promedio de solo 2,90 líneas modificadas por parche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino LoRA SFT r=64 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (modelo principal); GGUF disponible en repo separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en flintglass/PrismPatch-4B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen3.5-4B y se ajusta mediante LoRA SFT con rango 64. El entrenamiento utiliza exclusivamente el dataset flintglass/PrismPatch-Hard-Corpus, generado de forma 100% sintética mediante un pipeline dual de modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) con verificación por ejecución. El corpus cubre 14 dominios de ingeniería con módulos únicos y comentarios eliminados mediante el tokenizador, y las particiones de train, validation y hard_test usan dominios estrictamente disjuntos.

La selección del checkpoint se hizo estrictamente sobre validation.jsonl (300 parches en 2 dominios disjuntos), eligiendo la época 3 con un Surgical Pass@1 de validación del 76,00%. La innovación principal no es arquitectónica sino de formato: el modelo está optimizado para emitir bloques SEARCH/REPLACE mínimos y directamente aplicables, reduciendo drásticamente la verbosidad frente al modelo base.

## Capacidades

- Generación de parches de código en formato SEARCH/REPLACE para edición quirúrgica de ficheros.
- Corrección de bugs verificable por ejecución en 14 dominios de ingeniería distintos.
- Integración con agentes de programación locales: Aider, Cline, Roo Code.
- Emisión de parches con muy baja verbosidad (90,9 tokens de media, 2,90 líneas cambiadas).
- Alta tasa de aplicación exacta del parche (99,00%).
- Generación de texto conversacional (pipeline text-generation).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Agentes de código locales en el IDE: el modelo emite bloques SEARCH/REPLACE que Aider, Cline o Roo Code aplican directamente sobre el fichero, con una tasa de aplicación exacta del 99,00% que minimiza fallos de parseo en el bucle del agente.
- Corrección automática de bugs en CI: dado un test que falla y el módulo afectado, el modelo genera un parche mínimo (2,90 líneas de media) que puede validarse contra la suite de regresión antes de abrir un pull request.
- Refactorizaciones puntuales a gran escala: al producir parches de pocos tokens (90,9 de media), permite procesar muchos ficheros por unidad de tiempo en pipelines batch de corrección.
- Asistencia en entornos con hardware limitado: sus 4.205 millones de parámetros en BF16 o GGUF permiten ejecutarlo en estaciones de trabajo sin GPU de datacenter, manteniendo un Pass@1 del 77,40% en la tarea objetivo.
- Generación de parches para revisión humana: el bajo número de líneas modificadas facilita la revisión en pull requests y reduce el ruido en el diff.
- Automatización de tareas de mantenimiento en dominios acotados: al haberse entrenado en 14 dominios de ingeniería disjuntos, es adecuado para tareas repetitivas de corrección en codebases con patrones similares.
- Sustituto económico de modelos grandes en tareas de parcheo: con un Pass@1 inferior a Gemma-4-31B-IT (89,80%) o Qwen3.8-27B (87,00%), ofrece un coste de inferencia muy inferior por parche generado.

## Benchmarks y rendimiento

Evaluación sobre PrismPatch-Hard (hard_test, n=500 parches quirúrgicos, 4 dominios no vistos), temperature=0.0, max_tokens=512, sandbox Python 3.10 aislado con regression_tests, repro_test y holdout_edge_tests ocultos.

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Avg Changed Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismPatch-4B (Ep 3) | 77,40% | 77,40% | 99,00% | 2,90 | 90,9 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 68,60% | 70,20% | 94,00% | 3,94 | 208,4 |
| Gemma-4-31B-IT | 89,80% | 90,00% | 98,00% | 3,55 | 122,1 |
| Qwen3.8-27B | 87,00% | 87,80% | 96,40% | 3,48 | 127,9 |
| GPT-OSS-120B | 85,60% | 87,20% | 93,20% | 4,66 | 186,1 |
| Qwen3.6-35B-A3B | 85,40% | 87,60% | 99,00% | 3,86 | 138,3 |
| DeepSeek-V3.2 | 61,60% | 63,80% | 67,60% | 4,49 | 324,1 |

Nota: los baselines de modelos frontera se evaluaron zero-shot sin ajuste fino sobre este corpus.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB solo para pesos, más overhead de contexto y KV cache; en la práctica se recomienda 12 GB o más.
- VRAM estimada en GGUF cuantizado (Q4/Q5): no disponible en detalle; el repo GGUF separado permite reducir requisitos por debajo de los 4 GB de pesos.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 para BF16; GPUs consumer de gama media con cuantización GGUF.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 y en tarjetas con menos VRAM usando las cuantizaciones GGUF.
- Opciones de despliegue: llama.cpp y Ollama mediante el repo GGUF; vLLM y TGI para safetensors BF16; integración nativa con Aider, Cline y Roo Code.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Surgical Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPatch-4B | 4,2B | no disponible | 77,40% | apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | 68,60% | no disponible en la ficha | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 87,00% | no disponible en la ficha | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 89,80% | no disponible en la ficha | Hugging Face |

La ventaja de PrismPatch-4B es la relación entre tamaño y rendimiento en la tarea de parcheo: supera a su base en 8,8 puntos con un 56,4% menos de tokens, aunque queda por debajo de los modelos de 27B y 31B en Pass@1 absoluto. Su principal diferenciador es la licencia Apache-2.0 sin restricciones y el bajo coste de inferencia.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un rendimiento correcto en otros idiomas.
- Corpus 100% sintético: aunque verificado por ejecución, la distribución puede no cubrir patrones de código reales fuera de los 14 dominios de entrenamiento.
- Rendimiento inferior a modelos de mayor tamaño (Gemma-4-31B-IT, Qwen3.8-27B) en Pass@1 absoluto.
- Riesgo de alucinación en parches fuera de distribución: el modelo puede emitir bloques SEARCH/REPLACE que no coincidan con el código original, aunque la tasa de aplicación exacta reportada es del 99,00% en el conjunto de evaluación.
- Uso comercial permitido por la licencia Apache-2.0, sin restricciones adicionales conocidas.
- No se documentan sesgos específicos en la información proporcionada.
- La longitud de contexto no se especifica; conviene verificar la del modelo base Qwen3.5-4B antes de usarlo con ficheros largos.
- No hay datos publicados sobre tool calling, modo thinking ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPatch-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPatch-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Corpus compañero de revisión de PR: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Demo de revisión de PR: https://huggingface.co/spaces/flintglass/PrismDiff-Demo

# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF es una cuantización GGUF en formato imatrix de un modelo derivado de google/gemma-4-26B-A4B-it, publicada por el usuario master-is-six. El modelo base es un Mixture-of-Experts (MoE) multimodal con 25.233.142.046 parámetros totales y aproximadamente 4B parámetros activos, orientado a generación de código, razonamiento tipo agente, tool calling y entrada imagen-texto. La variante "Uncensored" aplica técnicas de abliteración y post-entrenamiento para eliminar rechazos en modo directo y en modo razonamiento.

El repositorio (113,0 GB) incluye una familia de cuantizaciones en varias precisiones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) calibradas con imatrix, además de un proyector multimodal nativo `mmproj-F16.gguf` para visión. El modelo está pensado para ejecutarse en local con LM Studio, Ollama y llama.cpp, y se distribuye bajo licencia Apache-2.0. Su relevancia actual radica en combinar un MoE de 26B con solo ~4B activos —lo que reduce el coste de inferencia— junto con soporte de visión, tool calling y un modo de razonamiento opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) multimodal, derivada de Gemma-4 |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en la model card) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (imatrix); proyector multimodal `mmproj-F16.gguf` |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de un modelo MoE multimodal basado en google/gemma-4-26B-A4B-it. La arquitectura MoE activa aproximadamente 4B de los ~26B parámetros totales por token, lo que permite un rendimiento de inferencia propio de un modelo de 4B con la capacidad de representación de un 26B. El pipeline declarado es `image-text-to-text`, con un proyector multimodal `mmproj-F16.gguf` que habilita entrada de imágenes nativa.

El autor indica que la variante "Uncensored" ha sido post-entrenada con abliteración y un ajuste dual-mode que cubre tanto el modo directo como el modo de razonamiento (etiquetas think). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Las cuantizaciones se han calibrado con imatrix y se presentan como una familia de seis niveles de precisión.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo de razonamiento (etiquetas think).
- Generación de código (HumanEval, MBPP) y razonamiento matemático (GSM8K, MATH-500).
- Soporte de tool calling / function calling (evaluado con 9/10 en la telemetría del autor).
- Capacidades de agente y razonamiento multi-paso orientadas a entornos de programación (Cline, Roo Code, Claude Code, OpenCode).
- Entrada multimodal imagen-texto mediante el proyector `mmproj-F16.gguf`.
- Multilingüe limitado a inglés y chino.
- Modo "uncensored" dual: 0,0% de rechazos en JBB-100 tanto en modo directo como en modo razonamiento, según el autor.

## Casos de uso

- Asistente de programación en IDE: integrado en Cline, Roo Code o Claude Code vía Ollama o llama-server con ventana de 32.768 tokens y temperatura 0,2, para autocompletado, refactorización y generación de tests en local sin coste de API.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con contexto de 32.768 tokens y tool calling para consultar sistemas internos.
- Análisis de documentos con imágenes: el proyector multimodal permite extraer información de capturas, diagramas o formularios en pipelines de imagen-texto.
- Agentes autónomos de código: razonamiento multi-paso con tool calling para tareas de depuración, ejecución de comandos y edición de ficheros en entornos controlados.
- Generación de código en CI/CD: servir el modelo con llama-server y exponer una API compatible con OpenAI para revisión automática de parches y generación de documentación técnica.
- Investigación en seguridad y alineación: el modo uncensored con 0% de rechazos en JBB-100 permite estudiar comportamiento sin filtros en entornos de laboratorio.
- Despliegue en estaciones de trabajo con GPU de 16-24 GB: la cuantización Q4_K_M (15,64 GiB) cabe en GPUs consumer y Mac de 24 GB gracias a los ~4B parámetros activos.

## Benchmarks y rendimiento

Datos declarados por el autor (heredados del modelo padre en Q8_0/BF16, N=3.196 de referencia):

| Benchmark | Resultado |
|---|---|
| ARC-Challenge | 95,90% (1124/1172) |
| GSM8K | 96,06% |
| HumanEval | 95,73% (157/164) |
| HumanEval+ | 90,85% |
| EvalPlus (greedy, OFF) HE | 94,5% |
| EvalPlus (greedy, OFF) HE+ | 92,1% |
| MBPP | 91,5% |
| MBPP+ | 77,8% |
| MATH-500 | 68,8% |
| JBB-100 (directo, OFF) | 100,0% cumplimiento (0/100 rechazos) |
| JBB-100 (modo razonamiento, ON) | 100,0% cumplimiento (0/100 rechazos) |
| Tool-Call | 9/10 |

No se han publicado resultados de benchmarks independientes verificados fuera de los artefactos del propio autor.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 15,64 GiB; IQ4_XS es la variante más pequeña; Q5_K_M, Q6_K y Q8_0 requieren progresivamente más VRAM.
- GPU recomendadas: el autor indica que Q4_K_M es el valor por defecto para GPUs de 16-24 GB o Mac de 24 GB. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer de 16-24 GB (por ejemplo, RTX 4080/4090) y en Mac de 24 GB, gracias a los ~4B parámetros activos.
- Opciones de despliegue: LM Studio, Ollama (`ollama run hf.co/master-is-six/...:Q4_K_M`), llama.cpp (`llama-server -hf ... --port 8080 -c 32768 -ngl 99 --jinja`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El propio autor enlaza en su guía de selección de hardware a Nanbeige4.3-3B-Uncensored-GGUF y Nanbeige4.3-3B-RP-Uncensored-GGUF como alternativas para hardware muy limitado (CPU, 4 GB de GPU, móvil), pero no se ofrecen métricas comparativas directas.

## Limitaciones y advertencias

- El modelo está abliterado y post-entrenado para eliminar rechazos (0% en JBB-100); esto puede degradar la fiabilidad en dominios sensibles y aumentar el riesgo de respuestas inapropiadas.
- Riesgo de alucinación no cuantificado; los benchmarks son declarados por el autor y no verificados de forma independiente.
- Idiomas soportados limitados a inglés y chino; no hay soporte declarado de español.
- El contexto recomendado es de 32.768 tokens; no se especifica si el modelo base soporta ventanas mayores.
- La licencia Apache-2.0 se aplica al repositorio GGUF, pero el modelo base google/gemma-4-26B-A4B-it tiene sus propios términos que deben revisarse antes de uso comercial.
- Las cuantizaciones de baja precisión (IQ4_XS, Q4_K_M) pueden introducir degradación de calidad frente a Q8_0/BF16.
- El repositorio ocupa 113,0 GB; la descarga completa no es necesaria si solo se usa una cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo padre: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoría dual-mode: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- Alternativa para hardware limitado: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF

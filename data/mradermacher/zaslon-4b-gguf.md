# mradermacher/Zaslon-4B-GGUF

## Resumen

Zaslon-4B-GGUF es la distribucion en formato GGUF del modelo Zaslon-4B, un modelo de lenguaje de 4.326.350.848 parametros (~4,3B) desarrollado originalmente por EvaRnimtb y cuantizado por mradermacher. Esta especializado en seguridad de agentes: deteccion de prompt injection (directa e indirecta), funcionamiento como guardrail y evaluacion de riesgos en flujos con agentes, segun las etiquetas de la model card (security, prompt-injection, indirect-prompt-injection, agent-safety, guardrail). Se distribuye bajo licencia Apache 2.0.

El modelo se anuncia como derivado de la familia Qwen3.5 (tag `qwen3.5`) y entrenado con tecnicas de refuerzo como GRPO y RLVR, ademas de usar Unsloth en el proceso. El repositorio GGUF facilita su despliegue en entornos locales y de produccion mediante llama.cpp, Ollama o servidores compatibles con GGUF, con cuantizaciones desde 2,1 GB (Q2_K) hasta 8,8 GB (f16).

Es relevante ahora porque los flujos basados en agentes y tool calling introducen superficies de ataque especificas (prompt injection indirecta en contenido recuperado, manipulado por terceros), y un modelo pequeno y cuantizable como este permite incorporar una capa de deteccion/guardrail con requisitos de hardware modestos, sin depender de un modelo grande como filtro de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5, segun tag de la model card); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No es MoE segun la informacion disponible; no aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (`language: en` en la model card); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); repo base en formato de transformers/safetensors (fuente de la cuantizacion) |

## Arquitectura y entrenamiento

La model card indica que Zaslon-4B es un modelo de ~4,3B parametros de la familia Qwen3.5 y que fue entrenado con tecnicas de aprendizaje por refuerzo: GRPO y RLVR (reinforcement learning with verifiable rewards), con apoyo de Unsloth. Las etiquetas `grpo`, `rlvr`, `unsloth` y `qwen3.5` confirman el enfoque, pero no se publican detalles sobre numero de tokens de entrenamiento, composicion del dataset, esfuerzos de DPO o RLHF, ni innovaciones concretas de arquitectura (atencion lineal, decodificacion especulativa, etc.) en la informacion disponible.

El repositorio GGUF es una cuantizacion estatica del modelo base EvaRnimtb/Zaslon-4B realizada por mradermacher. La model card aclara que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion y que la cuantizacion se genero con `quantize_version: 2` y `output_tensor_quantised: 1`, con skipping de mmproj y sin proyeccion multimodal (no se incluye un proyector de vision). El tamano total del repo es de 40,3 GB.

## Capacidades

- Deteccion de prompt injection directa e indirecta, segun las etiquetas `prompt-injection` e `indirect-prompt-injection`.
- Funcionamiento como guardrail o modulo de seguridad intercalado en flujos de agentes (`agent-safety`, `guardrail`).
- Evaluacion de riesgos en contenido recuperado externamente (p.ej. resultados de herramientas o documentos).
- Capacidades conversacionales (`conversational` en las etiquetas) y formato de chat compatible con endpoints.
- Soporte de generacion de texto general, aunque el foco declarado es la seguridad de agentes; capacidades de codigo, matematicas, razonamiento avanzado o tool calling no se detallan en la informacion disponible.
- Multilinguismo limitado al ingles segun la model card (`language: en`); no se declaran capacidades en otros idiomas.
- Sin capacidades multimodales (vision/audio) declaradas; el repo GGUF no incluye mmproj.

## Casos de uso

- Filtro de seguridad para agentes LLM en produccion: colocar Zaslon-4B como clasificador de guardrail antes de ejecutar acciones de un agente, detectando intentos de prompt injection indirecta en contenido recuperado (documentos, resultados de busqueda, respuestas de herramientas) antes de pasarlo al modelo principal. Su tamano de ~4,3B y su cuantizacion Q4_K_M (2,9 GB) permiten ejecutarlo en local con baja latencia.
- Proteccion de pipelines RAG: analizar pasajes recuperados de fuentes no confiables (foros, correos, paginas web) para detectar instrucciones maliciosas antes de que lleguen al prompt del modelo generador.
- Validacion de entradas de usuario en chatbots: usarlo como capa previa que clasifica si el mensaje de un usuario contiene un intento de manipular el comportamiento del asistente (jailbreak / injection) antes de procesarlo con el modelo principal.
- Asegurar tool calling en entornos de agentes: ante una propuesta de llamada a herramienta, pasar el contexto que la origina por Zaslon-4B para verificar que no proviene de una inyeccion indirecta que intente exfiltrar datos o ejecutar acciones no autorizadas.
- Monitoreo de contenido en plataformas colaborativas: procesar comentarios, PRs o issues abiertos por terceros para detectar instrucciones ocultas dirigidas a bots que automatizan tareas en el repositorio (revision de codigo, triaje de issues).
- Despliegue en entornos air-gapped o edge: la version cuantizada Q2_K (2,1 GB) o Q4_K_S (2,7 GB) cabe en GPUs de consumo y en equipos sin GPU, permitiendo llevar la capa de seguridad tambien a entornos con conectividad limitada o requisitos de privacidad estrictos.
- Gateway de API de LLM: integrar Zaslon-4B como paso intermedio en un proxy de LLM que analiza tanto los prompts entrantes como las respuestas de herramientas, gracias a la compatibilidad con endpoints y a los formatos GGUF ampliamente soportados (llama.cpp, Ollama, vLLM via GGUF/transformers).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluyendo overhead de contexto y runtime):
  - Q2_K: ~2,5-3 GB.
  - Q4_K_S / Q4_K_M: ~3-4 GB (tamano de archivo 2,7-2,9 GB).
  - Q8_0: ~5,5-6 GB.
  - f16: ~10-11 GB.
- GPU recomendadas: para inferencia en servidor, A100/H100 sobre-dimensionadas para un modelo de 4B; para despliegue realista, L4, L40S, A10 o T4 (con Q4) son suficientes. En consumo, RTX 3060 12 GB, RTX 4060 Ti, RTX 4070/4090 funcionan holgadamente en Q4/Q8.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q8_0 en GPUs con >= 6 GB VRAM; la f16 requiere ~10-11 GB.
- Opciones de despliegue: llama.cpp (binario `llama-cli` o `llama-server`), Ollama (importando el GGUF), llama.cpp-based servers (llama-cpp-python), LM Studio, y en general cualquier runtime que consuma GGUF. La model card indica compatibilidad con `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de benchmarks ni de rendimiento de seguridad publicados en la informacion disponible, por lo que la comparativa cuantitativa no puede establecerse. Se ofrece comparativa estructural con guardrails open source de tamano comparable:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zaslon-4B (GGUF, mradermacher) | ~4,3B | no disponible | Apache 2.0 | GGUF | Enfocado en prompt injection y agent safety; cuantizaciones Q2_K a f16 |
| Llama Prompt Guard 2 (familia Meta) | no disponible (variantes 86M y 22M) | no disponible | licencia Llama (restricciones) | safetensors/GGUF | Clasificador de inyeccion; mucho menor tamano |
| Granite Guardian (IBM) | no disponible (variantes 2B y 8B) | no disponible | Apache 2.0 | safetensors/GGUF | Familia de guardrails de IBM; requiere comparativa con benchmarks de referencia |
| ShieldGemma (Google) | no disponible (variantes 2B y 9B) | no disponible | licencia Gemma (terminos especificos) | safetensors | Guardrail generalista, no especificamente de inyeccion |

Nota: los parametros y contextos de los modelos alternativos no estan detallados en la informacion proporcionada; las celdas "no disponible" reflejan esa falta de datos, no la ausencia del modelo.

## Limitaciones y advertencias

- El modelo declara soporte unicamente de ingles; el rendimiento en castellano u otros idiomas no esta verificado y su uso fuera del ingles es un riesgo.
- Es un guardrail, no un modelo generalista de alta capacidad: no se documentan benchmarks de razonamiento, codigo o matematicas, por lo que no deberia usarse como modelo principal de generacion.
- La deteccion de prompt injection tiene falsos positivos y falsos negativos por naturaleza; en produccion conviene combinarla con politicas heuristicas y monitorizacion, no depender solo del modelo.
- No hay datos publicados de benchmarks ni de longitud de contexto; planificar el uso con margenes conservadores de contexto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base original (EvaRnimtb/Zaslon-4B) y de Qwen3.5 (familia de la que deriva), ya que la licencia del derivado puede arrastrar obligaciones del modelo origen.
- Los repositorios GGUF de mradermacher se publican con "static quants"; no hay cuantizaciones ponderadas/imatrix, lo que puede afectar ligeramente a la calidad en cuantizaciones bajas (Q2_K/Q3_K) respecto a versiones imatrix.
- No incluye proyector multimodal (`skip_mmproj`), por lo que no se puede usar para analisis de imagenes aunque el modelo base tuviera alguna capacidad multimodal.
- No hay informacion sobre sesgos ni sobre la composicion del dataset de entrenamiento; el sesgo y la robustez frente a ataques adversariales no estan documentados.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Zaslon-4B-GGUF
- Modelo base: https://huggingface.co/EvaRnimtb/Zaslon-4B
- Pagina resumen de cuants (HF TST): https://hf.tst.eu/model#Zaslon-4B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Graph de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones GGUF (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ / peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

# alphaedge-ai/gemma-3-1b-it-ast-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-ast-32768` es una version podada (trimmed) del modelo instructivo `google/gemma-3-1b-it` de Google, especializada en asturiano (`ast`) mediante la reduccion del vocabulario del tokenizador de 262.144 a 32.768 tokens. El proceso, documentado en el blog de Hugging Face sobre trimming, elimina los tokens poco frecuentes en el idioma objetivo y reconstruye el modelo con una matriz de embeddings y una cabeza de salida mas pequenas, lo que reduce el numero de parametros un 26,43% (de 999.885.952 a 735.644.800) y el peso en disco aproximadamente en la misma proporcion.

El modelo conserva la arquitectura transformer decoder-only de Gemma 3 (familia `gemma3_text`) y su ajuste instructivo original, pero su tokenizador y sus capas de entrada/salida estan recortados al subconjunto de tokens relevantes para asturiano, minado a partir de 63.347 textos del dataset `lbourdois/fineweb-2-trimming`. Es relevante para despliegues en entornos con recursos muy limitados (edge, movil, CPU) donde se necesite generacion de texto en asturiano con una huella de memoria notablemente menor que el modelo original, a costa de perder cobertura en otros idiomas.

El repo ocupa 1,5 GB, usa pesos en `safetensors`, se distribuye bajo los Terminos de Uso de Gemma y esta pensado para su uso con `transformers` y con text-generation-inference (es compatible con endpoints). No es un modelo oficial de Google: es una derivacion de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `gemma3_text`, derivada de Gemma 3) |
| Parametros totales | 735.644.800 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo del nombre, 32768, sugiere 32.768 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Asturiano (`ast`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamano del repo 1,5 GB; biblioteca `transformers`; pipeline `text-generation`; modelo base `google/gemma-3-1b-it` (relacion: quantized); dataset de minado `lbourdois/fineweb-2-trimming`; 13 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only denso de la familia Gemma 3 (informe tecnico arXiv:2503.19786). Sobre esa base se aplica la tecnica de **trimming**: se analiza la frecuencia de tokens en un corpus en asturiano (63.347 textos extraidos de `lbourdois/fineweb-2-trimming`) y se conservan los 32.768 tokens mas relevantes, descartando el resto del vocabulario original de 262.144 tokens (reduccion del 87,50%). Las matrices de embeddings de entrada y la cabeza de salida se recortan en consecuencia, lo que explica la reduccion del 26,43% en parametros totales.

No se ha realizado un reentrenamiento completo ni un ajuste adicional documentado: la model card indica que el modelo podado "deberia comportarse de forma similar al original" con 32.768 tokens y una huella de memoria mucho menor, pero advierte de que puede rendir peor en otros idiomas porque se han eliminado tokens poco usados en el idioma seleccionado. No se documentan datos sobre RLHF/DPO adicionales, composicion exacta del dataset de instrucciones ni innovaciones tecnicas propias mas alla del procedimiento de trimming descrito en el blog de Hugging Face.

## Capacidades

- Generacion de texto conversacional en asturiano, con plantilla de chat (`apply_chat_template`) heredada del modelo instructivo base.
- Razonamiento y generacion de codigo basicos, heredados del ajuste instructivo de Gemma 3 1B (no verificados especificamente en asturiano).
- Capacidad multilingue muy restringida: el vocabulario recortado esta orientado a asturiano, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Compatibilidad con `transformers` y con text-generation-inference (flag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido (etiquetas think) en la informacion proporcionada; el modelo base Gemma 3 1B es multimodal en su version completa, pero esta derivacion usa el componente `gemma3_text` y no declara soporte de imagen.

## Casos de uso

- **Generacion de texto en asturiano en dispositivos con recursos limitados**: con 735 M de parametros y un vocabulario de 32.768 tokens, el modelo cabe en CPU o en GPUs de gama baja, lo que permite desplegar asistentes de texto en asturiano en entornos edge o moviles donde el Gemma 3 1B original (999 M) resultaria mas pesado.
- **Prototipado rapido de aplicaciones conversacionales en asturiano**: la plantilla de chat y la integracion directa con `transformers` permiten montar un chatbot de pruebas en pocas lineas de codigo para validar flujos de producto antes de invertir en modelos mayores.
- **Traduccion y redaccion asistida de textos administrativos o educativos en asturiano**: el modelo puede generar borradores o reformulaciones en asturiano en entornos con presupuesto de memoria reducido, aunque conviene revisar la calidad por la perdida de cobertura del vocabulario.
- **Investigacion sobre trimming y compresion de vocabulario**: el modelo sirve como caso de estudio reproducible (dataset de minado publico y metodo documentado) para evaluar el impacto de reducir el vocabulario en el rendimiento de un LLM pequeno.
- **Generacion de contenido en lote con bajo coste de inferencia**: al tener menos parametros y un vocabulario mas pequeno, la matriz de embeddings y la capa de salida son mas ligeras, lo que reduce el coste por token en tareas de generacion masiva en asturiano.
- **Integracion en pipelines de text-generation-inference**: el flag `endpoints_compatible` permite servirlo detras de una API compatible con TGI en infraestructura propia con requisitos de memoria modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta estadisticas comparativas de tamano (vocabulario 262.144 -> 32.768 tokens, -87,50%; parametros 999.885.952 -> 735.644.800, -26,43%) y la afirmacion cualitativa de que el rendimiento "deberia ser similar" al original en asturiano, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones especificas en asturiano.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 735,6 M de parametros, en fp16/bf16 se necesitan aproximadamente 1,5 GB solo para pesos, mas overhead de activaciones y cache KV (dependiente del contexto); en cuantizacion de 8 bits rondaria 0,75-1 GB y en 4 bits unos 0,4-0,5 GB, aunque no se distribuyen pesos cuantizados oficiales.
- **GPU recomendadas**: cualquier GPU consumer moderna con 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en centros de datos, A100, H100 o L4 lo ejecutan con holgura y permiten mayor batch.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU consumer con al menos 4 GB de VRAM; tambien es viable en CPU con `torch_dtype="auto"` y `device_map="auto"`.
- **Opciones de despliegue**: `transformers` (soporte nativo documentado), text-generation-inference (compatible con endpoints); no se mencionan soportes especificos para llama.cpp, Ollama o vLLM, aunque al ser un modelo estandar de `transformers` podrian convertirse a GGUF con herramientas externas (no documentado por el autor).
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-ast-32768 | 735,6 M | 32.768 | No disponible (sufijo sugiere 32.768) | ast | Gemma Terms of Use | Hugging Face (repo publico) |
| google/gemma-3-1b-it | 999,9 M | 262.144 | No disponible en esta ficha | Multilingue (amplio) | Gemma Terms of Use | Hugging Face (oficial) |
| Otros modelos podados de la familia Gemma 3 1B (mismo metodo de trimming) | Variable segun idioma | 32.768 | No disponible | Un idioma por variante | Gemma Terms of Use | Hugging Face (derivaciones de terceros) |

La comparativa relevante es frente al modelo base original: esta derivacion reduce parametros un 26,43% y vocabulario un 87,50% a cambio de especializarse en asturiano y perder cobertura multilingue. No se dispone de datos de rendimiento comparado con otros modelos de ~1B (por ejemplo, Qwen, Llama o Phi de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- **Rendimiento degradado en otros idiomas**: al eliminar tokens no frecuentes en asturiano, el modelo puede fallar o producir salidas de baja calidad en castellano, ingles u otros idiomas, segun advierte la propia model card.
- **Riesgo de alucinacion**: como todo LLM de ~1B de parametros, es propenso a inventar hechos, especialmente en tareas de conocimiento factual; no se han publicado evaluaciones que cuantifiquen este riesgo.
- **Sesgos**: hereda los sesgos del modelo base `google/gemma-3-1b-it`; no se documenta ninguna mitigacion especifica.
- **Contexto**: no se confirma en la model card la longitud de contexto real; el sufijo "32768" del nombre sugiere 32.768 tokens, pero debe validarse antes de usarlo en produccion con prompts largos.
- **Licencia**: se rige por los Gemma Terms of Use de Google; el uso comercial esta sujeto a esas condiciones y el modelo no esta afiliado ni respaldado por Google.
- **Calidad del ajuste instructivo en asturiano**: el trimming no reentrena el modelo, por lo que las instrucciones y datos de ajuste originales estaban mayoritariamente en otros idiomas; la calidad conversacional en asturiano no esta verificada con benchmarks.
- **Adopcion muy baja**: 13 descargas y 0 likes en el Hub; no hay evidencia comunitaria de uso en produccion ni reportes de calidad.
- **Soporte de herramientas**: no se documenta tool calling ni function calling; no asumir su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ast-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Imagen de la model card: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-1b-it-32768.png

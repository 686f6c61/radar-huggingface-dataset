# ggufvault/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la versión cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 4.112 millones de parámetros (4,11B) orientado a generación de texto conversacional, con soporte declarado para inglés y chino, y una ventana de contexto máxima de 1.048.576 tokens según los metadatos del repositorio.

La relevancia de esta publicación radica en que ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar el modelo en hardware de consumo sin necesidad de infraestructura de servidor. El modelo base emplea la arquitectura Spark2_5ForCausalLM y se distribuye bajo licencia Apache 2.0.

La model card indica además que existe una variante separada con cuantizaciones ponderadas iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en el repositorio ggufvault/Spark-X2.6-4B-i1-GGUF, destinada a usuarios que priorizan un menor tamaño de archivo con pérdida de calidad controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer causal) |
| Parametros totales | 4.112.079.360 (4,11B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); variante separada con IQ4_NL, IQ4_XS, IQ3_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base XHToken/Spark-X2.6-4B utiliza la arquitectura Spark2_5ForCausalLM, un transformer causal de 4,11B parámetros. La model card no detalla la composición del dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO; estos datos no están disponibles en la información proporcionada.

La información disponible se centra en el proceso de cuantización: los archivos GGUF se generaron mediante conversión estática K-Quant con llama.cpp, usando el corpus de calibración bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, tool calling, código y cadena de pensamiento). La composición del dataset de calibración incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parámetros de calibración --chunks 40 y --chunk 512 (aproximadamente 20.480 tokens de calibración).

El modelo incorpora una plantilla de chat Jinja2 embebida en cada archivo GGUF (compatible con --jinja) que soporta un modo de razonamiento con etiquetas think y un parámetro reasoning_effort con valores "high" (por defecto) y "low". El token EOS es `<｜end▁of▁sentence｜>`. Los parámetros de muestreo por defecto en generation_config.json son temperature=1.0, top_p=0.95, top_k=-1 y repetition_penalty=1.0.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Modo de razonamiento configurable mediante reasoning_effort ("high" o "low") con etiquetas think.
- Soporte de tool calling / function calling: la plantilla de chat incluye una sección ## Tools con funciones en formato JSON.
- Capacidad de cadena de pensamiento (CoT), evidenciada por la inclusión de gsm8k en el corpus de calibración.
- Generación de código, con python_code_instructions_18k_alpaca en el corpus de calibración.
- Ventana de contexto de hasta 1.048.576 tokens según los metadatos del repositorio.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional local en inglés o chino: el modelo puede gestionar diálogos multi-turno con una ventana de contexto de hasta 1M tokens, lo que permite mantener el historial completo de conversaciones largas sin truncamiento, ejecutándose en llama.cpp u Ollama sobre hardware de consumo.
- Automatización con tool calling: la plantilla de chat incluye soporte nativo para funciones en JSON (sección ## Tools), lo que permite integrar el modelo en agentes que invocan APIs externas, consultas a bases de datos o herramientas de cálculo.
- Generación de código en pipelines de desarrollo: la inclusión de instrucciones de código Python en el corpus de calibración y el soporte de modo de razonamiento lo hacen adecuado para asistencia de código local, por ejemplo en editores con integración vía LM Studio u Open WebUI.
- Resolución de problemas matemáticos con razonamiento paso a paso: el modo reasoning_effort="high" activa cadenas de pensamiento extensas, útil para tareas de aritmética y lógica donde se requiere trazabilidad del razonamiento.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M reducen el tamaño del modelo para ejecutarlo en GPUs de consumo o incluso en CPU, manteniendo la licencia Apache 2.0 para uso comercial.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar documentos extensos, contratos o bases de código completas en una sola pasada, siempre que el hardware soporte la memoria KV necesaria.
- Integración en aplicaciones de escritorio: la disponibilidad de archivos GGUF para Jan, LM Studio y Open WebUI facilita su uso como backend local en aplicaciones de escritorio sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos; únicamente describe el corpus de calibración utilizado para la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa basada en el tamaño de parámetros (4,11B) y las cuantizaciones disponibles: Q8_0 requiere aproximadamente 4,5-5 GB, Q6_K unos 3,5-4 GB, Q5_K_M unos 3-3,5 GB y Q4_K_M unos 2,5-3 GB, sin contar la memoria KV adicional para contextos largos.
- GPU recomendadas: no especificadas en la model card. Por tamaño, el modelo es apto para GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, así como A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM usando cuantizaciones Q4_K_M o Q5_K_M; para contextos cercanos a 1M tokens la memoria KV requerida crecerá considerablemente y exigirá hardware de gama alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card); también es compatible con transformers según la librería declarada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La model card no incluye comparativas con otros modelos de la misma categoría. Como referencia estructural, el modelo se sitúa en la categoría de LLMs de ~4B parámetros con contexto extendido y licencia Apache 2.0, pero no se dispone de datos verificables para establecer una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado principalmente en inglés y chino, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no se proporcionan evaluaciones de fiabilidad ni tasas de alucinación; como todo LLM de 4B parámetros, es probable que presente alucinaciones en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: aunque se declara una ventana de 1.048.576 tokens, no se especifica si el modelo fue entrenado efectivamente con esa longitud o si se trata de una extensión por interpolación; el soporte multilingüe se limita a inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: la cuantización K-Quant introduce pérdida de precisión respecto al modelo base en fp16/bf16; el modo de razonamiento con etiquetas think puede aumentar la latencia y el consumo de tokens; la plantilla de chat requiere --jinja en llama.cpp para funcionar correctamente; el repositorio tiene un tamaño de 13,6 GB, lo que implica descargar varios archivos de cuantización si se desea probar distintas variantes.
- El modelo base tiene la etiqueta custom_code, lo que implica que puede requerir código personalizado para cargarse en transformers y no es compatible con implementaciones estándar sin adaptación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base upstream: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

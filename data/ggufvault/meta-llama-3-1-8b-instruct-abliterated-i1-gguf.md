# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF

## Resumen

Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF es una cuantización en formato GGUF del modelo mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, publicada por el usuario ggufvault. Se trata de una versión "abliterated" del Llama 3.1 8B Instruct de Meta, es decir, un ajuste que elimina (ablate) la dirección de rechazo en el espacio de activaciones para reducir las negativas del modelo a peticiones sensibles. Sobre esa base, ggufvault aplica una cuantización no lineal IQ4_NL generada con llama.cpp e iMatrix, orientada a despliegue local.

El modelo conserva la arquitectura LlamaForCausalLM de 8.030.261.312 parámetros (8,03B) y una ventana de contexto máxima de 131.072 tokens, según la model card. El repositorio ocupa 5,1 GB y contiene un único archivo GGUF de 5,10 GB con cuantización IQ4_NL (~4,50 bits por peso), con tensores de salida y embeddings protegidos en Q8_0.

Su relevancia radica en que permite ejecutar un modelo conversacional de 8B con contexto de 128K en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI, sin necesidad de GPU de datacenter. La licencia llama3.1 impone las condiciones de uso de Meta para Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (iMatrix, ~4,50 bpw); tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (archivo único de 5,10 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only con atención por grupos (GQA) y RoPE, empaquetado como LlamaForCausalLM. El modelo original de Meta fue entrenado sobre más de 15 billones de tokens según la documentación pública de Llama 3.1, con ajuste instructivo posterior (SFT y RLHF/DPO), aunque la model card de esta cuantización no detalla esos datos de entrenamiento.

La variante "abliterated" de mlabonne aplica una técnica de abliteración que identifica y elimina la dirección de rechazo en las activaciones internas del modelo, reduciendo la probabilidad de respuestas negativas ante peticiones sensibles. Sobre esa variante, ggufvault realiza la cuantización con llama.cpp usando iMatrix (matrices de importancia por capa) y cuantización no lineal IQ4_NL, que según la model card supera a Q4_K_S con un tamaño similar. No se documentan innovaciones adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno con formato de prompt Llama 3 (`<|begin_of_text|>`, `<|start_header_id|>`, `<|eot_id|>`).
- Razonamiento y respuesta a instrucciones heredadas del ajuste instructivo de Llama 3.1.
- Generación de código y matemáticas básicas, según las capacidades del modelo base Llama 3.1 8B Instruct.
- Soporte de tool calling / function calling nativo mediante `--jinja` en llama-server, según la model card.
- Ventana de contexto de 131.072 tokens para documentos largos y conversaciones extensas.
- Comportamiento "uncensored": menor tasa de rechazos gracias a la abliteración.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Llama 3.1 soporta oficialmente 8 idiomas, pero la model card no lo detalla).
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local: desplegado con Ollama o llama.cpp en un equipo con ~6,2 GB de VRAM/RAM, el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto, adecuado para uso personal o prototipado sin dependencia de la nube.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Generación de código en entornos locales: con soporte de tool calling vía `--jinja` en llama-server, puede integrarse en asistentes de IDE o pipelines de CI/CD que requieran un modelo ligero y sin censura para tareas de refactorización o generación de tests.
- Investigación sobre seguridad y alineación: la variante abliterated es útil para estudiar el comportamiento de modelos sin capa de rechazo, comparar tasas de cumplimiento de peticiones sensibles o evaluar sesgos residuales.
- Agentes y razonamiento multi-paso: el formato Llama 3 y el soporte de function calling permiten construir agentes que encadenan llamadas a herramientas en local, con latencia controlada y sin coste por token.
- Atención al cliente o chatbots de nicho: para dominios donde se necesita un modelo conversacional pequeño, desplegable en una sola GPU de consumo y con contexto amplio para historial de cliente.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido editorial donde los filtros de seguridad del modelo base resultan demasiado restrictivos, con la advertencia de revisión humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima para inferencia: ~6,2 GB con la cuantización IQ4_NL (5,10 GB de archivo más margen para KV-cache de 1-2 GB).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100). Con offload parcial puede ejecutarse en GPUs de 6 GB combinando VRAM y RAM del sistema.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con offload completo (`-ngl 99`).
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI-compatible), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de la model card: elegir la cuantización más alta cuyo tamaño más 1-2 GB de KV-cache quepa en VRAM; los K-quants son más rápidos en CPU y GPU, mientras que los I-quants ofrecen mejor relación calidad/tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF (este) | 8,03B | 131.072 | IQ4_NL (GGUF) | llama3.1 | Hugging Face (ggufvault) |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03B | 131.072 | safetensors (sin cuantizar) | llama3.1 | Hugging Face (mlabonne) |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03B | 131.072 | safetensors (sin cuantizar) | llama3.1 | Hugging Face (Meta) |

La diferencia principal frente al modelo base de Meta es la abliteración (menor tasa de rechazos) y la cuantización GGUF IQ4_NL para despliegue local. Frente a la variante de mlabonne, este repositorio aporta el formato GGUF listo para llama.cpp/Ollama/LM Studio. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce los rechazos del modelo, lo que aumenta el riesgo de generar contenido sensible, dañino o inapropiado; requiere supervisión humana en producción.
- Riesgo de alucinación inherente a un modelo de 8B, especialmente en tareas de razonamiento complejo o conocimiento factual especializado.
- La cuantización IQ4_NL introduce pérdida de precisión respecto al modelo en safetensors; la model card indica que supera a Q4_K_S, pero no se aportan métricas de degradación.
- La licencia llama3.1 impone restricciones de uso comercial (política de uso aceptable de Meta) y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- Idiomas soportados no documentados en la model card; el modelo base Llama 3.1 soporta oficialmente 8 idiomas, pero no se garantiza su rendimiento tras la abliteración y cuantización.
- Solo se publica una cuantización (IQ4_NL); no hay variantes Q4_K_M, Q5_K_M, Q8_0 ni superiores en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- No se han publicado benchmarks ni evaluaciones de seguridad específicas para esta variante.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault

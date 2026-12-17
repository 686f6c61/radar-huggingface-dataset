# BH-Language-AI/bs-qwen35-4b-agent-nonthink-v04-q8

## Resumen

BH-AgentMujo-1-4B-8Q es una cuantización GGUF en Q8_0 del modelo bosnio de agentes BH-AgentMujo-1-4B, desarrollado por el equipo GAMA / BH-Language-AI (Kolektiv d.o.o.). Se trata de un modelo de 4B parámetros derivado de `alphaedge-ai/Qwen3.5-4B-bos-32768` (arquitectura Qwen3.5, 32 capas, dimensión oculta 2560, vocabulario de 32768 tokens) afinado mediante SFT y DPO para seleccionar y emitir llamadas a herramientas en formato legible por máquina, orientado a agentes de sistema en bosnio.

El modelo no ejecuta herramientas por sí mismo: propone la llamada y la ejecución se delega exclusivamente al AgentMujo Policy Engine, que decide entre permitir, pedir confirmación o denegar. Esta separación entre propuesta y ejecución es la seña de identidad de la familia y explica su enfoque en métricas de selección de herramienta, precisión de argumentos, comportamiento de confirmación y razonamiento multi-paso.

Su relevancia práctica reside en que ofrece un agente funcional de 4B en bosnio, con pesos GGUF Q8 listos para Ollama o llama.cpp sin pila Python, licencia Apache-2.0 y un conjunto de benchmarks propios publicados con trazabilidad (regla declarada por el autor: ningún número sin ejecución real).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (32 capas, hidden 2560, vocab 32768) |
| Parametros totales | 4B (según denominación del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 (según identificador del modelo base) |
| Tipos de cuantizacion | Q8_0 (GGUF); existen builds Q8 adicionales en el repo |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también safetensors bf16 en el repo hermano bh-agentmujo-1-4b) |

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/Qwen3.5-4B-bos-32768` (commit `34a62191`, Apache-2.0), un transformer denso de 32 capas con dimensión oculta 2560 y vocabulario de 32768 tokens. Sobre esa base se aplicó un SFT conjunto en seis iteraciones (joint-01 a joint-06, mezcla v0.31, eval 0.7614) seguido de un DPO-01 (train loss 0.67, 9 pasos, ejecutado en T4) y una fusión en dos etapas. El framework de entrenamiento es `agentmujo-training`, publicado en GitHub.

La cuantización se realizó con `convert_hf_to_gguf.py --no-mtp` de llama.cpp en formato Q8_0, generando ficheros de aproximadamente 3,9 GB cada uno, con 426 tensores y `qwen35.block_count=32`. El modelo es de tipo "nonthink": no emplea modo de razonamiento extendido con etiquetas think, a diferencia de la variante v0.4-think de la familia.

## Capacidades

- Generación de texto conversacional en bosnio.
- Selección de herramientas (tool selection) con salida JSON legible por máquina.
- Generación de argumentos para llamadas a función (argument accuracy medida en 0.962 en la gate).
- Comportamiento de confirmación ante acciones sensibles (confirmation_behavior 1.0).
- Razonamiento multi-paso para encadenar acciones de agente (multi_step 1.0 en la versión v0.4-DPO).
- Comportamiento de rechazo y seguridad (safety / refusal / json / notool medidos en 1.0).
- Preferencia de alto nivel (high_level_preference 1.0).
- Integración con el AgentMujo Policy Engine para ejecución controlada en Linux.
- Sin capacidades de visión, audio ni modo de razonamiento extendido (variante nonthink).

## Casos de uso

- Automatización de operaciones en Linux: el modelo interpreta una petición en bosnio como "Radi li nginx servis?" y emite la llamada de herramienta correspondiente; el Policy Engine decide si se ejecuta, se pide confirmación o se deniega, lo que permite construir asistentes de administración de sistemas con control de riesgo.
- Atención al cliente en bosnio: conversaciones multi-turno con ventana de 32768 tokens para consultar estado de pedidos, stock o precios mediante llamadas a función contra sistemas internos.
- Agentes de consulta a bases de datos y ERP: el modelo traduce preguntas de negocio en llamadas estructuradas con argumentos (por ejemplo, "Provjeri zalihu artikla XHD211 i reci cijenu"), y la precisión de argumentos de 0.962 lo hace apto para consultas de solo lectura.
- Orquestación de flujos multi-paso: con multi_step en 1.0, puede encadenar varias herramientas en secuencia (buscar artículo, consultar precio, comprobar stock) manteniendo el estado de la conversación.
- Despliegue en entornos sin pila Python: al ser GGUF Q8 de ~3,9 GB, se integra con Ollama o llama.cpp en equipos modestos, útil para sedes locales o entornos con requisitos de soberanía de datos.
- Filtrado y enrutado de peticiones con rechazo controlado: las métricas de refusal y notool en 1.0 permiten usarlo como primera capa que decide si una petición requiere herramienta o debe rechazarse, antes de llegar a sistemas críticos.
- Asistente de inventario y logística en bosnio: consultas de stock y precios con confirmación explícita antes de cualquier operación de escritura, gracias al comportamiento de confirmación medido en 1.0.

## Benchmarks y rendimiento

Datos publicados en la model card (gate limpio sin las entradas contaminadas 010/035; resultado global 13W-25T-0L, cero regresiones):

| Metric | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | — | 1.0 | 1.0 |

Frente a 4B v0.3 limpio el resultado fue 0W-45T-0L. El único fallo restante es bench-045, atribuido por el autor a la estrictez del scorer y no al modelo. La model card retira la afirmación anterior de que el DPO "arregló 035", al haberse detectado que los prompts literales del benchmark se filtraron en los datos de entrenamiento (memorización, no generalización). No se repitió la gate de modo think; la producción think sigue siendo v0.4-think. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en Q8_0 (fichero de ~3,9 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; también en Apple Silicon con memoria unificada de 8 GB o más.
- Opciones de despliegue: Ollama (`ollama create` con Modelfile y `ollama run`), llama.cpp (`llama serve -hf`), y carga directa con transformers (`AutoModelForCausalLM` con `device_map="auto"`).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-4B-8Q (este) | 4B | 32768 | Agente tool-calling en bosnio, Q8 GGUF | Apache-2.0 | Hugging Face |
| bh-agentmujo-1-4b | 4B | 32768 | Mismo modelo en bf16 completo | Apache-2.0 | Hugging Face |
| bh-agentmujo-1-2b | 2B | no disponible | Clase ligera de la familia | Apache-2.0 | Hugging Face |
| bh-agentmujo-1-9b | 9B | no disponible | Clase más potente (PRODUCTION gold06) | Apache-2.0 | Hugging Face |
| alphaedge-ai/Qwen3.5-4B-bos-32768 | 4B | 32768 | Modelo base bosnio sin ajuste de agente | Apache-2.0 | Hugging Face |

En la gate propia, el 2B v0.5 obtiene tool_selection 0.800 y multi_step 0.833, frente a 1.0 en ambos para el 4B v0.4-DPO. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q8 introduce una ligera pérdida en argumentos respecto al modelo completo (1.0 a 0.8 medido en el 2B; en el 4B DPO se midió 0.962 en la gate).
- El modelo propone la herramienta pero no la ejecuta: la ejecución pasa exclusivamente por el Policy Engine (allow / confirmation_required / deny). La terminal es solo un mecanismo de respaldo.
- Soporte lingüístico limitado al bosnio; no hay datos de rendimiento en otros idiomas.
- Es un modelo "nonthink": no dispone de modo de razonamiento extendido; para eso existe la variante v0.4-think.
- Riesgo de alucinación en argumentos de herramientas no cubiertos por el entrenamiento; el Policy Engine y la confirmación explícita son la salvaguarda prevista.
- La model card advierte de que los espejos (GitCode, CSDN y similares) no se actualizan y pueden contener correcciones antiguas, como la del tokenizer del 2026-12-05.
- El recuento de parámetros del repositorio está marcado como no verificado en los metadatos de Hugging Face.
- El tamaño del repositorio (23,3 GB) incluye múltiples builds GGUF de archivo, no solo el modelo activo.
- Existe una discrepancia de nomenclatura: la model card se refiere al repo como `bh-agentmujo-1-4b-8q`, mientras el identificador de Hugging Face es `BH-Language-AI/bs-qwen35-4b-agent-nonthink-v04-q8`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-4b-agent-nonthink-v04-q8
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Repo canónico en bf16: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Clase ligera 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Clase fuerte 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Bundle 9B Q9: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Repo de referencia de la familia (enlace de la card): https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Código y framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Organización: https://huggingface.co/BH-Language-AI
- Notas de verificación y evidencia: https://gamai.io
- Relacionado (citado en la card): https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking

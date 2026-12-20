# ITLL/Maincoder-1B

## Resumen

Maincoder-1B es un modelo de lenguaje de 1.026 millones de parámetros orientado a la generación y completado de código, publicado por ITLL bajo el identificador `ITLL/Maincoder-1B`. Según la model card, se trata de un transformer decoder moderno con RoPE, RMSNorm, grouped-query attention (ratio 4:1) y normalización QK, con una relación profundidad-anchura elevada (32 capas, hidden size 1536).

El modelo está entrenado con mezclas de datos personalizadas para código y ajustado mediante un algoritmo de optimización de política por refuerzo denominado MCPO, orientado a mejorar la estabilidad del entrenamiento y acelerar la convergencia. Su interés radica en que, con solo 1B de parámetros y una ventana de contexto de 2.048 tokens, declara resultados competitivos en HumanEval, HumanEval+ y MBPP+ frente a modelos de código de tamaño similar, lo que permite despliegue local en hardware de consumo.

La ficha se elabora a partir de los metadatos del Hub y de la model card, sin datos adicionales de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (RoPE, RMSNorm, GQA 4:1, QK normalization, SwiGLU) |
| Parámetros totales | 1.026.203.136 (1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Hidden size | 1.536 |
| Capas | 32 |
| Cabezas de atención | 16 (4 KV heads) |
| Dimensión de cabeza | 96 |
| Tamaño de vocabulario | 151.936 |
| Precisión | bfloat16 |
| Tamaño del repo | 2,1 GB |

## Arquitectura y entrenamiento

Maincoder-1B emplea un transformer decoder con decodificación autorregresiva. Los componentes destacados en la model card son: Rotary Position Embeddings con theta de 1.000.000, RMSNorm como pre-normalización, grouped-query attention con ratio 4:1 entre cabezas query y key-value, normalización QK mediante RMSNorm aplicada a queries y keys de atención, y MLP SwiGLU con activación SiLU. La configuración concreta es de 32 capas, hidden size 1.536, 16 cabezas de atención (4 KV) y dimensión de cabeza 96, con un vocabulario de 151.936 tokens.

El entrenamiento se describe de forma genérica: preentrenamiento y mid-training sobre mezclas de datos personalizadas orientadas a código, seguido de un ajuste con el algoritmo MCPO (optimización de política por refuerzo). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de DPO o RLHF convencionales; de hecho, la propia model card indica que el modelo no ha recibido alineamiento ni ajuste de seguridad. Tampoco se documenta el uso de decodificación especulativa ni atención lineal.

## Capacidades

- Generación y completado de código, con foco principal en Python (funciones, clases y algoritmos).
- Generación de texto conversacional en inglés, con el pipeline `text-generation`.
- Razonamiento de código: la model card cita resultados en HumanEval, HumanEval+, MBPP+, MMLU y GSM8K, aunque los dos últimos son comparativamente bajos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tag `mcpo` aparece en los metadatos, pero no se detalla su significado ni su alcance.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Autocompletado de código en IDE: el modelo está optimizado para completar funciones y clases a partir de firmas y docstrings, con prompts como `def quicksort(arr: list) -> list:` y temperatura baja (0,2 en el ejemplo de la model card), lo que encaja en un plugin de autocompletado local.
- Generación de utilidades y scripts Python: para tareas de un solo archivo (parsers, transformaciones de datos, algoritmos clásicos) dentro de un contexto de 2.048 tokens, el modelo puede producir implementaciones completas revisables por el desarrollador.
- Asistente de documentación técnica: generación de docstrings y comentarios a partir de código existente, aprovechando su entrenamiento en código Python y su tamaño reducido para ejecución local.
- Prototipado en entornos sin GPU de gama alta: al ser un modelo de 1B en bfloat16 (aproximadamente 2 GB de pesos), puede ejecutarse en portátiles con GPU de consumo o incluso en CPU con cuantización, útil para pruebas de concepto de herramientas de código.
- Evaluación comparativa de pipelines de código: servir como baseline ligero en experimentos de generación de código, dado que la model card incluye un script reproducible de evaluación con `lm-evaluation-harness`.
- Generación de tests unitarios sencillos: a partir de una función Python, el modelo puede proponer casos de prueba básicos, siempre con revisión humana por el riesgo de código defectuoso.
- Enseñanza y formación: ejemplos de implementación de algoritmos (Dijkstra, árboles binarios de búsqueda) para material didáctico, con la advertencia de revisar la corrección del código generado.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados con `lm-evaluation-harness` de EleutherAI sobre 8 GPU AMD MI355X, semilla 42):

| Modelo | HumanEval | HumanEval+ | MBPP+ | MMLU | GSM8K |
|---|---:|---:|---:|---:|---:|
| Maincode/Maincoder-1B | 0,7622 | 0,7256 | 0,7090 | 0,3054 | 0,2976 |
| deepseek-ai/deepseek-coder-1.3b-instruct | 0,5610 | 0,5305 | 0,6217 | 0,2705 | 0,0413 |
| HuggingFaceTB/SmolLM3-3B | 0,5366 | 0,5000 | 0,6799 | 0,5928 | 0,5505 |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 0,4634 | 0,4451 | 0,6561 | 0,4984 | 0,4944 |
| Qwen/Qwen3-1.7B | 0,4024 | 0,3780 | 0,5582 | 0,5571 | 0,6865 |

Los datos corresponden a la model card del modelo base `Maincode/Maincoder-1B`; el repositorio `ITLL/Maincoder-1B` referencia ese modelo base en un comentario del frontmatter. No se han publicado resultados adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bfloat16 para los pesos; con overhead de activaciones y KV cache para 2.048 tokens, el consumo realista se sitúa en torno a 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el modelo cabe en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 sin problema. La evaluación oficial se realizó en AMD MI355X.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer con 6 GB o más; también es viable en CPU con cuantización.
- Opciones de despliegue: transformers (con `trust_remote_code=True` y `device_map="auto"`), y en principio vLLM, TGI, llama.cpp u Ollama si se generan conversiones a GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | MBPP+ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Maincoder-1B | 1B | 2.048 | 0,7622 | 0,7090 | Apache 2.0 | Hugging Face |
| deepseek-coder-1.3b-instruct | 1,3B | no disponible | 0,5610 | 0,6217 | no disponible en la información | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | 0,4634 | 0,6561 | no disponible en la información | Hugging Face |
| SmolLM3-3B | 3B | no disponible | 0,5366 | 0,6799 | no disponible en la información | Hugging Face |

La comparativa se limita a los datos de la model card; los contextos y licencias de los modelos alternativos no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 2.048 tokens, insuficiente para repositorios o archivos grandes.
- Optimizado principalmente para Python; el rendimiento en otros lenguajes puede degradarse.
- Puede generar código con errores o vulnerabilidades de seguridad; es obligatoria la revisión humana antes de usarlo en producción.
- Sin alineamiento ni ajuste de seguridad (sin RLHF/RLAIF, DPO ni fine-tuning de seguridad): las salidas pueden ser inseguras o sesgadas.
- Idiomas: solo inglés según los metadatos; no hay soporte declarado de castellano.
- Rendimiento bajo en tareas no relacionadas con código: MMLU 0,3054 y GSM8K 0,2976, muy por debajo de modelos generalistas del mismo rango.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de atribución y las condiciones del modelo base referenciado.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del repositorio; debe auditarse antes de desplegar.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, y el identificador del autor (ITLL) difiere del modelo base (Maincode); conviene verificar la procedencia antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Maincoder-1B
- Modelo base referenciado: https://huggingface.co/Maincode/Maincoder-1B
- Página del proyecto: https://maincode.com/maincoder/
- Framework de evaluación: https://github.com/EleutherAI/lm-evaluation-harness
- Modelos comparados citados: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct, https://huggingface.co/HuggingFaceTB/SmolLM3-3B, https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct, https://huggingface.co/Qwen/Qwen3-1.7B

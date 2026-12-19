# jordanwoodson/Assistant-Pepe-8B-mlx-8bit

## Resumen

Assistant-Pepe-8B-mlx-8bit es una conversión al formato Apple MLX del modelo Assistant_Pepe_8B, desarrollado por SicariusSicariiStuff. Se trata de un modelo de generación de texto de tipo conversacional, con arquitectura Llama y aproximadamente 8.000 millones de parámetros, cuantizado en 8 bits (group_size=64, modo affine, ~8,50 bits por peso) para su ejecución en hardware de Apple Silicon mediante la librería mlx-lm.

El modelo deriva, según la model card, de SicariusSicariiStuff/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct_Abliterated, un ajuste de la familia Llama 3.1 con extensión de contexto declarada de hasta 1 millón de tokens (configuración RoPE con rope_theta=500000 y factor=128,0). La conversión la firma jordanwoodson y está pensada para despliegue local en equipos con memoria unificada de 16 GB o más.

Su relevancia es acotada: no es un modelo de nueva generación ni un lanzamiento de laboratorio puntero, sino un artefacto derivado (una cuantización) publicado por un usuario independiente, con cero descargas y un like en el momento de la consulta. Resulta útil únicamente para quien quiera ejecutar esta variante concreta de 8B en Mac mediante MLX sin pasar por el proceso de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`model_type`: llama) |
| Parametros totales | ~8B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1M tokens declarada en el modelo base (RoPE theta=500000, factor=128,0); no verificado en esta conversión |
| Tipos de cuantizacion | 8 bits, group_size=64, mode=affine, ~8,50 bpw; existe variante de 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors en formato MLX, 2 shards, 8,54 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Llama, según el campo `model_type` de la conversión. El modelo base declarado es SicariusSicariiStuff/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct_Abliterated, que a su vez parte de la familia Llama 3.1 de Meta con un ajuste orientado a contexto ultralargo (la configuración RoPE indica rope_theta=500000 y factor=128,0, coherente con una extensión de ventana hasta 1M de tokens). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras.

La única innovación técnica documentada en esta ficha es la cuantización: pesos en 8 bits con group_size=64 y modo affine, lo que arroja ~8,50 bits por peso y un tamaño total de 8,54 GB repartido en dos shards. La conversión se realizó con mlx-lm 0.32.2 sobre mlx 0.33.0. No hay datos publicados sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline declarado: text-generation, con plantilla de chat aplicada mediante `apply_chat_template`).
- Razonamiento y código: no disponible como capacidad verificada; el modelo base es un instruct de la familia Llama 3.1, pero no hay evaluación publicada en esta conversión.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ventana de contexto extendida: el modelo base declara hasta 1M de tokens; no se ha verificado que la cuantización conserve el comportamiento en contextos largos.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede cargarse con `mlx_lm.load` y mantener diálogos multi-turno mediante la plantilla de chat, aprovechando la memoria unificada de Apple Silicon (16 GB o más) sin necesidad de GPU dedicada.
- Prototipado de aplicaciones de chat en Python: la API `mlx_lm.generate` permite integrar el modelo en scripts y notebooks para pruebas de prompts, temperaturas y plantillas antes de llevar la lógica a producción.
- Evaluación de contexto largo en local: si se confirma el comportamiento heredado del base UltraLong-1M, podría emplearse para resumir o consultar documentos extensos en un equipo de sobremesa; conviene validarlo empíricamente antes de confiar en ventanas de 1M.
- Generación de texto en entornos sin conexión: al ejecutarse íntegramente en local con MLX, es apto para escenarios con requisitos de privacidad o sin acceso a red, siempre que el caso de uso tolere la calidad de un modelo de 8B.
- Banco de pruebas para cuantización: sirve para comparar la calidad de la versión 8 bits frente a la variante de 4 bits del mismo autor y frente al modelo original, midiendo perplejidad o evaluaciones cualitativas.
- Integración en pipelines de CI para pruebas de regresión de prompts: el tamaño de 8,54 GB y la ejecución en MLX permiten incluirlo en runners con Apple Silicon para validar respuestas esperadas de forma reproducible.
- Base para ajuste fino ligero (LoRA/QLoRA) en local: un modelo de 8B cuantizado en 8 bits es un punto de partida manejable para adaptaciones de dominio en hardware de consumo, sujeto a los términos de la licencia llama3.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: la model card recomienda 16 GB o más de memoria unificada; los pesos ocupan 8,54 GB en dos shards, por lo que el margen restante cubre el KV cache y el overhead de ejecución.
- GPU recomendadas: hardware Apple Silicon (serie M) con 16 GB o más de memoria unificada; no aplica a GPU NVIDIA/AMD porque el formato MLX es específico de Apple.
- Cabe en GPU de consumo: sí, en Mac con chip M y 16 GB o más; no en GPU de consumo convencionales con este formato.
- Opciones de despliegue: mlx-lm (CLI `python -m mlx_lm generate` y API Python `mlx_lm.load`/`generate`); no se documentan otras (vLLM, llama.cpp, Ollama, TGI) para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jordanwoodson/Assistant-Pepe-8B-mlx-8bit | ~8B | hasta 1M declarado en el base (no verificado) | MLX safetensors 8-bit | llama3.1 | Hugging Face, 0 descargas |
| jordanwoodson/Assistant-Pepe-8B-mlx-4bit | ~8B | hasta 1M declarado en el base (no verificado) | MLX safetensors 4-bit | llama3.1 | Hugging Face, del mismo autor |
| SicariusSicariiStuff/Assistant_Pepe_8B | ~8B | hasta 1M declarado en el base | safetensors (original) | llama3.1 | Hugging Face |
| SicariusSicariiStuff/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct_Abliterated | ~8B | hasta 1M | safetensors | llama3.1 (según cadena de base) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes; la única diferencia documentada es el formato y el nivel de cuantización.

## Limitaciones y advertencias

- Modelo derivado de bajo perfil: cero descargas y un like en el momento de la consulta; no hay validación comunitaria ni evaluación publicada de esta conversión.
- Riesgo de alucinación: inherente a un modelo de 8B sin benchmarks publicados; no hay datos que permitan acotarlo.
- Contexto: la ventana de 1M tokens corresponde al modelo base declarado; no consta verificación tras la cuantización en 8 bits ni comportamiento real en contextos muy largos.
- Idiomas: el campo de idiomas no está informado; no se garantiza un rendimiento multilingüe más allá del que herede del base.
- Licencia llama3.1: impone condiciones de uso (incluida la política de uso aceptable de Meta y obligaciones de atribución); conviene revisar los términos antes de cualquier despliegue comercial.
- Formato MLX: los pesos solo son utilizables con mlx-lm en Apple Silicon; no son directamente compatibles con vLLM, llama.cpp ni TGI.
- Recuento de parámetros no verificado: el tamaño de ~8B proviene del nombre del modelo, no de un recuento confirmado.
- Dependencia de la cadena de modelos base: la calidad final depende de Assistant_Pepe_8B y de su base "Abliterated"; los detalles de ese ajuste no están documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordanwoodson/Assistant-Pepe-8B-mlx-8bit
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_8B
- Base upstream: https://huggingface.co/SicariusSicariiStuff/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct_Abliterated
- Variante 4-bit: https://huggingface.co/jordanwoodson/Assistant-Pepe-8B-mlx-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx-lm

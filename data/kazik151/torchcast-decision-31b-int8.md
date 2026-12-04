# kazik151/torchcast-decision-31b-int8

## Resumen

Torchcast Decision 31B INT8 es una cuantización no oficial en 8 bits del modelo Torchcast Decision 31B (tag v1.0.0) de Torchcast AI, publicada por el usuario kazik151. El objetivo es permitir la ejecución del modelo en dos GPU de 24 GB (probado en 2× RTX 3090) en lugar de requerir una GPU única de 80 GB o más. No está afiliada ni respaldada por Torchcast AI.

El modelo base es un transformer de 31B parámetros (32.682.372.656 parámetros reales según safetensors) especializado en "decisiones tipadas": en lugar de generar texto libre, lee los logits de letras de opción en un solo forward pass para responder preguntas de tipo sí/no (`noul`) o de elección múltiple (`choice`). Incorpora una torre de visión y atención global bidireccional (`hybrid_bidir_global`), lo que lo diferencia de los transformers causales convencionales.

Esta cuantización es relevante porque mantiene intacta la arquitectura de atención original y el paquete `torchcast_decision`, cambiando solo el almacenamiento de los pesos (LLM.int8() de bitsandbytes) y añadiendo un servidor de inferencia que reparte las 60 capas del decodificador entre 2 o 3 GPU. Está pensada para entornos con hardware consumer de gama alta, no para despliegues estándar con vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida bidireccional global (`hybrid_bidir_global`), 60 capas de decodificador, torre de visión |
| Parametros totales | 32.682.372.656 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens de prompt (presupuesto máximo); prompts más largos conservan cabeza y cola del estado |
| Tipos de cuantizacion | INT8 con bitsandbytes LLM.int8() (`load_in_8bit=True`, `llm_int8_threshold=6.0`, columnas outlier en fp16); `lm_head`, `vision_tower` y `embed_vision` en bf16 |
| Idiomas soportados | Inglés (en); el modelo base está documentado para inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 35,6 GB; descarga de 34 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con 60 capas de decodificador y atención híbrida que combina capas de atención global bidireccional (`hybrid_bidir_global`): las capas de atención global atienden al prompt completo en ambas direcciones, no solo de forma causal. Esta decisión arquitectónica es la razón por la que el modelo no puede ejecutarse con runtimes causales estándar (llama.cpp/GGUF, vLLM, MLX) sin alterar las probabilidades de salida. El modelo incluye además una torre de visión (`vision_tower` y `embed_vision`) que le permite procesar entradas image-text-to-text.

La cuantización no reentrena pesos: aplica LLM.int8() a las capas lineales del modelo de lenguaje, dejando `lm_head`, `vision_tower` y `embed_vision` en bf16 mediante `llm_int8_skip_modules`. El `config.json` es idéntico al original salvo el campo `quantization_config`. Se conservan sin modificar el paquete `torchcast_decision/`, el `decision_config.json` (temperaturas 0.8 / 0.6 / 0.6, umbral sí/no 0.801), el tokenizer, la plantilla de chat y la licencia. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Decisiones tipadas: responde preguntas de tipo sí/no (`noul`) y de elección múltiple (`choice`) leyendo los logits de las letras de opción en un solo forward pass.
- Procesamiento image-text-to-text: pipeline declarado en Hugging Face, con torre de visión integrada.
- Razonamiento sobre documentos largos: ventana de hasta 16.384 tokens con conservación de cabeza y cola en prompts más largos.
- Salida estructurada por criterios: el esquema de la petición define preguntas con `type`, `instructions` y `criteria` (mapa de opciones).
- Servidor compatible con API propia: `POST /v1/systemone`, `POST /v1/systemone/batch`, `GET /health`, `GET /v1/models`.
- Micro-batching dinámico en el servidor de inferencia incluido.
- Capacidades multilingües: limitadas al inglés según la model card; las pruebas de acuerdo se hicieron con páginas en polaco, pero el modelo está documentado para inglés.
- No se menciona soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Clasificación documental automatizada: el modelo responde preguntas de elección múltiple sobre documentos (por ejemplo, determinar si un texto es factura, contrato o carta) leyendo los logits de opción en un solo forward pass, lo que reduce la latencia frente a la generación autoregresiva.
- Extracción de condiciones en contratos: preguntas de tipo sí/no como "¿menciona el texto un plazo de pago?" se resuelven con el umbral calibrado (0.801) y una probabilidad asociada, adecuado para pipelines de revisión documental.
- Enrutamiento de documentos en atención al cliente: clasificar tickets o correos entrantes en categorías predefinidas mediante preguntas `choice` con criterios explícitos, aprovechando el procesamiento por lotes del servidor incluido.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede aplicarse a facturas o formularios escaneados donde la torre de visión aporta información que el texto solo no captura.
- Despliegue en hardware consumer de gama alta: con dos RTX 3090 de 24 GB se puede servir el modelo en local para prototipos y entornos de investigación que no disponen de H100 o RTX PRO 6000.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de acuerdo INT8 vs bf16 sobre 167 páginas, útil como referencia para quien mida el impacto de la cuantización en sus propios datos.
- Análisis de documentos largos en lote: con prompts de hasta 16.384 tokens y micro-batching dinámico, se pueden procesar lotes de páginas web o expedientes con preguntas múltiples por documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye una medición de acuerdo entre la versión INT8 y la bf16 original, que no constituye un benchmark de precisión del modelo:

| Métrica (n = 167) | INT8 vs bf16 |
|---|---|
| Misma decisión sí/no (`noul ≥ 0.5`) | 164 / 167 (98,2 %) |
| Misma elección de 5 vías | 164 / 167 (98,2 %) |
| Media de \|Δ P(yes)\| | 0,016 |
| Mayor \|Δ P(yes)\| en una página | 0,60 |
| Distancia de variación total media de la distribución de 5 vías | 0,024 |

Las páginas de la muestra son polacas (el modelo está documentado para inglés), la muestra es pequeña y no se ejecutó JevBench. Los datos de velocidad y memoria se midieron en RTX 3090 con una petición a la vez; la información disponible no incluye las cifras completas de latencia y throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 2 GPU de 24 GB (probado en 2× RTX 3090); también funciona con 3× RTX 3090.
- GPU recomendadas: 2× RTX 3090 (Ampere) como mínimo probado; el modelo original bf16 se probó en 1× H100 80 GB y 1× RTX PRO 6000 96 GB.
- Cabe en GPU consumer: sí, en 2 o 3 RTX 3090 de 24 GB; no cabe en una sola GPU consumer de 24 GB.
- RAM de CPU: unos 32 GB libres durante la carga (pico de 31,1 GiB residentes, 1,8 GiB una vez cargado).
- Almacenamiento: 34 GB de descarga, 35,6 GB de tamaño de repo.
- Opciones de despliegue: servidor propio `torchcast_31b_int8_server.py` (PyTorch SDPA, eager). No usar con transformers de generación de texto, vLLM ni llama.cpp, ya que se perdería la atención global bidireccional y cambiarían las probabilidades.
- Latencia y throughput: carga de unos 20 segundos con los ficheros en caché de página del sistema operativo, más el tiempo de lectura de disco de 34 GB. No se dispone de cifras completas de latencia y throughput en la información proporcionada.
- Opciones del servidor: `--max-batch-tokens` (por defecto 8192 tokens acolchados por forward pass) y `--max-length` (presupuesto de prompt, máximo 16.384 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware probado |
|---|---|---|---|---|---|
| Torchcast Decision 31B INT8 (este) | 32,68B | 16.384 tokens | INT8 (LLM.int8()) | Apache 2.0 | 2× RTX 3090 24 GB |
| Torchcast Decision 31B (bf16 original) | 31B (nominal) | 16.384 tokens | bf16 | Apache 2.0 | 1× H100 80 GB, 1× RTX PRO 6000 96 GB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de decisión tipada en la documentación proporcionada. La comparativa principal es frente al modelo base bf16: misma arquitectura y atención, distinto almacenamiento de pesos y distinto hardware objetivo.

## Limitaciones y advertencias

- Cuantización no oficial: no está afiliada ni respaldada por Torchcast AI; para el comportamiento del modelo, el entrenamiento y los benchmarks hay que consultar la model card original.
- No compatible con runtimes causales: cargar estos pesos con transformers de generación de texto, vLLM o llama.cpp pierde la atención global bidireccional y produce probabilidades distintas.
- Precisión: el acuerdo con bf16 es del 98,2 % en la muestra medida, con una diferencia máxima de 0,60 en P(yes) en una página; elementos límite pueden cambiar de decisión.
- Idioma: documentado para inglés; las pruebas de acuerdo se hicieron con páginas en polaco y la muestra es pequeña (167 páginas).
- Hardware: requiere al menos dos GPU de 24 GB; no cabe en una sola GPU consumer.
- Rendimiento: sin CUDA graphs ni FlashAttention-3 (la versión bf16 en H100 sí los usa); se usa PyTorch SDPA en modo eager.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el paquete `torchcast_decision` conservan su propia licencia y NOTICE, que deben respetarse.
- Sin datos publicados de benchmarks de precisión del modelo base en la información disponible; no se debe inferir rendimiento a partir de la métrica de acuerdo INT8 vs bf16.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; al ser un modelo de decisión tipada, el riesgo se traslada a la calibración de las probabilidades de opción.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/kazik151/torchcast-decision-31b-int8
- Modelo base: https://huggingface.co/torchcast-ai/torchcast-decision-31b
- Repositorio de código del servidor: incluido en el propio repo (`torchcast_31b_int8_server.py`)
- Paquete de inferencia original: `torchcast_decision/` (incluido en el repo, con su LICENSE y NOTICE)
- Paper, blog o demo: no disponible en la información proporcionada

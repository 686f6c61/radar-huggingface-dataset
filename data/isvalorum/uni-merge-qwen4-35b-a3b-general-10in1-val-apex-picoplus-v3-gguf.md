# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF es una cuantización GGUF del modelo base `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`, publicada por el usuario IsValorum dentro de su serie de cuantizaciones APEX. El modelo base es un transformer de arquitectura MoE con 35 000 millones de parámetros totales y 3 000 millones activos, orientado a tareas generales y multimodalidad (pipeline `image-text-to-text`), con soporte declarado para visión mediante proyector `mmproj`.

La cuantización se distribuye en formato GGUF para llama.cpp y emplea una mezcla quirúrgica de precisiones por tensor (Q4_K, Q5_K, Q6_K, Q8_0 y BF16 en las capas recurrentes del bloque SSM), optimizada con matrices de importancia (`imatrix`) y verificada mediante auditoría del GGUF resultante. El repositorio ocupa 101,3 GB e incluye varias variantes de la familia VAL-APEX (MiniPlus, NanoPlus, MicroPlus y esta PicoPlus, la de menor huella con 19,48 GiB).

Su relevancia radica en que permite ejecutar un modelo multimodal de 35B con activación dispersa en hardware de consumo, manteniendo en alta precisión los tensores críticos (atención, proyecciones recurrentes y embeddings) mientras se comprimen las capas de expertos. La licencia Apache 2.0 facilita el uso comercial, aunque el modelo base y sus datos de entrenamiento no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM/recurrentes (`ssm_a`, `ple_conv1d`, `ple_key`, `ple_value`) y proyector multimodal (`mmproj`); etiquetada como `moe`, `ple`, `mtp`, `strata` |
| Parametros totales | 35 000 millones (según denominación A3B / 35B) |
| Parametros activos | 3 000 millones (según denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixto: Q4_K, Q5_K, Q6_K, Q8_0 y BF16 (por tensor); variantes de la familia: MiniPlus 25,12 GiB, NanoPlus 22,31 GiB, MicroPlus 20,67 GiB, PicoPlus 19,48 GiB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo `mmproj` para visión |

## Arquitectura y entrenamiento

El modelo base combina capas de atención con componentes de estado recurrente (SSM) identificados en el mapa de tensores: `ssm_a` en 30 capas, y `ple_conv1d`, `ple_key` y `ple_value` en el bloque 1, todos mantenidos en BF16 durante la cuantización por su sensibilidad numérica. La atención se distribuye en 40 bloques (`blk.0` a `blk.39`) con proyecciones `attn_q`, `attn_k`, `attn_v`, `attn_output` y una proyección fusionada `attn_qkv_gate` en 30 capas. La denominación "10in1" del modelo base sugiere una fusión de diez variantes o checkpoints, aunque no se detalla el procedimiento en la información disponible.

El proceso de cuantización, realizado por IsValorum en clústeres cloud financiados por el autor, aplica una política diferenciada: Q8_0 para las proyecciones de atención en las capas 3, 7, 11, ..., 39 (k, v y output), Q5_K para las `attn_q` de esas mismas capas, Q4_K para las `attn_qkv_gate` de 30 capas, Q6_K para `output.weight` y Q4_K para `token_embd.weight`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modalidad imagen-texto (pipeline `image-text-to-text`) mediante el proyector `mmproj` incluido.
- Comprensión de imágenes y conversación multimodal.
- Razonamiento general y tareas de conocimiento, heredadas del modelo base de 35B con 3B activos.
- Soporte de modo de pensamiento según la etiqueta `qwen4exp` de la model card (etiquetas think).
- Capacidades de agente y flujo multi-paso, con integración declarada en V-Agent (siete servidores MCP).
- Ejecución local en llama.cpp con backend CUDA, Vulkan o CPU.
- Cuantización por tensor que preserva precisión en atención y capas recurrentes.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo procesa capturas de pantalla y texto mediante `mmproj` y llama.cpp, adecuado para entornos Windows con privacidad total sin telemetría, como en V-Agent.
- Atención al cliente con imagen adjunta: el pipeline `image-text-to-text` permite analizar capturas o fotos de producto en conversaciones multi-turno.
- Automatización documental: extracción de información de documentos escaneados o PDFs convertidos a imagen, combinando comprensión visual y generación de texto estructurado.
- Agente de escritorio con herramientas MCP: los 3B de parámetros activos reducen el coste por token y hacen viable la ejecución de bucles de razonamiento multi-paso en GPU de consumo.
- Análisis de interfaces y QA visual: revisión de capturas de aplicaciones para detectar errores o verificar flujos de usuario.
- Despliegue edge con presupuesto de VRAM limitado: la variante PicoPlus de 19,48 GiB cabe en GPUs de 24 GB con cuantización Q4_K dominante.
- Prototipado de investigación multimodal: experimentación con un MoE disperso de 35B sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,5 GiB para PicoPlus; 20,7 GiB para MicroPlus; 22,3 GiB para NanoPlus; 25,1 GiB para MiniPlus, más overhead del runtime y del archivo `mmproj`.
- GPU recomendadas: GPUs de 24 GB (RTX 3090, RTX 4090) para las variantes PicoPlus, MicroPlus y NanoPlus; GPUs de 32 GB o superiores (A100 40 GB, H100) para MiniPlus con margen de contexto.
- Compatibilidad con GPU de consumo: sí, las cuatro variantes caben en tarjetas de 24 GB si se limita el contexto; las variantes NanoPlus y MicroPlus dejan mayor margen.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), motores Strata/PolyStrata y Strata Rust; V-Agent como frontend en Windows; el uso con vLLM, Ollama o TGI no está documentado para este repositorio.
- Latencia y throughput estimados: no disponibles; al activar solo 3B de parámetros, el rendimiento por token depende mayoritariamente del ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B PicoPlus (este) | 35B / 3B | No disponible | Apache 2.0 | GGUF en HF | Cuantización mixta Q4_K–Q8_0, multimodal |
| Uni-Merge-Qwen4-35B-A3B MiniPlus | 35B / 3B | No disponible | Apache 2.0 | GGUF en HF | Mayor huella (25,12 GiB), misma familia |
| Uni-Merge-Qwen4-35B-A3B NanoPlus | 35B / 3B | No disponible | Apache 2.0 | GGUF en HF | Huella intermedia (22,31 GiB) |
| Uni-Merge-Qwen4-35B-A3B MicroPlus | 35B / 3B | No disponible | Apache 2.0 | GGUF en HF | Huella de 20,67 GiB |

No se dispone de datos de rendimiento que permitan comparar cualitativamente esta cuantización con modelos de la misma categoría (por ejemplo, otros MoE de 30B–40B), por lo que la comparación se limita a especificaciones de tamaño, licencia y formato de publicación.

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan verificarel impacto de la cuantización en calidad frente al modelo base.
- La fusión "10in1" del modelo base no está documentada; pueden aparecer comportamientos heterogéneos según el dominio de la consulta.
- Riesgo de alucinación propio de modelos generativos de 35B con 3B activos, sin evaluación específica publicada.
- Los idiomas soportados no están documentados; el multilingüismo no puede asumirse sin validación.
- La licencia Apache 2.0 del repositorio de cuantización no garantiza automáticamente los mismos términos sobre los datos de entrenamiento del modelo base; conviene revisar la licencia del modelo base.
- El archivo `mmproj` es imprescindible para el modo multimodal; ejecutar sin él degrada el modelo a solo texto.
- Se recomienda cargar las capas recurrentes SSM y el archivo `mmproj` sin cuantización adicional para mantener la coherencia numérica.
- La variante PicoPlus es la más compacta de la familia, por lo que previsiblemente conlleva la mayor pérdida de fidelidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Variante MiniPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF
- V-Agent (frontend open source): https://github.com/IsValorum/V-Agent
- Relaciones de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Soporte al autor: https://ko-fi.com/isvalorum

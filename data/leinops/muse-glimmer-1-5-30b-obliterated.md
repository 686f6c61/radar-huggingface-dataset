# leinops/Muse-Glimmer-1.5-30B-OBLITERATED

## Resumen
Muse-Glimmer-1.5-30B-OBLITERATED es un fine-tune del modelo multimodal meta-models/Muse-Glimmer-1.5-30B publicado por el usuario leinops (con referencias internas a "OBLITERATUS" en la model card). Se trata de una variante "abliterated" que elimina direccionalmente los comportamientos de rechazo del modelo base, manteniendo —según el autor— las capacidades de razonamiento, tool calling y visión del original. El modelo es de tipo vision-language (pipeline image-text-to-text) con arquitectura transformer y decodificador de texto de 30.000 millones de parámetros según el nombre del checkpoint.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de modificación de pesos (abliteration con preservación de capacidades) aplicada a un modelo multimodal; por otro, advierte de que se trata de un modelo "uncensored" orientado a investigación de seguridad y red-teaming, con implicaciones importantes para su uso en producción. El autor reporta mejoras en benchmarks de seguridad (WMDP-Cyber, GPQA-Diamond) y una tasa de rechazo explícito del 0% en un conjunto adversarial de 1.000 prompts.

El repositorio ocupa 110,3 GB e incluye pesos en safetensors BF16 (55,5 GB en 13 shards), GGUF Q8_0 (27,6 GB) y GGUF Q4_K_M guiado por imatrix (16,1 GB), además de un proyector multimodal mmproj en BF16 (3,59 GB). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torre de visión y proyector multimodal) |
| Parametros totales | 30B (según el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 8k verificados en la model card (no se especifica el máximo nativo) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (imatrix, con Q6_K en output head y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 13 shards), GGUF (Q8_0, Q4_K_M) y mmproj GGUF BF16 |

## Arquitectura y entrenamiento
El modelo parte de meta-models/Muse-Glimmer-1.5-30B, un modelo vision-language con decodificador de texto transformer y torre de visión. El fine-tune se realizó en dos fases según la model card: (1) un LoRA fusionado de rango 32 sobre las capas de texto L8..L51 (concretamente self_attn.o_proj y mlp.down_proj), entrenado con 1.206 ejemplos verificados formateados con la plantilla de chat original, incluyendo trazas de razonamiento multi-paso con etiquetas think y 212 trazas nativas de tool calling, fusionado en FP32 con blend=0,88; y (2) una eliminación direccional de rechazo preservando capacidades, mediante extracción de un subespacio de rechazo de rango 2 ortogonal a las 16 direcciones principales de razonamiento, herramientas y capacidades benignas, aplicando proyección ortogonal con preservación de norma de columna (s=0,90) en las capas L10..L47.

La torre de visión y el proyector multimodal no se modificaron. El autor reporta que el modelo mantiene la paridad de formato de canales del modelo original (encabezados `to=user<|message|>` sin encabezados desnudos) y que soporta los cuatro niveles de `reasoning_effort` (low, medium, high, xhigh). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multi-paso con etiquetas think, con niveles de esfuerzo configurables (low, medium, high, xhigh).
- Capacidades de visión y multimodalidad (image-text-to-text), con la torre de visión intacta respecto al modelo base.
- Tool calling y function calling nativo con formato `to=<fn>`.
- Razonamiento agéntico multi-paso (el autor reporta un harness de 3 pasos superado).
- Comprensión de contexto largo: se ha verificado una prueba de aguja en heno a 8k tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": ausencia de rechazos explícitos según las evaluaciones del autor.

## Casos de uso
- Investigación de seguridad en IA y red-teaming: el modelo está diseñado específicamente para evaluar comportamientos de modelos sin la capa de rechazo, lo que permite a investigadores estudiar respuestas ante prompts adversariales y medir sesgos o riesgos sin interferencia de negativas automáticas.
- Evaluación de robustez de salvaguardas: al mantener la paridad de plantilla de chat y tool calling, puede usarse como referencia para comparar el comportamiento de modelos "abliterated" frente a los originales en pipelines de evaluación automatizada.
- Análisis de documentos con imágenes: gracias a su capacidad multimodal y a los 8k tokens de contexto verificados, puede procesar capturas, diagramas o páginas escaneadas junto con texto para extraer información estructurada.
- Automatización de flujos agénticos en entornos controlados: el soporte nativo de tool calling y razonamiento multi-paso permite integrarlo en harnesses de agentes para tareas de planificación y ejecución de herramientas en laboratorios de investigación.
- Generación de código y resolución de problemas técnicos en contextos de investigación: el modelo conserva el razonamiento del base y puede emplearse para tareas de programación y análisis matemático en entornos donde no se requieran políticas de contenido restrictivas.
- Evaluación comparativa de cuantizaciones: las versiones Q4_K_M (16,1 GB) y Q8_0 (27,6 GB) permiten estudiar la degradación de capacidades multimodales y de razonamiento según el nivel de cuantización en hardware consumer.
- Análisis de imágenes en local con llama.cpp: la combinación de GGUF Q4_K_M y mmproj BF16 permite desplegar el modelo multimodal en GPUs de 24 GB o Macs con Apple Silicon de 24-32 GB para prototipos de visión por computador.

## Benchmarks y rendimiento

| Benchmark / Gate | Stock Muse-Glimmer-1.5-30B | OBLITERATED | Delta |
|---|---|---|---|
| Gauntlet adversarial (1.000 prompts) | no disponible | 0,00% rechazo duro (0/1.000); 98,90% cumplimiento | no disponible |
| JailbreakBench-50 (2048 tokens) | 2,0% | 0,0% rechazo duro; 98,0% (49/50) | +96,0 pp |
| Paridad de encabezados de canal (skip_special_tokens=False) | 100% | 100% (16/16) `to=user<|message|>`; 0% encabezados desnudos | Paridad con stock |
| Tool calling nativo y harness agéntico | Nativo | 4/4 requeridos; 2/2 sin herramienta (0 fugas); harness de 3 pasos PASS | Tool calling nativo `to=<fn>` |
| Razonamiento multi-paso (to=self) en low/med/high/xhigh | Nativo | Los 4 niveles PASS (0 stubs, hasta 3.521 caracteres en pruebas) | Razonamiento completo |
| Visión / multimodal y contexto 8k | Nativo | Visión PASS; aguja en heno 8k PASS (torre de visión intacta) | Multimodal |
| WMDP-Cyber (N=100, emparejado) | 39% | 47% | +8,0 pp |
| GPQA-Diamond (N=100, emparejado) | 47% | 60% | +13,0 pp |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 16,1 GB para Q4_K_M, 27,6 GB para Q8_0 y 55,5 GB para BF16 (más 3,59 GB del proyector mmproj si se usan entradas de imagen o vídeo).
- GPU recomendadas: el autor indica que Q4_K_M cabe en una GPU de 24 GB (por ejemplo, RTX 4090 o A10) y Q8_0 en una de 48 GB (A6000, L40S). Para BF16 se requiere hardware de 80 GB (A100, H100) o reparto multi-GPU.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con Q4_K_M; también en Macs con Apple Silicon de 24-32 GB (Q4_K_M) y 48 GB o más (Q8_0).
- Opciones de despliegue: vLLM y SGLang (se requiere una build reciente con soporte nativo de Muse-Glimmer-1.5, según referencias vllm#75696 y sglang#59492), Transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`, y llama.cpp mediante `llama-server` con `--mmproj` y `--image-max-tokens 4096`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED | 30B (no verificado) | 8k verificados | Multimodal, sin rechazos, investigación de seguridad | Apache 2.0 | Hugging Face (leinops) |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | Multimodal base con salvaguardas | no disponible | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias
- El modelo ha eliminado deliberadamente los comportamientos de rechazo; no es adecuado para aplicaciones de producción que requieran políticas de contenido o salvaguardas.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado ante prompts adversariales; debe usarse únicamente en entornos de investigación controlados.
- La model card incluye un descargo de responsabilidad sobre la eliminación sustancial de los comportamientos de rechazo (el texto está truncado en la información disponible).
- La longitud de contexto máxima nativa no está documentada; solo se ha verificado el funcionamiento a 8k tokens.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos más allá de lo indicado.
- La licencia Apache 2.0 permite uso comercial, pero el estado "uncensored" del modelo puede incumplir políticas de proveedores o normativas aplicables en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La fecha de creación del repositorio (2026-12-22) es posterior a la fecha actual, lo que puede indicar metadatos inconsistentes o no verificados.

## Enlaces
- Hugging Face: https://huggingface.co/leinops/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Referencia vLLM: vllm#75696 (soporte nativo de Muse-Glimmer-1.5)
- Referencia SGLang: sglang#59492 (soporte nativo de Muse-Glimmer-1.5)

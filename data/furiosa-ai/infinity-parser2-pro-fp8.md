# furiosa-ai/Infinity-Parser2-Pro-FP8

## Resumen

Infinity-Parser2-Pro-FP8 es una conversión cuantizada a FP8 del modelo infly/Infinity-Parser2-Pro, un modelo vision-language de arquitectura Mixture-of-Experts (MoE) especializado en parsing de documentos y OCR. Lo desarrolla furiosa-ai y está optimizado para ejecutarse sobre el hardware FuriosaAI RNGD mediante el motor de inferencia Furiosa-LLM. El modelo convierte imágenes de páginas de documentos en contenido estructurado: texto, tablas, fórmulas y metadatos de layout.

La relevancia de esta ficha radica en que se trata de un checkpoint de despliegue para un acelerador específico (RNGD), no de un modelo generalista. La cuantización FP8 estática en pesos (E4M3, bloques de 128 × 128) con cuantización dinámica de activaciones (grupos de 128 elementos) busca reducir el coste de memoria y cómputo manteniendo la calidad del modelo original, que reporta puntuaciones de 87,6 % en olmOCR-bench y 93,95 % en OmniDocBench v1.6 en BF16.

Con 35.107.181.936 parámetros totales y un tamaño de repositorio de 36,6 GB, el modelo se apoya en la arquitectura Qwen3.5-MoE (`Qwen3_5MoeForConditionalGeneration`). La licencia Apache 2.0 y el soporte de inglés, chino y multilingüe lo hacen apto para pipelines de digitalización documental en producción, aunque su despliegue exige hardware FuriosaAI y un Furiosa Executable Bundle (FXB) compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE (`Qwen3_5MoeForConditionalGeneration`, `qwen3_5_moe`); vision-language transformer con mezcla de expertos |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos E4M3 estáticos en bloques 128 × 128; activaciones FP8 dinámicas en grupos de 128 elementos); KV cache en 16 bits; visión, embeddings, cabeza de salida, normas y routers MoE en precisión original |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería furiosa-llm) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5-MoE, implementada como `Qwen3_5MoeForConditionalGeneration`. Se trata de un modelo vision-language con mezcla de expertos que procesa una imagen de documento junto con un prompt de texto y genera texto o contenido estructurado (Markdown, JSON de layout con bounding boxes, tablas HTML, fórmulas LaTeX). La conversión a FP8 se realizó con `llmcompressor.model_free_ptq(FP8_BLOCK)` sin dataset de calibración, aplicando cuantización estática a determinadas proyecciones y dejando en precisión original el encoder de visión, los embeddings, la cabeza de salida, las normas, los routers MoE y el resto de tensores excluidos. El KV cache permanece en 16 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; la model card de esta conversión remite a la model card upstream para esos detalles. La innovación técnica destacable de este checkpoint es la estrategia de paralelismo: apunta a la configuración de kernels de Qwen3.6-35B-A3B FP8 con un tamaño de tensor-parallel de 16 PEs repartidos en dos tarjetas RNGD (8 PEs por tarjeta), y requiere un FXB compatible con las dimensiones de imagen y secuencia previstas.

## Capacidades

- Parsing de documentos y OCR: extracción de texto y estructura a partir de imágenes de páginas.
- Salida estructurada: JSON de layout con bounding boxes, tablas HTML y fórmulas LaTeX, o Markdown directo mediante los prompts del modelo original.
- Entrada multimodal: imagen de documento más prompt de texto a través de una API compatible con OpenAI.
- Control de modo thinking: la plantilla de chat permite desactivar el razonamiento (`enable_thinking: false`) para tareas de parsing, tal como recomienda el ejemplo upstream.
- Multilingüe: inglés, chino y otros idiomas (etiqueta `multilingual`).
- Conversacional: pipeline `image-text-to-text` con formato de chat.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Digitalización de archivos administrativos: el modelo procesa imágenes de páginas escaneadas y devuelve Markdown o JSON con layout, lo que permite indexar expedientes en buscadores internos conservando la estructura de tablas y secciones.
- Extracción de tablas financieras: solicitar salida HTML de tablas permite convertir balances y facturas escaneadas en datos tabulares parseables por pipelines ETL, aprovechando la puntuación reportada en OmniDocBench v1.6 (93,95 % en BF16).
- Conversión de literatura científica a Markdown: la capacidad de generar fórmulas LaTeX resulta adecuada para digitalizar papers con ecuaciones y referencias, alimentando repositorios de documentación técnica.
- Procesamiento de facturas y albaranes en back-office: con temperatura 0.0 y thinking desactivado, el modelo ofrece salidas deterministas y de baja latencia para extraer campos estructurados de documentos repetitivos.
- Construcción de corpus para entrenamiento de LLM: el parsing masivo de PDFs a texto estructurado permite generar datasets limpios y con metadatos de layout para fine-tuning posterior.
- Accesibilidad documental: transformar documentos escaneados en Markdown legible por lectores de pantalla y sistemas de texto a voz, manteniendo el orden de lectura y la jerarquía de encabezados.
- Enrutamiento documental: clasificar y extraer contenido de imágenes de páginas dentro de un pipeline de gestión documental, usando la API compatible con OpenAI para integrarse con orquestadores existentes.

## Benchmarks y rendimiento

Los valores BF16 proceden de la model card upstream y son puntuaciones reportadas por el autor original, no reevaluadas para esta conversión. La evaluación FP8 en olmOCR-bench y OmniDocBench v1.6 figura como en progreso en la model card, aunque la tabla ya incluye valores FP8 preliminares.

| Benchmark | Metrica | BF16 original (reportado upstream) | FP8 |
|---|---:|---:|---:|
| olmOCR-bench | Overall score (%) ↑ | 87,6 | 85,8 ± 0,9 |
| OmniDocBench v1.6 | Overall score (%) ↑ | 93,95 | 94,00 |

Las puntuaciones usan escala 0–100. La configuración de evaluación FP8 puede diferir de la línea base upstream, por lo que las comparaciones deben tomarse con cautela.

## Requisitos de hardware

- Hardware objetivo: FuriosaAI RNGD, con tensor-parallel de 16 PEs en dos tarjetas RNGD (8 PEs por tarjeta).
- Motor de inferencia: Furiosa-LLM (librería `furiosa-llm`), con servidor compatible con la API OpenAI.
- Requisito adicional: un Furiosa Executable Bundle (FXB) compatible con el checkpoint y con las dimensiones de imagen y secuencia previstas; el repositorio no incluye el FXB.
- VRAM estimada en GPU convencionales: no disponible; el checkpoint está pensado para RNGD y no se documenta despliegue en A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este checkpoint.
- Latencia y throughput: no disponibles; la model card indica que la configuración de serving y validación sigue en progreso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infinity-Parser2-Pro-FP8 (este) | 35,1 B | no disponible | OCR y parsing documental, MoE vision-language, FP8 para RNGD | Apache 2.0 | Hugging Face, requiere FXB y Furiosa-LLM |
| infly/Infinity-Parser2-Pro (base) | 35,1 B | no disponible | OCR y parsing documental, MoE vision-language, BF16 | Apache 2.0 | Hugging Face |
| Otros modelos de parsing documental | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de alternativas comparables con datos verificables de parámetros, contexto o rendimiento; la comparación se limita al modelo base del que deriva esta conversión.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el checkpoint está diseñado para FuriosaAI RNGD y Furiosa-LLM; no se documenta su uso en GPUs convencionales.
- Requiere un FXB compatible que no se distribuye en el repositorio; sin él, el modelo no puede servirse.
- La configuración de serving y validación está marcada como trabajo en progreso en la model card.
- La cuantización FP8 puede introducir degradación de calidad; en olmOCR-bench se observa una caída de 1,8 puntos porcentuales frente al BF16 reportado, con un margen de ±0,9.
- Los valores BF16 de referencia son reportados por el autor upstream y no han sido reevaluados para esta conversión.
- Riesgo de alucinación en la transcripción de texto, tablas y fórmulas, especialmente con documentos de baja calidad, manuscritos o layouts atípicos.
- Idiomas documentados: inglés y chino principalmente; el rendimiento en otros idiomas no está cuantificado.
- No se han publicado datos sobre sesgos del modelo base en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo upstream y de los datasets de evaluación utilizados antes de un despliegue comercial.
- El límite de tokens de salida del ejemplo (8192) es ilustrativo, no una especificación del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/furiosa-ai/Infinity-Parser2-Pro-FP8
- Modelo base: https://huggingface.co/infly/Infinity-Parser2-Pro
- Model card upstream (referencia de rendimiento): https://huggingface.co/infly/Infinity-Parser2-Pro/blob/2ccc5c6cffc9fcfd040909a5da0698b36538f47f/README.md#performance
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- olmOCR-bench: https://github.com/allenai/olmocr/tree/main/olmocr/bench
- OmniDocBench: https://github.com/opendatalab/OmniDocBench

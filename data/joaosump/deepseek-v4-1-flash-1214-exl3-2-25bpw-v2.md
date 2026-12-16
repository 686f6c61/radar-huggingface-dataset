# joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v2

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v2 es una cuantización EXL3 (codebook `mul1`) del modelo multimodal y MoE DeepSeek-V4.1-Flash-1214, realizada por el usuario joaosump. El objetivo es reducir el peso de los expertos enrutados a 2,25 bits por peso efectivos (152,5 GB de expertos) para poder ejecutar el modelo completo con todos los expertos residentes en 56 GB de VRAM más un arena de 110 GB de RAM, sin lecturas de NVMe incluso a 1M de contexto. Es la segunda versión de una cuantización anterior del mismo autor, con expertos recuantizados y una asignación por experto de 1,5, 2 y 3 bits según su tasa de enrutamiento y sensibilidad.

El modelo base es un MoE multimodal (pipeline `image-text-to-text`) de DeepSeek con 80.537.055.600 parámetros totales según los metadatos del Hub. La cuantización mantiene sin cambios (tensores idénticos byte a byte respecto a v1) la atención, los expertos compartidos y la LM head a 6 bpw, así como el embedding, el router, las normas y la torre de visión en BF16. La licencia declarada es MIT, heredada del modelo base.

La relevancia de esta ficha radica en que documenta una cuantización agresiva de un MoE de gran tamaño orientada a despliegue local en GPUs de consumo combinadas con RAM del sistema, con métricas de calidad (KL top-256, perplejidad) y velocidad medidas en un entorno concreto (RTX 5090 + RTX 3090 + 128 GB DDR5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de visión; arquitectura `deepseek_v41` según tags |
| Parametros totales | 80.537.055.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (mencionado en la model card: "1M context") |
| Tipos de cuantizacion | EXL3 `mul1`: expertos enrutados a 1,5 / 2 / 3 bpw por experto (2,244 bpw efectivos); atención, expertos compartidos y LM head a 6 bpw; embedding, router, normas y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (42 shards `model-000NN-of-00042.safetensors` + tablas Engram externas `model-00047-of-00048` y `model-00048-of-00048` del repo base) |
| Libreria | exllamav3 |
| Tamano del repo | 161,2 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit `8108c1f4`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek (identificador de arquitectura `deepseek_v41`) con torre de visión en BF16, expertos compartidos y expertos enrutados por capa. La cuantización no modifica la arquitectura: redistribuye el presupuesto de bits entre los expertos enrutados. Un planificador con presupuesto asigna a cada experto un ancho de 1,5, 2 o 3 bpw en función de su cuota de enrutamiento, la sensibilidad medida por capa y el error por experto de cada candidato, con como máximo dos pares de anchos por capa. El reparto resultante es: 4.003 expertos a 3/3 bpw (capas 6-39, los más enrutados), 9.752 expertos a 2/2 bpw (todas las capas), 809 expertos a 1,5/1,5 bpw (capas 0-5, los menos enrutados) y 796 expertos a 2/2 bpw procedentes del repo de lucataco (capas 18-22). El archivo `expert_map.json` documenta el ancho y la procedencia de cada experto.

Los expertos enrutados se cuantizaron con el cuantizador de ExLlamaV3 1.7.4 y su calibración MoE por defecto (cada experto ve todos los tokens de calibración: una Hessiana compartida de gate/up por capa y una Hessiana de down por experto) sobre 229.264 tokens: la mezcla por defecto de ExLlamaV3 (65.504 tokens) más conversaciones de programación agéntica (163.760 tokens). Respecto a v1, que usaba Hessianas ponderadas por afinidad (`--moe_affinity_eps 0.01`) sobre 262.144 tokens, la calibración por defecto con más tokens reduce el error por experto (3,25 frente a 4,16 en 2 bits). No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con torre de visión en BF16.
- Razonamiento y generación de código orientados a flujos agénticos, según la calibración con conversaciones de programación agéntica y las métricas de decodificación en conversaciones reales de código.
- Contexto largo de hasta 1M de tokens, con todos los expertos residentes en VRAM y RAM sin lecturas de NVMe.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Programación asistida en local con contexto de repositorio completo: el modelo puede mantener conversaciones agénticas de código con prompts de 15K tokens y ventanas de hasta 1M, con una velocidad medida de 74,1 tok/s en decodificación sobre conversaciones reales de código tras prompts de 15K tokens.
- Agentes de código de varios pasos: la calibración con 163.760 tokens de conversaciones de programación agéntica y la decodificación agéntica en caliente a 80,5 tok/s lo hacen adecuado para bucles de edición-ejecución-prueba en entornos locales.
- Análisis de documentos e imágenes combinadas: el pipeline `image-text-to-text` y la torre de visión en BF16 permiten tareas de comprensión de capturas, diagramas o documentos escaneados junto con texto.
- Despliegue en estación de trabajo con dos GPUs de consumo y mucha RAM: el tamaño está calibrado para 56 GB de VRAM más 110 GB de RAM (por ejemplo, RTX 5090 de 32 GB + RTX 3090 de 24 GB + 128 GB DDR5), lo que permite ejecutar un MoE de 80,5B parámetros sin servidor en la nube.
- Procesamiento de contexto muy largo (hasta 1M tokens) en local: el diseño evita lecturas de NVMe a 1M de contexto, útil para resúmenes de corpus extensos o análisis de código de gran tamaño sin depender de almacenamiento rápido.
- Evaluación e investigación de cuantizaciones MoE: el repo incluye `expert_map.json` y `quantization_config.json` con el ancho por experto, lo que facilita estudios de sensibilidad por capa y comparaciones entre estrategias de cuantización.
- Inferencia con prefill corto y baja latencia de arranque: el prefill en frío de 2,8K tokens se mide en 1,79-2,08 s, adecuado para consultas interactivas con prompts moderados.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Incluye métricas de calidad de la cuantización y de velocidad medidas por el autor en su motor Luma (RTX 5090 32 GB + RTX 3090 24 GB + 128 GB DDR5, contexto de 1M):

| Metrica | v1 (mezcla anterior) | v2 (este repo) |
|---|---:|---:|
| KL top-256 (Lucebox, 8 x 1024 tokens, media de dos colocaciones) | 0,0962 | 0,0816 |
| Expertos en NVMe | 0 | 0 |
| Decodificacion agentica en caliente | 84,7 tok/s | 80,5 tok/s |
| Decodificacion en conversaciones reales de codigo (tras prompts de 15K tokens) | 72,8 tok/s | 74,1 tok/s |
| Prefill en frio de 2,8K tokens | 1,74-2,05 s | 1,79-2,08 s |
| Perplejidad agentica | 5,18 | 5,20 |
| Perplejidad en conversaciones | 9,66 | 9,67 |

Error de salida por experto sobre sus tokens enrutados (activaciones de decodificación de programación agéntica), relativo a los expertos MXFP4 oficiales, con la referencia de 3 bits de diffbot (menor es mejor; media sobre 32 expertos muestreados por capa):

| Cuantizacion | 2-bit | 3-bit |
|---|---:|---:|
| Este repo | 3,25 | 0,74 |
| lucataco 2.9bpw (ExLlamaV3 por defecto, 512K tokens) | 3,42 | 0,90 |
| LibertAIDAI 2.9bpw | 3,65 | 0,95 |
| Avifenesh 2.8bpw | 3,77 | 0,95 |
| v1 (misma cuenta, ponderada por afinidad) | 4,16 | - |

Según el autor, emparejados sobre los mismos expertos, sus 2 bits tienen un 12 % menos de error que los de lucataco y un 26 % menos que los de v1.

## Requisitos de hardware

- VRAM estimada: 56 GB de VRAM para todos los expertos residentes más un arena de 110 GB de RAM (configuración medida: 3.637 expertos en VRAM, con +480 prestados entre prompts, y 11.723 en un arena de RAM de 109,5 GB).
- GPUs recomendadas: el entorno medido usa una RTX 5090 (32 GB) y una RTX 3090 (24 GB) junto con 128 GB de DDR5. No se han publicado mediciones en A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, combinando dos GPUs de consumo (32 GB + 24 GB) con abundante RAM del sistema; no cabe en una sola GPU de consumo.
- Opciones de despliegue: validado en Luma, el motor del autor. No probado de extremo a extremo en ExLlamaV3 ni en TabbyAPI según la model card. El formato EXL3 `mul1` con anchos de 1,5 (solo `mul1`), 2 y 3 bpw corresponde a lo que escribe ExLlamaV3 1.7.4.
- Latencia y throughput medidos: decodificación agéntica en caliente de 80,5 tok/s; decodificación en conversaciones reales de código de 74,1 tok/s; prefill en frío de 2,8K tokens en 1,79-2,08 s; sin lecturas de NVMe a 1M de contexto.
- Requisito adicional: descargar las tablas Engram externas `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` del repo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (commit `8108c1f4`) y colocarlas junto a los shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (joaosump, EXL3 2.25bpw v2) | 80,5B (total) | 1M | EXL3 `mul1`, expertos 1,5/2/3 bpw, 2,244 bpw efectivos | MIT | Error 2-bit 3,25; 3-bit 0,74; 152,5 GB de expertos |
| joaosump EXL3 2.25bpw v1 | 80,5B (total) | 1M | EXL3, expertos ponderados por afinidad | MIT | Error 2-bit 4,16; decodificacion agentica 84,7 tok/s |
| lucataco EXL3 2.9bpw | 80,5B (total) | 1M | EXL3 por defecto, 512K tokens de calibracion | MIT | Error 2-bit 3,42; 3-bit 0,90; aporta los expertos 2-bit de capas 18-22 a este repo |
| LibertAIDAI 2.9bpw | 80,5B (total) | 1M | EXL3 | no disponible | Error 2-bit 3,65; 3-bit 0,95 |
| Avifenesh 2.8bpw | 80,5B (total) | 1M | EXL3 | no disponible | Error 2-bit 3,77; 3-bit 0,95 |
| diffbot EXL3 3bpw (2x RTX PRO 6000) | 80,5B (total) | 1M | EXL3 3 bpw | no disponible | Usado como referencia de error de 3 bits |

## Limitaciones y advertencias

- Cuantización agresiva: los expertos enrutados están a 2,244 bpw efectivos, con expertos de 1,5 bpw en las capas 0-5; la pérdida de calidad frente al modelo MXFP4 sin pérdida se refleja en un KL top-256 de 0,0816, no en una equivalencia exacta.
- La velocidad depende fuertemente de la colocación de expertos: la decodificación agéntica en caliente es un 5 % más lenta que en v1 porque los expertos de 3 bits son más grandes y caben menos en VRAM.
- Las mediciones de rendimiento proceden de un único entorno (RTX 5090 + RTX 3090 + 128 GB DDR5) y del motor Luma del autor; no hay validación independiente publicada.
- Compatibilidad no verificada de extremo a extremo en ExLlamaV3 ni en TabbyAPI; solo se validó en Luma. Los tensores de expertos tomados de lucataco se comprobaron idénticos byte a byte.
- Requiere descargar tablas Engram externas del repo base; sin ellas el modelo no funciona.
- Sesgos conocidos y riesgo de alucinación del modelo base: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe.
- Licencia MIT heredada del modelo base: permisiva para uso comercial, pero conviene verificar las condiciones del repo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de producción.
- Repo con 0 descargas y 2 likes en el momento de la consulta: cuantización comunitaria sin amplia validación de terceros.
- El repositorio ocupa 161,2 GB más las tablas Engram externas, lo que exige espacio de almacenamiento considerable.

## Enlaces

- Repo de la cuantización: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v2
- Versión anterior (v1): https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Commit del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Cuantización de lucataco (expertos 2-bit de capas 18-22): https://huggingface.co/lucataco/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Cuantización de diffbot (referencia de 3 bits): https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai

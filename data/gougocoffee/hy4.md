# gougocoffee/Hy4

## Resumen
Hy4 es un modelo insignia de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Tencent Hy, con capacidad de comprensión de texto e imagen. El backbone de lenguaje cuenta con 770.000 millones de parámetros totales, de los que se activan 49.000 millones por token, y se complementa con un codificador de visión ViT de 1,23.000 millones de parámetros y un drafter DFly2 de 3.300 millones para decodificación especulativa. El repositorio distribuido por gougocoffee/Hy4 añade a esos pesos un total de 774.434.002.142 parámetros según los metadatos del Hub.

La arquitectura se apoya en Gated DeepSeek Sparse Attention con IndexCache para reutilización de índices dispersos entre capas, conexiones residuales iHC con cuatro flujos y una ventana de contexto de 1.048.576 tokens. El modelo resuelve tareas de razonamiento multimodal, uso de computadora, desarrollo frontend, flujos de oficina y asistencia de largo alcance, y resulta relevante ahora porque combina un contexto de un millón de tokens con atención dispersa y decodificación especulativa de coste constante.

La ficha se basa en la model card publicada en el repositorio y en los metadatos del Hub. No todos los datos de cuantización, idiomas o benchmarks completos están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal; backbone de lenguaje con 78 capas (1 densa y 77 MoE), atención Gated DeepSeek Sparse Attention (Gated DSA) con IndexCache y MLA, residuales iHC con 4 flujos; codificador de visión ViT de 40 capas; drafter DFly2 de 5 capas |
| Parametros totales | 770.000 millones (backbone de lenguaje, excluyendo ViT, adaptador y DFly2); 774.434.002.142 según metadatos del Hub; ViT 1,23.000 millones; DFly2 3.300 millones |
| Parametros activos | Texto 49.000 millones + visión 1,23.000 millones por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No disponible en la model card; existe un repositorio GGUF de terceros (AngelSlim/Hy4-GGUF) |
| Idiomas soportados | No disponible; la model card está en chino e inglés |
| Licencia | Tencent Hy License (license: other, license_name: tencent-hy-license) |
| Formato de pesos | safetensors (librería transformers); GGUF disponible en repositorio de terceros |

Otros datos técnicos: tamaño oculto 6.144, vocabulario 120.832, 64 cabezas de atención, MLA q_lora_rank 2.048, MLA kv_lora_rank 512, indexer de 32 cabezas de dimensión 128, selección dispersa de los 2.048 tokens top, FFN denso de 18.432, 256 expertos enrutados y 1 compartido por capa MoE (top-8 activados), tamaño intermedio de experto 2.048. En visión: 40 capas, tamaño oculto 1.536, intermedio 6.144, 16 cabezas, parche de 16×16, embedding posicional de 128×128 y fusión de características visuales 2×2.

## Arquitectura y entrenamiento
El backbone de lenguaje sigue un diseño MoE con 78 capas, la primera densa y las 77 restantes con 256 expertos enrutados más un experto compartido por capa; cada token activa los 8 expertos enrutados principales junto con el compartido. El módulo de atención emplea Gated DeepSeek Sparse Attention con IndexCache, que reutiliza los índices dispersos entre capas, y una formulación MLA con rango de proyección q de 2.048 y kv de 512. Las conexiones residuales usan iHC (identity Hyper-Connections) con cuatro flujos para ampliar el flujo de información entre capas.

La parte multimodal la aporta un ViT de 40 capas que soporta resoluciones dinámicas, con un adaptador que convierte características de imágenes y fotogramas de vídeo en tokens visuales para el modelo de lenguaje. El drafter DFly2, de 5 capas y 3.300 millones de parámetros, reutiliza la caché KV y los índices dispersos de Hy4 para decodificación especulativa de contexto largo a coste bajo y constante. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; tampoco concreta detalles del ajuste de instrucciones más allá de la etiqueta "instruct".

## Capacidades
- Generación de texto y razonamiento multimodal con entrada de imagen y texto.
- Comprensión de imagen mediante ViT con resolución dinámica y fusión de características visuales 2×2.
- Visión y uso de computadora (computer use) según la model card.
- Desarrollo frontend y de videojuegos.
- Flujos de finanzas y oficina.
- Investigación científica e I+D en IA.
- Asistencia personal de largo alcance (long-horizon personal assistant).
- Contexto de hasta 1.048.576 tokens para tareas de contexto extendido.
- Decodificación especulativa integrada mediante DFly2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso
- Automatización de atención al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno e incluir historial extenso e imágenes del usuario gracias a su ventana de 1.048.576 tokens y al codificador de visión.
- Uso de computadora y agentes de escritorio: la model card cita visión y computer use, de modo que Hy4 puede interpretar capturas de pantalla y actuar sobre interfaces en flujos de varios pasos.
- Desarrollo frontend y de videojuegos: generación y revisión de código de interfaz a partir de descripciones y capturas de diseño, con la ventaja de razonar sobre imágenes y texto simultáneamente.
- Flujos financieros y de oficina: extracción y análisis de documentos con imágenes y texto combinados, como informes escaneados o tablas, gracias a la entrada multimodal.
- Investigación científica e I+D: lectura y síntesis de artículos con figuras y tablas, aprovechando el contexto de 1M tokens para revisar corpus extensos.
- Asistente personal de largo alcance: gestión de tareas prolongadas con memoria efectiva en ventana, apoyada por la atención dispersa y la decodificación especulativa para reducir coste en contextos largos.
- Servicios de inferencia multimodal de imagen-texto: el pipeline del Hub es image-text-to-text, adecuado para despliegues que combinan preguntas sobre imágenes con generación de texto.

## Benchmarks y rendimiento
La model card incluye resultados de pretraining few-shot. Los datos completos no están disponibles en la información proporcionada; la tabla siguiente recoge lo visible:

| Categoría | Benchmark | Shots | Hy4 Base | Hy4 flash Base | Hy3 preview Base | DeepSeek-V4-flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---:|---:|---:|---:|---:|---:|
| Conocimiento | MMLU† | 5 | 91,6 | 88,7 | 87,5 | 89,7 | 91,1 |
| Conocimiento | MMLU-Pro† | 5 | 73,9 | 71,1 | 65,8 | 68,6 | 73,4 |
| Conocimiento | MMLU-Redux† | 5 | 90,6 | no disponible | no disponible | no disponible | no disponible |

La model card menciona además una gráfica de bits-per-byte (BPB) en código y agentes internos frente a parámetros activos, sin cifras numéricas en la información proporcionada. No se han publicado resultados de benchmarks de instrucción (HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra oficial; con 770.000 millones de parámetros totales en safetensors y un repositorio de 1.548,9 GB, la inferencia en precisión completa exige clústeres multi-GPU y la cuantización es imprescindible para equipos de gama alta.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de modelo, cabría esperar configuraciones con múltiples aceleradores de centro de datos (A100, H100 o superiores), pero la model card no lo especifica.
- Cabe en GPU de consumo: no disponible en la información proporcionada; existe un repositorio GGUF de terceros (AngelSlim/Hy4-GGUF) que podría permitir cuantizaciones, sin cifras concretas de VRAM.
- Opciones de despliegue: vLLM y SGLang (secciones documentadas en la model card), transformers y GGUF de terceros; también se documentan DFly2 para decodificación especulativa y una sección de cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura y tamaño | Contexto | MMLU (5-shot) | MMLU-Pro (5-shot) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Hy4 (Tencent Hy) | MoE multimodal, 770B totales / 49B activos + ViT y DFly2 | 1M | 91,6 | 73,9 | Tencent Hy License | Hugging Face, ModelScope, AtomGit |
| Hy4 flash | MoE (variante reducida), tamaños no disponibles | no disponible | 88,7 | 71,1 | Tencent Hy License | no disponible en la información proporcionada |
| Hy3 preview | MoE (generación anterior), tamaños no disponibles | no disponible | 87,5 | 65,8 | no disponible | no disponible |
| DeepSeek-V4-flash | MoE, tamaños no disponibles | no disponible | 89,7 | 68,6 | no disponible | no disponible |
| DeepSeek-V4-Pro | MoE, tamaños no disponibles | no disponible | 91,1 | 73,4 | no disponible | no disponible |

Los datos de comparativa provienen de la tabla incluida en la model card de Hy4.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; la model card remite a una sección de limitaciones conocidas y a un system card no reproducidos aquí.
- Riesgo de alucinación: no se han publicado métricas específicas en la información disponible; como modelo de lenguaje generativo de gran escala, es esperable que pueda producir contenido incorrecto.
- Limitaciones de idioma: no hay datos sobre idiomas soportados distinta de la documentación en chino e inglés.
- Restricciones de licencia: la licencia Tencent Hy (license: other) puede imponer condiciones al uso comercial; debe revisarse el texto en el enlace oficial antes de desplegar en producción.
- Tamaño y despliegue: con 774.434.002.142 parámetros y un repositorio de 1.548,9 GB, el despliegue en precisión completa es muy exigente en memoria y requiere infraestructura de centro de datos o cuantización.
- Repositorio de terceros: gougocoffee/Hy4 aparece con 0 descargas y 0 likes y enlaza la licencia de Tencent; hay que verificar su procedencia frente al repositorio oficial tencent/Hy4 antes de usarlo.
- Impacto de la decodificación especulativa: DFly2 añade un drafter de 3.300 millones de parámetros; su configuración debe gestionarse en producción, aunque la model card indica que el coste es constante.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/gougocoffee/Hy4
- Repositorio oficial en Hugging Face: https://huggingface.co/tencent/Hy4
- Licencia: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
- README en chino: https://huggingface.co/tencent/Hy4/blob/main/README_CN.md
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4
- Sitio oficial: https://hy.tencent.ai/research/hy4
- GitHub: https://github.com/Tencent-Hunyuan/Hy4
- GGUF: https://huggingface.co/AngelSlim/Hy4-GGUF
- Paper de DeepSeek Sparse Attention: https://arxiv.org/abs/2512.02556
- Paper de IndexCache: https://arxiv.org/abs/2603.12201
- artículo sobre iHC: https://zhuanlan.zhihu.com/p/2010852389670908320

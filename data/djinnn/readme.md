# djinnn/README

## Resumen

`djinnn/README` no es un modelo de IA en senso estricto, sino la model card raíz del repositorio del usuario de Hugging Face `djinnn`, un empaquetador y cuantizador independiente que publica versiones GGUF "por niveles" (tiered) de modelos de terceros. El repositorio actúa como índice y punto de entrada a su catálogo: enumera las familias cuantizadas, enlaza a cada modelo hijo y explica la metodología de niveles.

Su propuesta diferencial es medir y publicar, para cada nivel de cuantización, el uso de VRAM, el tamaño en disco, la puntuación de benchmarks y el porcentaje de recuperación respecto al modelo original en BF16. De ese modo, el usuario elige el archivo por su hardware y por la degradación de calidad aceptada, no por intuición. El catálogo de 2026 incluye variantes de modelos MoE, densos multimodales, híbridos Mamba-MoE y transformadores con bucles, en versiones en su mayoría "uncensored" (abliterated).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia, idiomas ni pipeline. Todos los datos técnicos de los modelos concretos residen en los repositorios hijos enlazados, no en esta model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio índice; los modelos enlazados incluyen MoE, denso multimodal, híbrido Mamba-MoE y transformer con bucles) |
| Parametros totales | No disponible (el repositorio agrupa modelos de 6B a 35B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF por niveles (tiers); se menciona IQ4_NL como tabla PLE embebida en una variante |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (`llama.cpp`, `llama-server`, `llama-cli`, Ollama) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: distribuye cuantizaciones GGUF de modelos base ajenos. La "arquitectura" del catálogo es un esquema de niveles que, según la model card, intercambia una cantidad medida de calidad por una huella menor en disco y en VRAM. Para cada nivel se publica una tabla con VRAM, disco, puntuación de benchmark y recuperación respecto a BF16, de modo que la degradación es explícita y auditable.

Los modelos base listados abarcan varias arquitecturas: `Qwen4-35B-A3B` (MoE, con un "sweet spot" declarado de 12 GB de VRAM), `Muse-Glimmer-1.5-30B` (denso y multimodal, con variante uncensored), `Inkling-2-Mini` de thinkingmachines (transformer con bucles, 6 niveles de Nano a Ultra), `Nemotron-Labs/Cascade-3` (híbrido Mamba-MoE), `Apriel Agent 26B-A4B` (MoE orientado a agentes), una destilación de código de Fable-5 sobre Qwen4-35B-A3B y `loyal-6gb` (26,9B ternario, con abliteración del escritor en capas 8–63, 0/6 rechazos en prompts dañinos y un aumento de perplejidad del 0,7 %). No se documentan tokens de entrenamiento, composición de datasets ni fases de RLHF/DPO, porque el autor solo cuantiza modelos ya entrenados.

## Capacidades

- Distribución de pesos GGUF listos para `llama.cpp`, `llama-server`, `llama-cli` y builds de Ollama compatibles con cada arquitectura.
- Selección guiada por hardware: tablas de VRAM y disco por nivel, más un Space "GGUF Tier Picker" para elegir tamaño según GPU.
- Catálogo "uncensored" con capas abliterated (p. ej. `loyal-6gb` en capas 8–63), pensado para evitar rechazos en contenidos legítimos.
- Cobertura de arquitecturas diversas: MoE, densa multimodal, híbrida Mamba-MoE y transformer con bucles.
- Publicación de métricas de recuperación respecto a BF16 por nivel de cuantización.
- Capacidades concretas de cada modelo (código, agentes, visión, tool calling) no están descritas en esta model card; deben consultarse en cada repositorio hijo.

## Casos de uso

- Despliegue en GPU de consumo: consultar la tabla de niveles para localizar el archivo que cabe en la VRAM disponible (por ejemplo, el nivel Compact de Qwen4-35B-A3B declarado para 8 GB de VRAM) y ejecutarlo con `llama-server`.
- Selección automatizada de cuantización: usar el Space "GGUF Tier Picker" como paso previo en un pipeline de aprovisionamiento que elige el GGUF óptimo según la GPU detectada.
- Inferencia con Ollama: importar el GGUF del nivel deseado en entornos donde no se quiere compilar `llama.cpp` manualmente.
- Experimentación con modelos abliterated: emplear las variantes uncensored en investigación sobre rechazos, seguridad y alineación, con la advertencia de que la abliteración degrada la calidad medida (PPL +0,7 % en `loyal-6gb`).
- Modelos de agentes en local: el catálogo incluye Apriel Agent 26B-A4B en formato MoE, adecuado para flujos con tool calling en máquinas de gama media-alta.
- Evaluación de trade-offs de cuantización: reproducir las tablas de recuperación BF16 para comparar niveles y decidir el punto de operación en producción.
- Modelos multimodales cuantizados: las variantes de Muse-Glimmer-1.5-30B permiten probar capacidades multimodales en entornos con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que cada nivel publica puntuaciones y recuperación respecto a BF16, pero las cifras concretas residen en los repositorios hijos y no se incluyen en esta página.

## Requisitos de hardware

- VRAM estimada: no disponible en esta model card; los niveles declarados cubren desde 8 GB de VRAM (Compact de Qwen4-35B-A3B) hasta 35 GB en disco para el nivel Full.
- GPU recomendadas: no disponible; el catálogo está orientado explícitamente a GPUs de consumo ("12 GB VRAM sweet spot").
- GPU de consumo: sí, con niveles Compact y Balanced pensados para 8–12 GB de VRAM según la model card.
- Opciones de despliegue: `llama.cpp`, `llama-server`, `llama-cli` y Ollama; Space "GGUF Tier Picker" para selección de nivel.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Base | Arquitectura base | Niveles | Licencia |
|---|---|---|---|---|
| djinnn/README | Índice del catálogo | — | — | No disponible |
| Qwen4-35B-A3B-Uncensored | Qwen/Qwen4-35B-A3B | MoE | 4 (Full a Compact) | No disponible |
| Muse-Glimmer-1.5-30B-Tiered-GGUF | Muse-Glimmer-1.5-30B | Densa multimodal | Tiered | No disponible |
| Nemotron-Labs-Cascade-3-30B-A3B-Uncensored-Tiered-GGUF | Nemotron-Labs/Cascade-3 | Híbrida Mamba MoE | Tiered | No disponible |
| Inkling-2-Mini-Uncensored-Tiered-GGUF | thinkingmachines/Inkling-2-Mini | Transformer con bucles | 6 (Nano a Ultra) | No disponible |

## Limitaciones y advertencias

- No es un modelo utilizable: es un repositorio índice; descargar este repositorio no aporta pesos.
- Licencias no declaradas: el repositorio no indica licencia, por lo que el uso comercial debe evaluarse en cada modelo hijo y en su modelo base.
- Los modelos "uncensored" o abliterated eliminan salvaguardas y pueden generar contenido sensible; el autor no documenta mitigaciones en esta página.
- La información de idiomas, contexto y parámetros no está disponible aquí y debe verificarse en cada repositorio hijo.
- 0 descargas y 0 likes implican validación comunitaria inexistente en el momento de la consulta.
- Las tiered GGUFs dependen de builds de `llama.cpp` y Ollama compatibles con cada arquitectura; arquitecturas como Mamba-MoE o transformer con bucles pueden no estar soportadas en versiones antiguas.
- El repositorio se actualizó el 2026-12-23, un día después de la consulta de creación, por lo que su contenido puede cambiar con frecuencia.

## Enlaces

- Repositorio: https://huggingface.co/djinnn/README
- Qwen4-35B-A3B-Uncensored: https://huggingface.co/djinnn/Qwen4-35B-A3B-Uncensored
- Muse-Glimmer-1.5-30B-Tiered-GGUF: https://huggingface.co/djinnn/Muse-Glimmer-1.5-30B-Tiered-GGUF
- Muse-Glimmer-1.5-30B-Uncensored-Tiered-GGUF: https://huggingface.co/djinnn/Muse-Glimmer-1.5-30B-Uncensored-Tiered-GGUF
- Inkling-2-Mini-Uncensored-Tiered-GGUF: https://huggingface.co/djinnn/Inkling-2-Mini-Uncensored-Tiered-GGUF
- Nemotron-Labs-Cascade-3-30B-A3B-Uncensored-Tiered-GGUF: https://huggingface.co/djinnn/Nemotron-Labs-Cascade-3-30B-A3B-Uncensored-Tiered-GGUF
- Apriel-Agent-26B-A4B-Uncensored-GGUF: https://huggingface.co/djinnn/Apriel-Agent-26B-A4B-Uncensored-GGUF
- Qwen4-35B-A3B-Fable-5-Coding-Distilled-Uncensored-GGUF: https://huggingface.co/djinnn/Qwen4-35B-A3B-Fable-5-Coding-Distilled-Uncensored-GGUF
- loyal-6gb-Uncensored-GGUF: https://huggingface.co/djinnn/loyal-6gb-Uncensored-GGUF
- Space "GGUF Tier Picker": https://huggingface.co/spaces/djinnn/gguf-tier-picker
- Colección "Tiered GGUFs": https://huggingface.co/collections/djinnn/tiered-ggufs-measured-quality-6b297df43c83525e9f23bc79
- Colección "Uncensored single-file GGUFs": https://huggingface.co/collections/djinnn/uncensored-single-file-ggufs-6b2c4f26f491d2aac7225e19
- Colección "Archive (2023)": https://huggingface.co/collections/djinnn/archive-2023-6b297df5fa4a601ba3f0786a

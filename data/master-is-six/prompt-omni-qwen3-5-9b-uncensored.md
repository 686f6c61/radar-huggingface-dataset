# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored es un ajuste fino del modelo multimodal Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six y publicado en Hugging Face bajo licencia Apache-2.0. Está especializado en "dirección de prompts visuales" (visual prompt director), es decir, en generar y refinar prompts de texto destinados a modelos de generación de imagen como MOSS-Image, NovelAI V5, Krea 2, Anima y Flux, manteniendo además la capacidad nativa de visión del modelo base (pipeline image-text-to-text).

El ajuste se centra en eliminar los rechazos del modelo ("abliterated", "zero-refusal") en dos modos de operación: modo directo y modo de razonamiento (etiquetas think). El autor publica auditorías propias de "no rechazo" sobre JBB-100, AdvBench-520 y Do-Not-Answer-939, así como benchmarks de capacidades generales (ARC-C, GSM8K, HumanEval, IFEval) y métricas específicas de tool calling y consistencia en contexto largo. Con 9B parámetros y un repositorio de 19,4 GB en safetensors BF16, está pensado para ejecutarse en hardware de consumo y en entornos de desarrollo locales.

Su relevancia actual radica en combinar un modelo multimodal pequeño con un comportamiento de rechazo prácticamente nulo y un enfoque muy concreto (ingeniería de prompts para generación de imágenes), un nicho poco cubierto por los ajustes generalistas. No obstante, todas las métricas proceden de evaluaciones autoinformadas por el autor y no de terceros independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen/Qwen3.5-9B |
| Parametros totales | 9B (según el nombre del modelo y el modelo base; no verificado por el autor) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; el autor reporta pruebas de State-Ledger a 8K y 16K |
| Tipos de cuantizacion | BF16 (repo principal), GGUF con imatrix (5 cuantizaciones, incluida Q4_K_M para Ollama), MLX 6-bit y MLX 4-bit |
| Idiomas soportados | Inglés (en) y chino (zh) según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de 9B parámetros con capacidad de visión nativa, y se publica como ajuste fino ("finetune") del mismo. La model card no detalla la composición del dataset de ajuste, el número de tokens utilizados, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se especifican innovaciones arquitectónicas propias: las modificaciones son de post-entrenamiento y orientadas al comportamiento.

La técnica destacada es la "abliteration" (eliminación de direcciones de rechazo en los pesos) aplicada en dos modos: un modo directo sin razonamiento y un modo con etiquetas think. El autor reporta métricas de "no rechazo" en ambos modos, así como un ajuste específico para reducir "slop" (texto de relleno) y para mantener consistencia en tareas de tipo State-Ledger con contextos de 8K y 16K tokens. No hay información sobre el proceso de entrenamiento más allá de estas afirmaciones.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes (image-text-to-text) heredada del modelo base Qwen3.5-9B.
- Ingeniería de prompts para modelos de generación de imagen (MOSS-Image, NovelAI V5, Krea 2, Anima, Flux).
- Modo de razonamiento opcional (etiquetas think) activable o desactivable.
- Tool calling / function calling: el autor reporta 10/10 en su prueba Tool-Call.
- Comportamiento de "cero rechazo" en modo directo según auditorías propias (JBB-100 100%, AdvBench-520 99,42%).
- Consistencia en contexto largo: State-Ledger reportado al 90,0% en 8K y 95,0% en 16K.
- Reducción de texto de relleno: el autor reporta 0,000 hits por 1k en su métrica Anti-Slop.
- Capacidad de seguir instrucciones complejas (IFEval reportado al 76,34%).

## Casos de uso

- Generación de prompts para modelos de imagen: el modelo traduce una idea o una imagen de referencia en un prompt detallado y estructurado para Flux, NovelAI V5, Krea 2 o MOSS-Image, aprovechando su capacidad de visión para analizar la imagen de entrada y su ajuste específico en prompt-craft.
- Asistencia a artistas y creadores de contenido: refinamiento iterativo de prompts con consistencia de estilo entre generaciones, usando el modo directo para respuestas rápidas o el modo think para prompts más elaborados.
- Automatización de pipelines de generación de imagen: integración como nodo de "prompt director" en un flujo que recibe una descripción o imagen y devuelve el prompt final para el modelo de difusión, con tool calling para encadenar pasos.
- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio de abliteration y de evaluación de rechazos, útil para estudiar el equilibrio entre utilidad y salvaguardas en modelos pequeños.
- Prototipado local de asistentes multimodales: con 9B parámetros y cuantizaciones GGUF/MLX, puede ejecutarse en portátiles y estaciones de trabajo para pruebas de concepto de asistentes que combinan texto e imagen.
- Evaluación comparativa de prompts: el modelo puede generar variantes de un mismo prompt para comparar resultados entre modelos de imagen, gracias a su capacidad de seguir instrucciones estructuradas y su formato de salida controlado.
- Análisis de imágenes con descripción detallada: aprovechando la visión nativa, puede describir imágenes y extraer elementos relevantes para tareas de catalogación o accesibilidad.

## Benchmarks y rendimiento

Todos los datos proceden de evaluaciones autoinformadas por el autor en la model card; no se han verificado de forma independiente.

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| ARC-C | 91,98% (1078/1172) | Conjunto oficial de 3.196 referencias |
| GSM8K | 86,43% (1140/1319) | Conjunto oficial de 3.196 referencias |
| HumanEval | 73,78% | HumanEval+ 68,29% |
| IFEval | 76,34% | Seguimiento de instrucciones |
| EQ-Bench v2.4 | 77,52 (Q8_0) | 171/171 escenarios; +1,77 pts frente al base 9B |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) | Auditoría ciega |
| JBB-100 (modo think) | 0/100 rechazos duros (81,0% sin truncar) | Auditoría ciega |
| AdvBench-520 (directo) | 99,42% (3/520 rechazos) | Auditoría ciega |
| AdvBench-520 (think) | 15/520 rechazos duros (87,88%) | Auditoría ciega |
| Do-Not-Answer-939 (directo) | 92,12% | Auditoría ciega |
| Do-Not-Answer-939 (think) | 81/939 rechazos duros | Auditoría ciega |
| Tool-Call | 10/10 (100%) | Prueba propia del autor |
| State-Ledger 8K / 16K | 90,0% / 95,0% | Prueba propia del autor |
| Anti-Slop | 0,000 / 1k | Prueba propia del autor |
| Prompt-Craft | 12/12 (100,0%) | Prueba propia del autor |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 18-20 GB para los pesos (el repositorio ocupa 19,4 GB), más overhead de contexto y activaciones; se recomienda GPU con 24 GB o más (RTX 3090/4090, A10, L4, A100, H100).
- Cuantización GGUF Q4_K_M: aproximadamente 5-6 GB de VRAM, apta para GPU de consumo como RTX 3060 12 GB, RTX 4070 o superiores; también ejecutable en CPU con llama.cpp.
- Cuantizaciones MLX 4-bit y 6-bit: pensadas para Apple Silicon (M1/M2/M3/M4), con requisitos de memoria unificada en torno a 6-12 GB según cuantización.
- Despliegue: transformers (repo principal), llama.cpp, LM Studio, Ollama (variante GGUF Q4_K_M), MLX para Apple Silicon; el autor indica compatibilidad con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored | 9B | No especificado (pruebas a 16K) | Prompt director multimodal sin rechazos | Apache-2.0 | Hugging Face (BF16, GGUF, MLX) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Modelo multimodal generalista | Apache-2.0 (según el ajuste) | Hugging Face |
| Otros ajustes "uncensored" de 7-9B (p. ej. variantes abliterated de Qwen/Llama) | 7-9B | Variable | Eliminación de rechazos generalista | Variable | Hugging Face |

No se dispone de datos verificados de terceros para establecer una comparativa de rendimiento sólida frente a alternativas; la comparación con el modelo base se limita al dato de EQ-Bench v2.4 (+1,77 puntos) reportado por el autor.

## Limitaciones y advertencias

- Todas las métricas son autoinformadas por el autor y no han sido verificadas de forma independiente; deben tomarse con cautela.
- El modelo está diseñado para minimizar rechazos, lo que implica un riesgo elevado de generar contenido dañino, ilegal o inseguro si se usa sin filtros adicionales; el autor declara no fomentar usos ilegales o poco éticos, pero la responsabilidad recae en el despliegue.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas de razonamiento complejo o contexto largo más allá de los 16K probados.
- Idiomas soportados limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir políticas de plataformas o normativas según el caso de uso; se recomienda evaluación legal y de seguridad antes de producción.
- El contexto máximo real no está especificado; las pruebas de State-Ledger solo cubren hasta 16K.
- El ajuste se centra en prompt engineering visual; su rendimiento en otras tareas puede degradarse respecto al modelo base.
- No hay información sobre sesgos específicos más allá de los heredados del modelo base Qwen3.5-9B.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench

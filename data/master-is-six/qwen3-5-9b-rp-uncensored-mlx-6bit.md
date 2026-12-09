# master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit

## Resumen

Qwen3.5-9B-RP-Uncensored-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen3.5-9B-RP-Uncensored, un ajuste fino orientado a roleplay y escritura creativa derivado de la familia Qwen3.5. Lo publica el usuario master-is-six, que mantiene una línea completa de builds (BF16, GGUF, MLX 4-bit, MLX 6-bit, NVFP4, FP8) del mismo modelo base. El objetivo principal es ofrecer una variante "abliterated" y "uncensored" que reduzca los rechazos en generación creativa, manteniendo a la vez una distorsión baja respecto al modelo original.

La relevancia de esta ficha concreta es que se trata de la variante optimizada para Apple Silicon con memoria unificada, usando cuantización afín de 6 bits con `group_size=64`. El autor reporta un tamaño de pesos de 7,63 GiB y recomienda equipos con 16 GB o más de RAM unificada. El modelo tiene 9.409.813.744 parámetros (aproximadamente 9,4 mil millones), lo que lo sitúa en la gama compacta de la familia Qwen3.5.

La model card declara métricas agregadas del modelo padre (93,66 en un compuesto de 20 turnos de roleplay, 83,53 % de media en 4 benchmarks y 0 % de rechazos), pero no se aportan detalles por benchmark en esta página; los datos completos, según el autor, están en el repositorio BF16 padre. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla el uso de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), pesos en MLX afín de 6 bits, `group_size=64` |
| Parámetros totales | 9.409.813.744 (≈9,4 B) |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 6-bit afín (`group_size=64`); el autor ofrece además MLX 4-bit, GGUF (imatrix), NVFP4-Basalt, FP8 y BF16 en repositorios hermanos |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`; tamaño de repo 8,2 GB, pesos 7,63 GiB |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo: parte del checkpoint BF16 `master-is-six/Qwen3.5-9B-RP-Uncensored` y aplica cuantización afín de 6 bits con `group_size=64` para MLX. La arquitectura subyacente es la de Qwen3.5, un transformer decoder-only de aproximadamente 9,4 mil millones de parámetros; la model card no desglosa número de capas, dimensión oculta, cabezas de atención ni tipo de atención (lineal o completa), por lo que esos detalles quedan como "no disponible".

El ajuste del modelo padre se describe como "Optimized Low-Distortion Abliteration + Full Multi-Stage Post-Training". Es decir, se aplicó una técnica de abliteración (eliminación de direcciones de rechazo en el espacio de activaciones) buscando baja distorsión, seguida de un post-entrenamiento multi-etapa. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se usaron RLHF, DPO u otras técnicas de alineamiento. El autor indica que la build MLX 6-bit "preserva los pesos y el comportamiento del modelo padre" y que se verificó con una prueba de carga y decodificación en `mlx` antes de la subida.

## Capacidades

- Generación de texto conversacional y multi-turno, orientada a roleplay y narrativa.
- Escritura creativa: ficción, diálogo de personajes, continuación de historias.
- Modo "uncensored"/abliterated: el autor reporta 0 % de rechazos en su evaluación del modelo padre.
- Capacidad multimodal declarada por el pipeline `image-text-to-text` (entrada imagen + texto), aunque la model card no detalla su alcance.
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- Compatibilidad con LM Studio (backend MLX), `mlx-lm`, `mlx-vlm`, Open WebUI, SillyTavern y servidores locales compatibles con la API de OpenAI.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Roleplay interactivo en local: con SillyTavern o un servidor OpenAI-compatible levantado con `mlx_lm.server`, el modelo gestiona conversaciones de personaje multi-turno en un Mac con 16 GB de RAM unificada, sin depender de la nube.
- Escritura creativa asistida: generación de borradores de ficción, diálogos y descripciones donde el ajuste "uncensored" reduce los rechazos en temáticas adultas o controvertidas.
- Prototipado de narrativa ramificada: el modelo puede continuar escenas y mantener coherencia de personaje en sesiones largas, útil para diseñadores de videojuegos narrativos que trabajan en Apple Silicon.
- Asistente personal privado en Mac: al ejecutarse íntegramente en local con MLX, permite conversaciones sensibles sin enviar datos a terceros.
- Evaluación de técnicas de abliteración: investigadores pueden comparar esta build de 6 bits con la BF16 y la de 4 bits del mismo autor para medir el impacto de la cuantización en la calidad del roleplay.
- Integración en pipelines de escritura automatizada: mediante la API compatible de OpenAI, se puede conectar a herramientas de generación de contenido por lotes para guiones, relatos cortos o material de marketing creativo.
- Experimentación multimodal ligera: dado el pipeline `image-text-to-text`, puede probarse la descripción de imágenes en flujos creativos, aunque el autor no documenta el rendimiento en visión.

## Benchmarks y rendimiento

La model card solo aporta métricas agregadas del modelo padre, sin desglose por benchmark ni comparación con otros modelos. No se publican resultados por tarea en esta página.

| Métrica | Valor (modelo padre) |
|---|---|
| Compuesto roleplay 20 turnos | 93,66 |
| Media de 4 benchmarks | 83,53 % |
| Tasa de rechazos | 0 % |

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite al repositorio BF16 padre para los JSONL y tarjetas de evaluación completas.

## Requisitos de hardware

- VRAM/RAM: pesos de 7,63 GiB; el autor recomienda 16 GB o más de RAM unificada en Mac.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4) mediante MLX; no está pensado para NVIDIA/AMD (el autor ofrece builds GGUF, NVFP4 y FP8 para esas plataformas).
- ¿Cabe en GPU de consumo? Sí, en Macs con memoria unificada de 16 GB o superior; para 8 GB el autor recomienda la build MLX 4-bit.
- Despliegue: LM Studio (backend MLX), `mlx-lm`, `mlx-vlm`, Open WebUI, SillyTavern, Claude Code/OpenCode/Cline vía servidor local compatible con OpenAI (`python -m mlx_lm.server --model ... --port 8080`).
- Latencia y throughput: no disponibles; el autor solo indica que se verificó una prueba de carga y decodificación en `mlx`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-MLX-6bit (este) | ≈9,4 B | no disponible | MLX 6-bit afín | Apache-2.0 | Apple Silicon |
| Qwen3.5-9B-RP-Uncensored-MLX-4bit (mismo autor) | ≈9,4 B | no disponible | MLX 4-bit | Apache-2.0 | Apple Silicon (8-16 GB) |
| Qwen3.5-9B-RP-Uncensored-GGUF (mismo autor) | ≈9,4 B | no disponible | GGUF imatrix | Apache-2.0 | Windows/Linux, llama.cpp, LM Studio, Ollama |
| Qwen3.5-9B-RP-Uncensored (BF16, mismo autor) | ≈9,4 B | no disponible | BF16 | Apache-2.0 | Referencia / fine-tuning |

No se dispone de datos para comparar con modelos de otros autores (por ejemplo, otras familias de 9B para roleplay) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": puede generar contenido ofensivo, explícito o inapropiado; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se documentan evaluaciones de factualidad.
- Idiomas limitados a inglés y chino; el castellano no está declarado como soportado.
- No se documenta la longitud de contexto, lo que dificulta planificar conversaciones muy largas.
- La cuantización a 6 bits introduce cierta pérdida respecto a BF16, aunque el autor la describe como "near-lossless"; no se aportan métricas de degradación.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo "uncensored" puede implicar riesgos reputacionales y legales según el contexto de despliegue.
- Dependencia exclusiva de Apple Silicon y del ecosistema MLX; no funciona en GPUs NVIDIA/AMD sin cambiar de build.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que reduce la validación comunitaria.
- El pipeline declarado `image-text-to-text` no está detallado en la model card; conviene verificar el soporte real de visión antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Build MLX 4-bit: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit
- Build GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Banner del modelo: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored/resolve/main/hero_banner_rp.jpg
- Manifiesto del modelo (MODEL_MANIFEST.json): https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit/blob/main/MODEL_MANIFEST.json
- Ficha llms.txt: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit/blob/main/llms.txt

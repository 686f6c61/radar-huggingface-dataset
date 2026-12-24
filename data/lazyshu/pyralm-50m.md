# Lazyshu/PyraLM-50M

## Resumen

PyraLM-50M es un modelo de lenguaje causal en inglés de 49.814.726 parámetros (por debajo de 50M) desarrollado por Lazyshu y entrenado desde cero con la arquitectura propietaria PyraLMNext. Se trata de un transformer decoder-only de 20 capas con FFN SwiGLU de anchura decreciente (piramidal), atención GQA con 8 cabezas de consulta y 2 de clave/valor, y un tokenizador BPE propio de 16.384 tokens. Su ventana de contexto es de 1.024 tokens.

El modelo está orientado al segmento de small language models (SLM) y se publica bajo licencia MIT con pesos en safetensors y código personalizado (`custom_code`) para `transformers`. Según la model card, ocupa el primer puesto en la categoría de menos de 50M parámetros en los rankings Open SLM (puntuación II de 22,86) y BETU (35,64), con una ventaja declarada de +1,89 y +10,40 respectivamente sobre el segundo clasificado.

Su relevancia radica en que demuestra que arquitecturas con diseños no estándar (FFN piramidal, mezcla de residuos por bloques, convoluciones locales causales) pueden superar a transformers convencionales de tamaño similar en tareas de razonamiento básico y aritmética, con un coste de inferencia muy bajo y posibilidad de ejecución en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 20 capas con FFN SwiGLU piramidal (`PyraLMNextForCausalLM`), atención GQA, RoPE y convoluciones locales causales |
| Parametros totales | 49.814.726 (embeddings de entrada/salida compartidos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (solo se documenta evaluación en FP32 local) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (con código personalizado `custom_code` para `transformers`) |

## Arquitectura y entrenamiento

PyraLM-50M emplea una arquitectura denominada PyraLMNext, un transformer decoder-only con `d_model = 512` y 20 capas. El bloque FFN SwiGLU tiene anchuras decrecientes por capas: `[1376×5, 992×5, 752×3, 736×2, 544×5]`, de modo que las capas iniciales son más anchas y las finales más estrechas, manteniendo una sola evaluación por capa en cada pasada forward. La atención usa GQA con 8 cabezas de consulta y 2 de clave/valor (`head_dim = 64`), RoPE con `theta = 10000`, QK-Norm por cabeza, una compuerta de salida por cabeza y una ventana local de 16 tokens en la capa 0.

Como innovaciones adicionales, el modelo incorpora mezcla de residuos a nivel de bloque (`block_attnres_size = 4`), reutilización de la representación de valores de la capa 0 (Layer-0 Value Residual) y mezcla local mediante convoluciones depthwise causales con máscara de documento (Canon A/C, `kernel = 4`). El tokenizador es un BPE a nivel de byte con vocabulario de 16.384 tokens (`pad = 0`, `eos = 1`, sin `bos_token`). El checkpoint publicado es un único checkpoint de entrenamiento sin promediar, con inferencia densa de una sola pasada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card no documenta detalles del corpus ni del proceso de entrenamiento más allá de indicar que se entrenó "from scratch".

## Capacidades

- Generación de texto en inglés con modelo causal autoregresivo.
- Razonamiento básico y respuesta a preguntas de sentido común (evaluado en HellaSwag, PIQA, ARC-Easy y ARC-Challenge).
- Aritmética elemental (evaluado en ArithMark-3.0 con 61,80 de `acc_norm`).
- Inferencia densa de una sola pasada, sin modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Prototipado educativo de arquitecturas transformer: el código personalizado (`PyraLMNextForCausalLM`) y el diseño piramidal permiten estudiar variantes de FFN y mezcla de residuos en un modelo pequeño y entrenable desde cero en hardware modesto.
- Generación de texto en dispositivos con recursos limitados: con menos de 50M de parámetros y pesos en safetensors de ~0,2 GB, el modelo puede ejecutarse en CPU o en GPU de gama baja para tareas de autocompletado o generación de texto corto en inglés.
- Investigación en el segmento de small language models: sirve como referencia para comparar técnicas de eficiencia (GQA, ventana local, FFN piramidal) frente a transformers convencionales de tamaño similar.
- Evaluación de benchmarks de razonamiento elemental: su rendimiento en ArithMark-3.0 y ARC-Easy lo hace útil como línea base en estudios sobre capacidades aritméticas y de sentido común en modelos por debajo de 50M.
- Filtrado o clasificación ligera de texto en inglés: su contexto de 1.024 tokens permite procesar fragmentos cortos para tareas de puntuación o generación condicionada en pipelines de bajo coste.
- Educación e investigación académica: al ser MIT y estar entrenado desde cero, es adecuado para experimentos reproducibles de tokenización BPE personalizada y arquitecturas no estándar.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluación local en FP32, 0-shot, no verificados):

| Benchmark | Métrica | PyraLM-50M |
|---|---|---|
| HellaSwag (validation) | acc_norm | 36,47 |
| ARC-Easy (test) | acc_norm | 58,92 |
| ARC-Challenge (test) | acc_norm | 32,34 |
| PIQA (validation) | acc_norm | 65,45 |
| ArithMark-3.0 (test) | acc_norm | 61,80 |

Según la model card, el modelo obtiene 22,86 en el agregado II de Open SLM (primer puesto entre 186 modelos de menos de 50M) y 35,64 en BETU Overall (primer puesto en su categoría). También se declara ArithMark-4 con 37,02 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~200 MB para los pesos (49,8M parámetros × 4 bytes), más overhead de activaciones y KV cache para 1.024 tokens.
- VRAM estimada en FP16/BF16: ~100 MB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere el código personalizado `custom_code`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa con pares de la categoría 25M–50M según los datos de la model card (puntuaciones de leaderboard):

| Modelo | Parámetros | Contexto | Open SLM II | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| PyraLM-50M | 49,81M | 1.024 | 22,86 | 36,47 | 58,92 | 32,34 | 65,45 | MIT |
| Kyro-3-50M | 50,00M | No disponible | 20,97 | 36,81 | 50,46 | 27,90 | 66,32 | No disponible |
| Kyro-2.5-50M | 49,99M | No disponible | 19,58 | 36,89 | 48,53 | 25,94 | 65,83 | No disponible |
| Kyro-2.1-50M | 49,99M | No disponible | 18,43 | 35,35 | 47,10 | 25,26 | 66,00 | No disponible |
| Boris-2-50M | 48,95M | No disponible | 17,86 | 34,77 | 48,32 | No disponible | No disponible | No disponible |

PyraLM-50M lidera el agregado Open SLM II en su categoría, con ventajas claras en ARC-Easy y ARC-Challenge, aunque Kyro-3-50M obtiene valores ligeramente superiores en HellaSwag y PIQA. Dentro de la propia familia PyraLM, el modelo de 50M supera a PyraLM-10M-v2 (II 12,03), PyraLM-10M (9,59) y PyraLM-3M (7,54).

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Ventana de contexto muy reducida (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo elevado de alucinación y de generar texto incoherente en tareas complejas, propio de un modelo de ~50M de parámetros.
- Los benchmarks declarados son evaluaciones locales en FP32 marcadas como no verificadas (`verified: false`); conviene tratarlos con cautela.
- Requiere `trust_remote_code=True` para cargar el modelo, ya que usa una arquitectura personalizada (`custom_code`); esto implica ejecutar código del autor.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el modelo no está diseñado para aplicaciones de producción críticas.
- El checkpoint es un único checkpoint de entrenamiento sin promediar, no una versión final ajustada o alineada.

## Enlaces

- Hugging Face: https://huggingface.co/Lazyshu/PyraLM-50M
- Repositorio alternativo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-50M
- Colección de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm
- Modelo relacionado PyraLM-50M (EmotionMachine): https://huggingface.co/EmotionMachine/PyraLM-50M
- Peer Kyro-3-50M: https://huggingface.co/Astrosully/Kyro-3-50M
- Peer Boris-2-50M: https://huggingface.co/opencerebral/Boris-2-50M

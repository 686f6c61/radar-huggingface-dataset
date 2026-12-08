# Lazyshu/PyraLM-100M

## Resumen

PyraLM-100M es un modelo de lenguaje causal (decoder-only) de 99.546.839 parámetros entrenado desde cero por el autor independiente Lazyshu. Forma parte de la familia PyraLM de modelos pequeños (SLM), que abarca desde 3M hasta 100M de parámetros, y está orientado a continuación de texto e investigación sobre modelos de escala reducida. Emplea una arquitectura propia denominada PyraLMNext, con 18 capas, un vocabulario de 16.384 tokens y una ventana de contexto nativa de 2.048 tokens.

El modelo se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones significativas, y se publica únicamente en inglés. Su relevancia radica en ser un punto de referencia reproducible dentro del segmento de modelos por debajo de 100M de parámetros, con resultados declarados en tareas de razonamiento de sentido común (HellaSwag, ARC, PIQA) y aritmética (ArithMark-3.0), además de comparativas frente a otros modelos del mismo rango en la Open SLM Leaderboard.

La arquitectura incorpora varias innovaciones técnicas poco habituales en este tamaño, como GQA con QK-Norm, atención residual por bloques, Value Residual en la capa 0 y un mecanismo denominado TokenSmear. El checkpoint incluye post-entrenamiento con objetivo mixto y se publica como una única trayectoria de entrenamiento, sin fusión de pesos, EMA ni SWA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PyraLMNext, transformer decoder-only de 18 capas, inferencia de una sola pasada |
| Parametros totales | 99.546.839 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, código custom) |

Otros datos técnicos declarados: hidden size de 640; GQA con 10 cabezas de consulta, 2 cabezas KV y head_dim 64; SwiGLU FFN de anchura 2.080 en las 5 primeras capas y 2.048 en las 13 restantes; RoPE parcial (fracción 0,5, theta 10.000); tokenizador BPE byte-level propio con vocabulario de 16.384 (PAD=0, EOS=1, sin BOS ni inserción automática de BOS/EOS); SHA-256 de los pesos `76770738ad9aa8318a4b54aa2db2a82c11ef86a2fa2318228c0f203db58736a2`.

## Arquitectura y entrenamiento

PyraLM-100M es un transformer causal estándar en su flujo general (una sola pasada por capa, sin capas recurrentes ni MCTS en inferencia), pero con un conjunto de modificaciones internas agrupadas bajo el nombre PyraLMNext. Destacan: normalización Peri-LN, atención residual por bloques de 3 capas (Block AttnRes), Value Residual en la capa 0, un mecanismo de mezcla local denominado TokenSmear, ventana local de 16 tokens en la capa 0, y atención causal con máscara de documento Canon A/C (k=4). La atención usa GQA con QK-Norm y una compuerta de salida por cabeza. El modelo emplea RoPE parcial sobre la mitad de las dimensiones.

El entrenamiento parte de cero y el checkpoint publicado corresponde a una única trayectoria de entrenamiento, sin promediado de pesos ni técnicas de estabilización posteriores como EMA o SWA. El autor indica que el modelo recibió post-entrenamiento con objetivo mixto, pero no se detalla en la información disponible el número de tokens de preentrenamiento, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineación. Tampoco se especifican las características exactas del objetivo mixto ni los datos usados en esa fase.

## Capacidades

- Generación de texto y continuación de texto en inglés, con decodificación autorregresiva de una sola pasada.
- Razonamiento de sentido común básico, evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Aritmética elemental, evaluada en ArithMark-3.0 con un 69,1% de precisión declarada.
- Manejo de contexto de hasta 2.048 tokens, adecuado para documentos cortos o conversaciones breves.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés; no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Al ser un modelo de 100M con contexto corto, no se le atribuyen capacidades de instrucción conversacional avanzada ni de seguimiento de instrucciones complejas.

## Casos de uso

- Investigación sobre modelos pequeños: sirve como referencia reproducible para estudiar arquitecturas alternativas (Peri-LN, AttnRes, TokenSmear) en el rango de 100M de parámetros, con pesos y SHA-256 publicados.
- Generación de texto asistida y autocompletado: el modelo puede continuar fragmentos de texto en inglés con coherencia local gracias a su ventana de 2.048 tokens, útil en editores o herramientas de escritura que requieran un modelo ligero.
- Clasificación y puntuación de texto mediante perplejidad: al ser un LM causal, puede usarse para puntuar candidatos o detectar anomalías textuales en pipelines de datos en inglés.
- Experimentos educativos y docencia: su tamaño reducido (0,4 GB de repo) permite ejecutarlo en entornos con recursos limitados y estudiar el efecto de cada componente arquitectónico.
- Prototipado rápido de aplicaciones de NLP: al caber en CPU y GPUs de gama baja, permite validar ideas de producto antes de migrar a modelos mayores.
- Evaluación comparativa de SLMs: integrable en pipelines de evaluación tipo Open SLM Leaderboard para contrastar con KLM, Sekai, void.1 y otros modelos del mismo rango.
- Filtrado y moderación de contenido en inglés: como modelo de lenguaje pequeño, puede emplearse para tareas auxiliares de scoring en sistemas donde el coste por token es crítico.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluación FP32, 0-shot, no verificados de forma independiente según el model-index; el autor afirma que fueron reejecutados de forma independiente):

| Benchmark | Metrica | PyraLM-100M |
|---|---|---|
| HellaSwag (validation) | acc_norm | 42,621 |
| ARC-Easy (test) | acc_norm | 65,3199 |
| ARC-Challenge (test) | acc_norm | 37,4573 |
| PIQA (validation) | acc_norm | 69,4233 |
| ArithMark-3.0 (test) | acc_norm | 69,1 |

Comparativa de la Open SLM Leaderboard incluida en la model card (pares con 50M ≤ parámetros < 100M):

| Modelo | Parametros | HS | ARC-E | ARC-C | PIQA | AM3 |
|---|---:|---:|---:|---:|---:|---:|
| PyraLM-100M | 99,55M | 42,62 | 65,32 | 37,46 | 69,42 | 69,10 |
| KLM-1.6 | 98,98M | 45,28 | 61,07 | 33,53 | 70,18 | 55,90 |
| KLM-1.5 | 98,98M | 43,74 | 59,68 | 32,68 | 68,55 | 48,20 |
| Sekai-1 | 95,58M | 40,48 | 58,33 | 28,50 | 68,44 | 41,00 |
| void.1 | 90,15M | 39,46 | 49,32 | 29,35 | 67,19 | 43,70 |
| 100M-exp | 98,16M | 37,78 | 49,83 | 27,22 | 66,97 | 40,00 |
| tinctura-v1 | 96,20M | 37,96 | 47,98 | 25,77 | 65,61 | 38,40 |
| Rose-1.5-Medium | 98,28M | 38,09 | 47,22 | 27,13 | 64,80 | 40,70 |

El autor indica que no ha obtenido el resultado oficial oculto de AM4, por lo que la puntuación completa II de la leaderboard queda en blanco. El resultado agregado BETU Overall declarado para PyraLM-100M es 45,87.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB para los pesos, más overhead de activaciones y caché KV; en la práctica cabe en cualquier GPU con 1-2 GB libres.
- En FP16/BF16: alrededor de 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso iGPU o CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPUs consumer e incluso en dispositivos de gama baja y en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura custom); no se declara soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HS | ARC-E | ARC-C | PIQA | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|---|
| PyraLM-100M | 99,55M | 2.048 | 42,62 | 65,32 | 37,46 | 69,42 | MIT | Hugging Face, ModelScope |
| KLM-1.6 | 98,98M | no disponible | 45,28 | 61,07 | 33,53 | 70,18 | no disponible | Hugging Face |
| Sekai-1 | 95,58M | no disponible | 40,48 | 58,33 | 28,50 | 68,44 | no disponible | Hugging Face |
| void.1 | 90,15M | no disponible | 39,46 | 49,32 | 29,35 | 67,19 | no disponible | Hugging Face |

PyraLM-100M destaca en ARC-Easy y ARC-Challenge frente a sus pares, mientras que KLM-1.6 le supera ligeramente en HellaSwag y PIQA. La licencia MIT y la publicación en ModelScope son ventajas de disponibilidad frente a los competidores, cuyas licencias no se detallan en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas, propio de un modelo de 100M de parámetros.
- No se declara alineación mediante RLHF o DPO; el seguimiento de instrucciones complejas no está garantizado.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con datos no especificados, puede reflejar sesgos del corpus.
- Requiere `trust_remote_code=True` por su arquitectura custom, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en producción.
- El tokenizador no inserta BOS/EOS automáticamente, lo que puede afectar a la calidad si no se gestiona manualmente.
- Los resultados de benchmarks son declarados por el autor y no verificados de forma independiente según el model-index; deben tratarse con cautela.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación por la comunidad es nula.
- Licencia MIT: permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Lazyshu/PyraLM-100M
- ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-100M
- Colección de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- PyraLM-50M: https://huggingface.co/Lazyshu/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/Lazyshu/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/Lazyshu/PyraLM-10M
- PyraLM-3M: https://huggingface.co/Lazyshu/PyraLM-3M
- KLM-1.6 (comparativa): https://huggingface.co/MinimaLabs/KLM-1.6
- KLM-1.5 (comparativa): https://huggingface.co/MinimaLabs/KLM-1.5
- Sekai-1 (comparativa): https://huggingface.co/8BitStudio/Sekai-1
- void.1 (comparativa): https://huggingface.co/dotlabs/void.1

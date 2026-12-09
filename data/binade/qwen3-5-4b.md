# Binade/Qwen3.5-4B

## Resumen

Binade/Qwen3.5-4B es un checkpoint del modelo Qwen3.5-4B de Alibaba Qwen empaquetado con Binade, una técnica de compresión sin pérdida desarrollada por Guy Shafir que reduce el peso en disco de 9,32 GB a 6,27 GB manteniendo cada peso bit a bit idéntico al original en BF16. No se trata de un modelo nuevo entrenado desde cero, sino de una representación alternativa del mismo conjunto de pesos que produce salidas exactamente iguales al modelo base, no aproximadas. La relevancia radica en que demuestra que es posible reducir el almacenamiento de un LLM sin sacrificar exactitud, algo que las cuantizaciones convencionales (8-bit, 4-bit) no consiguen.

El modelo base Qwen3.5-4B es un transformer denso de aproximadamente 5.080 millones de parámetros según los tensores safetensors del repositorio, orientado a generación de texto y conversación. El pack de Binade conserva todos los tensores del checkpoint original, incluidos los de visión y predicción multi-token, aunque el runtime actual solo sirve texto a través de mlx-lm.

La ficha se centra en lo que la información disponible permite afirmar con rigor: las características del empaquetado, la equivalencia bit a bit verificada y los requisitos de ejecución. Cualquier dato sobre entrenamiento, benchmarks o capacidades del modelo base que no aparezca en la información proporcionada se marca como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-4B); empaquetado con Binade formato 2 |
| Parámetros totales | 5.084.799.654 (5,08 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Sin cuantización: pesos BF16 completos empaquetados a 10,743 bits por peso en los tensores empaquetados; se restaura BF16 exacto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Tensores empaquetados como uint8 (formato Binade); reconstruibles a safetensors BF16 con `binade unpack` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer denso de 5,08 mil millones de parámetros. La información proporcionada no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención), ni los datos de entrenamiento, número de tokens, composición del dataset o si hubo RLHF/DPO. Todo ello se considera no disponible en esta ficha.

La innovación técnica de este repositorio no está en el entrenamiento sino en el empaquetado. Binade codifica el exponente de cada peso por su rango de frecuencia y conserva signo y mantisa tal cual, logrando 10,743 bits por peso frente a los 16 de BF16. Sus kernels decodifican los pesos dentro de los productos matriciales y suman los productos en el mismo orden que los kernels BF16 del framework, de modo que los logits y los tokens generados coinciden con el modelo original. El checkpoint se empaquetó con Binade formato 2 en el commit `c974a8a`; los resultados reportados se midieron sobre el pack del commit `d0315fd`, que contiene los mismos tensores byte a byte y añade cabecera y SHA-256 por archivo.

## Capacidades

- Generación de texto y conversación: el runtime carga el modelo de texto a través de mlx-lm y sirve generación de texto conversacional.
- Equivalencia bit a bit: las salidas son idénticas al modelo BF16 original, no aproximadas; verificado en 16.352 posiciones de WikiText-2 y en 32 generaciones greedy de 128 tokens.
- Pesos de visión y predicción multi-token presentes en el checkpoint: `binade unpack` los restaura, pero el runtime actual no los sirve.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Almacenamiento y distribución de checkpoints: el pack reduce el peso en disco de 9,32 GB a 6,27 GB, lo que abarata el almacenamiento en el Hub y la transferencia de pesos entre máquinas sin renunciar a la exactitud del BF16.
- Inferencia en Apple Silicon con requisitos de fidelidad: gracias a los kernels fusionados en GPUs M3 y M4, se puede servir el modelo en un Mac con salidas idénticas al BF16, útil cuando la reproducibilidad bit a bit es un requisito.
- Validación y auditoría de modelos: `binade unpack --check` verifica el pack contra el SHA-256 que el Hub lista para cada archivo, lo que permite auditar la integridad de un checkpoint antes de desplegarlo.
- Reproducción de experimentos: al restaurar los pesos byte a byte, se puede reconstruir el checkpoint original para comparar resultados con el modelo base sin diferencias de redondeo.
- Desarrollo y pruebas en portátiles: en un Apple M4 Max se midieron 66,0 tok/s en decodificación greedy frente a 52,1 tok/s del BF16, lo que hace viable el desarrollo local con el modelo completo.
- Prototipado de pipelines de texto conversacional: el modelo se carga con mlx-lm y `apply_chat_template`, adecuado para probar flujos de chat multi-turno en local antes de escalar a producción.
- Evaluación comparativa de técnicas de compresión: sirve como referencia exacta frente a cuantizaciones con pérdida; por ejemplo, la cuantización MLX 8-bit solo coincidió en el argmax en el 98,0% de las posiciones, frente al 100% de Binade.

## Benchmarks y rendimiento

Los datos disponibles son de exactitud y velocidad de decodificación, no de calidad en tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la información disponible.

| Métrica | BF16 | Binade | MLX 8-bit (con pérdida) |
|---|---|---|---|
| Tamaño del checkpoint | 9,32 GB | 6,27 GB | No disponible |
| Bits por peso en tensores empaquetados | 16 | 10,743 | No disponible |
| Posiciones de WikiText-2 con logits idénticos (16.352 totales, Apple M4 Max) | Referencia | 16.352 / 16.352 | 0 / 16.352 |
| Acuerdo de argmax | Referencia | 100% | 98,0% |
| Generaciones greedy de 128 tokens idénticas (32 totales) | Referencia | 32 / 32 | No disponible |
| Decodificación greedy, Apple M4 Max | 52,1 tok/s | 66,0 tok/s | No disponible |
| Tensores verificados en roundtrip | — | 738 tensores, 0 valores distintos | — |
| Archivos restaurados con SHA-256 correcto | — | 2 / 2 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint empaquetado ocupa 6,27 GB y el BF16 restaurado 9,32 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos.
- GPU recomendadas: Apple Silicon M3 y M4 ejecutan los kernels de prompt fusionados; en NVIDIA están verificados en RTX PRO 6000, L4 y A100. En otras GPUs los prompts reconstruyen pesos BF16, lo que es exacto pero más lento.
- ¿Cabe en GPU de consumo? El tamaño de 6,27 GB empaquetado sugiere que cabe en GPUs de consumo con 8 GB o más de VRAM, aunque la información no lo confirma explícitamente para modelos concretos.
- Opciones de despliegue: `pip install binade` para Apple Silicon y `pip install "binade[cuda]"` para Linux con CUDA 12; requiere MLX 0.32.2 y mlx-lm 0.31.3, que instala el propio paquete. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66,0 tok/s en decodificación greedy sobre Apple M4 Max con Binade, frente a 52,1 tok/s en BF16. Los resultados en NVIDIA están enlazados en el repositorio pero no se detallan en la información proporcionada.
- Restauración: `binade unpack Binade/Qwen3.5-4B --out Qwen3.5-4B-bf16` recupera los archivos byte a byte (requiere binade 0.1.4 o posterior).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / compresión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Binade/Qwen3.5-4B | 5,08 mil millones | No disponible | Binade sin pérdida (10,743 bits/peso) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 5,08 mil millones | No disponible | BF16 (16 bits/peso) | Apache-2.0 | Hugging Face |
| Cuantización MLX 8-bit del mismo modelo | 5,08 mil millones | No disponible | 8-bit con pérdida | Apache-2.0 | Generable localmente |

La comparativa se limita al mismo modelo base y a su alternativa de cuantización con pérdida, porque la información proporcionada no incluye otros modelos comparables de la misma categoría con datos verificables. No disponible para alternativas externas.

## Limitaciones y advertencias

- La exactitud está ligada a los kernels de MLX; los tests del repositorio la verifican, pero cualquier cambio de versión de MLX o mlx-lm podría afectarla.
- El runtime solo sirve texto: aunque el checkpoint conserva los pesos de visión y predicción multi-token, no se cargan en la inferencia.
- En GPUs NVIDIA no verificadas (fuera de RTX PRO 6000, L4 y A100), los prompts reconstruyen pesos BF16, lo que es exacto pero más lento.
- El Hub etiqueta el repositorio como 8-bit y cuenta los parámetros por bytes porque los tensores empaquetados son uint8; los pesos reales son BF16 completos, lo que puede confundir a herramientas que lean los metadatos.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma del modelo base en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar los términos del mismo.
- El modelo base Qwen3.5-4B y su contexto no están documentados en la información disponible, por lo que no se puede garantizar su idoneidad para tareas que requieran ventanas largas.
- Requiere binade 0.1.4 o posterior para restaurar el checkpoint original con verificación de hash.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Binade/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de Binade en GitHub: https://github.com/GuyShafir/binade
- Paper de Binade: https://github.com/GuyShafir/binade/blob/main/paper/binade.pdf
- Resultados de roundtrip: https://github.com/GuyShafir/binade/blob/main/results/Qwen3.5-4B/roundtrip_v2.md
- Resultados de exactitud a escala: https://github.com/GuyShafir/binade/blob/main/results/Qwen3.5-4B/exactness_scale.md
- Resultados de velocidad de decodificación: https://github.com/GuyShafir/binade/blob/main/results/Qwen3.5-4B/decode_speed.md
- Resultados en NVIDIA: https://github.com/GuyShafir/binade/tree/main/results
- Árbol del modelo base en el commit referenciado: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a

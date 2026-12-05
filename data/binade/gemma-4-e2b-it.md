# Binade/gemma-4-E2B-it

## Resumen

Binade/gemma-4-E2B-it es un checkpoint del modelo Gemma 4 E2B instruct de Google, empaquetado con Binade, una técnica de compresión sin pérdida para pesos de modelos de lenguaje. El repositorio no contiene un modelo nuevo: contiene los mismos pesos BF16 del modelo original, codificados de forma que ocupan 6,84 GB en lugar de 10,25 GB, con restauración bit a bit verificada. La relevancia está en que permite servir el modelo con menos memoria y, según el autor, con mayor velocidad de decodificación en Apple Silicon, sin alterar las salidas respecto al checkpoint BF16.

El modelo subyacente es Gemma 4 E2B, de la familia Gemma 4 de Google, con aproximadamente 5.580 millones de parámetros en los tensores de safetensors y pesos de visión y audio incluidos en el checkpoint. La model card no detalla la arquitectura interna del modelo base, el número de tokens de entrenamiento ni el proceso de alineación; esta ficha se limita a lo que el autor documenta.

La licencia declarada es Apache-2.0, con enlace a los términos de Gemma 4 de Google. El runtime de Binade carga únicamente el modelo de texto a través de mlx-lm, por lo que las capacidades multimodales del checkpoint no están expuestas por esta vía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4 E2B de Google; el empaquetado Binade no cambia la arquitectura) |
| Parametros totales | 5.582.997.945 (según safetensors) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos BF16 empaquetados con compresión sin pérdida Binade (10,684 bits por peso en los tensores empaquetados); el Hub etiqueta el repo como 8-bit porque los bytes empaquetados se almacenan como uint8, no porque haya cuantización |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (términos de Gemma 4 de Google); Binade es Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en formato Binade 2 (uint8), restaurables a BF16 con `binade unpack` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es un empaquetado del checkpoint google/gemma-4-E2B-it. Binade codifica el exponente de cada peso por su rango de frecuencia y conserva signo y mantisa sin modificar. Los kernels decodifican los pesos dentro de las multiplicaciones matriciales y acumulan los productos en el mismo orden que los kernels BF16 del framework, de modo que los logits y los tokens generados coinciden con el modelo original. El paper del método está enlazado en el repositorio de GitHub.

La verificación de exactitud reportada por el autor incluye: 2011 tensores desempaquetados y comparados con el checkpoint original sin ninguna diferencia; 1 de 1 fichero restaurado con el SHA-256 que el Hub lista para el fichero original; 16.352 de 16.352 posiciones de WikiText-2 con logits bit a bit idénticos en Apple M4 Max; y 32 de 32 generaciones greedy de 128 tokens idénticas en tokens y log-probabilidades. Como comparación, la cuantización MLX de 8 bits del mismo modelo da 0 de 16.352 posiciones idénticas y un 96,4 % de coincidencia en argmax.

No se documentan en la información disponible los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación: el checkpoint es la variante instruct del modelo base y se usa con plantilla de chat (`apply_chat_template`).
- Inferencia bit a bit idéntica al modelo BF16 original en texto, según las pruebas del autor.
- El checkpoint conserva los pesos de visión y audio del modelo original y `binade unpack` los restaura, pero el runtime carga solo el modelo de texto mediante mlx-lm.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, modo thinking ni capacidades multilingües específicas.

## Casos de uso

- Servicio de texto en Apple Silicon con memoria limitada: cargar el modelo con `binade.mlx.r4.load` reduce el checkpoint de 10,25 GB a 6,84 GB, lo que facilita encajar el modelo en equipos con memoria unificada ajustada.
- Decodificación interactiva en Mac con M3 o M4: el autor reporta 99,0 tok/s en greedy decoding frente a 84,1 tok/s del BF16 en un M4 Max, útil para asistentes conversacionales de baja latencia.
- Evaluación y reproducción de resultados: al ser las salidas idénticas al BF16, sirve para reproducir experimentos sin depender del checkpoint completo.
- Archivado y distribución de pesos: el empaquetado reduce el tamaño del repositorio y permite recuperar los ficheros originales byte a byte con verificación SHA-256.
- Comparación de métodos de compresión: sirve como referencia de compresión sin pérdida frente a cuantizaciones con pérdida como MLX 8-bit.
- Pipelines de generación de texto en Linux con CUDA 12: instalando `binade[cuda]`, con kernels fusionados verificados en RTX PRO 6000, L4 y A100.

## Benchmarks y rendimiento

| Métrica | BF16 | Binade | MLX 8-bit (con pérdida) |
|---|---|---|---|
| Tamano del checkpoint | 10,25 GB | 6,84 GB | No disponible |
| Decodificacion greedy, Apple M4 Max | 84,1 tok/s | 99,0 tok/s | No disponible |
| Posiciones con logits identicos (16.352 de WikiText-2) | Referencia | 16.352 / 16.352 | 0 / 16.352 (96,4 % argmax) |
| Generaciones greedy de 128 tokens identicas | Referencia | 32 / 32 | No disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint empaquetado ocupa 6,84 GB; el BF16 restaurado, 10,25 GB. La memoria de inferencia añade la caché KV, cuyo tamaño no se documenta.
- Apple Silicon: MLX 0.32.2 y mlx-lm 0.31.3, instalados por `pip install binade`. Los kernels fusionados de prompt se ejecutan en GPUs M3 y M4; en otras GPUs Apple se reconstruyen pesos BF16, exacto pero más lento.
- NVIDIA: `pip install "binade[cuda]"` con CUDA 12 en Linux. Kernels fusionados verificados en RTX PRO 6000, L4 y A100; en otras GPUs los prompts reconstruyen pesos BF16.
- Cabe en GPUs de consumo con al menos 8 GB de memoria para el checkpoint empaquetado, aunque no se detallan requisitos exactos por GPU.
- Opciones de despliegue: runtime propio de Binade sobre mlx-lm; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput reportado: 99,0 tok/s en decodificación greedy sobre Apple M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Binade/gemma-4-E2B-it | 5.582.997.945 | No disponible | Binade (uint8 empaquetado) | Apache-2.0 | Compresion sin perdida, salidas identicas al BF16 |
| google/gemma-4-E2B-it | No disponible en la informacion | No disponible | BF16 safetensors | Apache-2.0 | Modelo base original |
| Gemma 4 E2B con MLX 8-bit | No disponible | No disponible | MLX 8-bit | Apache-2.0 | Cuantizacion con perdida; 96,4 % de acuerdo en argmax |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El runtime sirve solo texto: aunque el checkpoint conserva pesos de visión y audio, mlx-lm no los carga, y la exactitud solo se probó en generación de texto.
- La exactitud está ligada a los kernels de MLX 0.32.2 y mlx-lm 0.31.3; otras versiones pueden romper la equivalencia bit a bit.
- En GPUs NVIDIA no verificadas (fuera de RTX PRO 6000, L4 y A100), los prompts reconstruyen pesos BF16, lo que es exacto pero más lento.
- La etiqueta 8-bit del Hub es engañosa: los pesos son BF16 completos empaquetados como uint8, no una cuantización.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- Uso comercial sujeto a los términos de licencia de Gemma 4 de Google enlazados en la model card, aunque la etiqueta declare Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Binade/gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de Binade: https://github.com/GuyShafir/binade
- Paper de Binade: https://github.com/GuyShafir/binade/blob/main/paper/binade.pdf
- Resultados de exactitud: https://github.com/GuyShafir/binade/blob/main/results/gemma-4-E2B-it/exactness_scale.md
- Resultados de velocidad: https://github.com/GuyShafir/binade/blob/main/results/gemma-4-E2B-it/decode_speed.md
- Verificación de roundtrip: https://github.com/GuyShafir/binade/blob/main/results/gemma-4-E2B-it/roundtrip_v2.md
- Resultados en NVIDIA: https://github.com/GuyShafir/binade/tree/main/results
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

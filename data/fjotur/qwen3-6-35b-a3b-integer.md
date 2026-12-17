# fjotur/Qwen3.6-35B-A3B-integer

## Resumen

Qwen3.6-35B-A3B-integer es una conversión a formato entero del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario fjotur y pensada para ejecutarse con Fjotur, un motor de inferencia distribuida que reparte un único modelo entre varias máquinas propias. El modelo no se obtiene directamente de los pesos originales en safetensors, sino a partir del archivo GGUF cuantizado Q4_K_M de ggml-org, del que se conservan los bloques cuantizados y se convierten a enteros los tensores que permanecen en coma flotante.

La relevancia de esta publicación es que permite ejecutar un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token usando únicamente aritmética entera, lo que garantiza determinismo bit a bit entre dispositivos: según el autor, el mismo prompt produce el mismo texto en todos los dispositivos medidos hasta la fecha. El archivo resultante ocupa 20,5 GiB en un único `.npz` de NumPy y declara una ventana de contexto de 131.072 posiciones.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo original y del GGUF de ggml-org, y está pensado para que el propio Fjotur lo descargue automáticamente, fijado a un commit y a un hash sha256 concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según el nombre del modelo base (no disponible el detalle de capas) |
| Parámetros totales | 35B (según el identificador del modelo base) |
| Parámetros activos | 3B (según el identificador del modelo base) |
| Longitud de contexto | 131.072 posiciones |
| Tipos de cuantización | Conversión entera propia de Fjotur; valores de las sumas grandes en 8 bits, escalados por tramos de 32 columnas (`values.run`); bloques heredados del GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` (archivo `Qwen--Qwen3.6-35B-A3B.npz`, 20,5 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. La model card de esta conversión no describe el entrenamiento del modelo original ni los datos utilizados; esa información no está disponible en la documentación proporcionada.

La conversión se realizó a partir de `Qwen3.6-35B-A3B-Q4_K_M.gguf` del repositorio ggml-org/Qwen3.6-35B-A3B-GGUF (commit `52f9f9b8052f`, sha256 `f4ffe03c9139e6a905a5d346f77d9fabdd179367c3280dfd005d1e75ca5ed8c8`). Los bloques que ese archivo mantiene cuantizados se trasladan bloque a bloque, conservando los números pequeños tal cual y sus escalas como enteros, sin cuantizar una segunda vez. Los tensores que el GGUF mantiene en coma flotante, y el resto del modelo, se convierten a enteros mediante la conversión de referencia de Fjotur (`reference/` en su repositorio). Los valores que entran en las sumas grandes del modelo son de 8 bits, escalados por cada tramo de 32 columnas, ajuste que queda registrado en el propio archivo.

El autor compara el comportamiento del modelo entero frente al original en 8 conversaciones escritas en el formato de chat del modelo: coincidencia en el token más probable en 1.647 de 1.718 posiciones (95,9%) y en 1.280 de 1.332 posiciones de la última respuesta (96,1%), con una divergencia media de 0,0161 nats entre distribuciones. Estas conversaciones tienen menos de 310 tokens, por lo que el comportamiento más allá de esa longitud no queda medido.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.6-35B-A3B.
- Ejecución con aritmética entera exclusiva mediante los motores de Fjotur, con salida determinista entre dispositivos.
- Ventana de contexto de hasta 131.072 posiciones.
- Compatibilidad con el formato de chat propio del modelo base.
- Capacidad de ejecución distribuida: Fjotur reparte un único modelo entre varias máquinas.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia determinista y reproducible: al usar solo aritmética entera, el modelo produce el mismo texto en todos los dispositivos medidos para la misma petición, lo que resulta útil para pruebas de regresión, auditoría y entornos donde la reproducibilidad bit a bit es un requisito.
- Inferencia distribuida en clúster casero: Fjotur agrupa varias máquinas propias para ejecutar un único modelo de 35B, de modo que un equipo con varias GPU de consumo puede servir el modelo sin depender de un servidor con memoria unificada de gran capacidad.
- Procesamiento de documentos largos: la ventana de 131.072 posiciones permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Asistentes conversacionales de código: el modelo base Qwen3.6-35B-A3B está orientado a tareas de generación y razonamiento, por lo que puede emplearse para autocompletado, revisión y explicación de código dentro de un flujo de desarrollo.
- Despliegue en entornos con requisitos de seguridad: el archivo es un `.npz` de NumPy sin contenido ejecutable, lo que simplifica la verificación de integridad mediante el sha256 publicado y facilita su uso en entornos regulados.
- Investigación sobre cuantización entera: la conversión de referencia y las métricas de divergencia publicadas (95,9% de coincidencia en el token más probable) sirven como banco de pruebas para estudiar el impacto de la aritmética entera en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la comparación de fidelidad frente al modelo original en 8 conversaciones: 1.647 de 1.718 posiciones (95,9%) con el mismo token más probable y 1.280 de 1.332 (96,1%) en la última respuesta, con 0,0161 nats de divergencia media entre distribuciones.

## Requisitos de hardware

- Tamaño del archivo de pesos: 20,5 GiB (21.963.854.318 bytes), por lo que la inferencia requiere al menos esa cantidad de memoria entre todos los dispositivos que participan.
- Al ser un modelo MoE con 3B parámetros activos, el coste de cómputo por token es mucho menor que el de un modelo denso de 35B, aunque la memoria necesaria para cargar los pesos sigue siendo de 20,5 GiB.
- GPU recomendadas: no disponible en la información proporcionada. El autor indica que las mediciones de Fjotur están en el README del repositorio, pero no se incluyen en la model card.
- Despliegue: el único runtime documentado es Fjotur, que descarga el archivo automáticamente fijado a un commit y a un sha256. Otros motores (vLLM, llama.cpp, Ollama, TGI) no están mencionados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formato | Licencia |
|---|---|---|---|---|
| fjotur/Qwen3.6-35B-A3B-integer | 35B / 3B | 131.072 | `.npz` entero | Apache 2.0 |
| Qwen/Qwen3.6-35B-A3B | 35B / 3B | no disponible | safetensors (26 shards) | Apache 2.0 |
| ggml-org/Qwen3.6-35B-A3B-GGUF (Q4_K_M) | 35B / 3B | no disponible | GGUF | Apache 2.0 |

La diferencia principal frente a las otras dos versiones es el formato y el determinismo: el modelo original y el GGUF emplean coma flotante en parte de los tensores, mientras que esta conversión usa aritmética entera en todo el modelo, a costa de una divergencia media de 0,0161 nats frente al original.

## Limitaciones y advertencias

- El modelo entero no es equivalente al de coma flotante: para el mismo prompt no siempre elige los mismos tokens. La coincidencia medida es del 95,9% en el token más probable sobre conversaciones de menos de 310 tokens.
- El comportamiento más allá de 310 tokens no está medido, pese a que la tabla de posiciones alcanza 131.072.
- El archivo procede de un GGUF ya cuantizado en Q4_K_M, por lo que arrastra la pérdida de precisión de esa cuantización previa además de la conversión entera.
- No se dispone de información sobre idiomas soportados, sesgos, tasas de alucinación ni benchmarks estándar.
- El único runtime documentado es Fjotur; el uso con otros motores de inferencia no está garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero el archivo `LICENSE` es el de Qwen copiado sin cambios y la única modificación declarada es la conversión descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjotur/Qwen3.6-35B-A3B-integer
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- GGUF de origen: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF/tree/52f9f9b8052fb9c8b69bba4a95eda0f319ac3d2a
- Repositorio de Fjotur: https://github.com/fjotur/fjotur

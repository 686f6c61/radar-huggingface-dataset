# eyupcanakman/esp32-experts-33m

## Resumen

`eyupcanakman/esp32-experts-33m` es un modelo de lenguaje de 33,7 millones de parámetros diseñado para ejecutarse en una placa ESP32-WROOM-32, un microcontrolador con recursos muy limitados. Lo desarrolla Eyüp Can Akman y combina dos ideas: un modelo denso pequeño (cinco bloques estilo llama2.c, anchura 64, 8 cabezas de atención, vocabulario de 512 piezas) con una arquitectura de mezcla de expertos extrema (PEER) cuyos expertos viven fuera del chip.

La particularidad técnica es que solo 189.124 parámetros residen en el ESP32; los otros 33.554.432 se alojan en un servidor local y se organizan en cuatro bancos de 65.536 expertos de una sola neurona oculta cada uno. Por cada token, el chip enruta una vez, solicita 64 expertos por capa de expertos (256 en una petición) y realiza toda la aritmética localmente. Con ello alcanza 29,05 tokens por segundo en int8 sobre WiFi doméstico.

Es relevante porque demuestra que una arquitectura MoE con enrutamiento por claves de producto (product keys) permite superar ampliamente la calidad de un modelo denso del mismo presupuesto de memoria en el chip: 0,8352 de pérdida de validación frente a 1,1157 de un modelo denso de 557K parámetros con la misma receta, y frente a 1,3028 de `stories260K`. El modelo está entrenado con TinyStories, por lo que genera cuentos infantiles cortos en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer estilo llama2.c con mezcla de expertos PEER (product keys) en capas 2 a 5 |
| Parámetros totales | 33.743.552 |
| Parámetros activos | 221.892 por pieza de palabra (189.124 en el chip + expertos recuperados); 64 expertos por capa de expertos |
| Longitud de contexto | 128 piezas de palabra en la evaluación; caché de atención de 80 KB en RAM |
| Tipos de cuantización | int8 (pesos y claves), bf16 (caché de atención) o int8 en caché, fp32; bancos de expertos en 4 bits con escalas fp16 |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch); ficheros propios del firmware (`g1_final.bin`, `g1_final_kv8.bin`, `g1_final_f32.bin`); bancos `bank4_l1..4.bin`. Sin soporte GGUF ni llama.cpp |

## Arquitectura y entrenamiento

El modelo consta de cinco bloques transformer de anchura 64, 8 cabezas de atención y 4 cabezas clave-valor, con vocabulario de 512 piezas (tokenizador SentencePiece de llama2.c). La capa 1 mantiene una feed-forward convencional de 64 unidades ocultas. En las capas 2 a 5 esa feed-forward se sustituye por un banco de 65.536 expertos por capa, cada uno identificado por un par de claves cortas de 2 x 256 (product keys, según Lample et al., 2019). El enrutamiento usa puntuaciones coseno con temperatura aprendida: conserva los 32 mejores de cada mitad y luego toma los 64 mejores de la rejilla de 32 x 32. Como las cuatro capas de expertos enrutan a partir del estado normalizado que entra en el bloque 2, basta una petición por token, aunque cada capa aplica sus expertos sobre su propia entrada. El esquema de expertos de una neurona oculta es la capa PEER de Xu Owen He (2024, "Mixture of A Million Experts").

El entrenamiento se realizó en una Colab T4 durante 100.000 pasos de 512 x 128 tokens, es decir, 6,55 mil millones de tokens de TinyStories, con AdamW a tasa de aprendizaje 1e-3, warmup y decaimiento coseno. La cabeza de salida está atada a los embeddings de tokens, por lo que la carga en PyTorch requiere `strict=False`.

## Capacidades

- Generación de texto en inglés: cuentos infantiles cortos y simples, coherentes dentro de la ventana de 128 piezas.
- Razonamiento y conocimiento general muy limitados: el entrenamiento con TinyStories no cubre matemáticas, código ni conocimiento del mundo.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe nula: solo inglés.
- Ejecución híbrida placa-servidor: el ESP32 enruta y calcula, el servidor sirve los bancos de expertos por WiFi.
- Sin modo de razonamiento, visión ni audio.

## Casos de uso

- Demostración educativa de arquitecturas MoE en microcontroladores: permite ilustrar cómo el enrutamiento por product keys reduce la memoria en chip a 189.124 parámetros manteniendo la calidad de un modelo mucho mayor, con una placa ESP32-WROOM-32 y un servidor doméstico.
- Prototipos de narración infantil en dispositivos empotrados: el modelo genera cuentos simples en inglés a 29 tok/s sobre WiFi doméstico, suficiente para un juguete o altavoz conectado.
- Investigación sobre PEER y enrutamiento de expertos: el repositorio incluye configuración, tokenizador y bancos, lo que permite reproducir ablaciones como la comparación con el modelo denso de 557K (pérdida 0,8352 frente a 1,1157).
- Banco de pruebas de cuantización extrema: los ficheros int8, int8 con caché int8 y fp32 permiten medir el impacto de formatos numéricos en una placa real (29,05 frente a 18,12 tok/s).
- Validación de pipelines placa-servidor: útil como ejemplo de partición de cómputo entre un microcontrolador y un servidor de filas con bancos de 17,8 MB.
- Benchmark de referencia para modelos de juguete: la pérdida de 0,8352 sobre el shard 0 de TinyStories de llama2.c sirve como cota para modelos pequeños con expertos externos.

## Benchmarks y rendimiento

| Métrica | Este modelo | Denso 557K (misma receta) | stories260K |
|---|---|---|---|
| Pérdida de validación (shard 0 de TinyStories, ventana 128) | 0,8352 (float) / 0,845 (formatos de la placa) | 1,1157 | 1,3028 |
| Velocidad int8 en ESP32-WROOM-32 | 29,05 tok/s | no disponible | 28,04 tok/s |
| Velocidad fp32 en ESP32-WROOM-32 | 18,12 tok/s | no disponible | 16,77 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en placa: ESP32-WROOM-32 con 80 KB de caché de atención en RAM y fichero de modelo int8 de 253 KB en flash (offset 0x110000).
- Servidor de expertos: bancos de 17,8 MB en disco, con 65.536 registros de 68 bytes por capa de expertos (filas de 4 bits con escalas fp16). No se especifican requisitos de CPU o GPU del servidor.
- Red: WiFi doméstico; el chip necesita el servidor para cada token y no puede ejecutar el modelo sin los bancos.
- No cabe en GPU de consumo en el sentido habitual: es un modelo para microcontrolador más servidor de filas, no para vLLM, llama.cpp, Ollama o TGI.
- Despliegue: firmware propio del repositorio de GitHub (`firmware/g1_final.bin` y variantes) y servidor de filas con la carpeta `banks/`.
- Latencia y throughput: 29,05 tok/s en int8 y 18,12 tok/s en fp32, medidos de noche en red doméstica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pérdida TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esp32-experts-33m | 33,7M totales, 221.892 activos por token | 128 piezas | 0,8352 | MIT | Hugging Face y GitHub |
| Denso 557K (misma receta) | 557K densos | 128 piezas | 1,1157 | no disponible | incluido en el repositorio del autor |
| stories260K (llama2.c) | 260K densos | 128 piezas | 1,3028 | MIT (llama2.c) | llama2.c de Karpathy |

## Limitaciones y advertencias

- Solo escribe cuentos infantiles cortos y simples en inglés; no sirve para tareas generales, código, matemáticas ni conocimiento del mundo.
- Riesgo alto de alucinación fuera del dominio de TinyStories, por el tamaño y los datos de entrenamiento.
- Ventana de contexto muy corta (128 piezas de palabra); no hay gestión de conversaciones largas.
- Dependencia total del servidor: sin los bancos de expertos el modelo no funciona en la placa.
- Sin soporte de GGUF ni llama.cpp; la integración requiere el firmware y el servidor propios.
- Licencia MIT, permisiva para uso comercial, pero el modelo base TinyStories y las técnicas citadas tienen sus propias atribuciones.
- El código y los experimentos se realizaron con Claude Code y Gemini como revisor, según indica el autor; conviene auditar el firmware antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/eyupcanakman/esp32-experts-33m
- Artículo y demo en navegador: https://lab.eyupcanakman.com/esp32llm/
- Código, firmware y registros: https://github.com/eyupcanakman/ai-ml-lab/tree/main/esp32
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- llama2.c (Karpathy): https://github.com/karpathy/llama2.c
- Product keys (Lample et al., 2019): https://arxiv.org/abs/1907.05242
- PEER / Mixture of A Million Experts (Xu Owen He, 2024): https://arxiv.org/abs/2407.04153

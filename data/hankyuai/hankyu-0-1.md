# HankyuAI/Hankyu-0.1

## Resumen

Hankyu 0.1 es un transformer decoder-only de 149.520 parametros entrenado desde cero por HankyuAI (belugaRtx5080 y Muse) para NodeDOS, un mini sistema operativo que se ejecuta integramente en el navegador. Su objetivo no es competir con modelos de proposito general, sino demostrar que es viable entrenar e incrustar un modelo de lenguaje funcional dentro de un kernel ligero compilado a WebAssembly, con un peso en el entorno de los 150 KB en int8.

El modelo emplea una tokenizacion byte-level (vocabulario de 256, un byte por token) con una arquitectura de 3 capas, dimension de modelo 56 y 4 cabezas de atencion, y una ventana de contexto de 128 bytes. El entrenamiento se realizo con tinygrad sobre CPU, 4.000 pasos y batch de 32, sobre 17,2 millones de tokens byte extraidos de paginas de manual, TinyStories, README de GitHub, matematicas sinteticas, dialogos en ingles, documentacion de NodeDOS y aumento de erratas. La perdida paso de 5,72 a aproximadamente 1,33.

Su relevancia es fundamentalmente educativa y de investigacion: muestra el proceso completo de un modelo generativo integrado en un kernel, con cuantizacion int8 dentro del propio kernel C y un binario WASM de 202 KB con el modelo incluido. Es un experimento de juguete, tal y como el propio autor recalca, y no un modelo apto para tareas en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (3 capas, d_model 56, 4 cabezas) |
| Parametros totales | 149.520 |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | 128 bytes |
| Tipos de cuantizacion | fp32 (592 KB) e int8 dentro del kernel de NodeDOS (~150 KB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors; int8 embebido en kernel C / WASM |

## Arquitectura y entrenamiento

Hankyu 0.1 es un transformer decoder-only de tres bloques con dimension de modelo 56 y 4 cabezas de atencion, lo que da una dimension por cabeza de 14. El tokenizador es byte-level puro: no hay BPE ni SentencePiece, sino 256 tokens que corresponden uno a uno con los bytes de entrada. Isso implica que la longitud de contexto en bytes (128) coincide con la longitud en tokens, lo que simplifica el despliegue en un kernel.

El entrenamiento se ejecuto con tinygrad en CPU durante 4.000 pasos con batch 32, lo que supone alrededor de 16,4 millones de tokens vistos. El dataset tiene 17,2 millones de tokens byte y combina paginas de manual (man pages), TinyStories, README de GitHub, matematicas sinteticas, dialogos en ingles, documentacion del propio NodeDOS y aumento de erratas (typo augmentation). La perdida final se situo en aproximadamente 1,33, frente a unos 5,72 iniciales. No se menciona en la informacion disponible la aplicacion de RLHF, DPO ni tecnicas de ajuste por preferencias.

## Capacidades

- Generacion de texto en ingles a nivel de byte, con estructura de palabras y frases cortas.
- Aprendizaje de formatos de comandos y de estilo pregunta/respuesta, segun la model card.
- Generacion de fragmentos de estilo TinyStories y documentacion.
- Generacion de aritmetica sintetica basica (aunque con resultados incorrectos, como se muestra en los ejemplos).
- Tokenizacion byte-level, lo que le permite representar cualquier byte sin tokens especiales ni tokenizador externo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues demostradas: solo ingles.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Integracion como asistente minimo en shell: el modelo se invoca mediante el comando `ai <prompt>` dentro de la shell de NodeDOS y sirve para autocompletar comandos o generar respuestas cortas en entornos sin conexion.
- Demostracion didactica de extraccion de datos de modelos a kernel: el peso int8 de 150 KB se embebe en el kernel C de NodeDOS y se exporta a WASM (202 KB totales), lo que permite mostrar el ciclo completo entrenar-cuantizar-desplegar.
- Investigacion sobre minimos de escala: permite estudiar el comportamiento de un transformer a 150k parametros, con perdida ~1,33 en un corpus pequeno, como referencia para papers sobre scaling laws en dominios reducidos.
- Generacion de texto estructural y por bloques de bytes: util como banco de pruebas para pipelines byte-level, validacion de tokenizadores y experimentos de cuantizacion int8 en entornos con memoria limitada.
- Experimentos de confusion en produccion controlada: el autor muestra ejemplos en los que el modelo produce aritmetica incorrecta de forma segura y diagnostica, util como caso de estudio de alucinacion en modelos pequenos.
- Prototipos de interfaces conversacionales en navegador: carga del WASM sin backend, con respuesta en tiempo real por el tamano reducido, para demos academicas o charlas tecnicas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los unicos datos cuantitativos publicados son de tamano, contexto y perdida de entrenamiento:

| Metrica | Valor |
|---|---|
| Parametros | 149.520 |
| Pesos fp32 | 592 KB |
| Pesos int8 en kernel NodeDOS | ~150 KB |
| Contexto | 128 bytes |
| Tokens de entrenamiento vistos | ~16,4M |
| Perdida final | ~1,33 |
| Kernel WASM con modelo | 202 KB |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 (~592 KB de pesos y activaciones despreciables para contexto 128 y d_model 56); en la practica cabe en cualquier GPU, CPU o incluso en memoria de un microcontrolador.
- GPU recomendadas: ninguna en particular; el modelo es tan pequeno que no hay ventaja verificable en GPUs de datacenter (A100, H100) ni en consumer (RTX 4090).
- Cabe en cualquier GPU consumer con gran margen, y en CPU, Raspberry Pi y entornos WASM.
- Opciones de despliegue: el autor demuestra la integracion con el kernel C de NodeDOS (via WebAssembly), con pesos int8 embebidos. No hay informacion disponible sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se han publicado medidas; el despliegue en WASM con 202 KB totales sugiere unos tiempos de carga y de generacion muy bajos, aunque no hay cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hankyu 0.1 | 149.520 | 128 bytes | Byte-level (256) | MIT | Hub y NodeDOS (WASM) |
| TinyStories-1M | ~1M | ~1024 tokens | BPE | MIT (segun el repositorio original) | Hub, transformers |
| SmolLM-135M | ~135M | 8192 tokens | BPE | Apache 2.0 | Hub, transformers, llama.cpp |
| Karpathy nanoGPT (demo) | ~10M | 1024 tokens | BPE | MIT | Repositorio GitHub |

Los modelos comparables mas cercanos en espiritu son las variantes de TinyStories y nanoGPT, ambos de entrenamiento educativo; Hankyu 0.1 se distingue por el tokenizador byte-level puro, el contexto de 128 bytes y la integracion en un kernel WASM. SmolLM-135M esta tres ordenes de magnitud por encima en parametros y es de proposito general.

## Limitaciones y advertencias

- Es un modelo de juguete de 150k parametros: no comprende el mundo y alucina libremente, tal y como indica el autor en la model card.
- Los ejemplos publicados muestran errores evidentes (aritmetica incorrecta, texto sin coherencia gramatical), lo que refleja la perdida ~1,33 y la escala reducida.
- Sesgos no evaluados: no hay informacion disponible sobre sesgos; al entrenarse con datos mayoritariamente en ingles tecnicos, se esperan sesgos de dominio.
- Riesgo de alucinacion alto y sistematico: el modelo genera texto plausible pero sin garantia de veracidad.
- Contexto muy limitado (128 bytes): apto solo para respuestas muy cortas; no soporta conversaciones multi-turno largas.
- Unico idioma: ingles.
- Licencia MIT: permite uso comercial, pero el propio modelo no es adecuado para produccion por su calidad.
- Sin benchmarks estandar publicados, por lo que no es posible comparar su rendimiento relativo con modelos de la misma familia.
- No forma parte de un ecosistema de despliegue estandar (no hay GGUF ni integracion documentada con llama.cpp, vLLM u Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HankyuAI/Hankyu-0.1
- NodeDOS: no disponible (no se incluye URL en la informacion proporcionada)
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible

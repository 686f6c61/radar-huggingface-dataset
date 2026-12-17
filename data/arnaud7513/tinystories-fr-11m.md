# Arnaud7513/TinyStories-FR-11M

## Resumen

TinyStories-FR-11M es un modelo de lenguaje en francés de 10,7 millones de parámetros desarrollado por Arnaud7513, diseñado específicamente para generar historias cortas infantiles a partir de un inicio de frase. Emplea la arquitectura decoder-only transformer de llama2.c (6 capas, 288 dimensiones, 6 cabezas de atención, feed-forward de 768 y posiciones rotatorias), con una ventana de contexto de 256 tokens y un vocabulario BPE byte-level francés de 16.384 piezas.

Su principal singularidad es que está pensado para ejecutarse íntegramente en un acelerador Google Coral USB (Edge TPU, aritmética de 8 bits), alcanzando velocidades de cientos de palabras por segundo en hardware de bajo consumo. Se entrenó desde pesos aleatorios en unos 25 minutos sobre una A100 alquilada, primero con 800 millones de tokens de texto web en francés y después con 50 millones de tokens de TinyStories en francés.

El repositorio incluye tres checkpoints: el modelo final, una variante `-layers` optimizada para inferencia por lotes y el modelo base `fr-base-16k` para quien quiera entrenar el suyo. Es relevante como ejemplo reproducible de entrenamiento de un modelo pequeño en datos abiertos y de despliegue en hardware edge especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (llama2.c / TinyStories-15M): 6 capas, 288 dimensiones, 6 cabezas, feed-forward de 768, posiciones rotatorias |
| Parametros totales | 10,7 millones (4,7 M en la tabla de embeddings compartida con el clasificador; 6,0 M en las capas) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Inferencia en aritmetica de 8 bits sobre Edge TPU; pesos almacenados en float32 en el binario llama2.c |
| Idiomas soportados | Frances |
| Licencia | MIT |
| Formato de pesos | Binario llama2.c (7 int32 seguidos de pesos float32); no es un checkpoint de `transformers` |

## Arquitectura y entrenamiento

La arquitectura replica el transformer decoder-only de TinyStories-15M en el formato de llama2.c: seis capas con atención de 6 cabezas, dimensión de modelo 288, capa feed-forward de 768 y embeddings posicionales rotatorios. La tabla de embeddings (4,7 M de parámetros) está compartida con el clasificador de salida, y el vocabulario es un BPE byte-level francés de 16.384 piezas.

El entrenamiento parte de pesos aleatorios y se divide en dos fases: primero 800 millones de tokens de texto web en francés (procedentes de los datasets FineWeb-2 y C4) y después 50 millones de tokens de TinyStories en francés (`btecsec/tinystories-fr`). El proceso completo se completó en aproximadamente 25 minutos sobre una A100 alquilada. La variante `-layers` se obtuvo tras 4 millones de tokens adicionales de ajuste bajo la aritmética de 8 bits del camino por lotes, con un programa por capa. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en francés: continúa un inicio de frase con estilo de cuento infantil ("Il était une fois, dans un petit village…").
- No es un modelo de chat: no responde preguntas ni mantiene diálogo; dada una apertura, escribe una continuación.
- Generación condicionada por prompt con parámetros de muestreo (temperatura, top-k, semilla).
- Ejecución en Edge TPU (Google Coral USB Accelerator) con aritmética de 8 bits, además de emulación en CPU mediante `MOCKCORAL=1`.
- Inferencia por lotes en paralelo (hasta ocho historias simultáneas en la variante `-layers`).
- Tokenizador francés independiente disponible en formato `tokenizers` (JSON) y en formato llama2.c.
- Lista de tokens usados por las historias (`tokens.txt`, 7.955 tokens) para acelerar el clasificador en el camino por lotes.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Generación de cuentos infantiles en francés en dispositivos sin conexión: el modelo cabe en un Edge TPU y produce historias a cientos de palabras por segundo, útil para juguetes educativos, lectores electrónicos o aplicaciones de narración local.
- Prototipado de modelos de lenguaje pequeños: el checkpoint base `fr-base-16k` sirve como punto de partida para entrenar variantes en francés con presupuesto de cómputo muy reducido (minutos en una A100).
- Demostración educativa de entrenamiento e inferencia de LLM: el repositorio documenta el pipeline completo (tokenizador, pesos llama2.c, calibración de rangos de 8 bits) y permite reproducir el flujo de principio a fin.
- Inferencia por lotes en hardware edge: la variante `-layers` con `tokens.txt` alcanza 981 palabras/s con ocho historias en paralelo, adecuada para servicios de generación masiva de textos cortos en un único acelerador.
- Integración mediante API compatible con OpenAI: el ejemplo `llm_server.py` expone un endpoint local en formato OpenAI para conectar el modelo a aplicaciones existentes sin adaptar el cliente.
- Investigación sobre cuantización y calibración en Edge TPU: los ficheros `.calib.txt`, `.res.json` y `.ranges.json` documentan los rangos de aritmética de 8 bits, útiles para estudiar el impacto de la cuantización en modelos diminutos.
- Generación de texto en CPU sin acelerador: con `MOCKCORAL=1` se obtienen unos 40 tokens/s (30 palabras/s), suficiente para pruebas y desarrollo en equipos sin Coral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta mediciones de velocidad en un Coral USB Accelerator a 500 MHz sobre un PC Windows 11 (Ryzen AI, USB 3), con temperatura 0,8 y top-k 40:

| Configuracion | Palabras/s | Tokens/s |
|---|---|---|
| Una historia (`tinystories-fr-11m`) | 312 | 385 |
| Ocho historias en paralelo (`tinystories-fr-11m`) | 625 | 797 |
| Ocho historias en paralelo (`-layers`, sin `tokens.txt`) | 809 | no disponible |
| Ocho historias en paralelo (`-layers`, con `tokens.txt`) | 981 | 1.249 |
| Emulacion en CPU (`MOCKCORAL=1`) | 30 | 40 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el formato llama2.c (pesos de ~43 MB en float32); en Edge TPU los pesos se compilan a 8 bits y caben en el acelerador.
- GPU recomendadas: no se requiere GPU para inferencia; el entrenamiento se realizó en una A100 (25 minutos).
- Cabe en consumer GPU y en CPU: sí; el modelo es de 10,7 M de parámetros y puede ejecutarse en CPU mediante emulación (`MOCKCORAL=1`, ~40 tokens/s).
- Acelerador objetivo: Google Coral USB Accelerator (Edge TPU, 8 bits, 500 MHz).
- Opciones de despliegue: `llm_reborn.py` del repositorio CoralTPU-Reborn (formato llama2.c hacia Edge TPU); servidor API compatible con OpenAI (`examples/llm_server.py`); interfaz web local (`examples/web.py`); uso desde Python con `TinyLM`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 312 palabras/s (385 tokens/s) con una historia; hasta 981 palabras/s (1.249 tokens/s) con ocho historias en paralelo en la variante `-layers` con `tokens.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories-FR-11M | 10,7 M | 256 tokens | Frances | MIT | Hugging Face (formato llama2.c) |
| TinyStories-15M (karpathy/tinyllamas) | 15 M | no disponible en la informacion | Ingles | no disponible en la informacion | Hugging Face (llama2.c) |
| fr-base-16k (mismo autor) | 10,7 M | 256 tokens | Frances | MIT | Incluido en el mismo repositorio |

La comparativa se limita a los modelos citados en la información proporcionada; no se dispone de datos de rendimiento comparativos entre ellos.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo genera continuaciones de cuentos infantiles; no responde preguntas ni mantiene conversaciones.
- Contexto muy corto (256 tokens), lo que limita la coherencia en textos largos.
- Entrenado únicamente en francés; no soporta otros idiomas.
- Riesgo de alucinación y de continuaciones incoherentes fuera del estilo de cuento infantil.
- No es un checkpoint de `transformers`: el widget de inferencia de Hugging Face no puede ejecutarlo; requiere `llm_reborn.py` de CoralTPU-Reborn.
- La aritmética de 8 bits del Edge TPU introduce pérdida de precisión; la variante `-layers` se ajustó específicamente bajo esos rangos.
- Licencia MIT: permite uso comercial, pero el modelo no está diseñado para aplicaciones de producción que requieran fiabilidad factual.
- Sin datos publicados de benchmarks de calidad (perplejidad, MMLU u otros), por lo que no es posible evaluar su rendimiento frente a alternativas sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Arnaud7513/TinyStories-FR-11M
- Repositorio CoralTPU-Reborn: https://github.com/duan78/CoralTPU-Reborn
- llama2.c (karpathy): https://github.com/karpathy/llama2.c
- TinyStories-15M (karpathy/tinyllamas): https://huggingface.co/karpathy/tinyllamas
- Paper TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset tinystories-fr: https://huggingface.co/datasets/btecsec/tinystories-fr
- Dataset C4: https://huggingface.co/datasets/allenai/c4

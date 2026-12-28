# moconnor/dory2.0-4b-p150-regen

## Resumen

`moconnor/dory2.0-4b-p150-regen` es un paquete de despliegue —no un modelo nuevo— que empaqueta el modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (4,12B parámetros, transformer híbrido con capas GDP linear y atención NoPE-GQA, con bucles recurrentes que permiten entre 52 y 124 capas efectivas) para ejecutarlo «bare-metal» sobre una única tarjeta Tenstorrent Blackhole P150. Lo publica el usuario `moconnor` bajo la licencia OpenMDW-1.1 y el paquete se distribuye a través de `tt-model-manager` v6.

El problema que resuelve es la fricción de despliegue: elimina las dependencias de Python, PyTorch, vLLM, TT-Metal y cadena de compilación, y entrega un binario C++20 (`tt-lab`) con firmware RISC-V para los núcleos Tensix, un loader de Linux embebido y el código fuente reconstruible en `extra_code/dory2_regen/`. Expone una API compatible con OpenAI en el puerto 20000.

Su relevancia actual es doble: por un lado demuestra la viabilidad de servir un modelo de razonamiento de contexto muy largo (262.144 tokens) y arquitectura con bucles recurrentes sobre aceleradores no-GPU; por otro, introduce control elástico del número de bucles (`K=1..4`) por petición, lo que permite intercambiar calidad de razonamiento por velocidad sin reiniciar el servidor ni recargar pesos. El repositorio de la versión analizada figura con 0 descargas, 0 «likes» y 0,0 GB de tamaño, lo que sugiere que los pesos se descargan aparte mediante `--with-weights` o desde el repositorio complementario `moconnor/Dory2.0-4B-P150-ttq` (8,96 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GDP-linear + NoPE-GQA con bucles recurrentes (looped transformer) |
| Parametros totales | 4,12B |
| Parametros activos | No aplica (no es MoE); capas efectivas 52..124 según `K=1..4` |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | No disponible (pesos P* preconvertidos por el autor, 8,96 GB; perfil de cuantización no especificado) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en el campo `license` de Hugging Face) |
| Formato de pesos | No disponible (empaquetado propietario para Blackhole P150 vía `tt-model-manager`, sin safetensors ni GGUF declarados) |

## Arquitectura y entrenamiento

El modelo base es un transformer que combina dos mecanismos de atención/secuencia: capas GDP linear y atención con Grouped Query Attention sin codificación posicional (NoPE-GQA). Sobre ese tronco se aplica un esquema de reutilización de bloques con bucles recurrentes: con `K=1` se ejecutan 52 capas efectivas y con `K=4` se alcanzan 124. El servidor permite elegir `num_loops` (1 a 4, por defecto 4) y `kv_cache_mode` (`per_loop`, por defecto, o `last_loop`) en cada llamada.

El paquete de despliegue incorpora decodificación especulativa mediante `loop_draft` (los bucles internos actúan como borrador) y caching de prefijo con reutilización de KV, GDP y convolución mediante índices radix. No se han publicado en la información disponible datos sobre corpus de entrenamiento, número de tokens vistos, composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de razonamiento activado mediante etiquetas think y exposición del contenido en el campo `reasoning_content`.
- Razonamiento matemático y científico extenso (por ejemplo, demostraciones formales con ventanas de hasta 262.144 tokens).
- Programación y resolución de tareas de ingeniería de software (SWE-100*, Terminal-Bench 2.1).
- Tool calling / function calling mediante plantilla XML de estilo `qwen3_coder`.
- Formato de salida estructurado con JSON Schema vía `response_format`.
- Endpoints compatibles con OpenAI: `/v1/chat/completions` (streaming y no streaming), `/v1/completions`, `/v1/responses`, `/v1/models`, más `/health` y `/metrics`.
- Concurrencia de hasta 8 usuarios por instancia y caching de prefijo radix (97,99 % de reutilización en Terminal-Bench 2.1 y 97,19 % en SWE-100*).
- Ajuste por petición de profundidad de cómputo: `K=4` para razonamiento profundo y `K=2` para modo rápido.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos avanzados en producción: con `K=4` el modelo alcanza 96,7 % en AIME25 y 78,8 % en GPQA, y puede atender peticiones de demostración paso a paso aprovechando el modo de razonamiento y la ventana de 262K tokens.
- Agentes de ingeniería de software: con `qwen3_coder` para tool calling y 59 % en SWE-100*, encaja en flujos que necesitan editar repositorios, ejecutar comandos y leer ficheros en bucle.
- Automatización de terminal y DevOps: los resultados de Terminal-Bench 2.1 (27,0 %) indican capacidad para tareas de línea de comandos multi-paso, con caching de prefijo que reduce el coste en sesiones repetitivas.
- Servicio interactivo de baja concurrencia con requisito de baja latencia: en modo `K=2` entrega 109,48 tok/s por usuario a `B=1` con TTFT p50 de 0,982 s, adecuado para asistentes en tiempo real de un solo operador.
- Atención al cliente o análisis documental con contexto muy largo: la ventana de 256K permite cargar manuales, expedientes o logs extensos sin troceado, y el cacheo de prefijo acelera consultas sucesivas sobre el mismo documento.
- Inferencia de bajo consumo en servidores sin GPU: la tarjeta P150 opera con unas medias de 214,9–235,1 W y ofrece 0,380–1,090 tok/s/W según el nivel de concurrencia, lo que permite desplegar en host Linux x86_64 con una única tarjeta y sin stack CUDA.
- Evaluación de arquitecturas con bucles recurrentes: permite medir en un mismo servidor el compromiso calidad/velocidad entre `K=1` y `K=4` sin salir del proceso.

## Benchmarks y rendimiento

Rendimiento de servicio certificado en 1× Blackhole P150 (mediciones en frío, 0 % de caché de prefijo, OSL=1024, T=1.0, top_p=0.95, top_k=0):

| Modo | B | tok/s agregado (estable) | tok/s por usuario (decodificación) | TTFT p50 | Potencia media (máx. 1 s) | tok/s/W | tok/s/$1K |
|---|---:|---:|---:|---:|---:|---:|---:|
| K=4 por defecto (`loop_draft`) | 1 | 81,59 | 92,10 | 1,353 s | 214,9 W (277,5 W) | 0,380 | 58,32 |
| K=4 por defecto (`loop_draft`) | 2 | 135,16 (138,00) | 77,28 | 1,627 s | 221,0 W (276,1 W) | 0,612 | 96,61 |
| K=4 por defecto (`loop_draft`) | 4 | 202,37 (214,39) | 58,93 | 1,691 s | 228,1 W (272,3 W) | 0,887 | 144,66 |
| K=4 por defecto (`loop_draft`) | 8 | 256,15 (277,13) | 38,09 | 1,835 s | 235,1 W (274,7 W) | 1,090 | 183,10 |
| K=2 modo rápido (`loop_draft`) | 1 | 98,74 | 109,48 | 0,982 s | 215,0 W (270,4 W) | 0,459 | 70,58 |
| K=2 modo rápido (`loop_draft`) | 2 | 162,13 (165,16) | 90,98 | 1,224 s | 218,2 W (268,3 W) | 0,743 | 115,89 |
| K=2 modo rápido (`loop_draft`) | 4 | 258,39 (272,64) | 73,85 | 1,224 s | 225,0 W (266,0 W) | 1,148 | 184,69 |
| K=2 modo rápido (AR@B>=5) | 8 | 351,88 (369,79) | 47,85 | 0,850 s | 227,7 W (270,6 W) | 1,546 | 251,52 |

A 1K de contexto y `B=8`, el rendimiento agregado máximo alcanza 438,13 tok/s. El fabricante declara además 92,1 tok/s a `B=1` y 256 tok/s a `B=8` (K=4), y 109,5 tok/s a `B=1` y 352 tok/s a `B=8` (K=2), con `loop_draft` activado.

Calidad declarada por el autor (modelo base con `K=4` por defecto, salvo indicación):

| Benchmark | Resultado |
|---|---|
| AIME25 | 96,7 % (K=4); 90,0 % (K=2) |
| GPQA | 78,8 % (K=4); 75,8 % (K=2) |
| SWE-100* | 59 % |
| Terminal-Bench 2.1 | 27,0 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Acelerador: una tarjeta Tenstorrent Blackhole P150 con 120 núcleos Tensix, 32 GiB de GDDR6 y 512 GB/s de ancho de banda (MSRP de 1.399 USD).
- Host: Linux x86_64 con el dispositivo `/dev/tenstorrent/0` y KMD >= 2.11.0.
- VRAM: 32 GiB integrados en la tarjeta; los pesos preconvertidos ocupan 8,96 GB.
- GPU de consumo: no aplica; el paquete está compilado específicamente para Blackhole P150 y no se distribuye para CUDA ni ROCm.
- Stack de despliegue: `tt-model-manager` v6 (órdenes `tt-model pull`, `serve`, `ps`, `check`, `stop`) o arranque directo con `./run.sh`; no requiere Python, PyTorch, vLLM ni TT-Metal.
- Latencia y rendimiento: TTFT p50 entre 0,850 s y 1,835 s según modo y concurrencia; decodificación de 38,09 a 109,48 tok/s por usuario; throughput agregado de 81,59 a 369,79 tok/s y pico de 438,13 tok/s a 1K.
- Potencia medida con sensor INA228 a 100 Hz: 214,9–235,1 W de media y picos de 1 s entre 266,0 W y 277,5 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (base) | 4,12B | 262.144 | Base de este paquete; pesos BF16 para GPU | No disponible en la información | Hugging Face |
| `moconnor/Dory2.0-4B-P150-ttq` | 4,12B (perfil de cuantización no especificado) | 262.144 | Pesos preconvertidos para Blackhole P150, revisión fijada `c962b46e8c97` | OpenMDW-1.1 (según el paquete) | Hugging Face |
| Alternativas de 4B con ventana comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la misma categoría (mismo tamaño en hardware no-GPU o arquitecturas con bucles recurrentes equivalentes) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas, 0 «likes», 0,0 GB de tamaño y se creó y actualizó con 6 segundos de diferencia el 28 de diciembre de 2026: es un artefacto recién publicado y sin validación comunitaria independiente.
- Todo el rendimiento y la calidad citados provienen de mediciones declaradas por el autor en la model card; no hay verificación externa ni benchmarks de terceros.
- Dependencia de hardware exclusiva: solo Blackhole P150 con KMD >= 2.11.0; no hay soporte documentado para GPU NVIDIA, AMD u otras generaciones de Tenstorrent.
- El requisito de «cero dependencias» implica un binario C++20 con firmware propietario embebido; el código fuente es reconstruible pero su auditoría en producción requiere revisión propia.
- Las capacidades multilingües no están especificadas, por lo que el comportamiento fuera del inglés es desconocido.
- Riesgo de alucinación no cuantificado en la información disponible; los porcentajes de AIME25, GPQA, SWE-100* y Terminal-Bench 2.1 no sustituyen una evaluación en el dominio propio.
- Sesgos del modelo base: no documentados en la información proporcionada.
- Licencia OpenMDW-1.1: es una licencia de modelos abiertos con condiciones propias; debe revisarse el texto en https://openmdw.ai/license/1-1/ antes de uso comercial, especialmente en lo relativo a redistribución del binario y de los pesos convertidos.
- El modo `K=2` reduce notablemente la calidad (90,0 % frente a 96,7 % en AIME25; 75,8 % frente a 78,8 % en GPQA): no debe usarse como equivalente al modo por defecto en tareas sensibles.
- El consumo de picos de 1 s (hasta 277,5 W) supera en un 20–30 % la media declarada; el dimensionado eléctrico debe contemplar el pico y no la media.
- Las etiquetas think del chat template pueden exponer razonamiento interno en la respuesta si el cliente no filtra el campo `reasoning_content`.

## Enlaces

- Hugging Face (paquete): https://huggingface.co/moconnor/dory2.0-4b-p150-regen
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Pesos preconvertidos P150: https://huggingface.co/moconnor/Dory2.0-4B-P150-ttq
- Herramienta de despliegue: https://github.com/tenstorrent/tt-model-manager
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

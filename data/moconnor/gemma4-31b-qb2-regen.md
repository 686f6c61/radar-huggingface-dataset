# moconnor/gemma4-31b-qb2-regen

## Resumen

`moconnor/gemma4-31b-qb2-regen` es un paquete de despliegue (bundle v6 de `tt-model-manager`) publicado por el usuario moconnor que permite ejecutar `google/gemma-4-31B-it` en hardware Tenstorrent Blackhole (QuietBox 2, 2× p300c con 4 chips) mediante un motor de inferencia bare-metal en C++20 denominado `gemma4-tt`. No es un modelo entrenado desde cero: es una redistribución con cuantización propia y firmware embebido para aceleradores RISC-V Blackhole (BRISC/TRISC/ERISC1), con decodificación especulativa MTP apoyada en `google/gemma-4-31B-it-assistant` y torre de visión distribuida en 480 cores Tensix.

El paquete es relevante porque elimina las capas de software habituales (Python, PyTorch, TT-Metal, Docker, compilación JIT) y expone el código fuente completo del motor (231 ficheros C++20, firmware y microkernels SFPU) bajo licencia Apache-2.0. El modelo subyacente tiene 30,70B parámetros lineales en el conjunto cuantizado, ventana de contexto de 262.144 tokens con KV cache paginada de 128 tokens y capacidad multimodal image-text-to-text.

La cuantización es BFP (Block Floating-Point) mixta de 4 y 8 bits generada en una sola pasada round-to-nearest directamente desde los safetensors BF16 oficiales, con un promedio lineal de 5,79 bits por peso y un footprint de 22,21 GB repartido en los 4 chips. El rendimiento declarado por el autor es de 190 tokens/s por usuario a 8k de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención híbrida: 50 capas sliding-window y 10 capas de atención global; decodificación especulativa MTP |
| Parametros totales | 30,70B lineales en el conjunto cuantizado (base declarada: Gemma 4 31B IT) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (KV cache paginada de 128 tokens, prefix caching copy-on-write) |
| Tipos de cuantizacion | BFP4_b (4,50 bits/peso) en 60× MLP y BFP8_b (8,50 bits/peso) en atención y LM head; media lineal 5,79 bpw; KV cache en BFP8; acumulación FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete `.ttq` propietario de Tenstorrent (`gemma4-31b-v2-bfp4mlp.ttq`), más bundle v6 de `tt-model-manager`; los pesos cuantizados residen en `moconnor/Gemma-4-31B-IT-QB2-ttq` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, un transformer multimodal de 31B parámetros con atención híbrida: 50 capas con attention de ventana deslizante y 10 capas con attention global, lo que reduce el coste cuadrático en contextos largos. Cada capa global emplea empaquetado `K=V` fusionado (640 columnas), lo que según el autor reduce un 37,5% el footprint del KV global. El modelo incorpora además una torre de visión ejecutada sobre 480 cores Tensix con una precisión declarada de PCC 0,9983.

El entrenamiento del modelo base no se detalla en la información disponible; el paquete no reporta datos sobre tokens de preentrenamiento, composición del dataset ni si se aplicó RLHF o DPO. La contribución técnica de esta publicación es la cuantización y el runtime: cuantización BFP mixta en una sola pasada RTN sin dataset de calibración, agrupando 16 elementos por exponente IEEE de 8 bits compartido (0,50 bits/peso de sobrecarga de exponente), con mantisa signo-magnitud de 4 bits en BFP4_b (576 B por tile 32×32) y de 8 bits en BFP8_b (1.088 B por tile). Incluye decodificación especulativa con el asistente MTP (`google/gemma-4-31B-it-assistant`, 4 capas) y muestreo Top-64 de Leviathan exacto, además de DVFS de prefill a 950 MHz y decodificación/visión a 1.350 MHz.

## Capacidades

- Generación de texto multilingüe y razonamiento en contextos de hasta 262.144 tokens.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`) con torre de visión en dispositivo.
- Tool calling / function calling compatible con la API de OpenAI, incluyendo `tool_choice="required"` y llamadas multi-turno.
- Validación en dispositivo de JSON Schema estricta (PDA) dentro de etiquetas think.
- Decodificación especulativa MTP con asistente separado para acelerar la generación.
- Servidor HTTP compatible con OpenAI con 8 usuarios concurrentes por defecto y KV cache paginada con prefix caching copy-on-write.
- Ajuste dinámico de frecuencia (DVFS) y fallback automático de KMD a 800 MHz con throttle de emergencia ARC.
- Despliegue sin Python, PyTorch, TT-Metal, Docker ni JIT en el host.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de gran duración gracias a la ventana de 262.144 tokens y al prefix caching copy-on-write, reutilizando la parte común del contexto entre usuarios concurrentes (8 por defecto).
- Asistentes con recuperación aumentada sobre corpus extensos: una biblioteca completa o un historial de tickets puede caber en la ventana de contexto, evitando troceado y recomposición.
- Agentes con herramientas en producción: el soporte de `tool_choice="required"` y de JSON Schema validado en dispositivo permite integrar el modelo en pipelines de automatización que exigen salidas estructuradas sin postprocesado frágil en Python.
- Análisis de documentos con imagen: la entrada `image-text-to-text` permite extraer información de capturas, diagramas o formularios y combinarla con razonamiento textual en la misma sesión.
- Despliegue en entornos air-gapped o de borde: el motor bare-metal C++20 con firmware embebido y sin Docker ni JIT encaja en instalaciones industriales o de laboratorio donde no se permite una pila de software completa en el host.
- Evaluación de precisión de cuantización: al publicarse el código fuente y los formatos BFP, el paquete sirve para comparar el impacto de BFP4/BFP8 mixto frente a W4A16, AWQ, GPTQ, MXFP4 o FP8 en un mismo modelo base.
- Servidor compatible con OpenAI para prototipado: `tt-model serve` expone `http://127.0.0.1:20000` con la API de OpenAI, lo que permite conectar clientes existentes sin adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es el resumen de despliegue del autor:

| Metrica | Valor |
|---|---|
| Throughput declarado | 190 tokens/s por usuario a 8k de contexto |
| Contexto maximo | 262.144 tokens |
| Usuarios concurrentes por defecto | 8 |
| Precisión torre de visión (PCC) | 0,9983 |
| Utilización de ancho de banda DRAM | 95,6% (decode de 32 filas en 5-RISC) |
| Reducción de KV global | 37,5% (empaquetado K=V fusionado) |
| Frecuencias | 950 MHz en prefill, 1.350 MHz en decodificación y visión; fallback a 800 MHz |

No hay comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole QuietBox 2 con 2× p300c (4 chips, 480 cores Tensix y 128 GiB de GDDR6 en total), firmware KMD ≥ 2.11.0.
- Footprint de pesos en el hardware: 22,21 GB en total; MLP BFP4 11,71 GB (2.926,3 MB/chip), atención BFP8 9,01 GB (2.251,9 MB/chip) y LM head BFP8 1,50 GB (374,3 MB/chip).
- Repositorio de Hugging Face: 0,3 GB (bundle de código y binarios); los pesos cuantizados se obtienen de `moconnor/Gemma-4-31B-IT-QB2-ttq` y el bundle declarado pesa unos 18 MB para el código y unos 27 GB con pesos pre-cuantizados.
- No hay ruta de ejecución documentada en GPU consumer (RTX 4090 y similares), en A100/H100 ni en CPU; el binario `bin/gemma4-tt` es Linux x86_64 y depende de los chips Blackhole.
- Despliegue: `tt-model pull`, `tt-model serve` y `tt-model check` de `tt-model-manager` v6; el servidor es compatible con OpenAI y se enlaza por defecto a `127.0.0.1:20000`.
- Latencia: no disponible más allá del cambio de frecuencia de prefill a decodificación (< 2,2 ms) y el throughput de 190 tokens/s/user a 8k.

## Comparativa con modelos similares

No hay datos de calidad en la información disponible para comparar el modelo base Gemma 4 31B IT con alternativas de su categoría. La tabla siguiente resume únicamente lo que sí está documentado sobre el paquete frente a otras rutas de despliegue del mismo modelo:

| Aspecto | `moconnor/gemma4-31b-qb2-regen` | Despliegue en GPU (W4A16, AWQ, GPTQ, GGUF) | Otros motores de inferencia (vLLM, llama.cpp) |
|---|---|---|---|
| Cuantización | BFP4/BFP8 mixta RTN sin calibración | Cuantización con dataset de calibración (AWQ/GPTQ) o imatrix | Depende del formato cargado |
| Entorno de ejecución | Bare-metal C++20 sobre Blackhole, sin Python ni Docker | Pila CUDA/PyTorch o runtime GGUF | vLLM requiere Python/CUDA; llama.cpp soporta CPU y GPU |
| Contexto documentado | 262.144 tokens con KV BFP8 | No disponible en esta ficha | No disponible en esta ficha |
| Rendimiento documentado | 190 tokens/s/user a 8k | No disponible | No disponible |
| Hardware requerido | QuietBox 2 (2× p300c, 4 chips) | GPU NVIDIA | GPU NVIDIA, CPU o Apple Silicon |
| Licencia | Apache-2.0 | Depende del runtime | Depende del runtime |

## Limitaciones y advertencias

- El paquete no es portable: depende de hardware Tenstorrent Blackhole y de KMD ≥ 2.11.0; no existe ejecución documentada en GPU, CPU ni Apple Silicon.
- El repositorio de Hugging Face solo contiene el bundle (0,3 GB); los pesos cuantizados deben descargarse de otro repositorio (`moconnor/Gemma-4-31B-IT-QB2-ttq`), lo que añade una dependencia externa.
- Es un mirror de terceros (autor `moconnor`, no Google ni Tenstorrent oficial) con 0 descargas y 1 like en el momento de la consulta; conviene verificar procedencia y `SHA256SUMS` antes de usarlo en producción.
- El uso de BFP4_b en todos los MLP introduce pérdida de precisión frente a BF16 original; no se han publicado evaluaciones que cuantifiquen esa degradación.
- El enlace por defecto es solo local (`127.0.0.1`); exponerlo a la red requiere `-- --host 0.0.0.0` con `socat` en el host, lo que implica revisar la seguridad del servicio.
- No se documentan idiomas soportados ni evaluaciones multilingües, pese a que el modelo base los soporta.
- La cuantización es RTN sin calibración, por lo que no se aplica ninguna compensación específica por capa ni por canal más allá del exponente compartido cada 16 elementos.
- El procedimiento de actualización exige `tt-model pull ... --force`, y la versión mínima de KMD es una restricción dura: versiones anteriores no son compatibles.
- No se han publicado benchmarks de calidad ni de latencia p95/p99 en concurrencia máxima, por lo que las cifras de 190 tokens/s/user a 8k no deben extrapolarse a contextos de 262k.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/moconnor/gemma4-31b-qb2-regen
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Asistente MTP: https://huggingface.co/google/gemma-4-31B-it-assistant
- Pesos cuantizados: https://huggingface.co/moconnor/Gemma-4-31B-IT-QB2-ttq
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager

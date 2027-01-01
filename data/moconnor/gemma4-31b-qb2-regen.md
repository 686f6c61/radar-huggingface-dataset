# moconnor/gemma4-31b-qb2-regen

## Resumen

`moconnor/gemma4-31b-qb2-regen` es un paquete de despliegue (bundle v6 de `tt-model-manager`) para ejecutar `google/gemma-4-31B-it` con su asistente MTP (`google/gemma-4-31B-it-assistant`) sobre hardware Tenstorrent Blackhole QuietBox 2 (`2× p300c`, 4 chips). No es un modelo nuevo: es un motor de inferencia en C++20 "bare-metal" (`gemma4-tt`) con firmware RISC-V embebido para BRISC/TRISC/ERISC1, sin Python, PyTorch, TT-Metal, Docker ni calentamiento JIT, junto con pesos pre-cuantizados en formato propietario `ttq` publicados aparte en `moconnor/Gemma-4-31B-IT-QB2-ttq`.

El objetivo es ofrecer una ruta de despliegue reproducible y auditable (el árbol de fuentes completo, 231 ficheros C++20/RISC-V/SFPU, se incluye en `extra_code/gemma4_regen/`) para un modelo multimodal de 31B con ventana de contexto de 262.144 tokens, decodificación especulativa MTP de 4 capas y torre de visión de 480 núcleos Tensix. La cuantización es Block Floating-Point nativa del hardware (BFP4/BFP8), de una sola pasada round-to-nearest desde los safetensors BF16 oficiales, sin calibración ni AWQ/GPTQ.

Es relevante ahora porque demuestra inferencia de un modelo de 31B multimodal a 190 tokens/s por usuario con contexto de 256K sobre aceleradores no-GPU, con un formato de pesos mixto de 5,79 bits por peso efectivos (22,21 GB en total, 5.552,5 MB por chip) y un servidor compatible con la API de OpenAI incluido en el propio bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención deslizante y global, más asistente MTP para decodificación especulativa; motor de inferencia bare-metal C++20 sobre Tenstorrent Blackhole |
| Parametros totales | 30,70B lineales en los pesos transmitidos en decodificación (el modelo base se denomina gemma-4-31B-it); desglose: 20,81B MLP + 8,48B atención + 1,41B LM head |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K), con KV cache paginada de 128 tokens |
| Tipos de cuantizacion | BFP4_b (4,50 bits/peso) en MLP y BFP8_b (8,50 bits/peso) en atención y LM head; media lineal de 5,79 bits/peso; KV cache en BFP8; acumulación en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (según metadatos del repo; el modelo base es de Google) |
| Formato de pesos | `.ttq` propietario de Tenstorrent (repo separado `moconnor/Gemma-4-31B-IT-QB2-ttq`, ~27 GB); el bundle v6 pesa ~18 MB |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-31B-it`, un transformer multimodal con 60 capas de las cuales 50 usan atención deslizante y 10 atención global; las capas globales emplean `K=V` con empaquetado de 640 columnas, lo que reduce la huella de KV global un 37,5%. Sobre él se añade `google/gemma-4-31B-it-assistant`, un asistente MTP de 4 capas que actúa como modelo borrador en decodificación especulativa con muestreo Leviathan Top-64 exacto.

La cuantización se realiza en una sola pasada round-to-nearest desde los safetensors BF16 oficiales, sin doble cuantización, sin dataset de calibración y sin ajuste AWQ/GPTQ/imatrix. Los formatos BFP agrupan 16 elementos por exponente IEEE de 8 bits compartido: BFP4_b usa mantisa de 4 bits signo-magnitud (576 B por tile 32×32) y BFP8_b mantisa de 8 bits signo-magnitud (1.088 B por tile). El reparto es TP=4 entre cuatro ASIC Blackhole. No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Torre de visión de 480 núcleos Tensix con precisión PCC 0,9983.
- Decodificación especulativa mediante asistente MTP de 4 capas.
- Tool calling y function calling compatibles con la API de OpenAI, incluido `tool_choice="required"` y llamadas multiturno.
- Validación en dispositivo de JSON Schema mediante PDA estricto dentro de las etiquetas think.
- Ventana de contexto de 262.144 tokens con KV cache paginada de 128 tokens y caché de prefijos copy-on-write sin copia.
- Modo de pensamiento (razonamiento) delimitado por etiquetas think.
- Servidor HTTP compatible con OpenAI integrado en el bundle.
- Gestión de energía con DVFS: 950 MHz en prefill, 1.350 MHz en decodificación y visión, conmutación en menos de 2,2 ms y respaldo automático a 800 MHz.

## Casos de uso

- Servicio de chat multiusuario en local: el servidor OpenAI-compatible arranca por defecto con 8 usuarios, contexto de 262.144 tokens y 262.144 tokens máximos, con caché de prefijos CoW que evita recomputar system prompts compartidos.
- Análisis de documentos largos junto con imágenes: la ventana de 256K permite cargar contratos, informes o manuales completos y consultarlos con preguntas sobre figuras o capturas adjuntas mediante la torre de visión.
- Automatización con herramientas en flujos de agentes: `tool_choice="required"` y el PDA de JSON Schema en dispositivo garantizan salidas estructuradas válidas para encadenar llamadas a APIs sin post-procesado frágil.
- Despliegue en borde o entornos sin GPU: el bundle no requiere Python, PyTorch, Docker ni toolchain SFPI en el host, solo el QuietBox 2 con KMD ≥ 2.11.0, lo que simplifica la instalación en plantas o laboratorios.
- Evaluación de modelos sin dependencia de CUDA: útil para equipos que quieren medir el rendimiento real de un 31B multimodal en silicio Tenstorrent antes de comprometerse con un proveedor de GPU.
- Inferencia de baja latencia por usuario: 190 tokens/s por usuario a 8K de contexto con decodificación especulativa MTP permite respuestas interactivas en aplicaciones de asistencia en tiempo real.
- Auditoría y personalización del motor: al incluirse las 231 fuentes C++20, firmware RISC-V y microkernels SFPU, un equipo puede revisar el pipeline de cuantización, el gestor de KV o el servidor HTTP y adaptarlos a sus requisitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de rendimiento del motor: 190 tokens/s por usuario a 8K de contexto, 95,6% de ancho de banda de DRAM aprovechado en decodificación de 32 filas con 5-RISC, PCC 0,9983 de la torre de visión y 22,21 GB de pesos transmitidos en decodificación (5.552,5 MB por chip, 5,79 bits/peso lineales).

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole QuietBox 2 con `2× p300c` (4 chips), 480 núcleos Tensix y 128 GiB de GDDR6; KMD ≥ 2.11.0.
- VRAM: no aplica (no es GPU); los pesos ocupan 22,21 GB repartidos en 5.552,5 MB por chip, y el repositorio de pesos `.ttq` completo ronda los 27 GB.
- GPU recomendadas: no disponible; el bundle está compilado específicamente para Blackhole y no se indica soporte en A100, H100, RTX 4090 ni otras GPU.
- Despliegue: `tt-model-manager` v6 (`tt-model pull ... --with-weights`, `tt-model serve`, `tt-model check`, `tt-model stop`); también se menciona vLLM como etiqueta y `thin`/`tt-model-cache`/`tt-model-catalog`, pero no se detallan opciones de despliegue en GPU ni en llama.cpp u Ollama.
- Latencia y throughput: 190 tokens/s por usuario a 8K; conmutación de DVFS en menos de 2,2 ms; 95,6% de DRAM BW en decodificación. No se reporta latencia de prefill en milisegundos.
- Binario precompilado para Linux `x86_64` con firmware embebido y loader de `glibc`/`libstdc++`, verificado con `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| `moconnor/gemma4-31b-qb2-regen` (bundle sobre gemma-4-31B-it) | 30,70B lineales | 262.144 | BFP4/BFP8 nativa (5,79 bpw efectivos) | apache-2.0 (metadatos del bundle) | Tenstorrent Blackhole QuietBox 2 |
| `google/gemma-4-31B-it` (modelo base) | no disponible en la información | no disponible | BF16 safetensors (punto de partida de la cuantización) | no disponible en la información | GPU/hardware estándar (no detallado) |
| `google/gemma-4-31B-it-assistant` (borrador MTP) | no disponible en la información | no disponible | BF16 safetensors | no disponible en la información | usado junto al principal para decodificación especulativa |

No se dispone de datos de rendimiento en benchmarks de ninguno de los tres, ni de alternativas de la misma categoría para comparar.

## Limitaciones y advertencias

- Dependencia total de hardware propietario: requiere Blackhole QuietBox 2 (`2× p300c`, 4 chips) y KMD ≥ 2.11.0; no hay ruta de ejecución en GPU ni en CPU documentada en la información proporcionada.
- La licencia apache-2.0 aparece en los metadatos del bundle, pero el modelo base es de Google y no se detallan las condiciones de uso del modelo subyacente; conviene verificar la licencia del modelo base antes de uso comercial.
- El formato `.ttq` y el binario `gemma4-tt` son propietarios de Tenstorrent; la portabilidad de los pesos pre-cuantizados a otras pilas (vLLM, llama.cpp, GGUF) no está indicada.
- La cuantización BFP4 en el MLP (4,50 bits/peso) con round-to-nearest sin calibración puede degradar la precisión en tareas sensibles respecto al BF16 original; no hay benchmarks publicados que lo cuantifiquen.
- No se declaran idiomas soportados; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Riesgo de alucinación propio de un modelo generativo de 31B; el PDA de JSON Schema garantiza la forma de la salida, no la veracidad de su contenido.
- La exponención en red por defecto se limita a `127.0.0.1` y requiere `-- --host 0.0.0.0` (con `socat` en el host) para abrirse a otras interfaces, lo que implica responsabilidad adicional de seguridad del operador.
- El repositorio del bundle ocupa 0,0 GB porque los pesos (~27 GB) se descargan aparte con `--with-weights`; el proceso de arranque requiere dos pasos y acceso a Hugging Face.
- El rendimiento reportado (190 t/s/usuario) corresponde a 8K de contexto; a 262K la latencia de prefill y el consumo de KV no se detallan.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/moconnor/gemma4-31b-qb2-regen
- Pesos cuantizados: `moconnor/Gemma-4-31B-IT-QB2-ttq` (referenciado en la model card)
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Asistente MTP: https://huggingface.co/google/gemma-4-31B-it-assistant
- Herramienta de despliegue: https://github.com/tenstorrent/tt-model-manager
- Código fuente incluido en el bundle: `extra_code/gemma4_regen/`

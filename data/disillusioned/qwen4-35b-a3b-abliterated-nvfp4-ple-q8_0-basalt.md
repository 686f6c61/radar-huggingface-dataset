# disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B-abliterated de OrcaRouter, preparado por el usuario disillusioned para su uso con el motor de inferencia Basalt en GPUs NVIDIA Blackwell (como la RTX 5090). Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos, derivado de la familia Qwen4, que ha sido sometido a un proceso de "abliteration" para reducir los comportamientos de rechazo (refusal) y habilitar casos de uso de red teaming y generación sin restricciones.

El pack emplea una combinación de cuantizaciones específicas: los expertos enrutados se almacenan en NVFP4 (grupo 16, escalas FP8), las proyecciones densas y la cabeza de salida en int8, las hiperconexiones en FP8, y la tabla de embeddings n-gram por capa en Q8_0 (bloques de 32). Incluye además un cabezal MTP actualizado y un drafter DFlash 2 para decodificación especulativa. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text) y está orientado a razonamiento, código, uso agéntico y conversación.

Su relevancia radica en que demuestra cómo un modelo MoE de gran tamaño puede ejecutarse en una única GPU de consumo (RTX 5090) con velocidades de decodificación superiores a 400-1.200 tokens por segundo gracias a la combinación de cuantización agresiva, decodificación especulativa y gestión de memoria con offload selectivo de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con hiperconexiones, vision tower y cabezal MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurado con `--max-context 1048576`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, grupo 16, escalas FP8), int8 (proyecciones densas y cabeza de salida), FP8 (hiperconexiones), Q8_0 (tabla de embeddings n-gram, bloques de 32) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, formato versión 3), compatible con Basalt 0.8.0 o superior |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional por token comparable al de un modelo denso de 3B. Incorpora hiperconexiones (hyper-connections) cuantizadas en FP8, una torre de visión para entrada de imagen y texto, y un cabezal MTP (Multi-Token Prediction) que actúa como drafter para decodificación especulativa. El pack incluye dos drafters: el cabezal MTP actualizado de OrcaRouter (revisión `e21b34a6`) y DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2, siendo este último el predeterminado.

La cuantización se realizó con el conversor de Basalt 0.8.0 (`tools/convert/convert.py --splice … --ple-q q8_0`), redondeando la tabla de embeddings n-gram por capa desde los pesos BF16 de OrcaRouter (revisión `4ef6fe6d`) a Q8_0. Los expertos enrutados usan NVFP4 con redondeo error-feedback calibrado. Según la model card, el paso a Q8_0 en la tabla n-gram acerca ligeramente el modelo a BF16 (divergencia KL media de 0,0711 a 0,0697) al mismo coste de velocidad y memoria GPU, aunque el pack crece de 32,0 a 41,6 GiB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) con separación de razonamiento en la API.
- Generación de código y tareas de programación.
- Capacidades agénticas y de razonamiento multi-paso.
- Soporte de tool calling y function calling mediante la API compatible con OpenAI (`/v1/chat/completions`) y Anthropic Messages.
- Entrada multimodal imagen-texto (pipeline image-text-to-text, torre de visión incluida).
- Decodificación especulativa con DFlash 2 (predeterminado) o cabezal MTP (`--drafter mtp`).
- Comportamiento "uncensored" por abliteración: reducción sustancial de rechazos, orientado a red teaming de IA.
- Contexto extenso de hasta 1.048.576 tokens con caché KV en NVFP4 o int8.

## Casos de uso

- **Red teaming y evaluación de seguridad de IA**: el modelo, al haber sido abliterado, produce respuestas que otros modelos rechazarían, lo que lo hace útil para generar casos de prueba adversarios, evaluar filtros de seguridad y estudiar comportamientos no deseados en entornos controlados.
- **Atención al cliente automatizada en inglés y chino**: con hasta 1.048.576 tokens de contexto y soporte de conversaciones multi-turno, puede mantener hilos largos de soporte técnico o comercial sin perder información previa, aunque la abliteración exige revisar las salidas antes de enviarlas al usuario final.
- **Generación de código en producción**: soporta tool calling y la API de OpenAI, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE para autocompletar, refactorizar y generar tests, con la ventaja de ejecutarse en una única RTX 5090.
- **Agentes autónomos con razonamiento multi-paso**: el cabezal MTP y DFlash 2 permiten decodificación especulativa con tasas de aceptación del 91,8% en salidas estructuradas, adecuado para agentes que encadenan llamadas a herramientas y razonamiento intermedio.
- **Procesamiento de documentos con imagen y texto**: la torre de visión permite extraer información de capturas, diagramas o documentos escaneados combinados con texto, útil en tareas de extracción estructurada.
- **Generación de prosa y contenido creativo**: con velocidades de decodificación de 398-451 tok/s en prosa y 1.184-1.230 tok/s en salida estructurada, es viable para generación de contenido en lote o en tiempo real.
- **Investigación sobre cuantización y despliegue en GPU de consumo**: el pack sirve como referencia reproducible para estudiar el impacto de NVFP4, Q8_0 y la decodificación especulativa en modelos MoE de 35B en hardware Blackwell.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark propio de Basalt (`basalt-bench --community`, v0.10.0), medido en frío en un proceso de motor nuevo, con caché KV int8 y una única RTX 5090 (600 W, PCIe 5.0 x16), Ryzen 9 9950X3D y 64 GB de RAM:

| Test | tok/s | Draft accept | Draft len |
|---|---:|---:|---:|
| Prefill, 16 384 tokens | 18 366 | — | — |
| Prefill, 65 536 tokens | 27 437 | — | — |
| Decode — conversación | 476 | 57,9% | 2,8 |
| Decode — estructurado | 1 230 | 91,8% | 6,9 |
| Decode — prosa | 398 | 50,1% | 2,1 |

Decodificación combinada en frío: **869 tok/s**.

Comparativa Basalt 0.8.0 frente a 0.9.0 (mismo pack, misma RTX 5090, Windows 11, driver 621.40, `basalt-bench -t conv,struct,prose -p 16384 -r 2 --seed 42`, media de 2 repeticiones):

| Test | Basalt 0.8.0 | Basalt 0.9.0 | Cambio |
|---|---:|---:|---:|
| Prefill, prompt de 16.384 tokens | 31 255 / 31 275 | 30 906 / 31 438 | igual |
| Decode, conversación | 542 / 546 (61,5%) | 577 / 565 (61,5%) | +5% |
| Decode, salida estructurada | 1 140 / 1 137 (91,6%) | 1 184 / 1 171 (91,9%) | +3% |
| Decode, prosa | 412 / 417 (50,9%) | 442 / 451 (50,9%) | +8% |

Solicitudes concurrentes (prompts IFEval, temperatura 0, razonamiento desactivado, máximo 512 tokens; tokens de salida agregados por segundo):

| Solicitudes simultáneas (total) | Basalt 0.8.0 | Basalt 0.9.0 | Cambio |
|---|---:|---:|---:|
| 1 (16) | 361 / 364 | 387 / 391 | +7% |
| 8 (64) | 989 / 997 | 1 020 / 1 026 | +3% |
| 32 (128) | 1 750 / 1 771 | 1 765 / 1 778 | +1% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que "ningún benchmark cambió significativamente" al pasar la tabla n-gram de IQ4_NL a Q8_0, pero no aporta cifras concretas.

## Requisitos de hardware

- **VRAM estimada**: el pack ocupa 41,6 GiB en disco. Con `--gpu-plan` y 29,1 GiB libres en la tarjeta, Basalt usa 22,9 GiB al arrancar, mantiene 10.240 de 10.240 expertos enrutados en GPU y mueve 980-997 expertos a memoria host (offload selectivo).
- **GPU recomendadas**: NVIDIA Blackwell (RTX 5090) es el objetivo declarado; el formato NVFP4 requiere soporte de FP4 nativo, disponible en la generación Blackwell. No se especifican otras GPU compatibles.
- **Cabe en GPU de consumo**: sí, en RTX 5090 (32 GB de VRAM) con offload parcial de expertos a RAM del sistema (64 GB recomendados).
- **Opciones de despliegue**: motor Basalt 0.9.0 (probado también con 0.8.0) en Windows, con servidor compatible con la API de OpenAI (`/v1/chat/completions`, tool calls, separación de razonamiento) y la API de Anthropic Messages. Flags relevantes: `--kv nvfp4`, `--max-context 1048576`, `--ple-io direct`, `--mmap-experts`, `--max-running 64`, `--spec 8`, `--drafter mtp`.
- **Latencia y throughput**: prefill de 16.384 tokens a ~18.366-31.438 tok/s; decodificación de 398-1.230 tok/s según tipo de salida; hasta 1.778 tok/s agregados con 32 solicitudes concurrentes. El bench de 0.10.0 reporta 27.437 tok/s de prefill con 65.536 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt | 35B totales / 3B activos (MoE) | 1.048.576 tokens | 869 tok/s decodificación combinada en frío (RTX 5090); 18.366-27.437 tok/s prefill | apache-2.0 | Hugging Face, formato Basalt |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| disillusioned/Qwen4-35B-A3B-abliterated-Basalt | 35B totales / 3B activos (MoE) | no disponible | Similar al pack Q8_0; tabla n-gram en IQ4_NL (10,7 GiB) | apache-2.0 | Hugging Face, formato Basalt |
| disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt | 35B totales / 3B activos (MoE) | no disponible | no disponible | apache-2.0 | Hugging Face, formato Basalt (expertos en MXFP8) |

La comparativa se limita a variantes del mismo modelo base y sus packs cuantizados; no se dispone de datos de modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- **Abliteración**: reduce sustancialmente el comportamiento de rechazo, por lo que el modelo puede producir respuestas dañinas o inexactas. La model card recomienda revisar las salidas antes de actuar sobre ellas, especialmente las llamadas a herramientas.
- **Sesgos conocidos**: no se detallan sesgos específicos en la información disponible; la abliteración puede amplificar sesgos al eliminar mecanismos de moderación.
- **Riesgo de alucinación**: no se aportan métricas de alucinación; el modelo base es un MoE de 35B con 3B activos, y la cuantización NVFP4/int8/Q8_0 introduce errores de redondeo (KL media 0,0697 frente a BF16).
- **Idiomas**: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- **Licencia**: apache-2.0, permite uso comercial, pero la abliteración y el origen del modelo base (OrcaRouter) deben verificarse en la model card upstream por si existen restricciones adicionales.
- **Hardware**: requiere GPU NVIDIA Blackwell para NVFP4; no es portable a GPUs sin soporte FP4 sin reconversión.
- **Formato**: el archivo `.basalt` versión 3 exige Basalt 0.8.0 o superior; no es compatible con llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- **Contexto**: aunque se configura hasta 1.048.576 tokens, no se han publicado evaluaciones de calidad en contextos largos; el offload de expertos a host puede degradar la latencia en cargas sostenidas.
- **Producción**: la combinación de comportamiento sin censura y tool calling implica riesgos de ejecución de acciones no deseadas; se recomienda sandboxing y validación de llamadas.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Pack original: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt
- Variante MXFP8: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.9.0: https://github.com/jesdga95/basalt/releases/tag/v0.9.0
- Model card upstream (método de edición, evaluaciones y limitaciones): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/blob/e21b34a6b62ace7287f2473efb86c395f5bc1823/README.md

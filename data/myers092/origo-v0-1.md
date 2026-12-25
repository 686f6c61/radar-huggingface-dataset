# myers092/origo-v0.1

## Resumen

Primordia Origo v0.1 es un modelo de lenguaje de tipo Sparse Mixture-of-Experts (MoE) desarrollado por myers092 (proyecto Primordia / PrimeLM) y publicado en Hugging Face bajo el identificador `myers092/origo-v0.1`. Se trata de un modelo entrenado desde cero (*from-scratch*) con 1.339.411.712 parámetros almacenados y 311.269.376 parámetros activos por token (23,24 %), diseñado específicamente para inferencia en CPU con un requisito de memoria de 2,50 GiB en BF16. Su ventana de contexto es de 4.096 tokens.

El modelo se entrenó sobre 112.000 millones de tokens de texto humano no sintético y su coste directo de cómputo se estima en unos 975 dólares (aproximadamente 935 en preentrenamiento y 40 en post-entrenamiento). La relevancia de esta ficha radica en que documenta un experimento reproducible de entrenamiento de un MoE disperso de escala 1,3B desde cero, con evaluación exhaustiva mediante `lm-eval 0.4.13` en 16 benchmarks y métricas publicadas de salud de enrutamiento y terminación.

El checkpoint publicado corresponde a la fase de Reinforcement Fine-Tuning (RFT) de la "Stage C" (`origo-v0.1-final`), empaquetado en 2,50 GiB en BF16 con routers y normas en FP32. El modelo está orientado a generación de texto y razonamiento en inglés, con resultados modestos pero verificables en GSM8K (15,85 % en chat 0-shot) y HumanEval (8,54 % pass@1), y con limitaciones explícitas reconocidas por el autor sobre uso agéntico de herramientas y aritmética de varios pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido PrimeLM Gen 7 D0: 16 capas, `d_model=1024`, 3:1 Hybrid Local Sliding-Window RoPE (`W=1024`) + Global NoPE, QK-RMSNorm, GQA (8Q/2KV), head-wise sigmoid attention gating (G1-head), capa 0 densa + 15 capas Sparse MoE (47 expertos SwiGLU enrutados, `expert_size=512`, `k=7` activos + 1 experto compartido), MTP-1 con pesos compartidos |
| Parametros totales | 1.339.411.712 almacenados (1.322.096.640 en el tronco) |
| Parametros activos | 311.269.376 por token de inferencia (23,24 %) |
| Longitud de contexto | 4.096 tokens (`max_seq_len=4096`) |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas; el artefacto oficial es BF16 con routers y normas en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoint `origo_v0.1_bf16.pt`, 2,50 GiB); tokenizador en JSON (`primetok-d0-64k.json`) |

## Arquitectura y entrenamiento

La arquitectura `PrimeLM` Gen 7 `D0` combina atención local con ventana deslizante de 1.024 tokens mediante RoPE en tres de cada cuatro capas y atención global sin codificación posicional (NoPE) en la restante. Emplea QK-RMSNorm, Grouped Query Attention con 8 cabezas de consulta y 2 de clave/valor, y un mecanismo de *head-wise sigmoid attention gating* denominado `G1-head`. La primera capa es densa y las 15 restantes son capas Sparse MoE con 47 expertos enrutados de tamaño 512, activando `k=7` expertos más un experto compartido por token. El entrenamiento añade un módulo de predicción multi-token (MTP-1) con pesos compartidos.

El preentrenamiento se realizó sobre 100.000 millones de tokens (112B) de texto humano no sintético, con un 0,0 % de texto sintético generado por LLM en el preentrenamiento. El post-entrenamiento incluyó SFT y una etapa de Reinforcement Learning with Verifiable Rewards (RLVR) seguida de RFT en la "Stage C". El autor reporta salud de enrutamiento: 0 de 705 expertos inactivos a lo largo de 106.838 pasos de preentrenamiento y en la evaluación final de 455 documentos (peor cuota por capa del 3,93 %), además de un 0,0 % de EOS en el primer token en 1.359 evaluaciones. El tokenizador es un BPE a nivel de byte con vocabulario de 65.536 entradas y 1.280 identificadores especiales reservados seguros frente a inyección (`<|think_start|>`, `<|tool_call_start|>`, `<|record_start|>`, `<|cite|>`, `<|image_start|>`, `<|sensor_start|>`).

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de hasta 4.096 tokens.
- Razonamiento matemático y de sentido común de nivel básico, con mejoras verificadas tras RLVR/RFT en GSM8K (de 4,67 % raw 5-shot a 15,85 % en chat 0-shot completo).
- Generación de código de funciones simples (HumanEval pass@1 de 8,54 %, 14 de 164 casos).
- Modo de razonamiento mediante las etiquetas think del tokenizador (`<|think_start|>`).
- Soporte nominal de *tool calling* mediante identificadores especiales reservados (`<|tool_call_start|>`), aunque el autor documenta un rendimiento muy limitado en uso agéntico (1 de 18 en `origo-gate-v1`).
- Soporte nominal de citación (`<|cite|>`) y de registro estructurado (`<|record_start|>`) para abstención fundamentada.
- Identificadores reservados para modalidades adicionales (`<|image_start|>`, `<|sensor_start|>`), sin que se documenten capacidades multimodales efectivas en este checkpoint.
- Inferencia pura en CPU en BF16 con 13–24 tokens/s.

## Casos de uso

- **Asistente local en CPU sin GPU:** el modelo cabe en 2,50 GiB de RAM en BF16 y genera entre 23,61 tokens/s en AMD EPYC 7B13 (8 hilos) y 12,85 tokens/s en un escritorio Windows (8 hilos), lo que permite desplegarlo en portátiles o servidores sin acelerador para tareas de resumen y redacción en inglés.
- **Generación de texto con baja huella de memoria:** su condición de MoE con 311M activos permite ejecutar generación de 4.096 tokens de contexto en entornos restringidos donde un modelo denso de 1,3B no cabría o sería demasiado lento.
- **Investigación reproducible sobre MoE dispersa:** el proyecto publica informe técnico, 9 figuras, runner de CPU independiente y JSON de recibos, lo que lo hace adecuado como banco de pruebas para estudiar enrutamiento, colapso de expertos y balance de carga (0/705 expertos inactivos documentados).
- **Evaluación y reproducción de benchmarks:** con resultados detallados de `lm-eval 0.4.13` en 16 tareas y checksums SHA-256 publicados, sirve como referencia para validar pipelines de evaluación propios.
- **Prototipado de generación de código asistida:** con 8,54 % de pass@1 en HumanEval, es utilizable para autocompletar snippets sencillos o como línea base en estudios de post-entrenamiento con RLVR, no para producción crítica.
- **Punto de partida para post-entrenamiento:** al publicarse el checkpoint de Stage C con tokenizador propio y datos de partida documentados, investigadores pueden continuar el SFT/RLVR sobre una base abierta Apache-2.0.
- **Generación con abstención fundamentada:** el uso de `<|record_start|>` permite construir flujos donde el modelo se abstiene cuando faltan datos, comportamiento que el autor describe como funcional para entradas con registro grounding.

## Benchmarks y rendimiento

Resultados reportados con `lm-eval 0.4.13`, comparando la base `D0` con Origo v0.1:

| Benchmark | Base D0 | Origo v0.1 | Delta |
|---|---:|---:|---:|
| SciQ (0-shot) | 89,00 % | 89,70 % | +0,70 |
| PIQA (0-shot) | 69,75 % | 70,24 % | +0,49 |
| ARC-Easy (0-shot) | 66,84 % | 66,41 % | -0,43 |
| BoolQ (0-shot) | 58,96 % | 60,34 % | +1,38 |
| WinoGrande (0-shot) | 54,62 % | 55,25 % | +0,63 |
| HellaSwag (0-shot `acc_norm`) | 49,21 % | 49,44 % | +0,23 |
| LAMBADA OpenAI (0-shot acc / PPL) | 46,15 % / 13,38 | 46,54 % / 12,65 | +0,39 / -0,73 |
| TruthfulQA MC2 (0-shot) | 39,82 % | 40,94 % | +1,12 |
| OpenBookQA (0-shot `acc_norm`) | 36,00 % | 36,60 % | +0,60 |
| ARC-Challenge (0-shot `acc_norm`) | 35,84 % | 33,62 % | -2,22 |
| BBH (3-shot, n=5.761) | 31,61 % | 31,68 % | +0,07 |
| MMLU (5-shot A–D, n=14.042) | 23,73 % | 27,52 % | +3,79 |
| MMLU-Pro (5-shot, n=1.000) | 11,50 % | 10,90 % | -0,60 |
| GSM8K Raw 5-shot (n=150, flex / strict) | 4,67 % / 4,00 % | 13,33 % / 12,00 % | +8,66 |
| GSM8K Full 0-shot Chat (n=1.319) | — | 15,85 % ± 1,01 % | — |
| HumanEval (`pass@1`, n=164) | 0,00 % | 8,54 % (14/164) | +8,54 |

Calidad de fluidez: micro BPB en hold-out de 0,74101 tras RFT frente a 0,74065 tras SFT de Stage A. El autor reporta 12 de 15 mejoras emparejadas en `lm-eval 0.4.13` y diferencias de hasta 7,3 sigma en MMLU.

## Requisitos de hardware

- **Memoria:** el checkpoint BF16 ocupa 2,50 GiB y se ejecuta en CPU con 2,50 GiB de RAM; con routers y normas en FP32 el requisito de memoria es ligeramente superior al tamaño de los pesos.
- **GPU:** no se recomiendan ni documentan GPU concretas; el proyecto está optimizado para CPU. Cualquier GPU consumer con al menos 4 GB de VRAM podría cargar los pesos en BF16, aunque no se publican cifras de throughput en GPU.
- **CPU de referencia:** 23,61 tok/s de decode y 116,1 tok/s de prefill en AMD EPYC 7B13 con 8 hilos; 24,48 tok/s en chat en vivo; 12,85 tok/s en un escritorio Windows con 8 hilos.
- **Despliegue:** runner propio `origo-chat` del repositorio `github.com/mikelmyers/origo` (instalación con `pip install -e ".[fast]"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | HumanEval | Licencia | Notas |
|---|---|---|---|---:|---:|---:|---|---|
| Origo v0.1 | 1,34B totales / 311M activos | 4.096 | 27,52 % (5-shot) | 15,85 % (0-shot chat) | 8,54 % | Apache-2.0 | Entrenado desde cero, orientado a CPU |
| Qwen2.5-0.5B-Instruct | ~0,5B densos | 32.768 | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Apache-2.0 | El autor indica que rinde por encima en MMLU, GSM8K y HumanEval |
| Llama-3.2-1B-Instruct | ~1,2B densos | 128.000 | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Llama Community | El autor indica que rinde por encima en MMLU, GSM8K y HumanEval |

La única comparativa con datos concretos en la información disponible es cualitativa: el autor reconoce que modelos industriales destilados de 9T–18T tokens de entrenamiento superan a Origo en MMLU, GSM8K y HumanEval, dado que se entrenaron con entre 80 y 160 veces más tokens.

## Limitaciones y advertencias

- No es un sustituto directo de SLM destilados de 9T–18T tokens: Qwen2.5-0.5B-Instruct y Llama-3.2-1B-Instruct obtienen mejores resultados en MMLU, GSM8K y HumanEval según el propio autor.
- Uso agéntico multi-turno con herramientas muy limitado: 1 de 18 en `origo-gate-v1`, con bloqueo de modo herramienta en prompts en prosa y contaminación entre esquemas de herramientas con `additionalProperties: false`; el autor lo marca como objetivo para v0.2.
- Errores aritméticos en cadenas de varios pasos y de física, e invención de parámetros ante prompts poco especificados con solo 311M activos; la abstención solo funciona de forma fiable con `<|record_start|>`.
- Riesgo de alucinación en conocimiento factual: MMLU 27,52 % y TruthfulQA MC2 40,94 % son indicativos de fiabilidad baja para tareas de conocimiento general.
- Idiomas: solo inglés; no hay soporte multilingüe documentado.
- Licencia Apache-2.0: permite uso comercial, pero no hay garantías de soporte ni mantenimiento; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No se publican datos de seguridad alineado, red-teaming ni moderación de contenido; el autor solo menciona "0 safety red flags" en la prueba de 18 casos de `origo-gate-v1`.
- Sin cuantizaciones ni integraciones de despliegue estándar (GGUF, vLLM, Ollama), lo que limita la adopción en producción sin trabajo de integración propio.

## Enlaces

- Hugging Face: https://huggingface.co/myers092/origo-v0.1
- Repositorio GitHub: https://github.com/mikelmyers/origo
- Checkpoint de pesos: `origo_v0.1_bf16.pt` (SHA-256: `59536d8fd1c1b730a7fce3942cc22885b3ed34ffc122c6149851a8adec5e1013`)
- Tokenizador: `primetok-d0-64k.json` (SHA-256: `b993c1b09eb69512d652b28ed14dca96a692c8dccf98bbee3e1e438ddaa5a165`)

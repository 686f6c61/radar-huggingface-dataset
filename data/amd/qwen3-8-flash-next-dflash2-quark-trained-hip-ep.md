# amd/Qwen3.8-Flash-Next-DFlash2-Quark-trained-hip-ep

## Resumen

`amd/Qwen3.8-Flash-Next-DFlash2-Quark-trained-hip-ep` es un drafter de decodificación especulativa (DFlash2) entrenado con AMD Quark sobre respuestas en modo thinking del modelo Qwen3.8-Flash-Next, y exportado a ONNX para el execution provider hip-ep de ONNX Runtime sobre iGPU AMD Ryzen AI Max (Strix Halo, gfx1151). No es un modelo generativo autónomo: es un modelo borrador que propone bloques de hasta 7 tokens y se valida contra el modelo objetivo para acelerar la decodificación greedy.

El repositorio es autocontenido (126,0 GB): además del drafter incluye el modelo objetivo completo en `target/` (grafo spec, grafo de avance de estado, pesos y tokenizador), los scripts de exportación en `export/`, el arnés de benchmark en `scripts/` y los registros en `results/`. El modelo base original es Qwen/Qwen3.8-Flash-Next, con 48 capas, 512 expertos (10 activos por token), Gated DeltaNet + atención dispersa y embeddings de n-gramas (engram).

Su relevancia es práctica: demuestra una aceleración medida de 1,95x en tokens/s de decodificación (74,75 frente a 38,25 tok/s) con thinking activado sobre una Radeon 8060S con 96 GB de memoria unificada dedicada a GPU, en un único prompt de 256 tokens. Es la variante entrenada con Quark del repositorio `amd/Qwen3.8-Flash-Next-DFlash2-Quark-hip-ep`, que usa el drafter incoai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 block drafter: 5 capas decoder con convoluciones causales dinámicas agrupadas, condicionado a 5 hidden states del objetivo; atención completa, RoPE theta 1e7, ancho MLP 9728 |
| Parámetros totales | 682 M (drafter); modelo objetivo en `target/` con pesos int4 |
| Parámetros activos | no disponible (el objetivo es MoE con 10 expertos activos por token, pero el drafter no es MoE) |
| Longitud de contexto | no disponible (ventana de borrador: 1 llamada = bloque de 8 = ancla + 7 tokens máscara) |
| Tipos de cuantización | int4 MatMulNBits, bloque 32, activaciones FP16 (W4A16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0, con `LICENSE` y `NOTICE` en el repo) |
| Formato de pesos | ONNX con datos externos (`.onnx` + `.onnx.data`); grafo de drafter de 99 kB y 947,4 MB de pesos |

## Arquitectura y entrenamiento

El drafter es un modelo de block drafting DFlash2: en cada llamada propone hasta 7 tokens con una confianza por token, y un selector de candidatos traza un camino a través de los top-16 candidatos de cada posición. Se condiciona a cinco hidden states del objetivo, leídos tras las capas 1, 12, 23, 34 y 43, cada uno a través del mezclador final de hyper-connection del objetivo (4 streams). El vocabulario de borrador es el completo del objetivo, 248.320 tokens (`dflash2_b8.onnx`), con una variante de 65.536 tokens (`dflash2_b8_v64k.onnx`).

Se entrenó con AMD Quark sobre respuestas en modo thinking del objetivo, en la revisión `a7dd0b858ff2` de `amd/Qwen3.8-Flash-Next-Quark-DFlash2-Thinking-On-Full-Vocab`. Frente al drafter incoai del repositorio hermano, este tiene 682 M parámetros frente a 603 M, MLP de 9728 frente a 7680, RoPE theta 1e7 frente a 1e4, atención completa frente a ventana deslizante de 2.048 tokens, y lee capas distintas (1/12/23/34/43 frente a 5/15/25/35/45). El grafo `target/text_spec.onnx` añade 30 nodos (el mezclador clonado en 5 capas). Los scripts de exportación y el arnés son los mismos, con las claves `--tap-finalmix` y `rope_theta` añadidas. No se informa del número de tokens de entrenamiento ni de si hubo RLHF o DPO.

## Capacidades

- Decodificación especulativa greedy por bloques de hasta 7 tokens con confianza por token, para Qwen3.8-Flash-Next con thinking activado.
- Selección de candidatos mediante traza de un camino entre los top-16 candidatos por posición.
- Ejecución en ONNX Runtime con el execution provider hip-ep (modo estricto `HIPDNN_EP_STRICT=1`, donde una sesión falla en lugar de ejecutar un nodo en CPU).
- Hiperparámetros separados para thinking on (`dflash2:7:t0.5:b`) y thinking off (`dflash2:7:t0.6/0.65/0.7/0.8/0.8/0.8/0.9:b`).
- Incluye el modelo objetivo completo, el grafo de avance de estado y el tokenizador, de modo que el pipeline funciona con una sola descarga.
- No es un modelo de chat ni de generación autónoma: no tiene capacidades de tool calling, agentes, visión ni audio documentadas.

## Casos de uso

- Aceleración de inferencia local en Strix Halo: desplegar el pipeline completo en una Ryzen AI Max con 96 GB de memoria unificada dedicada a GPU y obtener 1,95x de tokens/s en decodificación con thinking activado, sin depender de GPU discretas.
- Servicio de razonamiento en producción con presupuesto de latencia ajustado: usar el drafter para reducir el tiempo por token en respuestas con cadena de pensamiento, donde la decodificación es el cuello de botella.
- Evaluación de técnicas de decodificación especulativa: el repositorio incluye `export/`, `scripts/` y `results/` con registros crudos, lo que permite reproducir y comparar variantes de drafter (Quark frente a incoai) en el mismo arnés.
- Integración en aplicaciones ONNX Runtime existentes: al ser un grafo ONNX con datos externos y execution provider hip-ep, se puede insertar en pipelines que ya usan ONNX Runtime en Windows 11 sin cambiar de framework.
- Investigación sobre feature tapping en modelos híbridos: los grafos de control `target/text_spec_premix.onnx` y `target/text_spec_mean.onnx` permiten estudiar el efecto de leer las capas como pre-mix de atención de la capa siguiente o como media de los 4 streams.
- Prototipado de asistentes con thinking en entornos de memoria unificada: el pipeline autocontenido (126 GB) simplifica la puesta en marcha de un asistente de razonamiento local sin gestionar descargas separadas de objetivo y borrador.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Velocidad de decodificación con thinking on | 74,75 tok/s frente a 38,25 tok/s en decodificación simple (1,95x) |
| Condición del benchmark | un prompt, 256 tokens, Radeon 8060S (gfx1151), 96 GB de memoria dedicada a GPU, Windows 11, hip-ep en modo estricto |
| Caso de respuesta con apertura casi empatada | 1,78x |
| Thinking off | 1,63x |
| Spec-Bench | no ejecutado |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; las únicas cifras son de velocidad de decodificación.

## Requisitos de hardware

- Hardware de referencia: AMD Radeon 8060S iGPU (gfx1151, Strix Halo) con 128 GB de memoria unificada, de los cuales 96 GB dedicados a la GPU, sobre Windows 11.
- VRAM estimada: no disponible como cifra aislada; el repositorio completo ocupa 126,0 GB y los pesos del drafter suman 947,4 MB (o 684,7 MB en la variante de vocabulario 64k).
- GPU recomendadas: iGPU AMD Ryzen AI Max (Strix Halo) con execution provider hip-ep; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el pipeline está diseñado para memoria unificada de 128 GB; no hay datos de ejecución en GPU de consumo con VRAM discreta.
- Opciones de despliegue: ONNX Runtime con hip-ep (modo estricto opcional); los grafos se ejecutan con `target/text_spec.onnx` como `--target` y el drafter como modelo borrador.
- Latencia y throughput: 74,75 tok/s con thinking on y 38,25 tok/s en decodificación simple, medidos en el hardware de referencia con un prompt de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Quark-trained, hip-ep) | 682 M (drafter) | no disponible | 1,95x con thinking on; 1,63x con thinking off | qwen-community-1.0 | Hugging Face, ONNX |
| amd/Qwen3.8-Flash-Next-DFlash2-Quark-hip-ep (revisión 2, drafter incoai) | 603 M (drafter) | ventana deslizante de 2.048 tokens | no disponible en la información | qwen-community-1.0 | Hugging Face, ONNX |
| amd/Qwen3.8-Flash-Next-Quark-DFlash2-Thinking-On-Full-Vocab | no disponible | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (objetivo original) | 48 capas, 512 expertos, 10 activos | no disponible | no disponible | qwen-community-1.0 | Hugging Face |

## Limitaciones y advertencias

- Solo sirve para decodificación especulativa greedy del objetivo con thinking activado; no es un modelo utilizable de forma independiente.
- Las cifras de aceleración provienen de un único prompt de 256 tokens; no hay evaluación con Spec-Bench ni con cargas diversas, y el propio autor reporta variación (1,78x) cuando la respuesta toma la otra de dos aperturas casi empatadas.
- Requiere el execution provider hip-ep y hardware AMD Strix Halo; en modo estricto, cualquier nodo no soportado hace fallar la sesión en lugar de caer a CPU.
- El rendimiento con thinking off (1,63x) es inferior y usa hiperparámetros distintos.
- Licencia Qwen Community License 1.0: hay que revisar `LICENSE` y `NOTICE` antes de uso comercial, ya que no es una licencia permisiva estándar y el drafter y el objetivo comparten licencia.
- El tamaño del repositorio (126,0 GB) impone requisitos de almacenamiento y descarga considerables.
- No hay información sobre idiomas soportados, sesgos ni tasas de alucinación; al ser un borrador validado por el objetivo, el riesgo de alucinación recae en el modelo objetivo.
- La model card está truncada en la información proporcionada, por lo que pueden faltar detalles de configuración y resultados.

## Enlaces

- Hugging Face: https://huggingface.co/amd/Qwen3.8-Flash-Next-DFlash2-Quark-trained-hip-ep
- Modelo base (checkpoint fuente del drafter): https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-DFlash2-Thinking-On-Full-Vocab
- Repositorio hermano con drafter incoai: https://huggingface.co/amd/Qwen3.8-Flash-Next-DFlash2-Quark-hip-ep
- Pesos del objetivo: https://huggingface.co/amd/Qwen3.8-Flash-Next_gpuep_1.0_gpu_128
- Modelo objetivo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Colección hip-ep speculators: https://huggingface.co/collections/amd/hip-ep-speculators-6ad8617cb41b5e7b389b0333
- Documentación de AMD Quark: https://quark.docs.amd.com

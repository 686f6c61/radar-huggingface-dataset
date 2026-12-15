# jamessmhong/DeepSeek-V4.1-Flash-1214-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt es un paquete de pesos autocontenido en formato `.basalt` para el motor de inferencia Basalt, derivado de los pesos oficiales de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Lo publica el usuario `jamessmhong` y no es un modelo entrenado desde cero: es una conversión y empaquetado del modelo base de DeepSeek en una única pieza de 359,9 GB que integra pesos cuantizados, proyector de visión y un drafter especulativo dentro del mismo fichero.

El modelo subyacente es un transformer de arquitectura MoE (mixture of experts) con atención MLA (multi-head latent attention), hyper-connections y un compresor/indexador de MLA. La conversión emplea cuantización `AD-Q2_K` para los expertos, con capas críticas en `MXFP4` nativo y `Q2_K`/`Q3_K`, y restaura en precisión original las 80 matrices hyper-connection en `F32` y las 27 matrices del compresor/indexador MLA en `BF16`. El contexto declarado alcanza 1.048.576 tokens.

Su relevancia es práctica: permite ejecutar un MoE de gran tamaño en configuraciones de GPU consumer o de gama alta combinadas (por ejemplo, una RTX 5070 Ti de 16 GB más una RTX 3090 Ti de 24 GB en modo peer) con decodificación especulativa, visión dinámica y contexto muy largo, todo desde un único fichero con verificación bit a bit frente a los shards GGUF de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (multi-head latent attention), hyper-connections y compresor/indexador MLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | `AD-Q2_K` (expertos; capas críticas en `MXFP4` nativo y `Q2_K`/`Q3_K`), `Q8_0` (drafter DSpark), `BF16` (proyector de visión y matrices MLA), `F32` (matrices hyper-connection), `Q5_K` (Engram widening de `per_layer_token_embd.weight`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (fichero único autocontenido de Basalt) |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| Tamano del repositorio | 359,9 GB (335,22 GiB) |
| SHA-256 del fichero | `fcc96b3099b66a5e7a4168b43dd64f025397c596fdf75699da3fdab718195256` |
| Libreria | `basalt` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `DeepSeek-V4.1-Flash-1214`: un transformer de tipo mixture-of-experts con atención MLA, hyper-connections (`hc_attn_fn`, `hc_ffn_fn`) y un compresor/indexador MLA. La conversión a `.basalt` no reentrena el modelo; reorganiza y cuantiza los pesos oficiales. En concreto, restaura las 80 matrices hyper-connection en `F32` y las 27 matrices del compresor/indexador MLA en `BF16` directamente desde los pesos oficiales de DeepSeek, evitando la pérdida que introduciría `Q8_0`. También ensancha `per_layer_token_embd.weight` de `Q4_K` a `Q5_K` de forma sin pérdida (0-ULP, `qh=0`, exactitud bit a bit en coma flotante) para que las versiones de Basalt `v0.7.3+` y `v0.8.0+` lo lean de forma nativa con lecturas `O_DIRECT` desde SSD y sin sobrecoste de RAM.

El empaquetado integra además el proyector de visión `mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf` (modo `--vision dynamic`) y un drafter DSpark `Q8_0` para decodificación especulativa (`--spec 5` o `6` por defecto). La conversión se verificó bit a bit frente a los shards GGUF de origen con `tools/convert/convert.py --verify`, y los expertos `AD-Q2_K` proceden de los pesos oficiales sin modificar, con una concordancia top-1 de código del 94,07 %. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (`think=on`) medido en suites de problemas.
- Razonamiento matemático y algorítmico de alta dificultad (suite AIME y algoritmos).
- Capacidad de visión mediante el proyector `mmproj` embebido y `--vision dynamic`.
- Parallel tool calling: la plantilla de chat actualizada de `DeepSeek-V4.1-Flash-1214` está embebida en el fichero.
- Contexto largo de hasta 1.048.576 tokens, con prefill medido a 524.288 tokens de ventana.
- Decodificación especulativa con drafter DSpark `Q8_0` embebido.
- Ejecución multi-GPU en modo peer (Blackwell `sm_120` en solitario, o con segunda tarjeta Ada `sm_89` / Ampere `sm_86`/`sm_80`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de hasta 1.048.576 tokens, manteniendo el contexto de toda la interacción sin truncar.
- Generación de código en producción: soporta parallel tool calling y puede integrarse en pipelines que invocan herramientas o funciones, con una concordancia top-1 de código del 94,07 % en los pesos cuantizados.
- Asistentes de razonamiento matemático: el modo `think=on` resolvió 23/23 problemas en la suite de pensamiento y 10/10 en la suite AIME y algoritmos a temperatura 0, adecuado para tutores o verificadores de problemas.
- Análisis de documentos largos: con contexto de hasta 1M de tokens, sirve para resumir, extraer y responder preguntas sobre libros, expedientes o bases de código completas en una sola pasada.
- Procesamiento de imágenes con visión dinámica: el proyector `mmproj` embebido permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas en el mismo flujo de texto.
- Despliegue en estaciones de trabajo con GPU mixtas: el modo peer permite ejecutar el modelo repartido entre una GPU consumer de 16 GB y una segunda tarjeta de 24 GB, sin spill a SSD, para prototipado e investigación local.
- Agentes multi-paso: la combinación de tool calling paralelo, contexto largo y decodificación especulativa (42,38 tok/s de media) lo hace apto para agentes que encadenan llamadas a herramientas.

## Benchmarks y rendimiento

Datos medidos por el autor con `Basalt v0.7.3` (`-DPEER_AMPERE=ON`), Threadripper 3970X + RTX 5070 Ti 16 GB + RTX 3090 Ti 24 GB en modo peer:

| Metrica | Resultado |
|---|---|
| Prefill en contexto largo (16K) | 2338,92 tok/s |
| Decodificación especulativa (`specbench`, código / json / prosa) | 39,4 / 41,95 / 45,8 tok/s (media 42,38 tok/s) |
| Suite de pensamiento (23 problemas, `think=on`) | 23/23 en 411 s (15.856 tokens) |
| Suite AIME y algoritmos (10 problemas, `temperature=0`, `think=on`) | 10/10 en 852,3 s (41,12 tok/s efectivos) |
| Concordancia top-1 de código (expertos `AD-Q2_K`) | 94,07 % |
| Spill a SSD | Cero con `--gpu 0,1 --gpu-mode peer --max-context 524288 --kv fp8 --vision dynamic --spec 0` en GPU principal de 16 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 359,9 GB (335,22 GiB), por lo que la carga completa exige esa capacidad agregada; el autor demuestra ejecución sin spill a SSD con 16 GB (GPU principal) + 24 GB (segunda GPU) en modo peer usando `--kv fp8` y `--max-context 524288`.
- GPU recomendadas: Blackwell (`sm_120`) en solitario; segunda tarjeta Ada (`sm_89`) o Ampere (`sm_86`/`sm_80`) en modo peer con `--gpu 0,1 --gpu-mode peer`.
- GPU consumer: cabe en configuraciones multi-GPU consumer; el drafter DSpark `Q8_0` embebido (`--spec 5`) funciona en GPU principales de 24 GB o más.
- Opciones de despliegue: motor Basalt `v0.7.3+` / `v0.8.0+` con el fichero `.basalt`; los pesos de origen están disponibles también como GGUF (`AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF`, `AD-Q2_K`).
- Latencia y throughput: prefill de 2338,92 tok/s en 16K; decodificación especulativa de 42,38 tok/s de media; 41,12 tok/s efectivos en la suite AIME.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Basalt (este) | no disponible | 1.048.576 tokens | MIT | `.basalt` (359,9 GB) | Hugging Face (`jamessmhong`) |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base oficial) | no disponible | no disponible | no disponible | pesos oficiales | Hugging Face (`deepseek-ai`) |
| `AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF` (`AD-Q2_K`) | no disponible | no disponible | no disponible | GGUF | Hugging Face (`AtomicChat`) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. No hay datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del modelo base ni de la conversión.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo `think=on` y la temperatura 0 se usaron en las suites de evaluación, pero no hay estudio de tasas de alucinación.
- Idiomas soportados: no disponible; no se declara cobertura multilingüe.
- Restricciones de licencia: licencia MIT declarada en el repositorio; conviene verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial, ya que no se detalla en la información proporcionada.
- La cuantización `AD-Q2_K` introduce pérdida frente a los pesos originales (concordancia top-1 de código del 94,07 %), por lo que tareas sensibles a precisión numérica pueden degradarse.
- El formato `.basalt` es específico del motor Basalt; no es portable a vLLM, llama.cpp u otros runners sin reconversión.
- Requiere GPU Blackwell o configuración multi-GPU peer con tarjetas Ada/Ampere; no está pensado para una única GPU consumer de gama media.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El autor es un usuario individual (`jamessmhong`), no el equipo de DeepSeek; la verificación bit a bit es autoinformada.

## Enlaces

- Hugging Face: https://huggingface.co/jamessmhong/DeepSeek-V4.1-Flash-1214-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de origen: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt

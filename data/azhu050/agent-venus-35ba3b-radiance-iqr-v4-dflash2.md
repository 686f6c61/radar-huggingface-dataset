# azhu050/Agent-Venus-35BA3B-Radiance-IQR-V4-DFlash2

## Resumen

Agent-Venus-35BA3B-Radiance-IQR-V4-DFlash2 es una cuantización comunitaria en formato Radiance (`.rad`) del modelo inclusionAI/Agent-Venus-35BA3B, un fine-tune orientado a agentes de Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del modelo base). La publica el usuario azhu050 y emplea el motor Radiance 2.13.0 junto con las recetas IQR-V4 de StillDeadcode, recalculadas específicamente sobre los pesos de Agent-Venus.

Se distribuye en dos niveles de cuantización: IQ4R (40,52 GiB, orientado a GPUs de 24 GB o más) e IQ3R (37,95 GiB, orientado a 16-20 GB con expertos en memoria jerárquica). Ambos incluyen la torre de visión en BF16 y el modelo borrador DFlash2 (0,51 GiB) para decodificación especulativa, lo que permite ejecutar texto, tool calling, visión y generación acelerada desde un único contenedor.

El interés actual radica en que demuestra que un MoE de 35B con capacidades agénticas y multimodales puede ejecutarse íntegramente en una GPU de consumo de 20 GiB (verificado en RX 7900 XT) mediante una tabla de n-gramas PLE mapeada (19,07 GiB en `fp8_e4m3`) y expertos cuantizados con trellis de 3-4 bits por peso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con mezcla de atención y SSM (trunk con `attn_qg`, `ssm_inz`/`ssm_out`), hyper-connections, tabla PLE de n-gramas por capa y expertos enrutados; según los nombres de tensor del contenedor |
| Parámetros totales | 35B-A3B (35.000 millones totales, 3.000 millones activos, según nomenclatura del modelo base) |
| Parámetros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 204,8K verificado en IQ4R (carga con 2,85 GiB de expertos en RAM); 131K verificado en IQ3R en 100 % VRAM (`131.152` tokens con 1,47 GiB de KV en `i8`) |
| Tipos de cuantización | IQ4R (expertos `u4`, trunk `i8`, PLE `fp8_e4m3`, embeddings BF16) e IQ3R (expertos `u3`/`u4` con capas de borde `u4`, `attn_qg`/`ssm_inz` en `u5`, trunk `i8`, PLE `fp8_e4m3`, embeddings BF16); borrador DFlash2 en `fp4_e2m1` + cabeza `u2` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (se incluye la `LICENSE` original del modelo base) |
| Formato de pesos | Radiance (`.rad`) con receta `.recipe` y `.rad.sha256`; tamaño de repo 84,3 GB |

## Arquitectura y entrenamiento

El modelo base es un fine-tune agéntico de Qwen4-35B-A3B con mezcla de atención y SSM, hyper-connections, un experto compartido (`shexp`) y una tabla de embeddings n-grama PLE por capa (`ple_ngram`, 160.003.584 × 128, capa 1). La torre de visión tiene 27 bloques más un merger y se conserva en BF16 (0,83 GiB). El borrador DFlash2 (`incoai/Qwen4-35B-A3B-DFlash2`) tiene 5 capas y se usa para decodificación especulativa.

La cuantización se generó con `stilldeadcode/radiance:2.13.0` a partir de las recetas `qwen4-35b-a3b-iq4r-v4-df2` y `qwen4-35b-a3b-iq3r-v4-df2`, recalibradas sobre Agent-Venus-35BA3B. La calibración emplea forward passes True-BF16 + E4M3 sobre 448 documentos y 1.338.165 tokens (`calib_v3_768k` + `calib_train_512k`), capturando Hessianos `RADGRAM2` en las 40 capas (trunk, `ffn_down_exps` agrupados y por experto, `ffn_gate_up_exps`). Se protegen en BF16 los 32 expertos super-outliers principales (top-4 en las 8 capas de mayor energía) seleccionados por `trace(X^T X)`. La tabla PLE se ajusta en `fp8_e4m3` con escala 0,005126953125 (absmax verificado 2,296875). IQ3R se construyó con `--reuse` desde IQ4R, de modo que 12.457 pesos (29,99 GiB: PLE, visión, `output.weight`, `shexp`, `attn_k/v/output`, `ssm_out`, super-expertos BF16 y DFlash2) son idénticos byte a byte entre niveles.

## Capacidades

- Generación de texto en modo directo y con modo thinking (el autor probó `enable_thinking: false`; las etiquetas think están soportadas por el modelo base).
- Tool calling nativo con finalización `finish=tool_calls` verificada (prueba con `get_weather`).
- Vision: la torre de visión en BF16 funciona (prueba con un PNG rojo de 16×16 que devolvió `'red'`).
- Decodificación especulativa integrada mediante DFlash2, sin cargar un contenedor adicional.
- Capacidades agénticas multirruida propias del fine-tune Agent-Venus (nombre y tags `agent` del modelo base).
- Multilingüismo: no disponible (los idiomas no se detallan en la información proporcionada).

## Casos de uso

- Agentes de tool calling en local: el nivel IQ3R ejecuta 131K tokens de contexto íntegramente en VRAM de 20 GiB y cierra correctamente `finish=tool_calls`, adecuado para asistentes que llaman a APIs de calendario, clima o bases de datos sin salir de la GPU.
- Automatización con documentos largos: el IQ4R mantiene 204,8K tokens con solo 2,85 GiB de expertos en RAM, útil para resumen y extracción sobre contratos o informes extensos en un equipo de 24 GB.
- Análisis de capturas y formularios: la torre de visión en BF16 permite consultas sobre imágenes (por ejemplo, identificar colores, campos o etiquetas) dentro del mismo contenedor que el modelo de texto.
- Pipelines de codificación asistida: tool calling y modo thinking habilitan agentes que editan ficheros y ejecutan comandos en entornos de desarrollo, con arranque rápido (TTFT 0,14 s en prueba de texto en IQ3R).
- Prototipado en GPUs de consumo: con 11,1 s de carga y 15,78 GiB de pesos en VRAM en IQ3R, cabe en tarjetas de 16-20 GB para investigación sobre agentes y evaluación de cuantizaciones.
- Servicio de alto throughput con decodificación especulativa: el borrador DFlash2 (`fp4_e2m1`) acelera la generación repetitiva; en la prueba de tool calling se alcanzaron 391,6 tok/s en RX 7900 XT.
- Evaluación comparativa de cuantizaciones: los niveles IQ4R e IQ3R comparten 22 GiB idénticos, lo que permite aislar el efecto de bajar los expertos de `u4` a `u3` en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay pruebas de humo del autor en RX 7900 XT 20 GiB (`gfx1100`, 64 GiB RAM, Radiance 2.13.0) con IQ3R:

| Prueba | TTFT | Velocidad | Resultado |
|---|---|---|---|
| Texto (`enable_thinking: false`) | 0,14 s | 128,6 tok/s | Generación correcta |
| Tool calling (`get_weather`) | 0,20 s | 391,6 tok/s | `finish=tool_calls` |
| Visión (PNG rojo 16×16) | 0,21 s | No disponible | `'red'` |

IQ3R cargó en 11,1 s con 0 avisos (`FINDINGS`), 15,78 GiB de pesos en VRAM y 1,47 GiB de KV `i8` para 131.152 tokens. IQ4R cargó con 0 avisos a 131K (16,46 GiB VRAM, 1,90 GiB de expertos en RAM) y a 204,8K (15,50 GiB VRAM, 2,85 GiB en RAM).

## Requisitos de hardware

- IQ4R: 40,52 GiB en disco, orientado a GPU de 24 GB o más (`all_vram`); con 20 GiB funciona dejando 1,90-2,85 GiB de expertos en RAM del host.
- IQ3R: 37,95 GiB en disco, orientado a 16-20 GB con expertos en memoria jerárquica (`expert_tiered`); en RX 7900 XT 20 GiB cabe con 100 % de pesos en VRAM a 131K.
- Memoria del host: los 19,07 GiB de la tabla PLE van mapeados desde disco (verificado `19,07 GiB mapped PLE`); se recomienda almacenamiento rápido y al menos 64 GiB de RAM (configuración probada por el autor).
- GPU probada: RX 7900 XT 20 GiB (`gfx1100`). No hay datos de A100, H100 ni RTX 4090 en la información disponible.
- Despliegue: exclusivamente mediante el motor Radiance (`stilldeadcode/radiance:2.13.0`, `rad-convert`, `libquant.so`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: únicamente los resultados de la tabla anterior en IQ3R sobre RX 7900 XT; sin datos para IQ4R.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Radiance IQR-V4-DFlash2 (este) | 35B totales / 3B activos | 131K-204,8K | Radiance (`.rad`), 40,52/37,95 GiB | Apache-2.0 | Incluye visión BF16 y borrador DFlash2 |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos | No disponible | Pesos originales (no especificado) | Apache-2.0 | Modelo base sin cuantizar; sin borrador |
| incoai/Qwen4-35B-A3B-DFlash2 | No disponible | No disponible | No disponible | No disponible | Borrador especulativo de 5 capas; se incluye en este contenedor |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | No disponible | No disponible | Recetas IQR-V4 | No disponible | Origen de las recetas `iq4r`/`iq3r` v4 con DFlash2 |

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados: se desconoce la degradación exacta de IQ4R e IQ3R frente al modelo base BF16.
- IQ3R cuantiza parte de `ffn_gate_up_exps` a `u3` con un error relativo medio de 0,1439, lo que puede afectar a tareas sensibles a precisión.
- La tabla PLE ocupa 19,07 GiB mapeados desde disco: sin almacenamiento rápido la carga y el acceso pueden penalizar la latencia.
- El despliegue está atado al motor Radiance 2.13.0; no se documenta compatibilidad con otros runtimes.
- Idiomas soportados no disponibles: conviene validar el comportamiento en castellano antes de producción.
- Riesgo de alucinación propio de un MoE de 35B sin datos de evaluación; las pruebas del autor son de humo y de una sola vuelta.
- Licencia Apache-2.0 permite uso comercial, pero las recetas y el motor Radiance se distribuyen por separado: hay que revisar sus términos en el repositorio del proyecto.
- La verificación solo cubre una GPU AMD (RX 7900 XT, `gfx1100`); el rendimiento en CUDA no está documentado.
- Contenedor único de ~38-41 GiB: requiere descargar el repositorio completo (84,3 GB) para usar ambos niveles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azhu050/Agent-Venus-35BA3B-Radiance-IQR-V4-DFlash2
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Borrador especulativo DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor Radiance: https://radiance.stilldeadco.de/
- Recetas IQR-V4: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Perfil de StillDeadcode: https://huggingface.co/StillDeadcode

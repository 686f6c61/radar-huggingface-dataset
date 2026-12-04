# Dankpaws/Hy4-flash-DankAttn-v4-h128-w6

## Resumen

Hy4-flash-DankAttn-v4-h128-w6 es un paquete de pesos pre-cuantizados y reempaquetados del modelo tencent/Hy4-flash, preparado por el desarrollador independiente Dankpaws para su motor de inferencia DankAttn sobre Apple Silicon con Metal 4. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada del checkpoint base de Tencent, re-quantizada a 4 y 6 bits con GPTQ calibrado y rotacion Walsh-Hadamard por bloques, y empaquetada en el formato propietario `pack-*.bin` del motor DankAttn.

El modelo base es un transformer de tipo Mixture of Experts con 42 capas, 512 expertos enrutados con top-16, e incluye un codificador de vision SigLIP2, un drafter especulativo DFly2 de 5 capas y una tabla n-grama Engram de gran tamano para decodificacion especulativa. El paquete ocupa 129,5 GB en el repositorio de Hugging Face, de los cuales unos 82 GB son shards de pesos y 36,9 GiB corresponden a la tabla Engram cuantizada en `u4_g32`.

Su relevancia es acotada pero concreta: demuestra que es posible servir un modelo MoE de gran escala con vision y decodificacion especulativa en un Mac de 128 GB de memoria unificada, alcanzando velocidades de prefill de 1.718 tok/s y decodificacion especulativa de hasta 358,7 tok/s en cargas de edicion. El precio es una dependencia total del motor DankAttn: los pesos no cargan en Transformers, MLX ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas, 512 expertos enrutados, top-16) con encoder de vision SigLIP2 y drafter especulativo DFly2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (512 expertos, top-16) |
| Longitud de contexto | 32k (single-slot), 128k, hasta 384k-512k en configuracion multi-lane |
| Tipos de cuantizacion | W4g64 (moe_gu), W4g128 + H128 (moe_dn, 38 capas), W6g128 + H128 (capas L1, L40, L41), W8g128 (attention gate/o, capas densas, shared experts, lm_head, vision), W6g128 (drafter), bf16 (embeddings), f32 (norms, biases, sinks), u4_g32 (tabla Engram) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia propia de Tencent, no OSI) |
| Formato de pesos | `pack-*.bin` propietario de DankAttn (no compatible con safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 42 capas con 512 expertos enrutados y activacion top-16, complementado por capas densas y expertos compartidos. El paquete incorpora ademas un encoder de vision SigLIP2 (`pack-12.bin`, W8g128) para entrada multimodal, un drafter especulativo DFly2 de 5 capas con LatentMoE y atencion convolucional (`pack-11.bin`, o la variante de 1024 dimensiones `DFly2-B6` en la revision `dfly2-b6`), y una tabla Engram n-grama de 660.006.416 filas por 96 dimensiones que se transmite desde SSD bajo demanda con una cache de filas lock-free de 128 MB.

La innovacion tecnica principal es la combinacion de cuantizacion GPTQ calibrada con 16k muestras, rotacion Walsh-Hadamard por bloques de 128 (`H128`) aplicada a las proyecciones `moe_dn` de 38 capas, y un esquema de decodificacion especulativa verificada bit a bit. El paquete declara paridad exacta entre verificacion multi-fila y decodificacion de una fila (`vtest`, `ntest 4`, `jtest 4` con cero diferencias de logits). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo, con cargas de trabajo especificas documentadas (`chat_code_high`, `chat_code_no_think`).
- Modo de razonamiento explicito con etiquetas think, segun la carga `chat_code_high` frente a `chat_code_no_think`.
- Vision: el paquete incluye el encoder SigLIP2, por lo que el modelo base es multimodal.
- Edicion de documentos y respuestas sobre documentos largos (`edit_spec`, `qa_doc`).
- Decodificacion especulativa con drafter DFly2 y verificacion bit-exacta.
- Servicio multi-lane: hasta 4 carriles concurrentes con una ranura principal de 384k-512k y tres ranuras laterales de 16k-32k.
- API compatible con OpenAI servida por DankAttn en el puerto 8341.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac de 128 GB: el modelo puede generar y editar codigo con el modo de razonamiento activado, alcanzando 91,2 tok/s en `chat_code_high` y 118,3 tok/s en `chat_code_no_think` en un M5 Ultra, sin enviar codigo a servicios en la nube.
- Edicion de documentos largos: la carga `edit_spec` alcanza 358,7 tok/s con coincidencia greedy exacta 400/400, lo que lo hace adecuado para tareas de reescritura y parcheo de ficheros de gran tamano con contexto de hasta 64k tokens.
- Preguntas y respuestas sobre documentacion: la carga `qa_doc` rinde a 163,7 tok/s, apropiada para asistentes internos que consultan manuales y bases de conocimiento con contexto extendido.
- Servicio multi-usuario en estacion de trabajo: con 4 carriles concurrentes y `HY4_SIDE_LANES=3`, puede atender a varios desarrolladores simultaneamente mediante la API compatible con OpenAI en el puerto 8341.
- Procesamiento multimodal local: con el encoder SigLIP2 incluido, puede describir capturas, diagramas o documentacion escaneada sin salir del equipo.
- Prototipado e investigacion en quantizacion: el paquete publica metricas de KL frente a bf16 (0,293 en wikitext-2, 0,0481 en ids96) y pruebas de bit-exactitud, lo que lo convierte en una referencia util para estudiar el impacto de W4/W6 con rotacion Hadamard en modelos MoE.
- Despliegue de inference en macOS como daemon: `dankattn serve hy4 start` y `smoke` permiten integrarlo en flujos de trabajo locales con arranque en segundo plano.

## Benchmarks y rendimiento

Resultados declarados por el autor en un Apple M5 Ultra con `HY4_QOS=1` y el pack `pack-v4-h128-w6`:

| Carga | Resultado | Notas |
|---|---|---|
| Prefill (12.272 tok) | 1.718 tok/s GPU (1.711 wall) | `wht128` 3,08 ms/chunk (0,5%) |
| Prefill (65.520 tok, `HY4_CAP=131072`) | 1.707 tok/s GPU (1.704 wall) | fd Engram de prefill con `F_NOCACHE` |
| Decode 1 fila (12k / 64k) | 19,85 / 20,28 ms GPU | Single-lane |
| Verify 5 / 8 / 16 filas (12k) | 28,30 / 33,74 / 44,94 ms GPU | Bit-identico a decode de 1 fila |
| Verify 5 / 8 / 16 filas (64k) | 28,00 / 32,58 / 42,14 ms GPU | Bit-identico a decode de 1 fila |
| Especulacion single-lane (`ids12k` / `chat_code` / `edit_spec` / `qa_doc`) | 157,1 / 120,1 / 358,7 / 163,7 tok/s wall | Coincidencia greedy exacta 400/400; 0,58-0,95 ms/rd |

Comparativa de la revision `dfly2-b6` frente a `main`:

| Carga | `main` | `dfly2-b6` | Delta |
|---|---|---|---|
| `chat_code_high` (T=0,9, 400 tok) | 91,2 tok/s | 95,3 tok/s (400/400 exacto) | +4,5% |
| `chat_code_no_think` (T=0,9, 400 tok) | 118,3 tok/s | 119,9 tok/s (400/400 exacto) | +1,4% |
| `jtest` greedy 4 carriles | 210,1 tok/s | 215,0 tok/s (0 diff) | +2,3% |
| `jtest` T=0,9 4 carriles | 205,9 tok/s | 208,9 tok/s (0 diff) | +1,5% |
| RAM de pesos wired | 87,4 GB | 86,6 GB | -0,8 GB |

Calidad frente a la referencia bf16 de `tencent/Hy4-flash`:

| Evaluacion | KL medio | Top-1 |
|---|---|---|
| wikitext-2 (24 x 512 tok, 12.288 posiciones) | 0,293 (mediana 0,071) | 81,9% |
| ids96 | 0,0481 | 92,7% |
| calib2048 | 0,0730 (max KL 13,03) | 89,9% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Apple Silicon con Metal 4 y `MetalPerformancePrimitives`; probado en M5 Ultra.
- Memoria unificada: 87,4 GB de pesos mapeados (86,6 GB wired con `dfly2-b6`) mas 5,0-6,5 GB de estado GPU wired para 4 carriles concurrentes, o 1,00 GB de estado a 32k single-slot (1,83 GB a 128k).
- Recomendado un Mac de 128 GB o mas para servicio multi-lane completo. Con 96 GB funciona usando `HY4_CAP=393216 HY4_SIDE_LANES=3 HY4_SIDE_CAP=16384` en `dfly2-b6` o limites de contexto menores.
- Almacenamiento: 119 GB en SSD NVMe local rapido (unos 82 GB de shards de pesos mas 36,9 GiB de `engram.bin`).
- Puede requerir elevar el limite de memoria wired de macOS: `sudo sysctl iogpu.wired_limit_mb=90112`.
- Opciones de despliegue: exclusivamente el motor DankAttn (`v2026.11.25+` para `moe_dn_had: 128` y Engram `u4_g32`; `v2026.11.26+` para la rama `dfly2-b6`). No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni MLX.
- Throughput estimado: prefill de 1.707-1.718 tok/s; decodificacion especulativa de 120-359 tok/s segun carga; 210-215 tok/s en `jtest` de 4 carriles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-DankAttn-v4-h128-w6 | MoE 42 capas, 512 expertos top-16 (total no disponible) | 32k-512k segun configuracion | `pack-*.bin` / DankAttn (Apple Silicon) | tencent-hy-license | Hugging Face, 0 descargas |
| tencent/Hy4-flash (base bf16) | MoE 42 capas, 512 expertos top-16 | no disponible | safetensors / Transformers | tencent-hy-license | Hugging Face |
| Dankpaws/Hy4-flash-DankAttn-g64-gptq-v3 | Mismo modelo base | no disponible | `pack-*.bin` / DankAttn | tencent-hy-license | Hugging Face (pack legacy con Engram FP8) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor DankAttn: los pesos no cargan en Transformers, MLX ni llama.cpp, lo que limita su portabilidad y su uso en infraestructura distinta de Apple Silicon.
- Requiere hardware muy especifico: Apple Silicon con Metal 4 y al menos 96-128 GB de memoria unificada; no es desplegable en GPU NVIDIA o AMD.
- La licencia `tencent-hy-license` no es de codigo abierto y puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base antes de cualquier despliegue productivo.
- La cuantizacion introduce degradacion medible: KL medio de 0,293 en wikitext-2 con 81,9% de top-1, y un maximo de KL de 13,03 en calib2048, lo que indica divergencias puntuales en algunas posiciones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor es un desarrollador independiente: no hay validacion externa ni soporte garantizado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento en tool calling del modelo base.
- La tabla Engram se transmite desde SSD bajo demanda, por lo que el rendimiento depende de la velocidad del almacenamiento local; un SSD lento degradara la latencia.
- El ajuste del limite de memoria wired de macOS requiere privilegios de administrador y puede afectar a la estabilidad del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dankpaws/Hy4-flash-DankAttn-v4-h128-w6
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Pack legacy con Engram FP8: https://huggingface.co/Dankpaws/Hy4-flash-DankAttn-g64-gptq-v3
- Repositorio del motor DankAttn: https://github.com/Dankpaws/DankAttn
- Script de instalacion: https://raw.githubusercontent.com/Dankpaws/DankAttn/main/install.sh

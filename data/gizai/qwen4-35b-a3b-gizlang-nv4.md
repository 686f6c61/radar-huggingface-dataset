# gizai/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es un paquete multimodal preconvertido en formato Vok del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos y vision tower nativa. Lo publica el usuario gizai sobre el runtime Vok (vok >= 0.4.6) e incorpora dos drafters para decodificacion especulativa sin perdida: DFlash-2 (por defecto, 396 MB) y el MTP nativo de Qwen4 (503 MB), ademas de un `--script-guard` activado por defecto para evitar fugas de caracteres chinos entre sistemas de escritura.

El repo ofrece tres ramas de cuantizacion: `fp4` (34,15 GB, experts y linears en FP4 E2M1 con escalas de bloque E4M3 y cabeza FP8), `cb3` (20,3 GB, experts en codebook de 3 bits con backbone FP4) y `fp8` (49,79 GB, linears y cabeza en FP8 E4M3). La relevancia practica esta en que permite ejecutar un MoE de 35B con vision en GPUs consumer de 8-16 GB mediante tiering VRAM/RAM, algo inviable con el modelo base en precision completa.

El punto critico es la compatibilidad: los pesos usan el layout safetensors de Vok (`quant_method: gizstack` en el config.json publicado) y no son cargables directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`; solo se sirven con el runtime `vok`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower nativa (familia Qwen4) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de despliegue usan `--context 8192`) |
| Tipos de cuantizacion | FP4 (E2M1 + escalas E4M3), codebook 3-bit (`cb3`), FP8 E4M3; n-grams Q4_0 o Q2_0; KV cache 4-bit u 8-bit |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | Apache-2.0 (pesos, toolchain y `@vok/llm`) |
| Formato de pesos | Safetensors con layout Vok (`quant_method: gizstack`); no compatible con transformers, vLLM, SGLang ni llama.cpp |

Ramas publicadas:

| Rama | Tamano de descarga | Hardware minimo | Precision |
|---|---:|---|---|
| `fp4` (`main`) | 34,15 GB (31,8 GiB) | 8-32 GB+ VRAM, 32 GB+ RAM | FP4 experts/linears, FP8 head, n-grams Q4_0 (11,52 GB) |
| `cb3` | 20,3 GB (18,9 GiB) | 12-16 GB VRAM, 16-24 GB RAM | Codebook 3-bit experts, backbone FP4, FP8 head, n-grams Q2_0 (6,4 GB) |
| `fp8` | 49,79 GB (46,4 GiB) | 48-96 GB VRAM | FP8 E4M3 linears y head, n-grams Q4_0 (11,52 GB) |

Artefactos adicionales empaquetados: `drafter/` (DFlash-2, 396 MB), `mtp/` (MTP nativo, 503 MB) y `visual.safetensors` (893 MB, carga bajo demanda, omitible con `--no-vision`). Solo el drafter seleccionado se carga en VRAM.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos por token, mas una torre de vision nativa que lo convierte en un modelo vision-language. El repo es una conversion y empaquetado del modelo base Qwen/Qwen4-35B-A3B y del derivado RadixArk/Qwen4-35B-A3B-Dflash2, no un entrenamiento nuevo; la model card no detalla el corpus de preentrenamiento, el numero de tokens ni si hubo RLHF o DPO.

Las innovaciones tecnicas destacables estan en la capa de inferencia: decodificacion especulativa con dos drafters alternativos (DFlash-2 por defecto, MTP nativo con `--draft mtp`, o modo autoregresivo puro con `--drafts 0`), cuantizacion mixta por componente (experts en FP4 o codebook de 3 bits, cabeza en FP8, n-grams en Q4_0/Q2_0), tiering automatico VRAM/RAM con KV cache de 4 u 8 bits, y un `--script-guard` activado por defecto que bloquea la fuga de caracteres chinos entre sistemas de escritura. El runtime expone endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`, `/v1/models`), Anthropic nativo (`/v1/messages`, con configuracion automatica de Claude Code via `vok connect claude`) y MCP (`/mcp`), ademas de `/monitor` y liberacion de VRAM con `POST /v1/sleep` y `/v1/wake`.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto configurable.
- Razonamiento multimodal image-text-to-text mediante la torre de vision (`pipeline_tag: image-text-to-text`).
- Tool calling y function calling, con etiquetas de la model card para integracion en flujos de agentes.
- Soporte de agentes y razonamiento multi-paso mediante endpoints MCP y compatibilidad OpenAI/Anthropic.
- Capacidades multilingues: ingles, chino, coreano, japones y multilingue general.
- Decodificacion especulativa con DFlash-2 y MTP nativo para acelerar la generacion.
- Modo de liberacion de VRAM en caliente (`/v1/sleep`, `/v1/wake`) para compartir GPU con otros procesos.
- Concurrencia por slots configurable (`--slots`) y KV cache cuantizado a 4 u 8 bits.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles, chino, coreano y japones con slots concurrentes configurables (hasta 64 en una RTX 5090) y KV cache de 8 bits, lo que permite atender varias sesiones simultaneas en una sola GPU.
- Analisis de documentos e imagenes: al ser image-text-to-text con torre de vision nativa, puede procesar capturas, diagramas o formularios junto con texto; `--no-vision` permite desactivar la torre cuando no se necesita y ahorrar 893 MB de VRAM.
- Agentes autonomos con herramientas: los endpoints MCP (`/mcp`) y la compatibilidad con OpenAI y Anthropic permiten conectar el modelo a servidores de herramientas y a Claude Code sin adaptadores propios.
- Despliegue en estaciones de trabajo con GPU consumer: la rama `cb3` (20,3 GB) cabe en 12-16 GB de VRAM con tiering a RAM, y la rama `fp4` corre en una RTX 4090 de 24 GB con 4 slots al 100% en VRAM.
- Inferencia en portatiles: con una RTX 4060 Laptop de 8 GB y 28 GB de RAM libre, la configuracion `--slots 2 --context 8192 --kv 4 --rows 512` reporta 19-23 tok/s en chat individual con DFlash-2.
- Servicio de codigo asistido en local: la compatibilidad Anthropic (`/v1/messages`) y el comando `vok connect claude` permiten sustituir el backend de un asistente de codigo por este modelo en un servidor local con `--api-key`.
- Reutilizacion del drafter en finetunes: cualquier finetune de Qwen4 en safetensors o GGUF puede convertirse con `vok convert --weights fp4 --head fp8 --ngrams 4` y servirse con el drafter de este repo (`--drafter`), acelerando modelos derivados sin entrenar uno nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo enlaza graficas de velocidad de VokBench con comparativas entre motores (Basalt, llama.cpp, vLLM, SGLang, Strata, MLX) por GPU.

Datos de rendimiento disponibles en la model card:

| Escenario | Dato |
|---|---|
| RTX 4060 Laptop 8 GB, 28 GB RAM libre, `--slots 2 --context 8192 --kv 4 --rows 512` | 19-23 tok/s en chat individual con DFlash-2 |
| RTX 4090 24 GB, `--slots 4 --kv 8` | 100% residente en VRAM a 4 slots |
| RTX 5090 32 GB, `--slots 64 --kv 8` | Alta concurrencia residente en VRAM |
| Demo en video | 1,0x tiempo real en RTX 5090, RTX 4070 Ti SUPER de 16 GB, Strix Halo y RTX 4060 Laptop de 8 GB |

## Requisitos de hardware

- VRAM estimada: 8-32 GB+ para `fp4` con tiering VRAM/RAM; 12-16 GB para `cb3`; 48-96 GB para `fp8` (PRO 6000, H100/H200, L40S o multi-GPU).
- GPU recomendadas: RTX 5090 (32 GB) para alta concurrencia, RTX 4090 (24 GB) para 4 slots residentes, RTX 4070 Ti SUPER o 5080 (16 GB) con tiering y KV de 4 bits, RTX 4060 Laptop (8 GB) con configuracion reducida.
- Cabe en GPU consumer: si, desde una RTX 4060 Laptop de 8 GB con 28 GB de RAM libre; tambien verificado en AMD Strix Halo (Radeon 8060S, `gfx1151`, ROCm UMA) y Apple Silicon M4 Pro de 48 GB via Metal.
- Multi-GPU: sharding por pipeline con `--device gpu:0,1` (por ejemplo, 2x 16 GB con `--slots 16 --reserve 1G`); `--gpus` ejecuta replicas.
- Opciones de despliegue: exclusivamente el runtime `vok >= 0.4.6` (`vok serve`, `vok chat`, `vok convert`), disponible para Linux x86-64 y ARM64, macOS Apple Silicon e Intel, y Windows x64. No es cargable por vLLM, SGLang, llama.cpp ni transformers.
- Latencia y throughput: 19-23 tok/s en RTX 4060 Laptop de 8 GB con DFlash-2; el resto de cifras solo aparecen en las graficas de VokBench, sin valores numericos en la informacion proporcionada.
- RAM: 32 GB+ para `fp4`; 16-24 GB para `cb3`. Por debajo de 32 GB de RAM se recomienda la rama `cb3` o un modelo menor como vok-sh/Qwen3.5-9B-Vok-Q4 (7,43 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 (`fp4`) | 35B totales / 3B activos | No disponible | Safetensors Vok, solo runtime `vok` | Apache-2.0 | Hugging Face, 1.308 descargas, 12 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Safetensors estandar | Apache-2.0 | Hugging Face (modelo base referenciado) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | No disponible | Safetensors estandar | No disponible | Hugging Face (modelo base referenciado) |
| vok-sh/Qwen3.5-9B-Vok-Q4 | 9B | No disponible | Safetensors Vok, runtime `vok` | No disponible | Hugging Face, 7,43 GB |

La comparativa se limita a los modelos referenciados en la model card; no hay datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos no se cargan en transformers, vLLM, SGLang ni llama.cpp; cualquier despliegue exige el runtime `vok >= 0.4.6`, lo que ata la infraestructura a un ecosistema concreto.
- El config.json publicado declara `quant_method: gizstack`, mientras que una conversion nueva con `vok convert` escribe `vok`; hay que verificar la coherencia al migrar checkpoints.
- Riesgo de fuga de caracteres chinos entre sistemas de escritura, mitigado con `--script-guard` activado por defecto; desactivarlo reintroduce el problema.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados en la informacion disponible.
- Idiomas: la model card declara ingles, chino, coreano, japones y multilingue; no se menciona soporte explicito de castellano.
- La cuantizacion a FP4 y codebook de 3 bits puede degradar la precision frente al modelo base; no se aportan mediciones de esa perdida.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir tamano de pesos ni VRAM.
- La licencia Apache-2.0 cubre pesos, toolchain y `@vok/llm`, pero no se detallan restricciones adicionales de los modelos base referenciados.
- En hosts con menos de 32 GB de RAM, `fp4` no es viable; hay que usar `cb3` o un modelo menor.
- El repo ocupa 94,4 GB en total por incluir las tres ramas de cuantizacion y los artefactos de drafter y vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base con drafter DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paquete Vok de referencia (ramas fp4, cb3, fp8): https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4
- Rama fp4: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4/tree/fp4
- Rama cb3: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4/tree/cb3
- Rama fp8: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4/tree/fp8
- Modelo alternativo menor: https://huggingface.co/vok-sh/Qwen3.5-9B-Vok-Q4
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalador de Vok: https://vok.sh/install
- Paquetes de Vok: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- VokBench del modelo: https://bench.vok.sh/models/qwen4-35b-a3b
- Grafica de velocidad: https://vok.sh/vokbench/qwen4-35b-a3b.svg
- Demo en video: https://youtu.be/SxB13uQ-HUg

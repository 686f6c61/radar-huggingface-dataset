# AXERA-TECH/Qwen3.5-2B-AX8860-llama.cpp

## Resumen
AXERA-TECH/Qwen3.5-2B-AX8860-llama.cpp es una adaptacion para inferencia en placas AX8860 y AX8860P de Qwen3.5-2B, un modelo multimodal de 1,94 mil millones de parametros desarrollado por Alibaba Qwen. El repositorio empaqueta los pesos en formato GGUF (q8_0, 1,93 GiB) junto con el encoder visual en BF16 (640 MiB) y binarios ARM64 de llama.cpp compilados contra el backend NPU ggml-axera, de modo que toda la ejecucion ocurre en la NPU sin retorno a CPU.

La relevancia practica del modelo radica en su perfil de despliegue: 2B de parametros con ventana de 32K tokens, vision nativa, decodificacion especulativa MTP integrada en el propio GGUF (sin fichero draft adicional) y soporte de 8 peticiones concurrentes con 506 tok/s agregados en 4 nucleos NPU. La arquitectura combina capas de atencion lineal tipo Gated DeltaNet con capas de atencion completa Gated Attention, lo que reduce el coste de atencion frente a un transformer denso convencional.

El modelo es relevante ahora porque demuestra que un modelo de razonamiento multimodal de ultima generacion puede ejecutarse en inteligencia de borde con 4,4-5,6 GiB de memoria CMM, un perfil adecuado para placas industriales o camaras inteligentes donde no hay GPU disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion lineal Gated DeltaNet + atencion completa Gated Attention, con encoder visual multimodal y capa MTP de prediccion multiple de tokens |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (configuracion por defecto del servicio) |
| Tipos de cuantizacion | Q8_0 (8-bit estandar GGUF, 1,93 GiB); se menciona como referencia de rendimiento una configuracion de 4-bit tipo NVFP4, sin pesos publicados para ella |
| Idiomas soportados | Chino y ingles (segun etiquetas de la model card); el resto no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | GGUF (llama.cpp): qwen3.5-2b-q8_0.gguf y mmproj-Qwen3.5-2B-BF16.gguf |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3.5-2B: combina capas de atencion lineal Gated DeltaNet con capas de atencion completa Gated Attention, un esquema hibrido que reduce el coste de atencion en secuencias largas frente a un transformer denso. Incorpora ademas un encoder visual multimodal nativo y una capa MTP (multi-token prediction) que actua como borrador interno para decodificacion especulativa sin necesidad de un modelo draft externo.

No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el procedimiento de ajuste (RLHF, DPO, etc.) de Qwen3.5-2B. La contribucion especifica de AXERA-TECH consiste en el empaquetado GGUF con pesos MTP embebidos, la cuantizacion Q8_0 con KLD medio de 0,0095 sobre WikiText-2 respecto al modelo original, los binarios ARM64 de llama.cpp con backend NPU ggml-axera (commit 4206a7744) y los scripts de arranque, afinidad de nucleos y benchmark.

## Capacidades
- Generacion de texto en chino e ingles con razonamiento multi-turno.
- Comprension de imagenes (pipeline image-text-to-text) mediante el encoder visual BF16, con lectura de texto impreso en imagen (OCR) a resolucion MT=768.
- Soporte de decodificacion especulativa MTP integrada: se activa con `--spec-type draft-mtp` y no requiere fichero draft adicional.
- Atencion a contexto largo de 32K tokens, con modo de concurrencia de 8 peticiones (`-np 8 -c 32768`).
- Ejecucion 100% en NPU, sin caida a CPU, con afinidad de nucleos fisicos para aislar instancias (`AXERA_CORES`, `AXERA_AFFINITY`).
- Compatibilidad con API OpenAI (llama-server) y con herramientas de linea de comandos de llama.cpp (llama-cli, llama-mtmd-cli, llama-bench, llama-perplexity).
- Soporte de function calling y de agentes: no disponible como dato verificado en la model card.
- Capacidades de audio: no disponible.

## Casos de uso
- OCR en camaras industriales o de trafico: el modelo identifica texto fino en imagenes (la model card muestra lectura de rotulacion `M150 / SEVILLA / EMT MADRID / cero emisiones` en `bus.jpg`) con 371 ms de TTFT en 4 nucleos; es adecuado para lectura de matricula, senaletica o etiquetas en tiempo real sobre placa.
- Asistente conversacional en dispositivo de borde: con 32K de contexto y 85-89 tok/s de decodificacion en 4 nucleos, sirve para dialogos multi-turno localizados en castellano/ingles/chino sin conectividad.
- Servicio de alto olvido con 8 peticiones concurrentes: `-np 8 -c 32768` ofrece 506 tok/s agregados con 4,46 GiB de CMM, suficiente para un gateway interno de un centro de datos de borde.
- Despliegue multi-tenant con aislamiento por nucleo: dos instancias con `AXERA_CORES=1 AXERA_AFFINITY=0x03` y `0x30` mantienen el 98,6 % del rendimiento individual (54,12 tok/s conjuntos), util para separar cargas por cliente o por aplicacion.
- Aceleracion mediante MTP en tareas de matematicas y codigo: con `MTP_N_MAX=2` se alcanzan 110,82 tok/s en Matematicas frente a 89,35 tok/s sin MTP; util para asistencia de codigo en terminal o generacion de expresiones matematicas en el borde.
- Clasificacion y extraccion de informacion a partir de formularios escaneados: el encoder visual trabaja por debajo de 150 ms en 4 nucleos y permite procesar lotes de documentos con latencia de primer token inferior a 400 ms.
- Evaluacion y monitorizacion de calidad en produccion: los binarios `llama-perplexity` y `llama-bench` incluidos permiten reproducir las metricas (KLD 0,0095, pp512 y tg128) sobre la propia placa.

## Benchmarks y rendimiento

Rendimiento propio medido por el autor en placa AX8860P (4 nucleos NPU, pesos Q8_0, build 4206a7744):

| Configuracion | pp512 (t/s) | pp2048 (t/s) | pp4096 (t/s) | Decode 1 peticion (t/s) | 8 concurrentes (t/s) | CMM |
|---|---:|---:|---:|---:|---|---:|
| 4 nucleos, 8-bit (Q8_0) | 6.296 | 10.450 | no disponible | 85,2-89,3 | B=8 506; 17,4K KV 370,7 | ~4,46 GiB |
| 4 nucleos, 4-bit (ref. NVFP4) | 9.126 | 14.272 | 15.391 | 129,8 | B=8 716,1; 8x2048 311,6 | ~3,2 GiB |
| 1 nucleo (AXERA_CORES=1) | 2.945 | 3.316 | 3.145 | 26,6-27,5 | hasta 4 instancias aisladas | ~4,36 GiB |

Decodificacion especulativa MTP (4 nucleos, `n_max=2`): Matematicas 110,82 t/s (1,24x, `mean_len` 2,73), chino 101,04 t/s (1,14x), ingles 98,88 t/s (1,11x), codigo 96,05 t/s (1,07x). En 1 nucleo con `n_max=3`: Matematicas 51,17 t/s (1,92x), chino 42,93 t/s (1,61x).

Vision (bus.jpg): ViT 131,3 ms en 4 nucleos con MT=768, TTFT total 371,3 ms, decode 83,7-88,4 t/s. En 1 nucleo con MT=256: ViT ~68 ms, TTFT 514,7 ms; con MT=768: ViT ~333 ms, TTFT 1.034,9 ms.

| Metrica | Valor |
|---|---|
| KLD medio (WikiText-2) frente al modelo base | 0,0095 |
| Doble instancia aislada por nucleo | 54,12 tok/s totales, 98,6 % de retencion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: placas AX8860 o AX8860P con 4 nucleos NPU y memoria CMM. Consumo por instancia de 4,36-5,59 GiB de CMM (4,46 GiB en texto 4 nucleos, 5,43-5,59 GiB con encoder visual).
- No cabe en GPU de consumo ni en GPU de datacenter convencionales: los binarios publicados son ARM64 para el NPU de Axera, no existe build para CUDA, ROCm ni Metal.
- Placas con 48 GiB de CMM permiten ejecutar simultaneamente 8 peticiones concurrentes o varias instancias aisladas por nucleo.
- Sistema dependiente: bibliotecas del sistema en `/opt/lib` y `/soc/lib`; los scripts del repositorio se lanzan con `sh`.
- Despliegue: llama-server (API OpenAI), llama-cli, llama-completion, llama-mtmd-cli, llama-bench y llama-perplexity incluidos en `bin/`.
- Latencia y rendimiento: TTFT de 371 ms en multimodal 4 nucleos; decodificacion de 85-89 t/s sin MTP y hasta 110,8 t/s con MTP; 506 tok/s con 8 peticiones simultaneas.
- Almacenamiento: repositorio de 5,0 GB (pesos q8_0 de 1,93 GiB + encoder visual de 640 MiB + binarios).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| AXERA-TECH/Qwen3.5-2B-AX8860-llama.cpp | ~1,94 B | 32K | Si | Apache-2.0 | GGUF para NPU AX8860/AX8860P | MTP integrado; 398 descargas al cierre de la ficha |
| Qwen/Qwen3.5-2B (modelo base) | ~1,94 B | no disponible en la informacion | Si | Apache-2.0 | Original de Alibaba | Necesita infraestructura GPU para inferencia en BF16 |
| llama.cpp generico de Qwen3.5-2B | ~1,94 B | no disponible en la informacion | Si (requiere mmproj) | Apache-2.0 | GGUF comunitario | Orientado a CPU/GPU; no incluye backend NPU ni MTP preconfigurado |

No se dispone de comparativas oficiales frente a otros modelos del mismo segmento en la informacion proporcionada.

## Limitaciones y advertencias
- Idiomas: la model card solo declara chino e ingles. El rendimiento en castellano no esta verificado y no se puede asumir calidad equivalente.
- Hardware propietario: el despliegue depende del backend ggml-axera y de CPU ARM64 con NPU Axera; no es portable a x86, CUDA ni Apple Silicon sin recompilar.
- Metadatos de idioma inconsistentes: los tags del Hub incluyen zh y en, pero el campo de idiomas figura como no disponible; conviene fijarse en la model card como fuente de verdad.
- Riesgo de alucinacion: al ser un modelo de 2B, la generacion sin verificacion en tareas de codigo o matematicas puede producir salidas plausibles pero incorrectas; los benchmarks publicados miden velocidad (t/s) y KLD, no exactitud en tareas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero hereda las condiciones y posibles avisos del modelo base Qwen/Qwen3.5-2B; revisar el LICENSE del repositorio.
- Cuantizacion: solo se publica Q8_0; las cifras de 4-bit (NVFP4) son referencias de rendimiento sin pesos descargables.
- Gestion de recursos: el repositorio advierte de que la finalizacion debe hacerse con `SIGINT` (Ctrl+C) para liberar recursos NPU y memoria CMM; un cierre abrupto puede dejar recursos retenidos.
- Los scripts descargados no incluyen permisos de ejecucion y deben lanzarse mediante `sh`.
- El numero de descargas (398) y likes (1) es muy bajo, por lo que la base de usuarios validando la integracion es reducida.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-2B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/AXERA-TECH/Qwen3.5-2B-AX8860-llama.cpp/blob/main/LICENSE
- Otras fuentes web, papers o demos: no disponibles en la informacion proporcionada.

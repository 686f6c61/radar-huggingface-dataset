# JGrhino/Muse-Glimmer-1.5-TJ-Mix35

## Resumen

Muse-Glimmer-1.5-TJ-Mix35 es una distribucion cuantizada de forma mixta del modelo base Muse-Glimmer-1.5-30B, publicada por el usuario JGrhino (teamJupiter) en Hugging Face. El paquete combina un banco de pesos unico en formato propietario `muse_mix35.tjbank` de 11,87 GB con precision mixta de 3,5 bits (MLP en Q3 y atencion, embeddings y cabeza en Q4), junto con un borrador especulativo DFlash-2 de 5 capas (1,63 GB) y binarios de inferencia nativos para Windows con CUDA/PTX y para Apple Silicon con Metal.

El modelo resuelve el problema de ejecutar un modelo de 30B parametros en GPUs de consumo (RTX 4080 de 16 GB) y en Apple Silicon, mediante repack en GPU de Q3 contiguo por tiles, MMA directo a registros sin SMEM de pesos y decodificacion especulativa DFlash. La release incluye resultados de rendimiento verificados por el autor: 88,73 tok/s con DFlash en contexto largo, 455-559 GB/s de ancho de banda DRAM en frio y una puntuacion combinada de 53/58 (91,4 %) en AIME 2026 y MMLU-Pro.

La relevancia actual radica en que demuestra una via de despliegue local de modelos de 30B con contexto de 32K sin dependencias externas (implementacion en Zig con backend CUDA y Metal), aunque con una licencia AGPL-3.0 que condiciona su uso en productos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion de ventana deslizante (SWA) y ring-buffer; no se detalla el tipo exacto de atencion |
| Parametros totales | 30B (segun el nombre del modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (contexto de 32K con snapshot de ring-buffer SWA) |
| Tipos de cuantizacion | Precision mixta 3,5 bits: Q3 en MLP (52 capas) y Q4 en atencion, embeddings y cabeza; tags adicionales: 3bit, 4-bit, fractional_q4, mixed-precision |
| Idiomas soportados | no disponible (la model card menciona decodificacion en coreano como caso de prueba) |
| Licencia | AGPL-3.0 (con terminos de procedencia del modelo base Meta Muse-Glimmer-1.5) |
| Formato de pesos | Banco propietario `muse_mix35.tjbank` (11,87 GB) y safetensors para el borrador DFlash (`dflash/model.safetensors`, 1,63 GB); tamano total del repo 14,5 GB |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base Muse-Glimmer-1.5-30B ni el proceso de cuantizacion mas alla de la descripcion de la precision mixta. Lo que si se detalla es la arquitectura de inferencia: un transformer con atencion de ventana deslizante (SWA) y ring-buffer, con un mecanismo de snapshot que corrige la sobrescritura del ring y el limite de escritura por lotes de 16 tokens. La cuantizacion aplica Q3 a las 52 capas MLP y Q4 a atencion, embeddings y cabeza, con un repack en GPU de Q3 contiguo por tiles de 384B y MMA directo a registros sin SMEM de pesos.

La innovacion tecnica principal es la decodificacion especulativa DFlash-2, un borrador de 5 capas que acelera la generacion con verificacion bit-exacta (`DFLASH_BIT_EXACT_DIFF=0`, `cmp=64`). Incluye una puerta adaptativa (Adaptive DFlash Gate) que conmuta automaticamente a `B=1` cuando la longitud aceptada en 4 pasos cae por debajo de 2,25, lo que recupera la decodificacion en coreano de 20,2 a 35,07 tok/s (+73,6 %). El despliegue se realiza mediante binarios nativos sin dependencias escritos en Zig, con backends CUDA/PTX para Windows y Metal para Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento: la model card reporta resultados en AIME 2026 (8/10) y MMLU-Pro (25/28), lo que indica capacidad de razonamiento matematico y de conocimiento general.
- Razonamiento matematico de competicion: 80 % en AIME 2026.
- Contexto largo: ventana de 32K tokens con gestion de ring-buffer SWA.
- Decodificacion especulativa: borrador DFlash-2 de 5 capas con verificacion bit-exacta y puerta adaptativa.
- Multilingue: la model card menciona decodificacion en coreano; no se especifica la lista completa de idiomas.
- Inferencia local sin dependencias: binarios nativos para Windows (CUDA/PTX) y macOS Apple Silicon (Metal).
- Servidor HTTP integrado: los binarios aceptan `--serve` con puerto configurable (8490 en CUDA, 8402 en Metal).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo de pensamiento explicito: no disponible.

## Casos de uso

- Inferencia local de un modelo de 30B en GPU de consumo: con la cuantizacion de 3,5 bits el banco de pesos ocupa 11,87 GB, lo que permite cargar el modelo en una RTX 4080 de 16 GB y ejecutarlo con los binarios CUDA/PTX incluidos, sin necesidad de servidores externos.
- Despliegue en Apple Silicon: los binarios Metal permiten ejecutar el modelo en Macs con chip de Apple, con un servidor HTTP integrado (`--serve 8402`) para servir peticiones desde aplicaciones locales.
- Razonamiento matematico y de conocimiento en entornos aislados: los resultados de AIME 2026 (80 %) y MMLU-Pro (89 %) lo hacen adecuado para tareas de resolucion de problemas donde no se puede depender de APIs en la nube.
- Generacion de texto con contexto largo: la ventana de 32K con ring-buffer SWA permite procesar documentos extensos, conversaciones multi-turno largas o analisis de codigo de repositorios medianos en una sola pasada.
- Aceleracion de decodificacion en produccion local: el borrador DFlash-2 con verificacion bit-exacta y la puerta adaptativa permiten mantener latencia baja tanto en generacion en lote (`B=16`) como en decodificacion individual (`B=1`), con hasta 88,73 tok/s en contexto largo.
- Evaluacion e investigacion de tecnicas de cuantizacion: el paquete sirve como referencia reproducible de repack Q3 en GPU, MMA directo a registros y decodificacion especulativa, con binarios y checksums SHA256 para verificar la integridad.
- Servicio de inferencia en red local: el modo `--serve` con puerto configurable permite exponer el modelo como endpoint HTTP en una red interna para prototipos y pruebas de integracion.

## Benchmarks y rendimiento

Los datos provienen de la model card y fueron verificados por el autor en una PC con RTX 4080 de 16 GB el 2026-12-21.

| Prueba | Resultado |
|---|---|
| `mlp_q3` (52 capas) | 40,47 ms -> 19,66 ms (2,06x), 0 MiB de VRAM persistente extra |
| Ancho de banda DRAM en frio, `gate B=16` | 455,4 GB/s |
| Ancho de banda DRAM en frio, `down B=16 spk8` | 473,9 GB/s |
| Ancho de banda DRAM en frio, `B=1` 4-warp K-split | 559,4 / 552,1 GB/s |
| `LONG DFLASH` | 72,5 -> 88,73 tok/s (+22,4 %, 3,22x de speedup), `DFLASH_BIT_EXACT_DIFF=0 (cmp=64)` |
| Decodificacion en coreano con Adaptive DFlash Gate | 20,2 -> 35,07 tok/s (+73,6 %) |
| AIME 2026 | 8/10 (80 %) |
| MMLU-Pro | 25/28 (89 %) |
| Combinado AIME 2026 + MMLU-Pro | 53/58 (91,4 %) |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el banco de pesos `muse_mix35.tjbank` ocupa 11,87 GB y el borrador DFlash 1,63 GB, lo que suma unos 13,5 GB de pesos; con el overhead de activaciones y KV cache para 32K de contexto, el autor lo ejecuta en una RTX 4080 de 16 GB.
- GPU recomendadas: RTX 4080 de 16 GB (configuracion verificada por el autor); no se han publicado pruebas en A100, H100 ni otras GPUs.
- GPU de consumo: cabe en una RTX 4080 de 16 GB; no se ha verificado en GPUs con menos VRAM.
- Apple Silicon: soporte nativo via Metal en macOS arm64; no se especifica el modelo de chip ni la memoria minima.
- Opciones de despliegue: binarios nativos incluidos en el repo (`sovereign-cuda-muse-glimmer-15-win-x64.exe` y `sovereign-metal-muse-glimmer-15-macos-arm64`), con servidor HTTP via `--serve`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 88,73 tok/s en contexto largo con DFlash en RTX 4080; 35,07 tok/s en decodificacion coreana con `B=1`; hasta 559 GB/s de ancho de banda DRAM en frio.
- Integridad: el repo incluye `SHA256SUMS` para verificar los ficheros con `sha256sum -c`.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas: la model card no menciona modelos de referencia ni resultados de terceros. Como referencia estructural, el modelo base es Muse-Glimmer-1.5-30B (Meta), pero no se dispone de sus especificaciones publicadas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-TJ-Mix35 | 30B | 32K | AGPL-3.0 | Hugging Face (JGrhino) |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | terminos de Meta | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en red o distribucion de software derivado obliga a liberar el codigo fuente bajo la misma licencia; esto descarta su uso en productos propietarios cerrados sin analisis legal previo. Ademas, aplican los terminos de procedencia del modelo base Meta Muse-Glimmer-1.5.
- Cuantizacion agresiva de 3,5 bits: la precision mixta Q3/Q4 puede degradar la calidad respecto al modelo base en tareas sensibles; no se han publicado comparativas de calidad frente al modelo sin cuantizar.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Idiomas: la lista de idiomas soportados no esta disponible; solo se menciona coreano como caso de prueba, con un rendimiento inferior (35,07 tok/s frente a 88,73 tok/s en contexto largo).
- Formato propietario: los pesos usan un banco `.tjbank` especifico de teamJupiter, no safetensors ni GGUF; esto limita la portabilidad a otras herramientas de inferencia.
- Dependencia de binarios nativos: el despliegue se realiza con ejecutables precompilados para Windows x64 con CUDA/PTX y macOS arm64 con Metal; no se documenta compilacion desde fuente ni soporte para Linux.
- Hardware verificado limitado: las pruebas solo se han realizado en RTX 4080 de 16 GB y Apple Silicon; no hay datos de rendimiento en otras GPUs ni en configuraciones multi-GPU.
- Contexto de 32K: la ventana es menor que la de modelos con 128K o 1M de contexto, lo que limita tareas de documentos muy extensos.
- Repositorio con poca traccion: 39 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas configurados en la ficha de Hugging Face.
- Sin soporte documentado de tool calling, agentes ni vision: no se puede asumir su uso en pipelines que requieran function calling.

## Enlaces

- Hugging Face: https://huggingface.co/JGrhino/Muse-Glimmer-1.5-TJ-Mix35
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.

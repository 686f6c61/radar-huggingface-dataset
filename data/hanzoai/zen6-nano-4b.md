# hanzoai/zen6-nano-4b

## Resumen

Zen 6 Nano (4B) es un modelo de lenguaje multimodal y orientado a agentes, publicado con pesos abiertos bajo licencia Apache 2.0 por Hanzo AI en colaboracion con Zen LM y Zoo Labs Foundation. Se distribuye en formato GGUF con pesos ternarios de 1.58 bits, lo que reduce el tamano en disco a entre 950 MB y 1.27 GB para el modelo de 4B, muy por debajo de un modelo denso convencional del mismo tamano.

El modelo esta disenado para flujos agenticos con llamadas a herramientas (tool calling) y recuperacion de errores, con soporte nativo del protocolo MCP de Hanzo y de herramientas de sistema de ficheros, ejecucion, codigo, git y tests. Incorpora un proyector de vision (`mmproj`) que lo habilita para tareas image-text-to-text, y se ejecuta tanto en `hanzo-engine` (CUDA, Metal, ROCm, Vulkan y CPU) como en llama.cpp a partir de la version b11556.

Su relevancia actual reside en la combinacion de pesos ternarios nativos (no destilados a posteriori desde un modelo denso), un backbone hibrido de atencion lineal y atencion completa, y mecanismos de decodificacion especulativa integrados (MTP, DFlash2 y SA_SPEC). El modelo se encuentra en estado de pre-lanzamiento, pendiente de certificacion completa `hanzo-gate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido: Gated-DeltaNet (atencion lineal) x3 intercalado con Grouped-Query Full Attention x1, MLPs SwiGLU, proyector de vision |
| Parametros totales | 782.004.736 (metadatos del Hub para los pesos publicados); el autor lo denomina tier 4B |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternario 1.58-bit: PQ2_0 (2,125 bpw), PTQ1_0 (1,750 bpw), Q2_0 (2,250 bpw); proyector en Q8_0 y BF16; borrador DFlash2 en BF16; MTP en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos GGML 142, 143 y 42) |

Artefactos publicados en el repositorio:

| Fichero | Formato | Tamano | Descripcion |
|---|---|---|---|
| `zen6-nano-4b-PQ2_0.gguf` | PQ2_0 (2,13 bpw) | 1,15 GB | Modelo ternario rapido |
| `zen6-nano-4b-PTQ1_0.gguf` | PTQ1_0 (1,75 bpw) | 950 MB | Empaquetado ternario por debajo de 1 GB |
| `zen6-nano-4b-Q2_0.gguf` | Q2_0 (2,25 bpw) | 1,21 GB | Banda ternaria de grupo 64 |
| `zen6-nano-4b-PQ2_0-MTP-Q8_0.gguf` | PQ2_0 + MTP | 1,27 GB | Borrador de Multi-Token Prediction integrado |
| `zen6-nano-4b-DFlash2-BF16.gguf` | BF16 | 1,58 GB | Borrador especulativo de difusion por bloques |
| `zen6-nano-4b-mmproj-Q8_0.gguf` | Q8_0 | 367 MB | Proyector de vision cuantizado |
| `zen6-nano-4b-mmproj-BF16.gguf` | BF16 | 676 MB | Proyector de vision a precision completa |

## Arquitectura y entrenamiento

El backbone combina bloques de atencion lineal Gated-DeltaNet (tres por cada bloque de atencion completa) con atencion completa agrupada por consultas (Grouped-Query Attention) y MLPs SwiGLU. La innovacion principal es la rotacion de valores atipicos mediante una base ortonormal de Sylvester-Walsh-Hadamard aplicada a los pesos lineales y a los embeddings de tokens: la matriz $H_B[r,c] = (-1)^{\text{popcount}(r \& c)}/\sqrt{B}$, con vectores de signo por canal almacenados en los metadatos KV de GGUF (`prism.hadamard.*`). Esta rotacion elimina los valores atipicos de activacion, de modo que los pesos ternarios de grupo 128 en $\{-d, 0, +d\}$ conservan suficiente precision para no degradar el rendimiento frente a un modelo denso.

El post-entrenamiento se realiza directamente en el espacio de pesos ternarios de Hadamard mediante Quantization-Aware Training con Straight-Through Estimator (STE), optimizando con una combinacion hibrida de Muon y AdamW. Las ejecuciones de alineacion se hacen sobre maestros BF16 canonicos (`zen6-*-aligned-bf16`) y despues se exportan a Q8_0, Q4_0 y MLX 4-bit; para los formatos ternarios extremos (PTQ1_0, PQ2_0) se aplica recuperacion QAT con profesor BF16. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

En inferencia, `hanzo-engine` incorpora Multi-Token Prediction (MTP), un borrador especulativo de difusion por bloques (DFlash2), busqueda por automata de sufijos (`SA_SPEC`) y `GuardedDraft`. El empaquetado PTQ1_0 usa cinco trits por byte en base 3; Q2_0 emplea grupos de 64 y PQ2_0 grupos de 128 con 34 bytes por cada 128 pesos.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text) mediante proyector de vision Q8_0 o BF16.
- Llamada a herramientas (tool calling) con etiquetas `tool_call` y `tool_response`, incluyendo sintesis de respuestas de herramienta, recuperacion de errores y abstención calibrada.
- Ejecucion agentica multi-paso con herramientas de sistema de ficheros (`fs`), ejecucion (`exec`), codigo (`code`), git (`git`), tests (`test`), `hanzo` y herramientas de director de motor de juego.
- Compatibilidad con el protocolo MCP de Hanzo dentro de la pila local (`hanzo up`).
- Identidad de pesos nativa de `zen6-nano`, sin sobrecarga de system prompt, pero respetando personas definidas por el desarrollador (por ejemplo, NPCs de Godot o extractores JSON).
- Decodificacion especulativa integrada mediante MTP y DFlash2.
- Interfaz compatible con OpenAI (`/v1/chat/completions`) en `hanzo-engine` y `llama-server`.
- Ejecucion en CPU sin claves de API ni coste por token, pensada para CI/CD.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con llamadas a `tool_call` para consultar bases de datos o APIs internas y recuperarse de errores de herramienta sin intervencion humana; el tamano de 950 MB permite desplegarlo en CPU junto a otros servicios.
- Generacion de codigo en produccion con CI/CD: se integra en GitHub Actions como servidor `llama-server -ngl 0` para ejecutar pruebas de extremo a extremo de LLM y tool calling sin coste por token (`Zen 6 Nano` en PTQ1_0, ~429 MB en el ejemplo de la model card).
- Agentes de operaciones sobre repositorios: con las herramientas `fs`, `exec`, `git` y `test` puede inspeccionar `Cargo.toml`, ejecutar los tests del workspace y resumir fallos, tal como muestra el ejemplo de la model card.
- Direccion de NPCs en motores de juego: la compatibilidad con herramientas de director de motor de juego y el respeto a personas definidas por el desarrollador permiten generar comportamiento de NPCs de Godot con instrucciones especificas del juego.
- Extraccion estructurada de documentos: la capacidad de vision (`mmproj`) y el ejemplo de extractor JSON permiten convertir imagenes o PDF renderizados en registros estructurados, desplegando el modelo junto al proyector en un nodo con GPU.
- Automatizacion de desarrollo asistido en portatiles: los paquetes MLX de 2 bits se ejecutan con `mlx-lm` en Apple Silicon, util para prototipar agentes de codigo en local sin servidor externo.
- Habilidad de comparacion y evaluacion offline: gracias a la licencia Apache 2.0 y al tamano inferior a 1 GB, sirve como modelo de referencia para evaluar tecnicas de cuantizacion ternaria o de decodificacion especulativa en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los ficheros `eval_receipts/*.json` y `SHA256SUMS` se publicaran al completarse la certificacion `hanzo-gate` (12/12), actualmente pendiente.

## Requisitos de hardware

- VRAM para pesos del modelo: unos 950 MB (PTQ1_0), 1,15 GB (PQ2_0) o 1,21 GB (Q2_0); con el borrador MTP, 1,27 GB; el proyector de vision anade 367 MB (Q8_0) o 676 MB (BF16).
- GPU recomendadas: el informe menciona ejecucion nativa en CUDA, Metal, ROCm y Vulkan de `hanzo-engine`, sin modelos concretos citados. Por el tamano de los pesos, cabe en cualquier GPU consumer actual con 2 GB o mas de VRAM libre, ademas de las placas profesionales tipo A100 o H100.
- CPU: si, ejecucion en CPU (`-ngl 0`) documentada y usada en GitHub Actions; consigna de ejemplo, `zen6-nano-2b-PTQ1_0.gguf` de ~429 MB.
- Opciones de despliegue: `hanzo-engine` (CUDA, Metal, ROCm, Vulkan, CPU), `llama.cpp` (Q2_0, a partir de la version b11556) y `mlx-lm` en Apple Silicon para los paquetes MLX de 2 bits.
- Latencia y throughput: no disponible; no se han publicado cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Zen 6 Nano (4B) | 782M en pesos publicados (tier 4B) | No disponible | Apache 2.0 | GGUF ternario 1.58-bit, MLX 2-bit | Multimodal, tool calling, MCP |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se identifican modelos equivalentes en la informacion proporcionada |

En la informacion suministrada no aparece ningun otro modelo ternario multimodal comparable de referencia; los unicos modelos citados en la model card (`zen6-nano-9b-PQ2_0.gguf`, `zen6-nano-2b-PTQ1_0.gguf`) pertenecen a la misma familia y no se describen en detalle.

## Limitaciones y advertencias

- Estado de pre-lanzamiento: pendiente de certificacion completa `hanzo-gate`; los resultados de evaluacion no estan publicados.
- Idiomas soportados: no disponibles, por lo que no se garantiza calidad fuera de los idiomas con los que se entreno.
- Contexto: longitud no documentada; usar ventanas largas puede provocar caida de precision o errores de atencion.
- Sesgos: no se documentan; la ausencia de informacion sobre composicion del dataset impide evaluar sesgo.
- Alucinacion: no hay mediciones publicadas; el uso de tool calling debe validarse con esquemas estrictos y abstención calibrada.
- Licencia Apache 2.0, permite uso comercial, pero se conservan atribuciones de terceros en `NOTICE`, que debe revisarse.
- No es un MoE; las cifras de "4B" y "9B" de los nombres de fichero no coinciden con los 782 M de parametros que informa el Hub, lo que exige verificar el estado real de cada artefacto antes de integrarlo.
- Enproduccion, los formatos PTQ1_0 y PQ2_0 tienen una clase de cuantizacion extremadamente baja y deben validarse por tarea mediante `eval_receipts/*.json` u evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen6-nano-4b
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
- Zoo Labs Foundation: https://zoo.ngo
- Repositorio de `hanzo-engine`: https://github.com/hanzoai/engine

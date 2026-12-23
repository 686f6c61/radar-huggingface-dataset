# kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF

## Resumen

LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF es una cuantización de 4 bits en formato ROCmFP4 del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario kingjones777. El modelo base lo desarrolla Liquid AI y emplea la arquitectura `lfm2` (familia LFM2.5), con 2.697.198.592 parámetros totales y una ventana de contexto de 131.072 tokens.

La particularidad de esta ficha es el formato de pesos: ROCmFP4 es un formato tensorial de runtime que solo existe en el fork ROCmFPX de llama.cpp, orientado a GPUs AMD RDNA 3.5, concretamente al chip Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151). El autor lo presenta como la primera build ROCmFP4 de cualquier checkpoint LFM2.5, frente a las builds existentes de LiquidAI, unsloth y terceros, que usan k-quants estándar.

Es relevante para desarrolladores que despliegan modelos locales en hardware AMD con memoria unificada: el archivo ocupa 1.593.894.944 bytes (1,48 GiB) y el autor reporta 103-105 tok/s de generación en un Ryzen AI Max+ 395 con 128 GB, además de una comparación medida del decodificador especulativo DSpark que resulta en pérdida neta de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `lfm2` (familia LFM2.5 de Liquid AI; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 2.697.198.592 |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | ROCmFP4 (ftype 102, `Q4_0_ROCMFP4_COHERENT`); histograma del archivo: ROCmFP4 x166, F32 x99, Q6_K x1 (embedding de tokens) |
| Idiomas soportados | no disponible |
| Licencia | `lfm1.0` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (librería `gguf`, 266 tensores) |
| Tamaño del archivo | 1.593.894.944 bytes (1,48 GiB) |
| Tamaño del repositorio | 1,6 GB |
| Modelo base | LiquidAI/LFM2.5-2.6B (relación: quantized) |
| Pipeline | text-generation |
| Descargas / likes | 178 / 0 |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-2.6B, de la familia LFM2.5 de Liquid AI. La información disponible no detalla la arquitectura interna más allá del identificador `lfm2` en el GGUF, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta si el modelo base es un transformer denso, un MoE o una arquitectura híbrida con componentes recurrentes.

Sí hay evidencia indirecta de que el modelo base incorpora estado recurrente: la model card menciona que llama.cpp informa de que el rollback de estado recurrente no es compatible con `draft-dspark`, y que la ruta de checkpoint de respaldo no es bit-exacta para el estado recurrente de LFM2. También se menciona que el modelo tiene la proyección de salida atada a `token_embd.weight`, por lo que no existe un `output.weight` separado que proteger en la cuantización.

La innovación técnica de esta publicación no está en los pesos, sino en el formato: ROCmFP4 es un formato tensorial de runtime que solo existe en el fork ROCmFPX de llama.cpp (MIT), y esta build se distribuye junto con Super Roc, un motor de inferencia local para Strix Halo. El autor distingue dos niveles de cuantización, LEAN (ftype 101) y COHERENT (ftype 102), que solo difieren en el tipo del embedding de tokens: `Q5_K` para LEAN y `Q6_K` para COHERENT; el resto de tensores es idéntico.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento opcional: la model card indica que el pensamiento está desactivado en el comando de ejemplo y se activa por petición con `chat_template_kwargs.enable_thinking` (etiquetas think).
- Soporte de tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automático en su medición.
- Generación de código: se reporta un throughput específico para prompts de código (106,3 tok/s, media de 2 prompts).
- Caché de prompt entre turnos: 4.815 de 4.854 tokens en caché en el segundo turno.
- Contexto largo de hasta 131.072 tokens cargados en el motor de ejemplo.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el modelo cabe en 1,48 GiB y, con 131.072 tokens de contexto y caché de prompt entre turnos (4.815/4.854 tokens en el turno 2), permite mantener conversaciones largas sin recargar el contexto en cada mensaje.
- Generación de código en un equipo de desarrollo con GPU AMD: el autor mide 106,3 tok/s en prompts de código, suficiente para autocompletado interactivo y generación de funciones en un editor o en un pipeline local.
- Agentes con tool calling en local: el modelo obtiene 7/8 en llamadas a herramientas requeridas y 7/8 en automáticas, lo que lo hace utilizable en flujos de agente de un solo paso o de varios pasos sobre datos que no deben salir de la máquina.
- Procesamiento de documentos largos: con 131.072 tokens de contexto se pueden ingerir informes, contratos o expedientes completos y hacer preguntas sobre ellos, siempre que el prompt quepa en la ventana y el hardware soporte la carga.
- Despliegue en servidor de inferencia local con API compatible con OpenAI: la etiqueta `endpoints_compatible` y el comando `superroc serve --host 127.0.0.1 --port 8080` permiten exponer el modelo como endpoint HTTP para integrarlo en aplicaciones existentes.
- Integración en Lemonade: la model card documenta `lemonade pull LFM2.5-2.6B-ROCmFP4-COHERENT` y `lemonade chat`, útil para equipos que ya usan ese gestor de modelos en escritorio.
- Evaluación de cuantizaciones de 4 bits en AMD: este checkpoint sirve como referencia para comparar ROCmFP4 frente a k-quants estándar (Q4_0, Q4_K_M, etc.) en el mismo hardware, aunque el autor aclara que no ejecutó ni midió las builds de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son de rendimiento de inferencia, medidos por el autor en un Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), ROCm 7.13.0, 125-128 GB de memoria unificada, una petición a la vez.

| Métrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 3.072,9 |
| Prompt tok/s (p8k) | 2.172,9 |
| Generación tok/s (p1k) | 103,17 |
| Generación tok/s (p8k) | 88,7 |
| Generación de código tok/s | 106,3 (media de 2 prompts) |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 |
| Caché de prompt, turno 2 | 4.815 / 4.854 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

Mediciones adicionales con `llama-cli -ngl 999 -fa on -c 512 -n 64 --temp 0 --seed 1234`: 104,7 t/s de generación. Benchmark separado de 3 repeticiones con `-c 2048 -n 512`: 103,1 t/s sin drafter.

Decodificación especulativa DSpark (medida por el autor, resultado negativo):

| Configuración | Generación | Efecto |
|---|---:|---:|
| Sin drafter | 103,1 t/s | — |
| `--spec-type draft-dspark --spec-draft-n-max 8` | 83,4 t/s | -19,1 % |

Longitud media aceptada: 2,58 (tamaño de bloque 9). En las tres tallas de LFM2.5 el resultado fue negativo: -28,4 % (1.2B), -19,1 % (2.6B) y -38,0 % (8B-A1B). El autor atribuye el problema a dos causas de runtime: `lfm2.cpp`/`lfm2moe.cpp` no rellenan `t_layer_inp[]`, lo que provoca un aborto en `GGML_ASSERT(t_layer_inp[il] != nullptr)` sin parche; y, con el parche de una línea, llama.cpp avisa de que el rollback de estado recurrente no es compatible con `draft-dspark` y recurre a una ruta de checkpoint no bit-exacta, con divergencia reproducible 3/3 respecto a la salida greedy.

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 1,48 GiB; en un Ryzen AI Max+ 395 con memoria unificada (125-128 GB) se carga completo en 1 s.
- GPU objetivo: AMD Strix Halo, Ryzen AI Max+ 395 / Radeon 8060S (gfx1151), con ROCm 7.13.0 y el motor Super Roc 0.20.1.
- GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la build AMD Preview 1 de Super Roc. No hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema, con menor velocidad.
- GPUs NVIDIA (A100, H100, RTX 4090): no aplica; ROCmFP4 es un formato específico de ROCm y solo existe en el fork ROCmFPX de llama.cpp.
- Despliegue: Super Roc (`superroc serve ... llm --model LFM2.5-2.6B-Q4_0_ROCMFP4_COHERENT.gguf --served-model-name lfm2.5-2.6b-coherent-rerun --context 131072 -t 0 --presence-penalty 0 --think off`), Lemonade con `llamacpp.rocm_bin=/opt/superroc/lemonade`, y llama.cpp/ggml a través del fork ROCmFPX.
- Throughput estimado: 103-105 t/s de generación y 2.172-3.073 t/s de prompt processing en Strix Halo, según los datos del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-ROCmFP4-COHERENT (esta ficha) | 2.697.198.592 | 131.072 | GGUF ROCmFP4 (4 bits) + Q6_K en embedding | lfm1.0 | Hugging Face, requiere Super Roc / ROCmFPX |
| LiquidAI/LFM2.5-2.6B (base) | 2.697.198.592 | no disponible | pesos originales (no disponibles en la información) | lfm1.0 | Hugging Face |
| Builds GGUF de LFM2.5-2.6B (LiquidAI, unsloth y otros) | 2.697.198.592 | no disponible | k-quants estándar | lfm1.0 | Hugging Face; el autor indica que todas las builds públicas existentes usan k-quants |
| LFM2.5-1.2B (talla inferior de la familia) | no disponible | no disponible | no disponible | lfm1.0 | Hugging Face |
| LFM2.5-8B-A1B (talla superior, MoE) | no disponible | no disponible | no disponible | lfm1.0 | Hugging Face |

La comparación de rendimiento entre esta build y las builds k-quants no está disponible: el autor aclara que la comparación fue solo de contenido del repositorio y que no ejecutó ni midió ninguna build de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para este checkpoint.
- Idioma: la información de idiomas soportados no está disponible; conviene verificar el comportamiento en castellano antes de usarlo en producción.
- Licencia: `lfm1.0` (etiquetada como `other` en el Hub). Es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial, ya que la información disponible no detalla sus restricciones.
- Dependencia de un fork: ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp y en Super Roc; no funciona con llama.cpp upstream ni con Ollama, vLLM o TGI estándar.
- Hardware restringido: el objetivo principal es gfx1151 (Strix Halo). En otras GPUs AMD solo hay una build de vista previa sin velocidades publicadas, y en GPUs NVIDIA no es aplicable.
- Decodificación especulativa: DSpark es una pérdida neta de rendimiento en este hardware (-19,1 % en 2.6B) y, además, diverge de la salida greedy por falta de soporte de rollback de estado recurrente. No debe activarse en producción.
- Tool calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en automáticas, es decir, hay fallos medidos en un caso de cada ocho; no es un 100 % fiable en flujos de agente críticos.
- Estado de la publicación: 178 descargas y 0 likes, creada el 2026-08-22 y actualizada el 2026-12-21; es una cuantización de terceros, no oficial de Liquid AI.
- Métricas de rendimiento: todas las cifras proceden del autor, con una sola petición simultánea y en un equipo inactivo; no hay mediciones independientes ni de concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX

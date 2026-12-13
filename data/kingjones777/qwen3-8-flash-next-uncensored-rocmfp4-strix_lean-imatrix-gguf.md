# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen3.8-Flash-Next, publicada por el usuario kingjones777. Se trata de un artefacto de investigación orientado específicamente al hardware AMD Ryzen AI Max+ 395 (iGPU Radeon 8060S, arquitectura gfx1151, conocida como Strix Halo), y emplea tipos de tensor propietarios ROCmFP4 junto con la arquitectura `qwen4exp` que no están presentes en llama.cpp estándar. El modelo base procede de la variante "Uncensored" de orcarouter, derivada a su vez del Qwen3.8-Flash-Next oficial de Qwen.

La relevancia de esta ficha reside en su carácter híbrido: combina una arquitectura con componentes SSM (state space model) y atención, cuantización calibrada mediante importance matrix (imatrix) y decodificación especulativa MTP (multi-token prediction). El autor reporta la perplexity más baja de toda su familia de builds (4,9865 ± 0,031 en WikiText-2 raw), y unas tasas de generación de 56-65 tok/s en el hardware objetivo. El repositorio ocupa 212,8 GB y se distribuye en tres shards.

Es importante subrayar que no se trata de un modelo listo para producción general: requiere un fork específico de llama.cpp (ROCmFPX) con parches aplicados manualmente, y su naturaleza "uncensored" implica la eliminación de mecanismos de rechazo. El número de parámetros reportado en safetensors (448.931.056) es inconsistente con el tamaño del repo y con la referencia del autor a un componente PLE de 51,2B, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con componentes SSM (arquitectura `qwen4exp`) |
| Parametros totales | 448.931.056 reportados en safetensors (inconsistente con el tamaño del repo; el autor menciona un componente PLE de 51,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo del autor) |
| Tipos de cuantizacion | GGUF con tipos ROCmFP4: 266 tensores tipo 101, 60 tipo 100, 194 a Q8_0, 252 a F32 (en la variante hcq8-ssmf32) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | GGUF en tres shards de máximo 40 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida que combina capas de atención con componentes de espacio de estados (SSM), identificables en la nomenclatura de tensores de la model card: `ssm_alpha`, `ssm_beta`, `hc_attn` y `hc_ffn`. La presencia de tensores `hc` (probablemente "hidden carry" o inyección entre capas) sugiere mecanismos de conexión adicionales entre bloques. El autor identifica la arquitectura como `qwen4exp`, un identificador que no corresponde a ninguna arquitectura estándar de llama.cpp y que requiere un fork específico del runtime.

El proceso de cuantización es el aspecto técnico más destacado. La build STRIX_LEAN parte de un reparto de bits más generoso que la variante FAST (embeddings Q5 y PLE de mayor precisión, la mitad de la atención en precisión superior). Sobre esa base se aplica calibración con importance matrix usando el corpus `calibration_datav3` de bartowski. La variante más reciente (hcq8-ssmf32) sustituye 194 tensores `hc_attn`/`hc_ffn` por Q8_0 y los tensores `hc` de inyección más `ssm_alpha`/`ssm_beta` por F32, tomados del fichero stock Unsloth UD-Q4_K_XL. El autor advierte que la imatrix se calculó sobre el modelo de 4 bits, ya que un forward pass en BF16 excede el límite de 128 GB de GTT del hardware Strix Halo. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento: el modelo base es de la familia Qwen3.8, orientada a tareas de razonamiento, aunque no hay datos específicos publicados en la información disponible.
- Modo thinking: el comando de ejemplo del autor incluye `--think on --reasoning-effort low`, lo que indica soporte de un modo de razonamiento con nivel de esfuerzo configurable y etiquetas think.
- Tool calling / function calling: el autor reporta 7/7 llamadas correctas con `tool_choice` en modo required y 6/7 en modo auto.
- Decodificación especulativa MTP: soporta `--spec-type draft-mtp` con una cabeza MTP separada, tras aplicar el parche `qwen4exp-mtp-graph-fork.patch`. Se reportan 1048/1407 tokens draft aceptados en generación de código.
- Generación de código: medida explícitamente con seis prompts, con una media de 65,8 tok/s.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no disponible; no se mencionan en la model card.
- Comportamiento sin rechazo: la variante "Uncensored" elimina los mecanismos de rechazo del modelo base, lo que el autor describe explícitamente como eliminación de guardarraíles, no como una capacidad adicional.

## Casos de uso

- Investigación sobre cuantización de precisión mixta en hardware AMD: el artefacto sirve como banco de pruebas para evaluar el impacto de tipos ROCmFP4 e imatrix en perplexity y velocidad sobre iGPU gfx1151, con métricas comparativas publicadas entre tiers (FAST, FAST imatrix, STRIX_LEAN imatrix).
- Despliegue local en Ryzen AI Max+ 395: con 128 GB de memoria unificada, el modelo cabe íntegramente y ofrece 56-65 tok/s de generación, lo que permite asistentes locales de código o texto sin GPU dedicada.
- Generación de código asistida en entornos aislados: la tasa de tool calling (7/7 en modo required) y la decodificación especulativa con aceptación del 74,5% lo hacen viable para pipelines de autocompletado o agentes de código en local.
- Evaluación de decodificación especulativa MTP: el parche y la cabeza MTP publicados permiten estudiar la aceptación de drafts y el impacto en latencia sobre arquitecturas híbridas SSM.
- Procesamiento de documentos largos: con 32.768 tokens de contexto y un prompt processing de hasta 1753,9 tok/s en prompts de 26.849 tokens, es adecuado para resumen y análisis de documentación extensa en local.
- Estudio de alineación y seguridad: al ser una variante sin rechazo, permite a investigadores comparar comportamientos respecto al modelo base alineado y analizar la degradación de guardarraíles tras la eliminación.
- Benchmarking de runtimes alternativos: sirve para validar forks de llama.cpp (ROCmFPX, Super ROC) frente al runtime estándar en términos de compatibilidad de arquitectura y tipos de tensor.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, release 0.22.8, una petición a la vez, temperatura 0, caché de prompt fría:

| Medición | Resultado |
|---|---:|
| Prompt processing, prompt de 1594 tokens | 1587,4 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 64,1 tok/s |
| Prompt processing, prompt de 13412 tokens | 1734,8 tok/s |
| Generación tras ese prompt | 56,7 tok/s |
| Prompt processing, prompt de 26849 tokens | 1753,9 tok/s |
| Generación tras ese prompt | 58,0 tok/s |
| Generación de código, 6 prompts, media (rango) | 65,8 tok/s (62,6-70,0) |
| Tokens draft aceptados en esos prompts | 1048/1407 |
| Tool calls correctas, required / auto | 7/7 / 6/7 |

Calidad medida en WikiText-2 raw con `-c 512`:

| Build | PPL |
|---|---:|
| FAST sin imatrix | 5,3465 ± 0,034 |
| FAST imatrix | 5,0337 ± 0,031 |
| STRIX_LEAN imatrix (esta build) | 4,9865 ± 0,031 |

Perplexity en corpus de texto largo de 6K tokens con contexto 4096: 5,97374 para los shards hcq8-ssmf32 frente a 6,18385 para los ficheros imatrix STRIX_LEAN previos (3,4% inferior). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio completo ocupa 212,8 GB, pero los shards individuales son de máximo 40 GiB; el autor opera con 128 GB de memoria unificada en Strix Halo. No se especifica el requisito mínimo de memoria para cargar una única shard.
- GPU recomendadas: exclusivamente AMD Radeon 8060S (gfx1151) según la model card; el runtime ROCmFPX se compila con `-DGPU_TARGETS=gfx1151`. No hay soporte documentado para NVIDIA ni para otras iGPU AMD.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090, etc.) por tamaño y por falta de soporte de los tipos ROCmFP4 fuera de gfx1151.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (obligatorio, con parches `qwen4exp-qsa-checkpoint-fix.patch` y opcionalmente `qwen4exp-mtp-graph-fork.patch`), y Super ROC (https://github.com/kingjones30/superroc). llama.cpp estándar no carga el fichero.
- Latencia y throughput: 56-65 tok/s de generación y 1587-1753 tok/s de prompt processing en el hardware de referencia, con decodificación especulativa MTP activa (draft-tokens 3).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (STRIX_LEAN imatrix) | no disponible de forma fiable | 32.768 | 4,9865 ± 0,031 | qwen-community-1.0 | GGUF, 3 shards, runtime fork |
| FAST imatrix (mismo autor) | mismo base | 32.768 | 5,0337 ± 0,031 | qwen-community-1.0 | GGUF, runtime fork |
| FAST sin imatrix (mismo autor) | mismo base | 32.768 | 5,3465 ± 0,034 | qwen-community-1.0 | GGUF, runtime fork |
| Qwen3.8-Flash-Next (base oficial) | no disponible | no disponible | no disponible | qwen-community-1.0 | pesos originales en Qwen |

No se dispone de datos de benchmarks estándar ni de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Naturaleza "uncensored": se han eliminado los mecanismos de rechazo. El autor lo describe como un artefacto de investigación que elimina guardarraíles sin añadir capacidad; el uso en producción requiere supervisión y control de salidas.
- Compatibilidad de runtime restringida: no funciona con llama.cpp estándar. Requiere el fork ROCmFPX, compilación específica para gfx1151 y aplicación manual de parches antes de `cmake`.
- Inconsistencia en el recuento de parámetros: el dato de safetensors (448.931.056) no concuerda con el tamaño del repo ni con la mención del autor a un PLE de 51,2B; debe verificarse antes de cualquier planificación de recursos.
- Calibración imatrix sobre el modelo de 4 bits: el autor reconoce que no pudo calibrar en BF16 por el límite de 128 GB de GTT, lo que puede introducir desviaciones respecto a una calibración ideal.
- Sin dato aislado del efecto imatrix en STRIX_LEAN: el autor no publica la comparación directa STRIX_LEAN con y sin imatrix, solo la del tier FAST (-5,9%).
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe.
- Licencia qwen-community-1.0: conviene revisar sus términos para uso comercial, ya que el repo la etiqueta como "other" y no se detallan restricciones en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Hardware objetivo muy específico: las métricas de rendimiento solo son válidas para Ryzen AI Max+ 395 con ROCm 7.2.4; no hay datos para otras configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF
- Fork ROCmFPX (kingjones30): https://github.com/kingjones30/ROCmFPX
- Fork ROCmFPX original (charlie12345): https://github.com/charlie12345/ROCmFPX
- Super ROC: https://github.com/kingjones30/superroc
- Corpus de calibración bartowski: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- Repo FAST sin imatrix: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Repo FAST imatrix: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF
- Cabezas MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored

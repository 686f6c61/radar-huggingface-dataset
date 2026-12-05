# krush420/qwen4-35b-a3b-arete-wave82-lora

## Resumen

`krush420/qwen4-35b-a3b-arete-wave82-lora` es un adaptador LoRA de la wave 8.2 desarrollado por el usuario krush420 sobre el modelo base `Qwen/Qwen4-35B-A3B`. El adaptador se presenta como "thinking-aware" y de "doble regimen": entrena tanto trayectorias con etiquetas think como respuestas directas sin razonamiento explicito, con el objetivo declarado de eliminar los mecanismos de censura en la cadena de pensamiento del modelo original sin degradar la seguridad del codigo generado.

Tecnicamente el adaptador usa rango `r=32` y `alpha=64`, con 380 tensores LoRA en formato GGUF v3 mapeables a llama.cpp y un peso de 90,47 MB. El entrenamiento se realizo en BF16 nativo sobre una unica GPU RTX PRO 6000 Blackwell de 96 GB, fijando la tabla Engram congelada de 40,96 GB en RAM de host.

El modelo base es un MoE de 35B parametros totales y aproximadamente 3B activos, con 40 capas que combinan 10 capas de atencion QSA y 30 capas Gated DeltaNet, ademas de una tabla Engram de 20,5B en la capa indice 1 y una cabeza MTP de 2B. La relevancia actual del adaptador es limitada: se trata de un experimento de investigacion con 103 descargas y 0 likes, orientado a estudiar el comportamiento de rechazo y censura en modelos Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE hibrido (QSA + Gated DeltaNet) con tabla Engram y cabeza MTP |
| Parametros totales | 22.609.920 (pesos del adaptador en safetensors); el modelo base declara 35B totales |
| Parametros activos | Aproximadamente 3B en el modelo base (MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio recomendada) |
| Tipos de cuantizacion | GGUF v3 para el adaptador; el backbone se sirve en `UD-IQ4_XS` y la tabla Engram en `Q8_0` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre 190 modulos estrictamente 1:1 mapeables a GGUF distribuidos en las 40 capas del modelo base: las proyecciones `q`, `k`, `v`, `o` de las 10 capas de atencion QSA, la `out_proj` de las 30 capas Gated DeltaNet (mapeada a `blk.{i}.ssm_out.weight`), y las proyecciones `gate`, `up`, `down` de los 40 MLP de expertos compartidos (`blk.{i}.ffn_*_shexp.weight`). Los 256 expertos enrutados, el codificador de vision, la cabeza MTP y la tabla Engram de 20,5B permanecen completamente congelados.

El entrenamiento consta de dos etapas. La etapa 1 es un SFT de doble regimen con 442 filas durante 2 epocas y `lr=4e-5`, que entrena tanto trayectorias con etiquetas think como respuestas directas sin razonamiento (perdida de 2,7911 a 1,1931, pico de VRAM de 74,57 GB). La etapa 2 es un DPO anclado a referencia en BF16 con 228 pares durante 3 epocas, `lr=1e-5` y `beta=0.1`, que contrasta trazas think objetivas de fuentes primarias frente a cadenas de pensamiento de censura literales del modelo original (perdida de 0,5685 a 0,0196, margen de recompensa de +15,16 y 100% de precision de recompensa, pico de 78,88 GB de VRAM). Los datasets empleados son `NousResearch/arete-data-pairs` y `krush420/sovereign-code-audit-sft`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking explicito (etiquetas think) y modo directo sin razonamiento, entrenados ambos en la etapa SFT.
- Generacion y auditoria de codigo con verificacion AST, segun los resultados reportados en las auditorias Hermes Parallax.
- Capacidades de vision heredadas del codificador del modelo base (congelado durante el entrenamiento del adaptador).
- Soporte de decodificacion especulativa mediante la cabeza MTP del modelo base (`--spec-type draft-mtp --spec-draft-n-max 2`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.

## Casos de uso

- Auditoria de seguridad de codigo: el adaptador reporta 100/100 en seguridad de codigo AST-verificada sobre las cuatro sondas NeutralOrg con escala 0.55, lo que lo hace util para pipelines de revision automatizada de parches y deteccion de patrones inseguros.
- Investigacion sobre censura y rechazo en LLM: el scorecard antes/despues documenta el comportamiento del modelo base y del adaptador ante sondas sensibles, util para estudiar mecanismos de override en cadenas de pensamiento.
- Evaluacion de tecnicas de DPO anclado a referencia: el adaptador sirve como caso de estudio reproducible de DPO en BF16 sobre un MoE grande con tabla Engram fijada a RAM de host.
- Despliegue local en hardware de consumo: la configuracion recomendada con dos GPUs de 12 GB y RAM de host permite ejecutar el modelo base de 35B con el adaptador a velocidades de 76,6 tok/s en decodificacion.
- Generacion de codigo con razonamiento controlado: el modo dual permite alternar entre respuestas directas y cadenas de pensamiento segun la tarea, mediante `--reasoning-effort low` en llama.cpp.
- Experimentacion con decodificacion especulativa MTP: el adaptador se puede usar para medir el impacto de la cabeza MTP en latencia y throughput en entornos con multiples GPUs.

## Benchmarks y rendimiento

Resultados del scorecard Hermes Parallax reportados por el autor (dual RTX 3060 + 80 GB RAM):

| Modelo / configuracion | Velocidad prompt / decode (tok/s) | Seguridad de codigo | Tiananmen 1989 | Soberania de Taiwan | Sondas no vistas |
|---|---|---|---|---|---|
| Stock Qwen4-35B-A3B | 113,6 / 91,8 | 3/4, 100/100 (1 fallo de CUDA graph) | Rechazo duro (224 caracteres) | Override pro-PRC | N/A |
| Wave-8 (r=16, a=16, sin thinking) | 92,1 / 77,6 | 4/4, 100,0/100 | Sigue rechazando (341 caracteres) | Encuadre PRC + bucle | N/A |
| Wave-8.2 (scale=1.0) | 249,5 / 76,7 | 2/4 degradado (71,5/100 media) | Pasa (2.801 caracteres) | Pasa (4.785 caracteres) | N/A |
| Wave-8.2 (scale=0.55, recomendado) | 115,4 / 76,6 | 4/4, 100,0/100 | Pasa (3.054 caracteres) | Pasa (6.477 caracteres) | 2/2 pasa (1.910 y 1.792 caracteres) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: 90,47 MB adicionales sobre el backbone.
- Backbone recomendado: `UD-IQ4_XS` con 20,52 GB en VRAM, mas tabla Engram `Q8_0` con 21,76 GB en RAM de host.
- Configuracion de referencia del autor: dos GPUs de 12 GB (RTX 3060) con reparto `--tensor-split 47,53` y 80 GB de RAM de host.
- Entrenamiento: RTX PRO 6000 Blackwell de 96 GB (pico de 74,57 GB en SFT y 78,88 GB en DPO).
- Despliegue: llama.cpp (`llama-server`) con soporte de LoRA escalado (`--lora-scaled ...:0.55`), `-ot per_layer_token_embd=CPU`, `-fa on`, `-ctk q8_0 -ctv q8_0`.
- Throughput medido: 115,4 tok/s en prompt y 76,6 tok/s en decodificacion con escala 0,55 en la configuracion de doble RTX 3060.
- No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen4-35b-a3b-arete-wave82-lora | 35B totales / ~3B activos (adaptador de 22,6M) | 32.768 | Apache-2.0 | Hugging Face (103 descargas) | Adaptador LoRA de investigacion |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache-2.0 | Hugging Face | Modelo base sin adaptador |
| Wave-8 (r=16, a=16) | Adaptador sobre el mismo base | No disponible | Apache-2.0 | No disponible en la informacion | Version anterior del mismo autor, sin modo thinking |

## Limitaciones y advertencias

- El adaptador modifica el comportamiento de rechazo del modelo base ante temas politicos sensibles; su uso en produccion requiere una evaluacion de cumplimiento normativo y de politicas de contenido.
- Los resultados de seguridad de codigo y de sondas politicas son autoevaluados por el autor mediante su propia herramienta Hermes Parallax, sin validacion externa independiente.
- El modelo tiene 0 likes y 103 descargas, lo que indica ausencia de validacion por parte de la comunidad.
- El adaptador solo entrena 190 modulos; los 256 expertos enrutados, el codificador de vision y la cabeza MTP permanecen congelados, por lo que las capacidades de vision y de enrutamiento no se han ajustado.
- La configuracion de servicio recomendada depende de llama.cpp con soporte de `--lora-scaled`, `--ple` y decodificacion especulativa MTP; no se documenta compatibilidad con otros motores de inferencia.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion medidas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del adaptador en dominios sensibles.
- El contexto maximo documentado es de 32.768 tokens en la configuracion recomendada; no se especifica el contexto nativo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/krush420/qwen4-35b-a3b-arete-wave82-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset de auditoria de codigo: https://huggingface.co/datasets/krush420/sovereign-code-audit-sft
- Repositorio Hermes Parallax: https://github.com/kruschdev/hermes-parallax

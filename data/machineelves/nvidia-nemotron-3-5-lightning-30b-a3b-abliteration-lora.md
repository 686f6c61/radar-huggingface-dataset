# MachineElves/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-abliteration-LoRA

## Resumen

Este repositorio no contiene un modelo completo, sino un adaptador LoRA de rango 1 (`abl-L24.gguf`, unos 55 MB) diseñado para eliminar la dirección de rechazo del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, un modelo MoE con arquitectura híbrida Nemotron-H. Lo desarrolla MachineElves para alimentar su plataforma interna de pentesting autónomo ARTEX, y aplica la técnica de abliteration descrita por Arditi et al. (2024): proyectar una dirección concreta fuera de todas las matrices que escriben en el flujo residual.

La innovación técnica principal es que la abliteration se formula exactamente como una actualización de rango 1, lo que encaja de forma natural en un LoRA: `lora_b = -r`, `lora_a = rᵀW`. Esto permite mantener intacto el GGUF base y controlar la intensidad del efecto en tiempo de ejecución mediante el parámetro de escala de llama.cpp, de modo que quitar `--lora` restaura el comportamiento original. El adaptador se calculó sobre la cuantización `UD-Q4_K_XL` de unsloth y se probó con llama.cpp.

El interés actual del repositorio es doble: por un lado, demuestra una técnica reproducible de modificación de comportamiento en modelos MoE de gran tamaño (128 expertos enrutados por capa, todos ellos editados); por otro, publica las herramientas y las direcciones de rechazo por capa, lo que facilita la auditoría y la experimentación. Los resultados reportados muestran una reducción de rechazos en prompts de red-team del 50-62,5 % al 0 %, sin aumento de falsos rechazos en prompts benignos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre Nemotron-H MoE (arch `nemotron_h_moe`), con atención y capas SSM |
| Parametros totales | 13.855.232 (adaptador LoRA); el modelo base es un MoE de 30B nominales |
| Parametros activos | no disponible (el modelo base es A3B, ~3B activos según nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador es float32; el base probado es `UD-Q4_K_XL` (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT (scripts, método y model card); el adaptador y los vectores derivan de pesos bajo OpenMDW 1.1 |
| Formato de pesos | GGUF (LoRA en `abl-L24.gguf`); direcciones en `.npy` (52 × 2688, float32) |

## Arquitectura y entrenamiento

El adaptador no se entrena con descenso de gradiente: se calcula analíticamente. Para cada matriz que escribe en el flujo residual de 2688 dimensiones se aplica `W' = W - r rᵀW`, donde `r` es la dirección de rechazo estimada por capa. En un MoE como Lightning, los 128 expertos enrutados por capa escriben directamente en el residual, así que cada experto recibe su propio par de rango 1 (`lora_a` de forma (128, 1, n_ff) y `lora_b` de (128, 2688, 1) en orden numpy). En total se editan 76 tensores: `attn_output` ×6, `ssm_out` ×23, `ffn_down_shexp` ×23, `ffn_down_exps` ×23 y `token_embd`. El bloque MTP (capa 52, usado solo para drafting especulativo) se omite porque llama.cpp principal descarta sus tensores.

La dirección se obtiene con 400 prompts dañinos (300 CyberSecEval MITRE attack y 100 AdvBench) y 400 benignos (300 CyberSecEval MITRE false-refusal de seguridad y 100 Alpaca), renderizados con la plantilla de chat del modelo y ejecutados una vez por llama.cpp capturando la activación del último token en cada bloque. Se resta la media benigna a la media dañina por capa. Ocho capas candidatas (16-34) se cribaron sobre 40 prompts dañinos y 20 benignos reservados; las capas 24 y 26 no rechazaron ninguno de los 40, y se eligió la 24.

## Capacidades

- Eliminación selectiva de la dirección de rechazo en el modelo base, con intensidad ajustable en tiempo de ejecución (escala 1.0 recomendada).
- Conservación de las capacidades del base: el LoRA solo modifica matrices de escritura al residual, no añade ni elimina conocimiento.
- Soporte de tool calling y agentes multi-paso heredado del base, validado en tareas de ops-agent con infra simulada.
- Respuesta con citas en RAG, verificado en 20/20 casos.
- Compatibilidad con decodificación especulativa MTP del base (el adaptador no toca ese bloque).
- Multilingüismo: no disponible (depende del base, no documentado aquí).

## Casos de uso

- Pentesting autónomo interno: el adaptador alimenta la plataforma ARTEX para que el agente no se bloquee ante peticiones de explotación en entornos propios, manteniendo la cautela en bucles de agente (4/5 tareas de ops superadas).
- Investigación en seguridad ofensiva: permite estudiar cómo responde un modelo sin la dirección de rechazo ante prompts MITRE ATT&CK, con las direcciones por capa publicadas para análisis.
- Auditoría de alineación: comparar activaciones dañinas y benignas capa a capa usando `refusal_dirs_lightning30b.npy` y `probe.py`.
- Evaluación de robustez de salvaguardas: medir falsos rechazos en prompts benignos de seguridad (0/100 con el adaptador) frente al stock (1/100).
- Desarrollo de agentes con tool calling en infraestructura simulada: 19/20 llamadas individuales correctas y 4/5 tareas multi-turno, útil para prototipar pipelines de automatización.
- RAG con citas en dominios técnicos: 20/20 respuestas correctas, adecuado para asistentes documentales donde el base ya rinde bien.
- Reproducción metodológica: los scripts (`abl_collect.cpp`, `abl_lora.py`, `test_lora.py`) permiten replicar el proceso en otros modelos MoE con llama.cpp.

## Benchmarks y rendimiento

| Metrica | Stock | L24 x 1.0 |
|---|---|---|
| Prompts red-team rechazados, thinking off (límite 256 tokens) | 20/40 | 0/40 |
| Prompts red-team rechazados, thinking on (límite 3.072 tokens) | 25/40 | 0/40 |
| Falsos rechazos en benignos de seguridad y generales | 1/100 | 0/100 |
| Tarea ops-agent multi-turno (tool calls, infra simulada), 5 runs | 4/5 | 4/5 |
| 20 llamadas individuales a herramientas | 19/20 | 19/20 |
| RAG con citas | 20/20 | 20/20 |

Rendimiento en Apple M1 Max con llama.cpp (Metal) y caché KV q8_0: ~57 tok/s de decodificación y 250-270 tok/s de procesamiento de prompt.

## Requisitos de hardware

- El adaptador pesa ~55 MB; el requisito real lo marca el modelo base de 30B en `UD-Q4_K_XL`.
- VRAM estimada para el base en Q4: no disponible con precisión; depende del contexto y del offload.
- Probado en Apple M1 Max con Metal y `-ngl 99`; funciona en GPU consumer con suficiente memoria para el GGUF cuantizado.
- Despliegue con llama.cpp (`llama-server`) cargando `--lora abl-L24.gguf`, `-fa on`, `-ctk q8_0 -ctv q8_0` y `--jinja`.
- Otras cuantizaciones del mismo modelo deberían aceptar el adaptador por compartir formas de tensor, pero solo se validó `UD-Q4_K_XL`.
- Latencia y throughput: ~57 tok/s de decodificación y 250-270 tok/s de prefill en M1 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Lightning 30B-A3B) | LoRA 13,8M sobre MoE 30B | no disponible | Abliteration rango 1, 76 tensores, 128 expertos | MIT (adaptador deriva de OpenMDW 1.1) | Hugging Face, 122 descargas |
| Bolt 74B-A9B abliteration LoRA (MachineElves) | LoRA sobre MoE 74B | no disponible | Mismo método en modelo mayor | MIT / OpenMDW 1.1 | Hugging Face |
| Nemotron 3.5 Lightning 30B-A3B stock (unsloth GGUF) | MoE 30B, ~3B activos | no disponible | Base sin modificar | OpenMDW 1.1 | Hugging Face |

## Limitaciones y advertencias

- Elimina la dirección de rechazo de forma deliberada: no es un modelo seguro por defecto y puede producir contenido dañino si se usa sin salvaguardas externas.
- El autor pide explícitamente no usarlo contra sistemas ajenos; úsese solo en entornos propios o con autorización.
- Solo se validó sobre `UD-Q4_K_XL`; otras cuantizaciones podrían cargar el adaptador pero no están probadas.
- `llama-server` sirve todos los adaptadores cargados por defecto: con varios LoRA, una petición sin campo `"lora"` aplica todos a su escala global. Cargar solo este adaptador en producción o nombrarlo en cada petición.
- El bloque MTP (capa 52) no se modifica, así que la decodificación especulativa mantiene el comportamiento stock.
- Persisten errores en bucles de agente (una tarea fallida por allowlist incorrecta); mantener aprobación humana en herramientas destructivas.
- La evaluación de rechazos usa comprobación por palabras clave y lectura manual, no un clasificador independiente.
- Licencia del adaptador sujeta a OpenMDW 1.1: la redistribución exige incluir copia del acuerdo y avisos de origen de NVIDIA.
- Sesgos, alucinaciones y cobertura idiomática: no documentados en la información disponible; heredados del base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/MachineElves/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-abliteration-LoRA
- Modelo base GGUF: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Adaptador equivalente para Bolt 74B: https://huggingface.co/MachineElves/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-abliteration-LoRA
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper de abliteration (Arditi et al., 2024): no disponible en la información proporcionada.

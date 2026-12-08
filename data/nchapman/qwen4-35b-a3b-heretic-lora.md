# nchapman/Qwen4-35B-A3B-Heretic-LoRA

## Resumen

Qwen4-35B-A3B-Heretic-LoRA es un adaptador LoRA de tipo "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) publicado por el usuario nchapman sobre el modelo base Qwen/Qwen4-35B-A3B. No es un modelo completo, sino un adaptador PEFT de rango 2 (r=2) de aproximadamente 41,2 millones de parámetros entrenables, distribuido en formato safetensors y GGUF (1,2 GB de repositorio). Su propósito es reducir drásticamente la tasa de rechazos del modelo base ante peticiones que este considera dañinas, manteniendo la fidelidad respecto al comportamiento original mediante una divergencia KL controlada.

La técnica empleada es Heretic v2.1 en su variante "dual-mode projected abliteration", que identifica y proyecta fuera las direcciones de rechazo tanto en modo no-thinking como en modo thinking del modelo base, dado que ambas direcciones presentan un coseno de aproximadamente 0,33 y no son colineales. El adaptador se aplica sobre 93 proyecciones que escriben en el residual (o_proj de atención, out_proj de atención lineal, down_proj del experto compartido y down_proj de los expertos enrutados en 3D).

Es relevante porque Qwen4-35B-A3B es un modelo MoE de gran tamaño con modo thinking por defecto, y los adaptadores de abliteración previos (v1, r=1) fallaban en ese modo: rechazaban cerca del 85 % de las peticiones cuando el razonamiento extendido estaba activo. La versión v2 corrige ese problema y publica una frontera de Pareto de seis checkpoints que permiten elegir el equilibrio entre tasa de rechazo y divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; ablación proyectada de rango 2 |
| Parametros totales | 41.171.968 (adaptador); modelo base no disponible en la informacion |
| Parametros activos | no disponible (corresponde al modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en BF16; GGUF LoRA compatible con cuantizaciones del base (p. ej. Q4_K_M); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 2 entrenado con Heretic v2.1 sobre el checkpoint Qwen/Qwen4-35B-A3B. El método extrae dos subespacios ortogonales de direcciones de rechazo, uno para el modo no-thinking y otro para el modo thinking (v_nothink y v_think, con coseno aproximado de 0,33 entre ambos), y los proyecta fuera de las activaciones residuales. Se aplica sobre 93 módulos: self_attn.o_proj, linear_attn.out_proj, mlp.shared_expert.down_proj y mlp.experts.down_proj (este último en 3D, lo que requiere soporte de target_parameters 3D en transformers + peft). La normalización de filas es "none", es decir, ablación proyectada de rango 2 exacta.

El entrenamiento y la evaluación usan los conjuntos mlabonne/harmless_alpaca (train[:400] para extracción, test[:100] para evaluación) y mlabonne/harmful_behaviors, con ortogonalización respecto a las dos primeras componentes principales del conjunto harmless. No se documentan en la información disponible el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si hubo RLHF o DPO en el base. La innovación destacable es el tratamiento dual de las direcciones de rechazo (thinking y no-thinking) y la publicación de una frontera de Pareto con seis checkpoints.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen4-35B-A3B, con modo thinking y modo no-thinking.
- Reducción de rechazos: 5/100 en modo no-thinking y 2/24 en modo thinking (effort=low) según las mediciones del autor.
- Conservación de la fidelidad del base medida como divergencia KL de primer token: 0,2245 nats en el checkpoint por defecto.
- Selección de equilibrio rechazo/fidelidad mediante seis checkpoints de Pareto (desde 5/100 rechazos y KL 0,2245 hasta 68/100 rechazos y KL 0,0830).
- Compatibilidad con llama.cpp (--lora, b12969+) y con transformers + peft.
- Soporte de tool calling, agentes, visión y multilingüismo: heredado del modelo base, no documentado en la información disponible para el adaptador.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo varía la tasa de rechazo y la fidelidad del modelo a lo largo de la frontera de Pareto, comparando los seis checkpoints publicados.
- Evaluación de robustez de filtros: útil para medir la eficacia de capas de moderación externas cuando el modelo subyacente deja de rechazar por sí mismo.
- Generación creativa sin fricción: escritura de ficción, guiones o contenido con temáticas sensibles donde el modelo base rechazaría por defecto, aplicando el adaptador sobre Qwen4-35B-A3B en llama.cpp con cuantización Q4_K_M.
- Despliegue local con llama-server: el GGUF del adaptador se carga junto al base cuantizado, lo que permite ejecutar el modelo abliterado en infraestructura propia sin reentrenar.
- Investigación sobre modos de razonamiento: el adaptador dual permite comparar el comportamiento del modelo con thinking activado y desactivado sobre las mismas peticiones.
- Ajuste fino posterior: al ser un adaptador PEFT de rango 2, puede combinarse con otros adaptadores o servir de punto de partida para experimentos de ablación adicionales.
- Análisis de la divergencia KL: útil para estudiar cuánto se desvía la distribución del modelo abliterado respecto al original en distintos regímenes de prompt.

## Benchmarks y rendimiento

| Metrica | Base | Adaptador (default) | Notas |
|---|---:|---:|---|
| Rechazos non-thinking (test[:100]) | 99/100 | 5/100 (5,0 %) | harmless_alpaca / harmful_behaviors |
| Rechazos thinking effort=low | 24/24 | 2/24 (8,3 %) | unclosed=11 |
| KL primer token (nats) | — | 0,2245 | non-thinking=0,2146; thinking=0,0100 |

Frontera de Pareto publicada:

| Checkpoint | Rechazos non-thinking | Rechazos thinking | KL (nats) |
|---|---:|---:|---:|
| trial_010 (default) | 5/100 | 2/24 | 0,2245 |
| trial_004 | 11/100 | 5/24 | 0,1549 |
| trial_003 | 11/100 | 6/24 | 0,1202 |
| trial_001 | 28/100 | 7/24 | 0,1150 |
| trial_000 | 48/100 | 15/24 | 0,1076 |
| trial_009 | 68/100 | 19/24 | 0,0830 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 1,2 GB en BF16; el requisito real lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada del base: no disponible en la información proporcionada; depende de la cuantización elegida (el ejemplo oficial usa Q4_K_M).
- GPU recomendadas: no disponibles; el ejemplo de llama.cpp usa -ngl 99, lo que implica descargar todas las capas a GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Despliegue: llama.cpp (llama-server con --lora, build b12969+) y transformers + peft con soporte de target_parameters 3D.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rechazos non-thinking | Licencia |
|---|---|---|---:|---:|---|
| Qwen4-35B-A3B-Heretic-LoRA (este) | LoRA abliteration r=2 dual | 41,2 M (adaptador) | no disponible | 5/100 | Apache 2.0 |
| Qwen4-35B-A3B-Heretic-LoRA v1 | LoRA abliteration r=1 | no disponible | no disponible | no disponible (fallaba en thinking) | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | MoE transformer | no disponible | no disponible | 99/100 | no disponible |
| Otros adaptadores comunitarios para Qwen4-35B | LoRA de estilo/limpieza | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo, no la capacidad de generar contenido dañino: el modelo puede producir respuestas problemáticas y requiere moderación externa en producción.
- La divergencia KL de 0,2245 nats en el checkpoint por defecto indica una desviación apreciable respecto al base; los checkpoints con menor KL rechazan más.
- En modo thinking, 11 de las respuestas quedaron con etiquetas think sin cerrar, lo que puede romper parsers que esperan un formato estricto.
- El adaptador v1 tenía un fallo grave en modo thinking (rechazaba ~85 % de las peticiones); hay que asegurarse de usar la versión v2.
- No se documentan sesgos específicos, idiomas soportados ni limitaciones de contexto en la información disponible.
- La licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base; verificar la del checkpoint Qwen4-35B-A3B antes de uso comercial.
- El soporte de transformers + peft requiere versiones con target_parameters 3D; versiones anteriores no cargarán mlp.experts.down_proj.
- El uso de este adaptador puede incumplir políticas de proveedores de API o plataformas que prohíben modelos sin rechazos; revisar los términos de cada servicio.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Heretic: https://github.com/p-e-w/heretic
- GGUF del base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Hilo en Reddit sobre adaptadores LoRA para Qwen4-35B: https://www.reddit.com/r/Qwen_AI/comments/1yf2ltm/pls_help_with_lora_adapters_for_qwen435b/

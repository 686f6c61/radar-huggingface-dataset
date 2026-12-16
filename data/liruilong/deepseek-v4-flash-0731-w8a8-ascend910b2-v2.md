# liruilong/deepseek-v4-flash-0731-w8a8-ascend910b2-v2

## Resumen

DeepSeek-V4-Flash-0731-W8A8-Ascend910B2 (v2) es una cuantizacion comunitaria en formato W8A8 dynamic para Ascend 910B2 del modelo DeepSeek-V4-Flash-0731, publicada por el usuario liruilong. No es una cuantizacion oficial de DeepSeek: parte del modelo abliterated de cebeuq (revision 21bd923c2574d9edcd7b914885024ce72fd5c076), que modifica unicamente 92 de los 72.317 tensores (0,13%) respecto al modelo base, concretamente los pesos `attn.wo_b` de 43 capas y 3 capas MTP.

El modelo hereda la arquitectura DeepseekV4ForCausalLM: 43 capas, hidden size 4096, 256 expertos enrutados con 6 activos por token mas 1 experto compartido, y prediccion multi-token (MTP). El modelo base declara 284B parametros totales y 13B activos, con una ventana de contexto nativa de 1.048.576 tokens. Esta version cuantiza a INT8 de peso con escalas F32 por canal de salida y se distribuye en 78 shards safetensors que suman aproximadamente 291,84 GiB.

Es relevante porque ofrece una via de despliegue del modelo en hardware Ascend 910B2 mediante vLLM-Ascend, con soporte de decodificacion especulativa DSpark y tool calling, aunque su uso esta restringido a entornos con 8 aceleradores NPU de 64 GB HBM cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV4ForCausalLM (transformer MoE con MTP), 43 capas, hidden 4096 |
| Parametros totales | 284B (segun model card del modelo base) |
| Parametros activos | 13B (segun model card del modelo base); 6 de 256 expertos enrutados mas 1 compartido |
| Longitud de contexto | 1.048.576 nativo; 786.432 en configuracion de produccion Ascend |
| Tipos de cuantizacion | W8A8 dynamic: INT8 weight + F32 scale/offset por canal de salida; tensores FLOAT conservados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (78 shards, ~291,84 GiB, 107.771 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 43 capas, dimension oculta 4096 y 256 expertos enrutados, de los cuales se activan 6 por token, mas un experto compartido. Incluye cabezas MTP (multi-token prediction) para decodificacion especulativa. El modelo base se distribuye originalmente en FP8 E4M3 para tensores densos, FP4 E2M1 empaquetado para expertos y escalas de bloque E8M0, conservando los pesos MTP/DSpark.

El proceso de cuantizacion de esta version desquantiza tensor a tensor los pesos del modelo abliterated de cebeuq y aplica cuantizacion simetrica INT8 por canal de salida, generando el triplet `weight / weight_scale / weight_offset`. No se aplicaron tecnicas como QuaRot, Flex Smooth Quant ni calibracion con datos. La modificacion abliterated afecta solo a 92 claves de peso/escala en las capas `attn.wo_b` (46 en F8_E4M3 y 46 en F8_E8M0), de modo que 72.225 de los 72.317 tensores son byte-identicos al modelo base. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni sobre procesos de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con hasta 786.432 tokens de contexto en produccion.
- Razonamiento multi-paso y modo de razonamiento, con parser dedicado (`--reasoning-parser deepseek_v4`).
- Tool calling y function calling, con parser `deepseek_v4` y `--enable-auto-tool-choice`.
- Soporte de agentes mediante tool calling y cadenas multi-paso.
- Capacidades multilingues: no disponible (el campo de idiomas no esta declarado).
- Decodificacion especulativa DSpark con 7 tokens especulativos.
- Comportamiento sin rechazo (abliterated/uncensored) por modificacion de pesos `attn.wo_b`.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con 786.432 tokens de contexto en produccion, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia largos sin truncar.
- Generacion de codigo en pipelines de CI/CD: el soporte nativo de tool calling y function calling permite integrarlo como agente que invoca herramientas de build, tests o despliegue.
- Analisis de documentos extensos: la ventana de contexto nativa de 1.048.576 tokens permite procesar libros, informes o bases de codigo completas en una sola pasada.
- Agentes autonomos multi-paso: el modo de razonamiento y la decodificacion especulativa DSpark reducen la latencia en tareas encadenadas de planificacion y ejecucion.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, resulta util para estudiar el efecto de modificar pesos `attn.wo_b` sobre el comportamiento de rechazo.
- Evaluacion de cuantizacion en Ascend: sirve como referencia para medir el impacto de W8A8 dynamic frente a FP8/FP4 nativo en hardware Ascend 910B2 con vLLM-Ascend.
- Despliegue en entornos con NPU Ascend: el repositorio incluye `serve-example.sh` y una unidad systemd de ejemplo para levantar el servicio con TP8 y EP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de despliegue en 8x Ascend 910B2:

| Metrica | Valor |
|---|---|
| TTFT prompt 8K | 1,374 s |
| TTFT prompt 32K | 3,773 s |
| TTFT prompt 128K | 14,346 s |
| Pruebas funcionales | models/chat/stream/tool_call superadas |

## Requisitos de hardware

- VRAM: 8x Ascend 910B2 con 64 GB HBM por tarjeta (512 GB agregados), configuracion verificada. El repo ocupa ~291,84 GiB de pesos en disco.
- GPU/NPU recomendadas: 8x Ascend 910B2. 8x Ascend 910B3 requiere revalidacion segun la model card.
- Compatibilidad con GPU consumer: no disponible; el formato W8A8 Ascend y la cuantizacion especifica no estan pensados para RTX 4090 ni similares.
- Opciones de despliegue: vLLM-Ascend v0.32.0rc1 con CANN 9.2.1, imagen `quay.nju.edu.cn/ascend/vllm-ascend:v0.32.0rc1`. Paralelismo TP8 + EP, `--max-model-len 786432`, `--max-num-batched-tokens 8192`, `--max-num-seqs 32`, `--gpu-memory-utilization 0.9`.
- Decodificacion especulativa: DSpark con `num_speculative_tokens=7` y `enforce_eager=true`.
- Latencia y throughput: TTFT de 1,374 s (8K), 3,773 s (32K) y 14,346 s (128K) en 8x 910B2; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731 (base) | 284B / 13B activos | 1.048.576 | FP8 + FP4 + E8M0 | no disponible | Hugging Face |
| DeepSeek-V4-Flash-0731-abliterated (cebeuq) | 284B / 13B activos | 1.048.576 | FP8 + FP4 + E8M0 | no disponible | Hugging Face |
| DeepSeek-V4-Flash-0731-W8A8-Ascend910B2 v2 (este) | 284B / 13B activos | 786.432 en produccion | W8A8 dynamic INT8 | MIT | Hugging Face, ModelScope |
| Version previa de 79 shards (Bahushruth ARA) | 284B / 13B activos | no disponible | W8A8 dynamic | no disponible | no disponible |

La diferencia clave frente al modelo base es el formato de cuantizacion (INT8 W8A8 en lugar de FP8/FP4) y la modificacion abliterated en 92 tensores. Frente a la version previa de 79 shards, la model card indica que no son el mismo origen de pesos: 11 de 12 tensores representativos son byte-identicos, 165 de 35.679 escalas difieren y 1 de 60 pesos aleatorios difiere.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria no oficial: no debe asumirse equivalencia con una cuantizacion W8A8 de DeepSeek.
- La cuantizacion no empleo QuaRot, Flex Smooth Quant ni calibracion, por lo que puede haber degradacion de calidad no medida.
- El modelo es abliterated/uncensored: puede emitir contenido que el modelo base rechazaria, con implicaciones legales y de seguridad en produccion.
- La ventana de contexto nativa es 1.048.576, pero en Ascend se limita a 786.432; el prefill se trocea con `--max-num-batched-tokens 8192`, lo que afecta al TTFT en prompts largos.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue no esta garantizado.
- El despliegue requiere 8x Ascend 910B2 y vLLM-Ascend v0.32.0rc1 con CANN 9.2.1; no hay soporte documentado para GPU NVIDIA ni consumer.
- La licencia MIT del repo aplica a la cuantizacion; el modelo base puede tener condiciones adicionales no declaradas en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no se publican benchmarks de fidelidad ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/liruilong/deepseek-v4-flash-0731-w8a8-ascend910b2-v2
- ModelScope: https://modelscope.cn/models/liruilongs/deepseek-v4-flash-0731-w8a8-ascend910b2-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Modelo abliterated de cebeuq: https://huggingface.co/cebeuq/DeepSeek-V4-Flash-0731-abliterated (revision 21bd923c2574d9edcd7b914885024ce72fd5c076)
- Imagen de contenedor vLLM-Ascend: quay.nju.edu.cn/ascend/vllm-ascend:v0.32.0rc1

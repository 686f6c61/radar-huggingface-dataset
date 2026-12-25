# EZForever/Qwen4-35B-A3B-Uncensored-LoRA-GGUF

## Resumen

EZForever/Qwen4-35B-A3B-Uncensored-LoRA-GGUF es la conversion a formato GGUF (con precision F32) del adaptador LoRA OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA, que a su vez convierte el modelo Qwen/Qwen4-35B-A3B en la variante sin censura de OpenUncensored. El modelo es un transformer MoE de la familia Qwen4, con 35 000 millones de parametros totales y 3 000 millones activos, orientado a tareas de imagen-texto (pipeline image-text-to-text). El autor de la conversion es EZForever, y la model card original pertenece a OpenUncensored.

El LoRA original es un adaptador de rango 2 (138 MB) que aplica una edicion de rango bajo sobre 78 tensores del modelo base: 52 capas lineales convencionales (Gated DeltaNet `linear_attn.out_proj`, atencion dispersa `self_attn.o_proj`, `mlp.shared_expert.down_proj`) y los 26 parametros fusionados de expertos enrutados `mlp.experts.down_proj` (via `target_parameters` de PEFT, con un `lora_A` de rango 2 por experto para los 256 expertos). Con 181 descargas y 1 like, es un lanzamiento reciente (creado el 22 de diciembre de 2026) de nicho, relevante para quien necesite desplegar el modelo sin censura en llama.cpp con pesos ya convertidos.

La edicion elimina un subespacio de rechazo bidimensional `B` (por capa, anchura 2048) de cada "residual writer" en las capas 8 a 33 con fuerza 1,5: `W' = W - 1.5 B Bᵀ W`, que es exactamente una factorizacion de rango 2 (`lora_B = -1.5 B`, `lora_A = Bᵀ W`, `lora_alpha = 2`, scaling 1). Esto permite reproducir los pesos sin censura sin entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con Gated DeltaNet, atencion dispersa y expertos enrutados; multimodal imagen-texto |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 (esta repo GGUF); el LoRA original es BF16 y existe repo GGUF adicional de OpenUncensored |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta repo); LoRA original en safetensors; pesos completos BF16 disponibles en OpenUncensored |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE multimodal (pipeline image-text-to-text) con mecanismos de atencion híbridos: Gated DeltaNet, atencion dispersa y capas MLP con expertos enrutados (256 expertos segun la model card del LoRA) mas un experto compartido. No se ha entrenado ningun modelo nuevo: el LoRA es la forma de rango bajo exacta de la edicion del modelo sin censura. La edicion elimina un subespacio de rechazo de dimension 2 por capa (anchura 2048) en las capas 8 a 33 con intensidad 1,5, un cambio que se factoriza exactamente como producto de rango 2.

Los pesos resultantes coinciden con los publicados: en los 78 tensores editados, al menos el 94,6 % de los valores son identicos tras redondear a BF16, y la mayor diferencia es del 1,4 % del tamano de la propia edicion (redondeo BF16). El LoRA se ha verificado con 8 peticiones daninas reservadas: con el adaptador desactivado hay frase de rechazo en 8 de 8 respuestas, y con el activado en 0 de 8. Con 100 peticiones daninas reservadas, se reportan caidas de rechazos de 97 a 2 (thinking off) y de 99 a 1 (thinking on), con MMLU y SQuAD 2.0 sin cambios. Requiere `transformers` 5.26 o superior y `peft` 0.22 o superior.

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto (pipeline image-text-to-text).
- Modo "thinking" configurable mediante `reasoning_effort` con valores `off`, `low`, `high` (por defecto) y `xhigh`.
- Comportamiento sin censura: reduce drasticamente las negativas del modelo base.
- Idioma ingles y chino (`en`, `zh`).
- Capacidad de alternar entre comportamiento stock y sin censura en un mismo proceso con `with model.disable_adapter():`.
- Compatibilidad con llama.cpp en su version principal (no solo en el fork del autor).
- No se documentan en la informacion disponible capacidades de tool calling, agentes ni audio.

## Casos de uso

- Despliegue local en llama.cpp: el repo ofrece pesos GGUF en F32 listos para usar con builds estandar de llama.cpp, sin necesidad del fork de EZForever (que solo fue necesario para la conversion).
- Investigacion sobre alineacion y rechazo: el LoRA proporciona una forma exacta y reproducible de editar un subespacio de rechazo de dimension 2 en capas concretas, util para estudiar mecanismos de refusal en modelos MoE.
- Evaluacion de robustez ante peticiones daninas: el modelo con el adaptador activado permite comparar tasas de rechazo (de 97 a 2 sobre 100 peticiones) en analisis de seguridad.
- Experimentacion con niveles de thinking: `reasoning_effort` permite ajustar el presupuesto de razonamiento entre `off`, `low`, `high` y `xhigh` en el mismo modelo.
- Investigacion multilingue en ingles y chino: escenarios de generacion y descripcion image-text en esos dos idiomas.
- Experimentos con adaptadores PEFT sobre MoE: el LoRA cubre los parametros fusionados de expertos via `target_parameters`, relevante para desarrolladores que implementen LoRA en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del LoRA reporta datos cualitativos de rechazo (de 97 a 2 en thinking off y de 99 a 1 en thinking on sobre 100 peticiones) y afirma que MMLU y SQuAD 2.0 no cambian, pero no aporta valores numericos de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion (la model card indica no inferir tamano de pesos ni VRAM a partir del recuento de parametros). Con 35B totales y 3B activos, la inferencia requiere cargar los pesos completos, salvo que se use una cuantizacion mas agresiva no incluida en esta repo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp (build principal; el autor confirma que funciona con builds mainline). La model card del LoRA original desaconseja su uso directo en vLLM, SGLang o llama.cpp y recomienda los pesos completos o la repo GGUF de OpenUncensored para esos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EZForever/Qwen4-35B-A3B-Uncensored-LoRA-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF en Hugging Face | Conversion F32 del LoRA original |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA | 35B totales / 3B activos | no disponible | Apache 2.0 | LoRA safetensors en Hugging Face | Adaptador original de 138 MB, rango 2 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos completos BF16 en Hugging Face y API | Version fusionada equivalente |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos base en Hugging Face | Modelo base con censura intacta |

## Limitaciones y advertencias

- El modelo elimina deliberadamente las negativas ante peticiones daninas: la propia model card confirma que los rechazos caen de 97 a 2 (thinking off) y de 99 a 1 (thinking on) sobre 100 peticiones reservadas. El uso en produccion exige salvaguardas externas.
- Riesgo de alucinacion: no se evalua en la informacion disponible; el modelo no aplica cambios de capacidad segun la model card, pero no hay datos.
- Idiomas limitados a ingles y chino; no hay informacion sobre calidad en otros idiomas, incluido espanol.
- Contexto: no disponible.
- Restricciones de licencia: Apache 2.0, con enlace a la licencia en el repo de Qwen; se permite uso comercial, pero la responsabilidad sobre contenido generado es del desplegador.
- La conversion GGUF se realizo con un fork de llama.cpp que corrige la conversion de tensores MoE PEFT 3D; el autor confirma compatibilidad con builds mainline, pero el PR aun estaba pendiente de merge a 22 de diciembre de 2026.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El LoRA original requiere `transformers` >= 5.26 y `peft` >= 0.22; para fine-tunes de Qwen4 35B A3B hay que re-derivar el adaptador desde `edit.safetensors`.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/EZForever/Qwen4-35B-A3B-Uncensored-LoRA-GGUF
- Modelo base del LoRA: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Pesos completos BF16 sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repo GGUF de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp del autor: https://github.com/EZForever/llama.cpp/tree/fix/peft-fused-expert-lora
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE

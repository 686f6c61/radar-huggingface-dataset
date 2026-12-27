# goodmai/Qwen3.5-9B-MTP

## Resumen
`goodmai/Qwen3.5-9B-MTP` es un repositorio auxiliar que contiene unicamente la cabeza de prediccion multi-token (MTP, *multi-token prediction*) extraida del checkpoint oficial `Qwen/Qwen3.5-9B`. No es un modelo completo: es un paquete de 15 tensores en BF16 (~464 MiB) empaquetados en un unico fichero `mtp.safetensors`, que se usa como modulo borrador (*draft head*) para decodificacion especulativa junto al modelo base.

El motivo de su existencia es practico: el modelo cuantizado `z-lab/Qwen3.5-9B-PARO` declara `mtp_num_hidden_layers: 1` en su `config.json` pero no incluye ningun tensor `mtp.*`, por lo que vLLM inicializa el modulo borrador con pesos aleatorios y la tasa de aceptacion cae al 0 %. Este repositorio aporta los pesos que faltan, copiados literalmente del modelo base BF16 sin modificacion, para que la decodificacion especulativa funcione de verdad.

Es relevante ahora porque la decodificacion especulativa es una de las tecnicas mas extendidas para acelerar la inferencia de LLM en GPU de consumo, y este repo resuelve un caso concreto de integracion rota con vLLM. Su tamano minimo (menos de 0,5 GB) y su verificabilidad mediante sumas SHA256 por tensor lo hacen facil de auditar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de prediccion multi-token (MTP) sobre transformer, extraida de `Qwen/Qwen3.5-9B` |
| Parametros totales | no disponible (15 tensores BF16, ~464 MiB en disco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Heredada del modelo base `Qwen/Qwen3.5-9B`; no se especifica en la model card |
| Tipos de cuantizacion | Pesos en BF16; el modelo base puede ejecutarse en INT4 (paroquant) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de `Qwen/Qwen3.5-9B`) |
| Formato de pesos | safetensors (un unico fichero `mtp.safetensors`) + `SHA256SUMS` |

## Arquitectura y entrenamiento
El repositorio no entrena nada: redistribuye sin modificar los tensores `mtp.*` del checkpoint oficial BF16 de `Qwen/Qwen3.5-9B`. El proceso de extraccion consistio en leer las dos particiones de safetensors del modelo base que contienen las claves `mtp.*` segun `model.safetensors.index.json` y guardarlas en un unico fichero. La model card indica que se trata de 15 tensores BF16 y que cada uno tiene su suma SHA256 publicada en `SHA256SUMS` para verificacion.

La cabeza MTP se usa como *draft head* dentro de un esquema de decodificacion especulativa: el modelo borrador propone varios tokens futuros y el modelo verificador (aqui, `Qwen3.5-9B-PARO`) los acepta o rechaza en una sola pasada. La model card documenta que la cabeza fue entrenada contra estados ocultos en BF16, y que la cuantizacion INT4 introduce ruido que penaliza mas la aceptacion en modelos pequenos (9B) que en mayores (27B). No se proporcionan datos sobre el dataset de entrenamiento ni sobre tecnicas de alineamiento (RLHF/DPO) de la cabeza MTP.

## Capacidades
- Prediccion multi-token como modulo borrador para decodificacion especulativa en vLLM.
- Integracion via la herramienta `paroquant-inject-mtp`, que enlaza simbolicamente los safetensors del LM superior y escribe solo el shard MTP.
- Uso en despliegue local mediante Basalt (Swift 6.4 / MLX) en Apple Silicon con el flag `--mtp`.
- Inferencia con el modelo base multimodal: la model card indica que el *vision encoder* multimodal fue verificado funcionando tras inyectar esta cabeza.
- No aporta capacidades propias de generacion, razonamiento, codigo o tool calling: esas residen en `Qwen/Qwen3.5-9B`.

## Casos de uso
- Acelerar inferencia en una GPU de 24 GB: sirve de borrador junto a `Qwen3.5-9B-PARO` cuantizado en INT4 con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'` en vLLM, alcanzando ~120 tok/s en stream unico y ~72 % de aceptacion.
- Reparar despliegues de decodificacion especulativa rotos: si un usuario esta ejecutando `z-lab/Qwen3.5-9B-PARO` con `method: "mtp"` y ve 0 % de aceptacion, este repo aporta los tensores faltantes sin reinstalar 14 GB de pesos.
- Servidores locales en Apple Silicon: mediante Basalt (`basalt serve --model goodmai/Qwen3.5-9B-MTP --mtp --rest`) se expone un servidor compatible con local OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP, util para integrar el modelo en agentes locales sin Python.
- Evaluaciones reproducibles: las sumas SHA256 por tensor permiten auditar que los pesos MTP coinciden exactamente con los del checkpoint oficial, util en pipelines de validacion de modelos o investigacion de cuantizacion.
- Investigacion en decodificacion especulativa: permite medir tasas de aceptacion de MTP sobre distintas cuantizaciones del mismo modelo base y comparar con las cifras publicadas (72 % a 9B frente a ~92 % en modelos mayores).
- Experimentos con MCP y tool use local: la combinacion Basalt + MCP permite exponer el modelo base en un flujo de agentes sobre macOS 27+ con Apple Silicon, sin dependencias Python.

## Benchmarks y rendimiento
| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput de salida (stream unico, greedy) | ~120 tok/s | GPU de 24 GB, paroquant INT4, `num_spec=2` |
| Aceptacion media del borrador | ~72 % | Media a traves de posiciones |
| Codificador de vision multimodal | funcionando | Verificado tras inyectar MTP |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para el shard MTP: inferior a 1 GB (0,5 GB en disco, 15 tensores BF16); el coste principal recae en el modelo base.
- GPU recomendadas: una GPU de 24 GB es suficiente para el caso medido (paroquant INT4 + MTP + `num_spec=2`). No se han publicado cifras para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, al menos en GPUs de 24 GB como la configuracion medida; no se especifica comportamiento en 16 GB o 12 GB.
- Opciones de despliegue: vLLM con `--speculative-config '{"method": "mtp"}'`; Basalt v0.11.0+ (Swift 6.4 / MLX) en Apple Silicon; `paroquant-inject-mtp` para preparar el directorio del modelo antes de servir.
- Latencia y throughput: ~120 tok/s en stream unico (greedy) y ~72 % de aceptacion en el caso medido; la model card advierte que la ganancia neta puede ser marginal en el tamano mas pequeno y recomienda hacer bench del caso concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos MTP | Licencia | Uso principal |
|---|---|---|---|---|
| `goodmai/Qwen3.5-9B-MTP` | Cabeza MTP aislada | Si (15 tensores BF16) | Apache 2.0 | Reparar decodificacion especulativa en paroquant/Qwen3.5-9B |
| `z-lab/Qwen3.5-9B-PARO` | Modelo completo cuantizado | Declarado pero ausente (0 tensores `mtp.*`) | Apache 2.0 | Inferencia cuantizada de Qwen3.5-9B |
| `Qwen/Qwen3.5-9B` | Modelo completo BF16 | Si (embebida en los safetensors) | Apache 2.0 | Base oficial |
| `guru87/Qwen3.5-9B-MTP` | Cabeza MTP aislada (origen upstream) | Si | Apache 2.0 | Mismo fin, repo original |

## Limitaciones y advertencias
- Este repo no es un modelo autonomo: no puede generar texto por si mismo; requiere el modelo base y un servidor compatible (vLLM o Basalt).
- La aceptacion baja a ~72 % en 9B (frente a ~92 % en 27B) porque la cabeza fue entrenada con estados ocultos en BF16 y la cuantizacion INT4 penaliza mas la prediccion en modelos pequenos. La ganancia neta puede ser marginal.
- No se han publicado datos sobre sesgos, alucinacion ni idiomas soportados especificos de la cabeza; estos dependen del modelo base `Qwen/Qwen3.5-9B`.
- La licencia Apache 2.0 se hereda del modelo base; el repo no introduce restricciones adicionales, pero redistribuye pesos del checkpoint upstream.
- El flujo de inyeccion `paroquant-inject-mtp` utiliza enlaces simbolicos a los safetensors del modelo base; cualquier manipulacion erronea del directorio resultado puede producir pesos inconsistentes. Se recomienda verificar `SHA256SUMS`.
- No hay cifras publicadas para GPUs NVIDIA distintas a la configuracion de 24 GB medida; hacer bench antes de confiar en el speed-up.
- El repo Basalt requiere macOS 27+ / Swift 6.4 / Apple Silicon; no esta disponible en otras plataformas.

## Enlaces
- Hugging Face: https://huggingface.co/goodmai/Qwen3.5-9B-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repo upstream de la cabeza MTP: https://huggingface.co/guru87/Qwen3.5-9B-MTP
- `z-lab/Qwen3.5-9B-PARO`: https://huggingface.co/z-lab/Qwen3.5-9B-PARO
- `paroquant-inject-mtp` (GitHub): https://github.com/guru1987/paroquant
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Lanzador 1-click (Apple Silicon): https://goodmai-run-with-basalt.static.hf.space/
- Web de Basalt: https://bas-alt.vercel.app
- Agent index: https://bas-alt.vercel.app/llms.txt
- ModelScope index: https://www.modelscope.ai/models/goodmai/Basalt

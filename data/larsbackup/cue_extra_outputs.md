# larsbackup/CUE_extra_outputs

## Resumen

CUE_extra_outputs no es un modelo generativo al uso, sino un repositorio de artefactos de evaluacion del proyecto CUE (text context for driving video models and planners), un trabajo de investigacion sobre modelos de mundo y planificadores para conduccion autonoma condicionados por texto. El repositorio lo publica el usuario larsbackup y contiene 6.394 ficheros (4,04 GB segun la model card, 3,3 GB segun el tamano reportado por Hugging Face) almacenados en sus rutas relativas originales bajo el prefijo `CUE/`. El proyecto se detuvo el 29 de noviembre de 2026.

El contenido principal son salidas de evaluacion de un modelo de video condicionado por texto sobre ventanas de NAVSIM navtest: ficheros `texts_*.jsonl` con los textos dados al modelo por ventana (texto vacio, prefijo fijo, frases de ego-movimiento, descripciones de escena escritas por un VLM, controles barajados), ficheros `loss_*.jsonl` con la perdida de denoising a cinco niveles de ruido, mapas espaciales de perdida en `.npz`, y comparaciones con el modelo publico ReSim sobre 300 clips de validacion. Tambien incluye salidas de planificadores sobre navtest, listas de frames de navtrain, manifiestos de ventanas de ScenePilot y adaptadores LoRA de 18 ejecuciones del VLM que redacta las descripciones.

Es relevante ahora porque documenta un experimento reproducible sobre si el contexto textual mejora la prediccion de video en conduccion y porque expone adaptadores LoRA entrenados sobre modelos Qwen3.5 de 0,8B, 2B y 4B. No obstante, el codigo que escribe y lee estos ficheros (paquetes Python `cue` y `tide`) no esta incluido, lo que limita su reutilizacion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos; los adaptadores LoRA se aplican sobre Qwen3.5 de 0,8B, 2B y 4B) |
| Parametros totales | no disponible como modelo unico; adaptadores LoRA sobre bases de 0,8B, 2B y 4B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan ejecuciones con sufijo `q4b`, sin detalle de esquema) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no comerciales de investigacion heredados de NAVSIM / OpenScene sobre nuPlan; los adaptadores VLM quedan bajo la licencia de Qwen3.5) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`), JSONL, JSON, NPZ, PT, YAML, TSV |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia de modelo, sino que agrupa artefactos de varias piezas. Por un lado, un modelo de video condicionado por texto evaluado sobre ventanas de NAVSIM navtest (mayoritariamente 512 ventanas), con perdida de denoising medida a cinco niveles de ruido y mapas espaciales de perdida por ventana. Por otro, un VLM redactor de descripciones de escena, afinado sobre modelos Qwen3.5 (tamanos `q08b`, `q2b`, `q4b`; 4B cuando el nombre de la ejecucion no indica tamano, salvo `grpo_smoke_1118`, que usa el 2B). Se documentan 18 ejecuciones del redactor, de las cuales seis guardaron adaptadores LoRA (`dw_smoke_*`, `grpo_smoke_1118`, `sft_true_long4`, `simwam_smoke`, `wan_smoke5`, `wanrw_vl1000_swap`), incluyendo checkpoints por paso bajo `checkpoints/step_*`; el resto solo conserva `run_config.json`, `train_log.jsonl` y `samples.jsonl`.

Entre las tecnicas empleadas se infieren, por los nombres de las ejecuciones, ajuste supervisado (SFT), optimizacion por politica con GRPO (`grpo_*`), y para `wanrw_sft*` un modelo fusionado de `CUE_text_context_models/prompter_merged_sft`. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Los datos base derivan de NAVSIM / OpenScene, construido sobre nuPlan, y de los videos de ScenePilot, cuyos frames no se incluyen (solo indices con token, region, video, numero de frame y rutas antiguas).

## Capacidades

- Evaluacion de modelos de video condicionados por texto en conduccion autonoma: medida de perdida de denoising a cinco niveles de ruido por ventana y variante de texto.
- Analisis contrafactual de contexto textual: comparacion entre texto vacio, prefijo fijo, frases de ego-movimiento, descripciones de escena generadas por VLM y controles barajados.
- Cuantificacion del efecto de una descripcion sobre la perdida del modelo de video frente a no dar descripcion (`CUE/pvi/`, sobre 2.000 a 12.000 ventanas).
- Generacion de descripciones de escena mediante VLM afinado (adaptadores LoRA sobre Qwen3.5 de 0,8B, 2B y 4B).
- Salidas de planificadores sobre navtest en varias configuraciones (`r0_context`, `r0_noprompt`, `r0_hindsight_causal`, `ref_wajepa`) con trayectorias en pickle.
- Comparacion con el modelo publico ReSim sobre 300 clips de validacion (`*_resim*`).
- Mapas espaciales de perdida por ventana en `.npz` para inspeccion cualitativa de donde falla el modelo.
- No incluye tool calling, soporte de agentes, modo thinking ni capacidades multimodales de uso general: es un corpus de evaluacion, no un modelo desplegable.

## Casos de uso

- Reproduccion de experimentos de condicionamiento textual en modelos de mundo para conduccion: usar los ficheros `texts_*.jsonl` y `loss_*.jsonl` de `CUE/zs/` para replicar el analisis de si una descripcion de escena reduce la perdida de denoising frente a un prefijo fijo o texto vacio.
- Investigacion sobre evaluacion contrafactual: los controles barajados y las variantes de texto permiten medir cuanto de la mejora se debe al contenido semantico y cuanto a la mera presencia de texto.
- Analisis de sensibilidad al ruido: los cinco niveles de ruido por ventana permiten estudiar en que regimen de difusion el contexto textual aporta mas informacion.
- Estudio de planificadores de trayectoria: los pickles de `CUE/eval/` con salidas `r0_context`, `r0_noprompt` y `r0_hindsight_causal` sirven para comparar el efecto del contexto en la planificacion sobre navtest.
- Reutilizacion de adaptadores LoRA para redaccion de descripciones de escena: los seis adaptadores guardados en `CUE/prompter/<run>/` pueden cargarse sobre las bases Qwen3.5 correspondientes para generar descripciones de escena de conduccion, previa correccion de `base_model_name_or_path`, que apunta a una ruta local antigua.
- Auditoria de metodologia: el `manifest.tsv` con tamano y sha256 de cada fichero permite verificar integridad y trazabilidad de un pipeline de evaluacion completo.
- Construccion de indices de datasets de conduccion: las listas de frames de navtrain (`navtrain_frames*`, `navtrain_complete.yaml`) y los manifiestos de ventanas de ScenePilot (4.000 de entrenamiento y 512 de evaluacion) sirven para reconstruir particiones, aunque los frames deben obtenerse de las fuentes originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene perdidas de denoising y comparaciones con ReSim, pero la model card no reporta cifras agregadas (MMLU, HumanEval, GSM8K ni metricas de conduccion como PDMS) que puedan tabularse sin inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el conjunto; los adaptadores LoRA sobre Qwen3.5 de 0,8B, 2B y 4B requeririan, en cuantizacion de 16 bits, aproximadamente 2 GB, 5 GB y 9 GB respectivamente solo para los pesos base, mas overhead de activaciones y del modelo de video asociado.
- GPU recomendadas: no disponibles. Para las bases Qwen3.5 de 0,8B y 2B bastaria una GPU consumer con 8-12 GB; para la de 4B, 16 GB o mas.
- Cabe en GPU consumer: probablemente si para los adaptadores pequenos (0,8B y 2B); el modelo de video condicionado por texto no tiene requisitos documentados.
- Opciones de despliegue: los adaptadores son compatibles con PEFT sobre transformers; para el modelo de video no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: 3,3 GB de repositorio; los dos caches de imagenes de navtest (`eval/navtest2k_480x832.pt` y `eval/navtestf2k_480x832.pt`, 3,3 GB cada uno) se excluyeron y deben reconstruirse desde NAVSIM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CUE_extra_outputs | Repositorio de artefactos de evaluacion (adaptadores LoRA sobre Qwen3.5 0,8B/2B/4B) | No aplica como modelo unico | no disponible | other (no comercial por herencia de NAVSIM/nuPlan) | Hugging Face, 0 descargas |
| ReSim | Modelo de simulacion/resimulacion de conduccion | no disponible | no disponible | no disponible | Referenciado en la model card; comparado sobre 300 clips de validacion |
| CUE_text_context_models | Modelos de contexto textual del mismo proyecto | no disponible | no disponible | no disponible | Repositorio hermano en Hugging Face (`larsbackup/CUE_text_context_models`) |
| Qwen3.5 (base de los adaptadores) | LLM/VLM | 0,8B, 2B, 4B | no disponible | Licencia propia de Qwen3.5 | Publico |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo desplegable: es un repositorio de salidas de evaluacion, indices y adaptadores; el codigo que lee y escribe los ficheros (paquetes `cue` y `tide`) no esta incluido.
- Muchos ficheros JSONL, JSON y dos ficheros `.pt` contienen rutas absolutas del servidor antiguo; son solo procedencia y rompen la portabilidad si se usan como entrada directa.
- `base_model_name_or_path` en los `adapter_config.json` apunta a una ruta local antigua; hay que sustituirla por el identificador correcto de Qwen3.5 antes de cargar los adaptadores.
- Restricciones de licencia: los ficheros derivados de NAVSIM / OpenScene (construido sobre nuPlan) mantienen terminos no comerciales de investigacion; el uso comercial requiere revisar la licencia de nuPlan y de Qwen3.5 por separado.
- Los indices de ScenePilot referencian videos que no se incluyen; sin ellos no pueden reconstruirse las ventanas.
- Los caches de imagenes de navtest se excluyeron (6,6 GB en total) y deben regenerarse desde NAVSIM.
- Riesgo de alucinacion y sesgos: no evaluables aqui; aplican los de los modelos base Qwen3.5 usados para redactar descripciones, no auditados en esta publicacion.
- Proyecto detenido el 29 de noviembre de 2026, sin mantenimiento esperado; 0 descargas y 0 likes en el momento de la consulta.
- No se documentan idiomas soportados, contexto ni esquema de cuantizacion; el sufijo `q4b` en nombres de ejecucion no se detalla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/CUE_extra_outputs
- Repositorio hermano con los modelos de contexto textual: https://huggingface.co/larsbackup/CUE_text_context_models
- NAVSIM (dataset y benchmark base): no disponible en la informacion proporcionada
- OpenScene / nuPlan: no disponible en la informacion proporcionada
- ScenePilot: no disponible en la informacion proporcionada
- Modelo ReSim: no disponible en la informacion proporcionada
- Qwen3.5: no disponible en la informacion proporcionada

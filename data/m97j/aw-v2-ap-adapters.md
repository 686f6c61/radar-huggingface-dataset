# m97j/aw-v2-ap-adapters

## Resumen

aw-v2-ap-adapters es un conjunto de adaptadores LoRA (PEFT) en precision BF16, sin fusionar, entrenados sobre el modelo base Qwen/Qwen3-8B-Base. Los publica el autor m97j (Minjae Kim) como artefacto de investigacion del Protocolo v2-AP dentro del informe tecnico Axiom-World v2.0. El objetivo es el entrenamiento por refuerzo online (GRPO) con verificador en un entorno sintetico denominado PlayWorld v1, orientado a planificacion estructurada en JSON, manteniendo al mismo tiempo la capacidad de razonamiento matematico de la fase previa (GSM8K/MATH).

El repositorio archiva cuatro checkpoints sellados en subcarpetas (`ap1-s42`, `ap1-s43`, `ap1-s44` y `ap1-s42-relaxed`), cada uno con 506 tensores y con `modules_to_save: [lm_head, embed_tokens]`. El modelo base tiene 8.000 millones de parametros y la longitud de contexto no se especifica en la informacion disponible. Su relevancia es metodologica: documenta una frontera de rendimiento en planificacion verificable y advierte de una deriva silenciosa de precision de hasta 9,7 puntos porcentuales si se fusiona el adaptador en BF16.

La licencia es Apache-2.0, heredada de Qwen3-8B-Base, y el codigo de entrenamiento y evaluacion se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre Qwen3-8B-Base con adaptadores LoRA (PEFT); `modules_to_save: [lm_head, embed_tokens]`; 506 tensores por adaptador |
| Parametros totales | 8.000 millones en el modelo base (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en BF16 sin fusionar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos del adaptador, heredada de Qwen3-8B-Base); codigo de entrenamiento y evaluacion MIT |
| Formato de pesos | Safetensors (PEFT, sin fusionar, en BF16) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen/Qwen3-8B-Base, revision `49e3418fbbbca6ecbdf9608b4d22e5a407081db4`. El entrenamiento parte de padres congelados de PlayWorld v1 (`B4v2`, semillas 42/43/44), con la fase 1 (B1v2/P1) fija y aislamiento estricto respecto a `v2.0-CLB` (`is_clb_distributed_rl = false`). Se emplea RL online con verificador y GRPO. Cada adaptador se entreno en una unica NVIDIA RTX PRO 6000 Blackwell de 96 GB de VRAM.

Los cuatro brazos varian el coeficiente de penalizacion KL (`beta_KL`), el numero de actualizaciones y la semilla. `ap1-s42`, `ap1-s43` y `ap1-s44` usan `beta_KL = 0.04` con 200 actualizaciones (selladas en los pasos 160, 160 y 200). `ap1-s42-relaxed` usa `beta_KL = 0.01` con 400 actualizaciones (sello en el paso 400) y no habia alcanzado meseta en `train-ap-val`. Los conjuntos de datos son `m97j/aw-playworld-v2`, `m97j/aw-playworld` y `m97j/axiom-general-posttrain`. No se detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto en ingles con foco en planificacion estructurada en formato JSON dentro del entorno sintetico PlayWorld v1.
- Razonamiento matematico heredado de la fase 1 (evaluado en GSM8K y MATH).
- Entrenamiento con RL online con verificador (GRPO): el modelo genera planes que se validan computacionalmente.
- Consistencia multi-semilla: cuatro brazos con resultados de evaluacion sellados.
- Capacidad de decodificacion controlada en evaluacion: `greedy(1)`, `BoN(4)`, `BoN(16)` y `cg(1)` (con la configuración exacta no detallada en la informacion disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible (el foco es planificacion verificable en un entorno concreto).
- Capacidades multilingues: solo ingles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- **Evaluacion de metodos de RL online con verificador**: los adaptadores permiten reproducir los brazos `ap1-s42`, `ap1-s43`, `ap1-s44` y `ap1-s42-relaxed` para validar el efecto del coeficiente KL y del presupuesto de actualizaciones en el rendimiento. Es apropiado porque el repositorio incluye manifiestos SHA-256 y resultados sellados.
- **Investigacion en planificacion estructurada**: el modelo genera planes en JSON verificables dentro de PlayWorld v1, util para estudiar la frontera computo-rendimiento descrita en el informe Axiom-World v2.0.
- **Reproduccion de resultados academicos**: permite reevaluar los 435 celdas del protocolo v2 y las 3.500 evaluaciones de holdout de la fase 1 documentadas en el informe tecnico.
- **Pruebas de deriva por fusion de adaptadores**: serve de caso practico para medir la deriva silenciosa (hasta -9,7 pp) al invocar `merge_and_unload()` en BF16 con `lm_head` y `embed_tokens` en `modules_to_save`.
- **Estudio de retencion de razonamiento matematico**: sirve para comprobar que el postentrenamiento en el entorno sintetico mantiene un rendimiento de 81,6%-82,6% en el holdout P1 (GSM8K/MATH).
- **Investigacion sobre sensibilidad a KL**: `ap1-s42-relaxed` sirve para explorar el escalado de KL relajado (`beta_KL = 0.01`) a mayor numero de pasos como linea base para replicaciones multillavera.
- **Desarrollo de sistemas de verificacion para agentes**: dado que el modelo produce planes en un entorno verificable, sirve de base para disenar verificadores y oraculos en entornos simulados.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados con PEFT BF16 sin fusionar, en `sdpa`):

| Brazo | `beta_KL` | Actualizaciones | Paso sellado | All-5 greedy(1) | All-5 BoN(4) (`comp_ood`) | All-5 BoN(16) | All-5 cg(1) | Holdout P1 (`n=500`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `ap1-s42` | 0.04 | 200 | 160 | 45,1% | 60,9% (50,7%) | 76,7% | 75,2% | 82,2% |
| `ap1-s43` | 0.04 | 200 | 160 | 47,9% | 63,3% (50,3%) | 81,1% | 75,5% | 82,0% |
| `ap1-s44` | 0.04 | 200 | 200 | 51,7% | 66,5% (53,3%) | 81,8% | 76,6% | 81,6% |
| `ap1-s42-relaxed` | 0.01 | 400 | 400 | 57,8% | 72,1% (66,0%) | 81,9% | 79,0% | 82,6% |

No se han publicado resultados de benchmarks externos adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 8.000 millones de parametros en BF16, lo que requiere del orden de 16 GB de VRAM solo para pesos, mas el adaptador LoRA y el overhead de atencion y KV cache. No se especifica una cifra exacta en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX PRO 6000 Blackwell (96 GB). Para inferencia son razonables GPUs con al menos 24 GB en BF16.
- Cabe en GPU de consumo: presumiblemente si en tarjetas con 24 GB o mas en BF16, o en 16 GB con cuantizacion; no se publican cifras verificadas.
- Opciones de despliegue: la model card proporciona codigo de carga con `transformers` y `peft` (`PeftModel.from_pretrained`) manteniendo el adaptador sin fusionar. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Restriccion critica de servicio: no llamar a `merge_and_unload()` en BF16, ya que produce hasta -9,7 pp de deriva silenciosa de precision. Usar el adaptador sin fusionar con `attn_implementation="sdpa"` y `dtype=torch.bfloat16`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Tipo |
|---|---:|---|---|---|
| aw-v2-ap-adapters (este) | 8.000 M (base) + adaptador | No disponible | Apache-2.0 | Adaptador LoRA sobre Qwen3-8B-Base |
| Qwen/Qwen3-8B-Base | 8.000 M | No disponible | Apache-2.0 | Modelo base denso |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

En la informacion proporcionada no se describen modelos externos directamente comparables en el mismo benchmark (PlayWorld v1). La unica referencia interna son los padres congelados de PlayWorld v1 (`B4v2` semillas 42/43/44) y los propios brazos entre si.

## Limitaciones y advertencias

- Artefacto de investigacion: entrenado para planificacion JSON en el entorno sintetico PlayWorld v1; no es un asistente de conversacion de proposito general.
- Solo ingles: el campo de idioma del repositorio es exclusivamente `en`.
- Sesgos conocidos: no disponibles explicitamente; al derivar de Qwen3-8B-Base hereda los sesgos del modelo base.
- Riesgo de alucinacion: relevante, como en todo modelo generativo, especialmente fuera del dominio de PlayWorld v1.
- Restriccion de licencia: Apache-2.0 (uso comercial permitido segun esa licencia); el codigo de entrenamiento y evaluacion es MIT.
- Advertencia de servir: no usar `merge_and_unload()` en BF16; provoca hasta -9,7 pp de deriva silenciosa. Mantener el adaptador sin fusionar en BF16 con `sdpa`.
- Alcance de la semilla relajada: `ap1-s42-relaxed` es una sensibilidad de una sola semilla (`seed = 42`) que no habia alcanzado meseta en el paso 400; la replicacion multillavera queda como trabajo futuro.
- Versionado de base: debe utilizarse exactamente la revision `49e3418fbbbca6ecbdf9608b4d22e5a407081db4` de Qwen3-8B-Base; otros commits pueden invalidar los resultados.
- Contexto e idiomas no especificados en detalle; no se documentan capacidades de tool calling ni de agentes generales.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/m97j/aw-v2-ap-adapters
- Informe tecnico v2.0 (Zenodo, DOI de version): https://doi.org/10.5281/zenodo.25741072
- Informe tecnico v2.0 (Zenodo, DOI de concepto): https://doi.org/10.5281/zenodo.25741071
- Informe tecnico v1 (Zenodo, DOI de concepto): https://doi.org/10.5281/zenodo.22052148
- Codigo y pre-registros (GitHub): https://github.com/m97j/axiom-world
- Dataset con pool de prompts y resultados verificados: https://huggingface.co/datasets/m97j/aw-playworld-v2
- Padres congelados PlayWorld v1 (`B4v2`): https://huggingface.co/m97j/aw-runs-b4
- Padres congelados PlayWorld v1 (semillas): https://huggingface.co/m97j/aw-runs-seeds
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base

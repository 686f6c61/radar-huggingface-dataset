# lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA

## Resumen

Qwen3.6-35B-A3B-dbt-bench-LoRA es un adaptador LoRA de PEFT publicado por el usuario lanczos sobre el modelo base Qwen/Qwen3.6-35B-A3B. No es un modelo completo, sino un ajuste fino de bajo rango (rank 32) orientado a tareas de ingenieria de datos con dbt (data build tool), entrenado mediante rejection-sampling fine-tuning: el modelo base ejecuto las tareas de entrenamiento como agente de codigo y el adaptador se entreno con sus propias ejecuciones exitosas.

El interes del adaptador es que especializa un modelo MoE de gran tamano (35B totales, 3B activos segun la nomenclatura del ID) en un dominio muy concreto: proyectos dbt extraidos de ADE-bench, Spider2-DBT y data-eng-bench, ejecutados en contenedores bajo Harbor con el agente Qwen Code. El adaptador solo modifica 38,3 M de parametros (0,11 % del total), lo que lo hace ligero de almacenar (0,3 GB de repo) y de servir junto al modelo base.

La relevancia practica esta en la mejora medida en evaluacion: sobre 7 tareas del split de test, el modelo base resuelve 17 de 56 ejecuciones y con el adaptador 28 de 56, con un p-valor de 0,025 en el test exacto de Fisher (15/40 frente a 26/40 excluyendo dos tareas bloqueadas por problemas de red). Es un resultado modesto pero estadisticamente significativo para un ajuste de 30 minutos en 4 GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE hibrido del modelo base Qwen3.6-35B-A3B |
| Parametros totales | 38,3 M entrenables en el adaptador (0,11 % del modelo base); el base es de 35B |
| Parametros activos | no disponible en la informacion proporcionada (el ID sugiere 3B activos en el base) |
| Longitud de contexto | hasta 131.072 tokens durante el entrenamiento (contexto maximo usado en las ejecuciones) |
| Tipos de cuantizacion | no disponible; los pesos del adaptador se almacenan en fp32, el base se usa en bf16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), en dos variantes: raiz para transformers+peft y subcarpeta vllm/ para vLLM |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 32 con alpha 64 y dropout 0 aplicado sobre las proyecciones q/k/v/o de las 10 capas de atencion completa, sobre in_proj_qkv, in_proj_z y out_proj de las 30 capas de atencion lineal, y sobre las proyecciones gate/up/down de los expertos compartidos de las 40 capas. El router y los expertos enrutados no se adaptan. Esto confirma que el modelo base emplea una arquitectura hibrida con mezcla de atencion completa y atencion lineal, mas un esquema MoE con expertos compartidos.

El entrenamiento uso rejection sampling: el modelo base ejecuto cada una de las 49 tareas de entrenamiento 16 veces (784 ejecuciones, temperatura 0,6, top-p 0,95, top-k 20, hasta 131.072 tokens de contexto). Una ejecucion cuenta como exito si pasa el verificador propio de la tarea; para data-eng-bench se exige ademas una auditoria mas estricta. Las 194 ejecuciones exitosas sobre 27 tareas dieron 218 muestras (Spider2 100, data-eng-bench 83, ADE 35), 11,4 M de tokens en total, de los cuales 2,37 M son salida del modelo y concentran la perdida. La muestra mas larga tiene 99.270 tokens, sin truncamiento. Optimizacion: learning rate 1e-4 con 5 pasos de warm-up y decaimiento coseno a 1e-5, batch global de 16 muestras, 3 epocas (42 pasos), gradient clipping 1,0, sin weight decay. Pesos base en bf16, 4 GPUs NVIDIA GB200, 30 minutos. Perdida por epoca: 0,1072, 0,0918, 0,0856.

## Capacidades

- Generacion de codigo orientada a proyectos dbt: modelos, tests y configuracion de proyectos de transformacion de datos.
- Ejecucion como agente de codigo en entornos contenerizados (Harbor) con el agente Qwen Code.
- Razonamiento multi-paso sobre tareas de ingenieria de datos con contexto largo (hasta 131.072 tokens en entrenamiento).
- Resolucion de tareas de reparacion y construccion de proyectos dbt procedentes de ADE-bench, Spider2-DBT y data-eng-bench.
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo thinking especifico del adaptador.

## Casos de uso

- Generacion de modelos dbt en produccion: el adaptador puede proponer ficheros SQL de modelos dbt y su configuracion a partir de una descripcion de la tarea, integrándose en un pipeline de revision humana antes del merge.
- Reparacion automatica de proyectos dbt rotos: dado un proyecto que falla tests o compilacion, el modelo diagnostica y corrige los modelos afectados, tarea para la que fue entrenado explicitamente (tareas fix-* de data-eng-bench).
- Agente de ingenieria de datos en CI: conectado a un runner con Harbor, el adaptador puede ejecutar tareas de construccion y validacion de proyectos dbt de forma autonoma dentro de contenedores.
- Asistente interno para equipos de analitica: desplegado via vLLM con API compatible con OpenAI, sirve para responder consultas sobre transformaciones dbt y generar esqueletos de proyectos.
- Evaluacion comparativa de modelos en dominios de datos: al incluir scripts de evaluacion y resultados por tarea (eval/eval-test-v1.json), sirve como referencia reproducible para medir agentes de codigo en dbt.
- Investigacion en rejection-sampling fine-tuning: el repositorio documenta datos, hiperparametros y metricas, lo que lo hace util como caso de estudio de ajuste de bajo rango sobre modelos MoE grandes.

## Benchmarks y rendimiento

Evaluacion sobre 7 tareas del split de test, 8 ejecuciones por tarea y modelo, mismos seeds, Harbor 0.25.0 y Qwen Code 0.26.5 en GPUs GB200. Exito = pasar el verificador de la tarea.

| Tarea | Base | Con adaptador |
|---|---|---|
| data-eng-bench customer-risk-scoring | 0/8 | 3/8 |
| data-eng-bench fix-email-attribution* | 2/8 | 2/8 |
| data-eng-bench fix-multi-touch-attribution* | 0/8 | 0/8 |
| Spider2 marketo001 | 3/8 | 8/8 |
| Spider2 recharge002 | 0/8 | 0/8 |
| Spider2 shopify002 | 6/8 | 7/8 |
| Spider2 tickit001 | 6/8 | 8/8 |
| **Total 7 tareas** | **17/56** | **28/56** |
| **Sin las dos tareas marcadas** | **15/40** | **26/40** |

*Las tareas marcadas no pudieron descargar paquetes dbt en el cluster de evaluacion, lo que bloqueo casi todas las ejecuciones de ambos modelos; se excluyen de la comparacion principal. Test exacto de Fisher sobre 15/40 frente a 26/40: p = 0,025 (bilateral).

## Requisitos de hardware

- VRAM para inferencia: el modelo base en bf16 ocupa aproximadamente 67 GB; una GPU de unos 80 GB es suficiente para servir base + adaptador.
- GPUs recomendadas: NVIDIA GB200 (usadas en entrenamiento y evaluacion), A100 80 GB, H100 80 GB.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en bf16; requeriria cuantizacion del base, no documentada para este adaptador.
- Despliegue con vLLM 0.19.0 usando la subcarpeta vllm/ (obligatorio: servir la raiz con vLLM carga el base sin avisar). Tambien con transformers 5.23 + peft 0.21.3 usando la clase text-only Qwen3_5MoeForCausalLM.
- El script serve_vllm.sh usa MAX_NUM_SEQS=1 (una peticion a la vez); hay que subirlo para mayor throughput.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-dbt-bench-LoRA | 38,3 M (adaptador sobre 35B) | hasta 131.072 en entrenamiento | LoRA especializado en dbt | other | Hugging Face, 35 descargas |
| Qwen3.6-35B-A3B (base) | 35B (MoE) | no disponible | Modelo generalista | no disponible | Hugging Face |
| Alternativas especializadas en dbt | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion muy reducida: solo 7 de las 17 tareas del split de test, 8 ejecuciones por tarea; dos tareas quedaron bloqueadas por problemas de red en el cluster.
- Mejora modesta en terminos absolutos (17/56 a 28/56) y con dos tareas sin mejora alguna (fix-multi-touch-attribution y recharge002 siguen en 0/8).
- Riesgo de alucinacion no medido en la informacion disponible; el adaptador se entreno solo con ejecuciones exitosas, lo que puede sesgar hacia soluciones que funcionaron en entrenamiento.
- Los datos de entrenamiento no se incluyen en el repositorio, lo que limita la reproducibilidad completa.
- Licencia "other": hay que revisar los terminos del autor y del modelo base antes de uso comercial.
- Caveat critico de despliegue: servir la carpeta raiz en vLLM no aplica el adaptador y no emite aviso; es obligatorio usar vllm/ y verificar con check_vllm_adapter.py.
- Idiomas soportados no documentados; el entrenamiento esta centrado en tareas dbt en ingles tecnicamente.
- El adaptador no modifica router ni expertos enrutados, por lo que su efecto se limita a las proyecciones adaptadas.

## Enlaces

- Hugging Face: https://huggingface.co/lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Codigo y preparacion de tareas dbt-bench: https://github.com/zhuconv/dbt-bench
- Framework Harbor: https://github.com/harbor-framework/harbor

# IteraCompute/flint-v1.1-NVFP4

## Resumen

flint-v1.1-NVFP4 es la version cuantizada por IteraCompute del modelo RecursiveSI/flint-v1.1, un mixto de expertos disperso (MoE) orientado a agentes de codigo y razonamiento. El modelo original tiene 39,8 mil millones de parametros totales con solo 2,5 mil millones activos por token, 49 capas y una arquitectura denominada FlintForCausalLM. Esta build aplica cuantizacion NVFP4 en formato W4A16 mediante la libreria compressed-tensors, reduciendo el checkpoint de 74,11 GiB en BF16 a 23,35 GiB, lo que representa un ahorro del 68,5%.

La relevancia de esta variante radica en que permite desplegar un MoE de casi 40B en una unica GPU consumer de 32 GB (RTX 5090) o en una L40S de 48 GB, algo imposible con los pesos BF16. La cuantizacion preserva integramente en BF16 las 49 capas de atencion, los expertos compartidos, los routers MoE, los embeddings (150K), la lm_head y todas las RMSNorm, de modo que la fidelidad se concentra en mantener intactas las rutas de enrutamiento disperso y la atencion.

Segun la model card, el modelo base alcanza un 76,6% en SWE-bench Verified, 64,5% en Terminal-Bench 2.1 y 91,5% en SWE-bench Pro v2, aunque no se publican benchmarks de la version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (FlintForCausalLM), 49 capas |
| Parametros totales | 39,8B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1, W4A16, group_size=16, escalas FP8-E4M3 por bloque y weight_global_scale FP32; BF16 nativo en modulos sensibles |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 6 shards, 108.938 tensores; repo de 25,1 GB |
| Libreria de despliegue | vLLM |
| Hardware objetivo | NVIDIA Blackwell (RTX 5090, PRO 6000, B200) |

## Arquitectura y entrenamiento

flint-v1.1 sigue una arquitectura de mezcla de expertos dispersa con 39,8B de parametros totales y 2,5B activos por token, repartidos en 49 capas. Cada capa combina modulos de atencion con un bloque MLP MoE que incluye routers (`mlp.gate`) y expertos compartidos (`mlp.shared_expert`). Segun la model card, el entrenamiento del modelo base y su composicion de dataset no estan detallados; solo se reportan resultados de evaluacion en tareas de codigo y agentes.

La build NVFP4 no reentrena el modelo: es una cuantizacion de solo pesos con activaciones en BF16 (W4A16) realizada mediante cuantizacion en streaming sobre el commit `db1fdc0` del repositorio base. Se cuantizaron 36.102 proyecciones lineales 2D con formato NVFP4 E2M1 y `group_size=16`, logrando una SQNR media de 20,435 dB (minimo 20,37 dB, RMSE aproximado del 9,51%). Se preservaron en BF16 nativo todas las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `softmax_offset`, `q_norm`, `k_norm`), los expertos compartidos, los routers MoE, los 150K embeddings, la lm_head y las RMSNorm. El artefacto distribuye `SHA256SUMS` y `quantization-run.json` para verificacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multilingue.
- Razonamiento y resolucion de problemas complejos orientado a tareas de ingenieria.
- Generacion de codigo y edicion de repositorios en entornos de agente (swe-agent).
- Ejecucion de tareas interactivas de terminal (Terminal-Bench) y parches sobre repositorios reales (SWE-bench).
- Razonamiento multi-paso para flujos de agentes autonomos.
- Capacidad de cuantizacion NVFP4 compatible con aceleracion en hardware Blackwell.
- No se documenta soporte explicito de tool calling ni vision en la informacion disponible.

## Casos de uso

- Agentes automaticos de resolucion de incidencias (issue-to-patch): el modelo gestiona el ciclo completo de leer el repositorio, localizar el fallo y generar un parche, tarea para la que esta optimizado con 76,6% en SWE-bench Verified.
- Automatizacion de tareas de terminal y CI: su especializacion en Terminal-Bench permite ejecutar comandos, depurar fallos de build y corregir scripts de despliegue en pipelines automatizados.
- Asistente de programacion en IDE o CLI: con 2,5B parametros activos por token, ofrece baja latencia de generacion, adecuada para autocompletado y refactorizacion interactiva.
- Despliegue en una unica RTX 5090 de 32 GB: al ocupar 23,35 GiB, habilidades de agente de codigo de casi 40B quedan disponibles en estacion de trabajo local sin cluster.
- Servicio multilingue de atencion tecnica en ingles y chino: puede atender consultas de programacion en ambos idiomas en un mismo despliegue.
- Evaluacion e investigacion de cuantizacion: el repo incluye SQNR y checksums, lo que permite a investigadores comparar fidelidad NVFP4 frente a MXFP4 sobre el mismo modelo base.
- Inferencia batch en servidor L40S: vLLM con W4A16 permite atender varios usuarios concurrentes en 48 GB con margen para cache KV.

## Benchmarks y rendimiento

Resultados reportados por la model card para el modelo base (no para la version cuantizada):

| Benchmark | flint-v1.1 (base) |
|---|---:|
| SWE-bench Verified | 76,6% |
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |

Metricas de cuantizacion de esta build:

| Metrica | Valor |
|---|---:|
| Profundidades de pesos | 23,35 GiB (25,07 GB) |
| Reduccion frente a BF16 (74,11 GiB) | -68,5% |
| SQNR media (36.102 proyecciones) | 20,435 dB |
| SQNR minima | 20,37 dB |
| RMSE aproximado | 9,51% |

No se han publicado resultados de benchmarks de tarea (SWE-bench, MMLU, HumanEval) para la version NVFP4 en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: 23,35 GiB (25,07 GB) en safetensors; la VRAM total en inferencia sera mayor por la cache KV y los buffers de runtime, no cuantificada en la model card.
- GPU recomendadas: 1x RTX 5090 (32 GB) o 1x L40S (48 GB); el formato NVFP4 esta pensado para NVIDIA Blackwell (RTX 5090, PRO 6000, B200).
- Comparacion: el modelo en BF16 requiere 74,11 GiB, es decir, 1-2x A100/H100 de 80 GB o 2x GPU de 48 GB.
- Despliegue: vLLM con soporte compressed-tensors; la model card no documenta llama.cpp, Ollama ni TGI para este formato NVFP4.
- Alternativa para GPUs no Blackwell (Hopper, Ampere, AMD): la build hermana flint-v1.1-MXFP4, compatible con Marlin y ROCm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de pesos | Reduccion vs BF16 | SQNR | Hardware objetivo |
|---|---|---:|---:|---:|---|
| RecursiveSI/flint-v1.1 | BF16 | 74,11 GiB | referencia | referencia | 1-2x 80 GB A100/H100 o 2x 48 GB |
| IteraCompute/flint-v1.1-NVFP4 | NVFP4 W4A16 | 23,35 GiB | -68,5% | 20,435 dB | 1x 32 GB RTX 5090 / 48 GB L40S |
| IteraCompute/flint-v1.1-MXFP4 | MXFP4 (group_size=32) | ~22,2 GiB | ~-70,0% | medida en su repo | RTX 5090, Marlin, AMD ROCm |

La comparativa de modelos alternativos de otros autores de tamano equivalente no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de tarea (SWE-bench, Terminal-Bench) corresponden al modelo BF16: no hay datos publicados que confirmen la perdida de rendimiento tras la cuantizacion.
- La cuantizacion introduce un RMSE aproximado del 9,51% en proyecciones lineales; aunque las rutas criticas se protegen en BF16, no se garantiza paridad total de salidas.
- NVFP4 esta orientado a NVIDIA Blackwell; en generaciones anteriores el soporte puede no existir o degradarse, y para esos casos se sugiere la build MXFP4.
- La model card no documenta sesgos conocidos ni riesgos especificos de alucinacion.
- Como modelo de codigo y agentes, puede generar comandos o parches erroneos ejecutados sin supervision en entornos de terminal.
- Los idiomas documentados son ingles, chino y multilingue; no se especifica cobertura detallada ni que el espanol este soportado de forma robusta.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribucion y revisarse las condiciones del modelo base.
- El recuento de parametros (39,8B) no se ha verificado de forma independiente.
- La longitud de contexto no esta documentada; definirla es imprescindible antes de usarlo con repositorios grandes.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/flint-v1.1-NVFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Build MXFP4 hermana: https://huggingface.co/IteraCompute/flint-v1.1-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Imagen de portada: https://huggingface.co/IteraCompute/flint-v1.1-NVFP4/resolve/main/assets/iteracompute-cover.png
- Grafica de cuantizacion: https://huggingface.co/IteraCompute/flint-v1.1-NVFP4/resolve/main/assets/iteracompute-quant-chart.png

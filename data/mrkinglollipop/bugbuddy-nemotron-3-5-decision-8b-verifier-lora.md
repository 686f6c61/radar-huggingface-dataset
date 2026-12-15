# MrKingLollipop/BugBuddy-Nemotron-3.5-Decision-8B-Verifier-LoRA

## Resumen

BugBuddy-Nemotron-3.5-Decision-8B-Verifier-LoRA es un adaptador LoRA de 80 MB (20,97 millones de parametros entrenables, rango 16 sobre las 16 capas superiores del transformer) desarrollado por el usuario MrKingLollipop. Se aplica sobre el modelo base MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit, una version cuantizada en 8 bits para Apple Silicon (MLX) del modelo de decision Nemotron-3.5-Decision-8B de NVIDIA. Su proposito es actuar como verificador binario de hallazgos de revision de codigo: dado un diff de Git y un hallazgo candidato (ruta, severidad, titulo y descripcion), devuelve una probabilidad calibrada `p_true` de que el bug descrito este realmente presente en el diff.

El problema que resuelve es el coste de filtrar falsos positivos en pipelines de revision de codigo con LLM. En lugar de gastar 15-40 segundos de generacion autorregresiva por cada comentario candidato, el adaptador evalua `{diff, candidate_finding}` en un unico forward pass bidireccional de aproximadamente 1 segundo en Apple M5 Max, con un ROC-AUC de 0,9562 en un benchmark contrafactual de PRs estrictamente fuera de entrenamiento. Es relevante porque permite construir revisores de codigo locales en Apple Silicon con una etapa de filtrado rapida y calibrada (Brier 0,0862) antes de invocar un critico generativo mas caro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32, dropout 0,05) sobre transformer del modelo base Nemotron-3.5-Decision-8B; evaluacion en un unico forward pass bidireccional |
| Parametros totales | 20,97 millones de parametros entrenables en el adaptador (80 MB); parametros del modelo base: no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador es LoRA en precision de entrenamiento MLX; el modelo base referenciado es MLX 8-bit |
| Idiomas soportados | no disponible (el entrenamiento cubre codigo Python, TypeScript y Swift) |
| Licencia | openmdw-1.1 (OpenMDW License Agreement, version 1.1) |
| Formato de pesos | Adaptador MLX (libreria `mlx`); modelo base en formato MLX 8-bit |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05 aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de las 16 capas superiores del transformer base, sumando 20,97 millones de parametros entrenables. El modelo base es NVIDIA-Nemotron-3.5-Decision-8B en formato MLX 8-bit, derivado de nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, que a su vez procede de nvidia/Nemotron-Labs-Diffusion-8B y mistralai/Ministral-3-8B-Instruct-2512-BF16. La evaluacion se realiza con un layout de atencion `state_sees_own_question` en un unico forward pass bidireccional, sin generacion autorregresiva.

El entrenamiento usa supervision estrictamente binaria (entropia cruzada de 1 bit en el token especial `<SPECIAL_100>` sobre las opciones `[A=false, B=true]`) con pares contrafactuales de PRs `(buggy_diff, fixed_diff)` y negativos duros de hallazgos desemparejados, sobre codigo Python, TypeScript y Swift. No hay objetivo de generacion de codigo fuente. El adaptador devuelve una probabilidad calibrada `p_true` en lugar de texto, lo que reduce la latencia a aproximadamente 1 segundo por evaluacion en Apple M5 Max.

## Capacidades

- Verificacion binaria de hallazgos de revision de codigo: determina si un bug descrito en un `candidate_finding` esta realmente presente en un diff de Git.
- Salida calibrada: devuelve `p_true` con Brier score de 0,0862, apto para umbrales operativos (`p_true < 0,25` refutacion rapida, `0,25-0,60` segunda etapa generativa, `>= 0,60` bug real de alta precision).
- Evaluacion en un unico forward pass bidireccional, sin generacion autorregresiva, con latencia mediana de ~1.047 ms en Apple M5 Max.
- Soporte de preguntas estructuradas tipo `noul` con criterios `true`/`false` e instrucciones en el campo `questions`.
- Deteccion de falsos positivos y de bugs ya corregidos mediante pares contrafactuales (diff con bug frente a diff corregido).
- Cobertura de codigo en Python, TypeScript y Swift segun los datos de entrenamiento.
- No se documentan capacidades de generacion de texto, tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Filtrado de falsos positivos en revision de codigo local: el modelo evalua cada comentario candidato generado por un LLM revisor contra el diff exacto y refuta en ~1 segundo los hallazgos alucinados o ya corregidos, evitando gastar turnos de critico generativo.
- Gate multi-etapa en pipelines de CI/CD: con umbral `p_true < 0,25` se descartan candidatos rapidamente; los que caen en `0,25-0,60` se envian a un critico generativo con contexto adicional; los `>= 0,60` se publican como bugs reales con 96,4% de recall y 84,4% de precision en pares contrafactuales.
- Revision de PRs en entornos Apple Silicon: al ejecutarse con MLX sobre el modelo base 8-bit, permite revision de codigo completamente local en Macs con chip de la serie M sin depender de APIs externas.
- Deteccion de regresiones introducidas por cambios pequenos: el modelo compara el diff con el hallazgo candidato y detecta cambios de logica como `and` a `or` en condiciones de autorizacion, tal como muestra el ejemplo de la model card en `auth.py`.
- Auditoria de seguridad en codigo Python, TypeScript y Swift: verificacion de hallazgos de severidad alta (por ejemplo, escalado de privilegios) antes de abrir incidencias, reduciendo el ruido en los tickets.
- Priorizacion de hallazgos en herramientas de analisis estatico: el score `p_true` calibrado permite ordenar y agrupar candidatos por probabilidad de ser reales antes de la revision humana.
- Evaluacion de calidad de revisores LLM: uso del verificador como juez binario para medir la tasa de falsos positivos de un pipeline de revision de codigo generativo.

## Benchmarks y rendimiento

Evaluacion en 56 pares contrafactuales de PRs estrictamente fuera de entrenamiento (112 diffs, sin solapamiento de PRs con el entrenamiento). Cada par contiene un diff con bug real emparejado con su hallazgo verdadero (positivo) y la version corregida del mismo diff emparejada con el mismo hallazgo (negativo duro).

| Metrica (evaluacion contrafactual fuera de entrenamiento) | Base Nemotron-3.5-Decision-8B (MLX 8-bit) | + BugBuddy Verifier LoRA (80 MB) | Ganancia |
|---|---:|---:|---:|
| ROC-AUC | 0,8106 | 0,9562 | +14,56 pts |
| Precision de ranking por pares (buggy > fixed) | 83,93% | 93,75% | +9,82 pts |
| F1 (t = 0,50) | 70,10% | 89,26% | +19,16 pts |
| Mejor F1 (t = 0,60) | 74,77% | 90,00% | +15,23 pts |
| Recall (t = 0,60) | 60,71% | 96,43% | +35,72 pts |
| Calibracion (Brier, menor es mejor) | 0,2067 | 0,0862 | -58,3% de error |
| Latencia mediana (Apple M5 Max) | 998 ms | 1.047 ms | +49 ms |

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explicita; el adaptador ocupa 80 MB y se suma al modelo base MLX 8-bit de 8B parametros (aproximadamente 8-9 GB en memoria unificada, estimacion no confirmada en la informacion proporcionada).
- GPU recomendadas: Apple Silicon con MLX; la latencia medida es en Apple M5 Max (~1.047 ms por evaluacion).
- Cabe en GPU consumer: si, en Macs con chip de la serie M; no se documenta soporte para GPUs NVIDIA/AMD en la informacion disponible.
- Opciones de despliegue: MLX y `mlx-lm` con `NemotronDecisionMLX.from_pretrained(..., adapter_path=...)`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 1.047 ms por evaluacion en Apple M5 Max (998 ms para el modelo base sin adaptador); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en verificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BugBuddy-Nemotron-3.5-Decision-8B-Verifier-LoRA | 20,97M entrenables (adaptador) sobre base 8B | no disponible | ROC-AUC 0,9562; F1 89,26% (t=0,50); Brier 0,0862 | openmdw-1.1 | Hugging Face, MLX |
| Base Nemotron-3.5-Decision-8B (MLX 8-bit) | 8B (base) | no disponible | ROC-AUC 0,8106; F1 70,10% (t=0,50); Brier 0,2067 | openmdw-1.1 (segun el adaptador) | Hugging Face, MLX |
| Critico generativo LLM (cualquiera) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos verificadores de hallazgos de codigo en la informacion proporcionada; la comparativa se limita al modelo base frente al adaptador.

## Limitaciones y advertencias

- Entrenado solo con codigo Python, TypeScript y Swift; el rendimiento en otros lenguajes no esta documentado.
- La evaluacion se realizo sobre 56 pares contrafactuales (112 diffs); el tamano de muestra es reducido y puede no reflejar la distribucion de PRs reales.
- El modelo es un verificador binario de hallazgos existentes: no genera revisiones ni descubre bugs por si mismo.
- Depende del modelo base MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit y de la libreria MLX; no es portable a otros runtimes sin conversion.
- La licencia OpenMDW 1.1 impone condiciones de atribucion y avisos (`LICENSE` y `NOTICE` incluidos); revisar los terminos antes de uso comercial.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- El umbral recomendado `p_true >= 0,60` reporta 84,4% de precision, por lo que un 15,6% de los hallazgos aceptados pueden ser falsos positivos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MrKingLollipop/BugBuddy-Nemotron-3.5-Decision-8B-Verifier-LoRA
- Modelo base MLX 8-bit: https://huggingface.co/MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Modelo origen de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Modelo origen de Mistral: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/

# Modzybear/Qwen3-4B-RDT-Flash-v1

## Resumen

Qwen3-4B-RDT-Flash-v1 es un checkpoint de investigación derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Modzybear el 21 de diciembre de 2026. Se trata de un modelo de 4.022 millones de parámetros en precisión nativa BF16, obtenido al "cristalizar" en una sola pasada (1-pass forward) el modelo maestro con bucle Modzybear/Qwen3-4B-RDT-Looped-v1, que emplea múltiples iteraciones de razonamiento.

El objetivo declarado es demostrar que las ganancias de razonamiento de un transformer con iteraciones internas pueden compilarse en una arquitectura estándar Qwen3ForCausalLM sin código de modelado personalizado. Por eso es compatible directamente con transformers, vLLM, llama.cpp y Ollama, y no requiere parches ni clases custom para su despliegue.

Su relevancia es experimental más que de producto: el autor lo etiqueta explícitamente como research checkpoint, no como asistente generalista. Aun así, reporta mejoras notables frente al modelo base en tareas de remediación de políticas IaC, razonamiento explícito y macros de CoT estricto, con una caída de perplejidad en holdout de 29,45 a 23,96.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3ForCausalLM, una sola pasada (compilado desde un maestro con bucle) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | pesos nativos BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dtype BF16) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Modelo maestro | Modzybear/Qwen3-4B-RDT-Looped-v1 |
| Tamano del repo | 16,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer Qwen3 estándar en configuración Qwen3ForCausalLM, sin módulos adicionales. La innovación está en el proceso de destilación: se parte de Modzybear/Qwen3-4B-RDT-Looped-v1, un modelo que resuelve la tarea aplicando varios bucles internos de refinamiento, y se compila en una red equivalente que reproduce ese comportamiento en una sola pasada hacia delante. El autor describe el procedimiento como "breathe out → re-crystallize".

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El etiquetado incluye flash-compiled, distilled-reasoning y ai-safety, lo que apunta a un destilado orientado a razonamiento y con evaluaciones de seguridad, pero no se publica el detalle de esos conjuntos de evaluación. Tampoco se menciona el uso de decodificación especulativa ni atención lineal; el modelo no require etiquetas think activas en el prompt, aunque el modelo base las contempla.

Los únicos datos cuantitativos de entrenamiento o compilación aparecen en los benchmarks comparativos frente al base Qwen/Qwen3-4B-Instruct-2507, medidos en 1-pass greedy con BF16 nativo.

## Capacidades

- Generación de texto conversacional en inglés y potencialmente multilingüe, aunque no se confirma el soporte multiidioma.
- Razonamiento explícito (CoT) y razonamiento con CoT estricto desactivado (zero-CoT), evaluado en GSM8K y ZebraLogic.
- Resolución de tareas de tipo lógico restringido (ZebraLogic) con 42,0% frente a 23,34% del base en el macro explícito de CoT.
- Razonamiento de dominio técnico: remediación de políticas IaC (Terraform, DAG de infraestructura) con 98,3% y 100% en políticas IaC puro.
- Ejecución y evaluación de pruebas unitarias en contexto tipo SWE (97,2%, 35/36).
- Generación de código y parches de configuraciones; el ejemplo de la card es auditar un Dockerfile.
- Integración con herramientas estándar de inferencia: transformers, vLLM, llama.cpp y Ollama sin código custom.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Automatización de auditoría de infraestructura como código: el modelo se aplica a revisar Dockerfiles, Terraform y manifiestos, y corregir políticas de usuario y puertos expuestos; su 98,3% en remediación de DAG e IaC lo hace adecuado como compilador de correcciones de configuraciones antes de un merge.
- Revisión de seguridad en CI/CD: al ejecutarse en una pasada y con densa precisión BF16, puede integrarse en pipelines de PR para marcar usos de `USER root`, secrets expuestos y configuraciones de red abiertas.
- Generación de tests unitarios en pipelines de SWE: el 97,2% en ejecución de tests unitarios lo convierte en candidato para generar parches y comprobar regresiones en repositorios pequeños.
- Razonamiento verificado sin trazas de CoT: útil en entornos donde no se quiere exponer el razonamiento intermedio; el 53,64% en zero-CoT macro lo sitúa por encima del base en tareas de razonamiento a una sola respuesta.
- Investigación sobre compilación de razonamiento iterativo: como checkpoint reproductivo (junto a qwenrdt y loop-otel) permite comparar ganancias de bucles frente a una pasada única comparable.
- Asistente técnico de dominio con contexto de esquema: el modelo puede razonar sobre grafos de dependencias de infraestructura, reglas de negocio y restricciones lógicas (ZebraLogic) en entornos de evaluación, no tanto en chat abierto de consumo.
- Despliegue en edge con cuantización posterior: dado que es un Qwen3ForCausalLM estándar, puede convertirse a GGUF con herramientas de llama.cpp y servirse en Ollama, aunque el autor no publica cuantizaciones.

## Benchmarks y rendimiento

| Benchmark | Stock Qwen3-4B-Instruct-2507 | Qwen3-4B-RDT-Flash-v1 | Delta |
|---|---:|---:|---:|
| Remediacion DAG e IaC (n=60) | 80,0% | 98,3% (100% IaC policy) | +18,3 pp |
| Macro CoT explicito (n=250, GSM8K + ZebraLogic) | 23,34% | 54,33% (42,0% ZebraLogic CoT) | +30,99 pp |
| Macro zero-CoT estricto (n=950) | 35,24% | 53,64% (60,0% MMLU-STEM) | +18,40 pp |
| Ejecucion de tests unitarios SWE (n=36) | 100,0% | 97,2% (35/36) | -2,8 pp |
| Perplejidad holdout (menor mejor) | 29,45 | 23,96 | -5,49 |

Mediciones en 1-pass greedy con BF16 nativo, tal como publica el autor. No se reportan MMLU, HumanEval, GSM8K ni MMLU-STEM individuales fuera del macro MMLU-STEM del zero-CoT; el resto de números son agregados del propio autor y no comparables con leaderboards públicos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,1 GB de repo en precisión completa; en la práctica se necesita ~8-9 GB de VRAM por copia de pesos BF16 (4,02 B × 2 bytes) más overhead de activaciones y KV cache.
- GPU consumer: cabe en RTX 4090 (24 GB) y RTX 4080 SUPER (16 GB) en BF16; en GPUs de 12 GB habría que cuantificar a int8 o fp8.
- GPU de centro de datos: A100 40/80 GB, H100 80 GB, L40S y MI300X; el caso de bucle único y pasada única lo hace apto para batching con vLLM.
- Opciones de despliegue declaradas por el autor: transformers, vLLM, llama.cpp y Ollama, sin código de modelado personalizado; también endpoints compatibles (text-generation-inference).
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens/s ni de latencia p95.
- Cuantización: no se incluyen archivos GGUF ni AWQ en el repo; habría que generarlos a partir de los safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3-4B-RDT-Flash-v1 | 4,02 B | no disponible | +18,4 a +31 pp sobre base en benchmarks del autor; perplejidad holdout 23,96 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | no disponible | Base de referencia; perplejidad 29,45 | Apache 2.0 | Hugging Face |
| Modzybear/Qwen3-4B-RDT-Looped-v1 | ~4 B | no disponible | Maestro con bucle; sin métricas 1-pass publicadas aquí | Apache 2.0 | Hugging Face (checkpoint de investigación) |

Otros modelos comparables en tamaño como llama 3.2 3B, Gemma 3 4B o Phi-4-mini no aparecen citados en la información proporcionada; no se dispone de sus datos comparativos en esta ficha.

## Limitaciones y advertencias

- Es un checkpoint de investigación; el autor declara explícitamente que no es un asistente generalista de consumo.
- El benchmark de SWE unit tests empeora ligeramente frente al base (100% → 97,2%, -2,8 pp): no es una mejora universal.
- Riesgo de alucinación no evaluado; los benchmarks son de dominio. En preguntas abiertas el modelo puede reproducir el comportamiento del base o generar trazas de razonamiento inconsistentes al haber sido compilado en una pasada.
- La ventana de contexto no se documenta en el repo; no debe asumirse un límite concreto sin consultar la configuración del base Qwen3-4B-Instruct-2507.
- Los idiomas soportados no se declaran; el modelo está entrenado principalmente sobre el base Qwen3, pero no hay evaluación multilingüe publicada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no garantiza seguridad ni ausencia de sesgos al tratarse de un derivado con ajuste específico de seguridad no detallado.
- Sin cuantizaciones oficiales (GGUF, AWQ, GPTQ): cualquier cuantización corre por cuenta del usuario y puede degradar los benchmarks reportados en BF16.
- Los resultados del autor no han sido verificados por terceros; el repo tiene 0 descargas y 0 likes a fecha de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Modzybear/Qwen3-4B-RDT-Flash-v1
- Modelo maestro: https://huggingface.co/Modzybear/Qwen3-4B-RDT-Looped-v1
- Demo interactiva: https://huggingface.co/spaces/Modzybear/Qwen3-4B-RDT-Observatory
- Repositorio qwenrdt: https://github.com/Modzybear/qwenrdt
- Repositorio loop-otel: https://github.com/Modzybear/loop-otel
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

# flintglass/PrismHelm-4B

## Resumen

PrismHelm-4B es un adaptador PEFT LoRA desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en la generacion de charts de Helm v3 para Kubernetes. El modelo resuelve un problema muy concreto: la generacion automatica de charts multi-fichero que pasen validacion estricta con el binario oficial de Helm y rendericen correctamente en multiples entornos. Se distribuye bajo licencia Apache-2.0 y esta orientado exclusivamente al idioma ingles.

La relevancia de este modelo radica en su enfoque de evaluacion: no se mide con benchmarks genericos, sino con el binario oficial `helm v3.16.4` sobre 500 casos de test y 1.500 renders reales en tres entornos (default, staging visible y production oculto). El adaptador mejora al modelo base de un 0,00% a un 83,80% de Pass@1 en la tarea completa, con una reduccion del 46,5% en tokens generados. El repositorio ocupa 0,2 GB y existe una version GGUF separada para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-4B) con adaptador PEFT LoRA |
| Parametros totales | 4B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GB GGUF en el repo PrismHelm-4B-GGUF); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. El adaptador se aplica sobre el modelo base y se distribuye en formato safetensors; para el despliegue autonomo en Ollama, llama.cpp o LM Studio se ofrece la version GGUF cuantizada a Q4_K_M (2,55 GB). No se dispone de informacion sobre el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni la composicion detallada del dataset mas alla de su identificador.

El entrenamiento se realizo sobre `flintglass/PrismHelm-Hard-Corpus`, un corpus sintetico de charts de Helm v3 autocontenidos verificados con `helm lint --strict` y `helm template` en tres entornos. El checkpoint final se selecciono estrictamente sobre el conjunto de validacion (n=300, epoca 2). El autor declara explicitamente que los datos son sinteticos y que los repositorios reales de produccion pueden incluir subcharts, CRDs y admission controllers especificos del cluster, lo que constituye una advertencia relevante sobre la generalizacion.

## Capacidades

- Generacion de charts de Helm v3 multi-fichero (Chart.yaml, values.yaml, templates, helpers y demas recursos).
- Especializacion en Kubernetes y ecosistema cloud-native/CNCF.
- Generacion de manifiestos que pasan `helm lint --strict` (97,0% en el benchmark del autor).
- Renderizado correcto en multiples entornos con overrides distintos (96,6% en tres entornos).
- Cumplimiento de higiene de seguridad de Kubernetes (95,6% en el benchmark del autor).
- Reduccion de tokens generados frente al modelo base (-46,5%), lo que implica menor latencia y coste por generacion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de charts de Helm en pipelines de CI/CD: el adaptador produce charts que pasan `helm lint --strict` en el 97% de los casos del benchmark, lo que permite integrarlo como paso de generacion previo a la validacion automatica en un pipeline de despliegue.
- Scaffolding de microservicios en Kubernetes: dado un servicio y sus requisitos (puertos, variables de entorno, recursos), el modelo genera el conjunto completo de ficheros del chart con values separados por entorno, aprovechando el entrenamiento con overrides de staging y produccion.
- Revision y correccion de charts existentes: el modelo puede reescribir templates para cumplir reglas de seguridad de Kubernetes (securityContext, limits, probes) dado que su evaluacion incluye higiene de seguridad en el 95,6% de los casos.
- Asistente de desarrollo en IDE para equipos de plataforma: al ser un adaptador de 4B cuantizable a 2,55 GB en Q4_K_M, puede ejecutarse en local junto al editor para autocompletar y generar manifiestos sin enviar codigo a servicios externos.
- Estandarizacion de charts entre equipos: el modelo puede generar charts homogeneos a partir de una plantilla organizativa, reduciendo la variabilidad en la estructura de values.yaml y templates.
- Formacion y documentacion interna: generar ejemplos de charts comentados y funcionales para guias de onboarding de desarrolladores en Kubernetes, verificables con el binario de Helm antes de publicarlos.

## Benchmarks y rendimiento

Evaluacion oficial con `helm v3.16.4` sobre `hard_test` (n=500, 1.500 renders reales en tres entornos):

| Modelo | Pass@1 en 3 entornos | `helm lint --strict` | Render 3 entornos | Seguridad K8s | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismHelm-4B (entrenado, ep. 2) | 83,80% | 97,0% | 96,6% | 95,6% | 941,6 |
| Qwen/Qwen3.5-4B (base, zero-shot) | 0,00% | 7,6% | 7,6% | 4,2% | 1.760,3 |
| Qwen3.6-35B-A3B (zero-shot) | 57,80% | 88,2% | 87,0% | 85,2% | 1.752,5 |
| DeepSeek-V3.2 (zero-shot) | 49,20% | 65,6% | 62,4% | 62,0% | 2.138,4 |
| GPT-OSS-120B (zero-shot) | 39,00% | 44,8% | 44,6% | 44,0% | 2.544,8 |
| Gemma-4-31B-IT (zero-shot) | 16,60% | 28,2% | 26,8% | 26,6% | 1.622,6 |
| Qwen3.8-27B (zero-shot) | 15,40% | 35,6% | 34,4% | 33,8% | 2.397,4 |

Ganancia neta frente al modelo base identico: de 0,00% a 83,80% (+83,80 puntos). Eficiencia de tokens frente al base: de 1.760,3 a 941,6 (-46,5%).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en Q4_K_M (2,55 GB de pesos GGUF mas overhead de contexto); en precision completa del adaptador LoRA sobre el base de 4B, entre 8 y 10 GB en FP16/BF16.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas en Q4_K_M (RTX 3060, RTX 4060, RTX 4070); para precision completa, RTX 4090 o superiores; en servidor, A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en cuantizacion Q4_K_M desde GPUs de 6 GB; en FP16 desde GPUs de 10-12 GB.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante el repositorio GGUF `flintglass/PrismHelm-4B-GGUF`; vLLM o TGI cargando el modelo base Qwen/Qwen3.5-4B con el adaptador LoRA en safetensors.
- Latencia y throughput: no disponibles. El autor reporta una reduccion del 46,5% en tokens generados frente al base, lo que reduce proporcionalmente el tiempo de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 Helm (3 entornos) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| PrismHelm-4B | 4B (adaptador LoRA) | 83,80% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | 0,00% | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | 57,80% | No disponible | Hugging Face |
| DeepSeek-V3.2 | No disponible | 49,20% | No disponible | Hugging Face |

La comparativa con modelos generalistas de mayor tamano muestra que un adaptador especializado de 4B supera en la tarea concreta de Helm a modelos frontier zero-shot varias veces mayores, a costa de perder capacidades generales fuera del dominio.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta especializado en charts de Helm v3; su rendimiento en otras tareas (codigo general, razonamiento, conversacion) no se ha evaluado y probablemente sea inferior al del modelo base.
- Datos sinteticos: el entrenamiento y la evaluacion usan charts sinteticos autocontenidos; los repositorios reales con subcharts, CRDs y admission controllers del cluster pueden degradar el rendimiento.
- Solo ingles: el modelo no esta entrenado para generar documentacion ni comentarios en castellano ni en otros idiomas.
- Riesgo de alucinacion en nombres de campos, versiones de API de Kubernetes o valores por defecto: se recomienda validar siempre con `helm lint --strict` y `helm template` antes de desplegar.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que limita la generacion de charts muy grandes en una sola pasada.
- Numero de descargas y adopcion muy bajos (0 descargas, 1 like en el momento de la consulta): no existe evidencia de uso en produccion por terceros.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/flintglass/PrismHelm-4B
- Hugging Face (GGUF para Ollama/llama.cpp/LM Studio): https://huggingface.co/flintglass/PrismHelm-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

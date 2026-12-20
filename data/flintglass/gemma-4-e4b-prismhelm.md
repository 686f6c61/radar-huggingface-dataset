# flintglass/Gemma-4-E4B-PrismHelm

## Resumen

Gemma-4-E4B-PrismHelm es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base `google/gemma-4-e4b-it`, especializado en la generación y corrección de charts de Helm v3 para Kubernetes. El adaptador ocupa 0,3 GB en el repositorio y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su propósito es convertir un modelo generalista de 4,5 B de parámetros efectivos en un especialista de dominio para infraestructura cloud-native.

El problema que aborda es concreto: los modelos generalistas, incluso los de frontera, fallan de forma sistemática al generar charts de Helm multiarchivo que pasen validaciones reales (`helm lint --strict` y `helm template` en múltiples entornos). Según la model card, el modelo base sin ajuste obtiene un 0,60 % de Pass@1 en el benchmark del autor, mientras que este adaptador alcanza el 83,00 %, con una reducción del 41,7 % en tokens generados.

Es relevante porque demuestra que un adaptador LoRA de bajo coste sobre un modelo pequeño puede superar a modelos de frontera de decenas o cientos de miles de millones de parámetros en una tarea vertical bien definida, y porque el autor publica el corpus de entrenamiento y el procedimiento de evaluación con el binario oficial de Helm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma-4-E4B-IT) con adaptador LoRA/PEFT |
| Parametros totales | 4,5 B efectivos (según model card: "4.5B Effective Dense") |
| Parametros activos | No aplica (no es MoE; el adaptador LoRA añade parámetros entrenables sobre el base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4,94 GB) mencionado en la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF disponible en el repo hermano `flintglass/Gemma-4-E4B-PrismHelm-GGUF` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `google/gemma-4-e4b-it`, un transformer decoder-only de 4,5 B de parámetros efectivos. El adaptador se distribuye en formato PEFT con pesos safetensors y requiere cargar el modelo base para su uso. El autor indica que el checkpoint seleccionado fue la época 2, elegida estrictamente sobre el conjunto de validación (`n=300`), no sobre el conjunto de test.

El entrenamiento se realizó sobre el dataset `flintglass/PrismHelm-Hard-Corpus`, también bajo Apache 2.0, compuesto por charts de Helm v3 sintéticos y autocontenidos, verificados mediante `helm lint --strict` y renderizado con `helm template` en tres entornos (por defecto, staging visible y overrides de producción ocultos). El autor declara explícitamente que el corpus es sintético: no incluye subcharts reales, CRDs ni admission controllers específicos de clúster. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es el pipeline de verificación ejecutiva: cada ejemplo de entrenamiento y evaluación se valida con el binario oficial `helm v3.16.4`, lo que convierte la generación en una tarea con señal de recompensa verificable (execution-verified), un enfoque análogo al usado en modelos de código con tests unitarios.

## Capacidades

- Generación de charts de Helm v3 multiarchivo (Chart.yaml, values.yaml, templates/).
- Razonamiento sobre configuración de Kubernetes y buenas prácticas de seguridad (security hygiene).
- Cumplimiento de validación sintáctica y semántica mediante `helm lint --strict`.
- Renderizado correcto en múltiples entornos con overrides distintos (default, staging, producción).
- Generación de valores por defecto y overrides de entorno coherentes entre sí.
- Especialización en el ecosistema CNCF y cloud-native (Kubernetes, Helm).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la tarea es de generación de artefactos, no de agencia.
- Capacidades multilingües: limitadas al inglés según la metadata.
- Capacidades especiales: verificación ejecutiva contra el binario oficial de Helm; no se mencionan modos de razonamiento ni visión/audio.

## Casos de uso

- Generación automatizada de charts de Helm en pipelines de CI/CD: el modelo produce charts multiarchivo que pasan `helm lint --strict` en el 96,8 % de los casos del benchmark, lo que permite integrarlo como paso de scaffolding antes de la revisión humana.
- Migración de manifiestos Kubernetes a charts parametrizados: a partir de YAML planos, el modelo puede estructurar Chart.yaml, values.yaml y templates con overrides por entorno, aprovechando su entrenamiento en tres entornos simultáneos.
- Auditoría y corrección de charts existentes: el modelo puede detectar problemas de seguridad y lint en charts heredados y proponer versiones corregidas, dado su 96,2 % en K8s Security del benchmark.
- Plataformas internas de desarrollador (IDP): integrado como servicio de generación de charts bajo demanda para equipos de producto, con latencia y coste reducidos al ser un modelo de 4,5 B desplegable en local.
- Formación y documentación técnica: generación de ejemplos de charts comentados y values.yaml explicativos para onboarding de equipos DevOps.
- Despliegue en entornos air-gapped: al ser un adaptador pequeño con versión GGUF de 4,94 GB, puede ejecutarse en infraestructura sin acceso a internet usando llama.cpp u Ollama, algo crítico en entornos regulados.
- Prototipado rápido de aplicaciones cloud-native: generación de un chart funcional en segundos para validar una arquitectura antes de invertir en su industrialización.

## Benchmarks y rendimiento

Benchmark oficial CNCF Helm v3.16.4 sobre `hard_test` (`n=500`, 1.500 renders en vivo), evaluado con `helm lint --strict` y `helm template` en tres entornos:

| Modelo | All-3-Env Helm Pass@1 | `helm lint --strict` | 3-Env Render | K8s Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismHelm (Ep 2) | 83,00 % | 96,8 % | 97,0 % | 96,2 % | 987,1 |
| google/gemma-4-e4b-it (zero-shot) | 0,60 % | 3,4 % | 2,4 % | 1,6 % | 1692,7 |
| Qwen3.6-35B-A3B (zero-shot) | 57,80 % | 88,2 % | 87,0 % | 85,2 % | 1752,5 |
| DeepSeek-V3.2 (zero-shot) | 49,20 % | 65,6 % | 62,4 % | 62,0 % | 2138,4 |
| GPT-OSS-120B (zero-shot) | 39,00 % | 44,8 % | 44,6 % | 44,0 % | 2544,8 |
| Gemma-4-31B-IT (zero-shot) | 16,60 % | 28,2 % | 26,8 % | 26,6 % | 1622,6 |
| Qwen3.8-27B (zero-shot) | 15,40 % | 35,6 % | 34,4 % | 33,8 % | 2397,4 |

Ganancia neta frente al base idéntico: de 0,60 % a 83,00 % (+82,40 puntos). Eficiencia de tokens frente al base: de 1.692,7 a 987,1 (−41,7 %). Todos los datos proceden de la model card del autor; no se han publicado resultados independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantización Q4_K_M (GGUF de 4,94 GB); en FP16 el modelo base de 4,5 B requiere del orden de 9-10 GB, más el adaptador LoRA.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100/H100 solo si se sirve en lote o con contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando Q4_K_M; en 6-8 GB con cuantizaciones más agresivas (no documentadas por el autor).
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante el repo GGUF `flintglass/Gemma-4-E4B-PrismHelm-GGUF`; vLLM y TGI son compatibles con el adaptador PEFT sobre el base, aunque no están documentados por el autor.
- Latencia y throughput estimados: no disponibles. El benchmark reporta tokens medios por respuesta (987,1), no latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 Helm (3 env) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismHelm | 4,5 B efectivos + LoRA | No disponible | 83,00 % | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| google/gemma-4-e4b-it | 4,5 B efectivos | No disponible | 0,60 % | Gemma Terms (no Apache) | Hugging Face |
| Qwen3.6-35B-A3B | 35 B (MoE, 3 B activos) | No disponible | 57,80 % | No disponible en la información | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 49,20 % | No disponible en la información | No disponible |

La comparativa se limita a los modelos incluidos en el benchmark del autor; no se dispone de datos de otros adaptadores LoRA especializados en Helm para comparar directamente.

## Limitaciones y advertencias

- Corpus de entrenamiento 100 % sintético: el autor advierte que charts reales de producción pueden incluir subcharts, CRDs y admission controllers específicos de clúster que el modelo no ha visto durante el entrenamiento.
- Evaluación realizada por el propio autor: no hay validación independiente del benchmark ni del pipeline de evaluación.
- Idioma: solo inglés; el modelo no está entrenado para documentación o comentarios en castellano.
- Contexto: la longitud de contexto no está documentada, lo que impide garantizar el manejo de charts muy grandes o conversaciones multi-turno extensas.
- Riesgo de alucinación en APIs de Kubernetes: aunque el benchmark mide verificación ejecutiva, el 17 % de fallos en Pass@1 implica charts que no renderizan correctamente en los tres entornos; no debe desplegarse sin revisión humana.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el modelo base `google/gemma-4-e4b-it` se rige por los términos de Google, que deben revisarse antes de uso comercial.
- Dependencia del modelo base: el adaptador no es autónomo; requiere descargar y cargar el base para su uso en formato PEFT.
- Sin datos de sesgo ni de robustez fuera del dominio Helm: no se han publicado evaluaciones de sesgo, toxicidad o comportamiento en tareas generales.

## Enlaces

- Modelo (adaptador LoRA): https://huggingface.co/flintglass/Gemma-4-E4B-PrismHelm
- Versión GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismHelm-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
- Modelo base: google/gemma-4-e4b-it (referenciado en la metadata; sin URL directa en la información proporcionada)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

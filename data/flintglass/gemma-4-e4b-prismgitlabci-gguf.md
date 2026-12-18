# flintglass/Gemma-4-E4B-PrismGitLabCI-GGUF

## Resumen

Gemma-4-E4B-PrismGitLabCI-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo ajustado `flintglass/Gemma-4-E4B-PrismGitLabCI`, publicado por el usuario flintglass. Se trata de una especialización del modelo base `google/gemma-4-e4b-it` orientada a la generación de ficheros `.gitlab-ci.yml` endurecidos (hardened), con foco en DevSecOps, seguridad de pipelines y buenas prácticas de CI/CD. El modelo está pensado para ejecutarse localmente en Ollama, llama.cpp y LM Studio sin necesidad de infraestructura de servidor.

El modelo cuenta con 7.463.013.674 parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de ~7-8B. El ajuste se realizó sobre el corpus `flintglass/PrismGitLabCI-Hard-Corpus` y, según la model card, eleva el All-Pass@1 en la suite `PrismGitLabCI hard_test` (n=500) del 49,80% del modelo base al 100,00%, superando en esa métrica concreta a modelos frontier como DeepSeek-V3.2, Qwen3.6-35B-A3B o GPT-OSS-120B. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

La relevancia de este modelo radica en su especialización vertical: no compite en capacidades generales, sino en la generación de pipelines de GitLab CI conformes a un esquema oficial y con controles de seguridad e higiene. Su tamaño reducido y su formato GGUF lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-E4B; arquitectura concreta no especificada en la model card) |
| Parametros totales | 7.463.013.674 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de indicar que deriva de `google/gemma-4-e4b-it` (etiquetado como "8B (E4B)" en la tabla de resultados) y que ha sido ajustado sobre el corpus `flintglass/PrismGitLabCI-Hard-Corpus`. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

El proceso de cuantización sí está descrito: se realizó una fusión en BF16 del modelo ajustado antes de aplicar la cuantización Q4_K_M, y los resultados verificados en la model card corresponden a esa versión cuantizada. El repositorio ocupa 5,3 GB, coherente con un GGUF Q4_K_M de un modelo de ~7,5B parámetros.

## Capacidades

- Generación de texto especializada en ficheros `.gitlab-ci.yml` conformes a un esquema oficial.
- Generación de pipelines con reglas de workflow, DAG de `needs` acíclico, imágenes fijadas por digest y despliegue a producción protegido (según el ejemplo de la model card).
- Aplicación de controles de seguridad en pipelines (categoría "Security" evaluada en el benchmark).
- Aplicación de buenas prácticas de higiene de CI/CD (categoría "Hygiene" evaluada en el benchmark).
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades generales de razonamiento, código o matemáticas fuera del dominio CI/CD: no documentadas en la información disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de pipelines de GitLab CI desde cero: el modelo produce `.gitlab-ci.yml` conformes al esquema oficial, con reglas de workflow y DAG de `needs` acíclico, lo que reduce el tiempo de redacción y los errores de sintaxis en equipos de plataforma.
- Auditoría y endurecimiento de pipelines existentes: dado su rendimiento en las categorías Security e Hygiene del benchmark, puede revisar un pipeline dado y proponer cambios para fijar imágenes por digest, restringir variables sensibles o proteger jobs de despliegue.
- Integración en pipelines de CI/CD como paso de validación: al ser un GGUF Q4_K_M ejecutable con llama.cpp u Ollama, puede desplegarse en un runner con CPU o GPU modesta para validar automáticamente los cambios en `.gitlab-ci.yml` antes de fusionar.
- Asistente local para desarrolladores en entornos sin conexión: el formato GGUF y el tamaño de ~5,3 GB permiten ejecutarlo en un portátil con Ollama o LM Studio, útil en entornos con restricciones de red o de confidencialidad.
- Estandarización de plantillas de CI/CD entre equipos: el modelo puede generar variantes de un pipeline base adaptadas a distintos proyectos manteniendo las convenciones de seguridad e higiene evaluadas en el benchmark.
- Formación y onboarding de equipos DevSecOps: sirve como referencia interactiva para explicar por qué un pipeline cumple o no los controles de seguridad, dado su entrenamiento específico en el corpus de pipelines endurecidos.
- Evaluación comparativa de políticas de CI: al estar especializado en un esquema concreto, puede usarse para generar casos de prueba y contrastar el cumplimiento de pipelines reales frente al esquema oficial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismGitLabCI hard_test` (n=500, BF16 fusionado antes de Q4_K_M):

| Modelo | All-Pass@1 | Official Schema | Security | Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismGitLabCI (8B (E4B)) | 100,00% | 100,00% | 100,00% | 100,00% | 533,3 |
| DeepSeek-V3.2 (Frontier) | 88,20% | 89,40% | 99,20% | 99,00% | 627,9 |
| Qwen3.6-35B-A3B (Frontier) | 79,60% | 82,20% | 95,40% | 100,00% | 511,5 |
| GPT-OSS-120B (Frontier) | 76,20% | 83,60% | 95,20% | 93,80% | 1287,9 |
| Qwen3.8-27B (Frontier) | 76,00% | 83,80% | 89,60% | 96,80% | 471,9 |
| Gemma-4-31B-IT (Frontier) | 53,20% | 53,20% | 99,20% | 99,20% | 491,3 |
| google/gemma-4-e4b-it (Base) | 49,80% | 49,80% | 94,40% | 94,40% | 1111,1 |

La model card indica una mejora de +50,20 puntos porcentuales en All-Pass@1 respecto al modelo base (49,80% -> 100,00%). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 5,3 GB, por lo que se requiere aproximadamente esa cifra de memoria (VRAM o RAM) más el overhead de contexto.
- GPU recomendadas: no especificadas en la model card; por tamaño, cualquier GPU con 8 GB o más de VRAM debería poder cargar el Q4_K_M.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares con 8 GB o más; también es viable en CPU con suficiente RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismGitLabCI-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismGitLabCI-GGUF | 7.463.013.674 | no disponible | 100,00% | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | 49,80% | no disponible en la información | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 88,20% | no disponible en la información | no disponible |
| Qwen3.6-35B-A3B | no disponible | no disponible | 79,60% | no disponible en la información | no disponible |
| GPT-OSS-120B | no disponible | no disponible | 76,20% | no disponible en la información | no disponible |

La comparativa se limita a la métrica del benchmark específico de la model card; no hay datos de benchmarks generales ni de contexto para establecer una comparación más amplia.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (GitLab CI endurecido) y su rendimiento fuera de ese dominio no está documentado; no debe asumirse capacidad general equiparable a modelos de su tamaño.
- Solo se declara soporte de inglés; el comportamiento en castellano u otros idiomas no está evaluado.
- Los resultados del 100,00% provienen de un benchmark propio del autor (`PrismGitLabCI hard_test`, n=500) sobre el corpus de entrenamiento del ajuste; existe riesgo de sobreajuste al esquema y a las convenciones del corpus, por lo que el rendimiento en pipelines reales fuera de esa distribución puede ser inferior.
- No se documentan sesgos conocidos ni tasas de alucinación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`google/gemma-4-e4b-it`) puede tener sus propios términos que conviene verificar antes de producción.
- La model card no especifica la longitud de contexto soportada, lo que limita la planificación de pipelines muy largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan capacidades de tool calling ni de agentes, lo que restringe su integración en flujos automatizados que requieran invocación de herramientas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismGitLabCI-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGitLabCI
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus
- Modelo original de Google: https://huggingface.co/google/gemma-4-e4b-it
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.

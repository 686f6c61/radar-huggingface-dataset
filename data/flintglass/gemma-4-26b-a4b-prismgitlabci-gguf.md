# flintglass/Gemma-4-26B-A4B-PrismGitLabCI-GGUF

## Resumen

Gemma-4-26B-A4B-PrismGitLabCI-GGUF es una cuantización GGUF en formato Q4_K_M del modelo flintglass/Gemma-4-26B-A4B-PrismGitLabCI, un ajuste fino de Gemma-4-26B-A4B orientado a la generación de pipelines de GitLab CI/CD endurecidos (DevSecOps, SRE y seguridad). Lo publica el usuario flintglass y está pensado para inferencia local inmediata en Ollama, llama.cpp y LM Studio, sin necesidad de infraestructura GPU de datacenter.

El modelo parte de una arquitectura MoE (Mixture of Experts) de 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token, lo que permite un coste de inferencia propio de un modelo de 4B con capacidad de representación de 26B. La cuantización Q4_K_M reduce el repositorio a 16,8 GB, un tamaño manejable en equipos de consumo con suficiente VRAM o RAM.

Su relevancia radica en que está especializado en una tarea concreta y verificable: producir ficheros `.gitlab-ci.yml` conformes a un esquema oficial, con reglas de workflow, DAG de dependencias acíclico, imágenes fijadas por digest y despliegues a producción protegidos. El autor reporta un All-Pass@1 del 100 % en su corpus de evaluación interno, frente al 58,40 % del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; número de capas y expertos no disponible |
| Parametros totales | 25.233.142.046 (≈25,2B) |
| Parametros activos | ≈4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base sin cuantizar no se distribuye en este repo |

## Arquitectura y entrenamiento

El modelo es una cuantización Q4_K_M de un ajuste fino sobre `google/gemma-4-26b-a4b-it`, según se deduce de la tabla comparativa de la model card, donde el base se identifica como `google/gemma-4-26b-a4b-it`. La arquitectura subyacente es un transformer con mezcla de expertos: 25,2B parámetros totales y aproximadamente 4B activos por token. El autor indica que la cuantización se aplicó tras fusionar los pesos en BF16, es decir, el proceso fue merge a BF16 y posterior conversión a Q4_K_M.

El ajuste fino se realizó sobre el dataset `flintglass/PrismGitLabCI-Hard-Corpus`, orientado a tareas de configuración de GitLab CI con requisitos de seguridad y buenas prácticas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El autor etiqueta el resultado como "execution-verified", lo que sugiere que las salidas fueron validadas mediante ejecución o comprobación automática, aunque el procedimiento no se describe en detalle.

## Capacidades

- Generación de ficheros `.gitlab-ci.yml` conformes a un esquema oficial, con reglas de workflow, DAG de `needs` acíclico, imágenes fijadas por digest y despliegues a producción protegidos.
- Razonamiento orientado a DevSecOps, SRE y seguridad en pipelines CI/CD.
- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Generación de pipelines de GitLab CI endurecidos: el modelo produce `.gitlab-ci.yml` con reglas de workflow, DAG acíclico y despliegues protegidos; es adecuado porque fue ajustado específicamente sobre un corpus de configuración CI/CD con requisitos de seguridad.
- Auditoría y remediación de pipelines existentes: se le puede pedir que revise un `.gitlab-ci.yml` y proponga una versión con imágenes fijadas por digest y permisos mínimos, aprovechando su entrenamiento en buenas prácticas DevSecOps.
- Integración en flujos de revisión de merge requests: al ejecutarse localmente con Ollama o llama.cpp, puede invocarse desde hooks o bots de CI para validar cambios en la configuración del pipeline antes de fusionar.
- Asistencia a equipos SRE en definición de jobs de despliegue: el modelo conoce patrones de entornos protegidos y reglas de aprobación, útil para estandarizar despliegues a producción entre equipos.
- Generación de plantillas reutilizables de CI para múltiples proyectos: su ventana de contexto (no disponible) y su naturaleza conversacional permiten iterar sobre plantillas parametrizadas con variables de proyecto.
- Formación y documentación interna: puede generar ejemplos comentados de pipelines seguros para guías de onboarding de desarrolladores, dado su enfoque en esquema oficial y seguridad.
- Prototipado local sin conexión: al ser un GGUF Q4_K_M de 16,8 GB, permite experimentar con generación de CI en estaciones de trabajo sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados reportados por el autor en `PrismGitLabCI hard_test` (n=500, BF16 fusionado antes de Q4_K_M):

| Modelo | All-Pass@1 | Esquema oficial | Seguridad | Higiene | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismGitLabCI (26B MoE, 4B activos) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 524,7 |
| DeepSeek-V3.2 (Frontier) | 88,20 % | 89,40 % | 99,20 % | 99,00 % | 627,9 |
| Qwen3.6-35B-A3B (Frontier) | 79,60 % | 82,20 % | 95,40 % | 100,00 % | 511,5 |
| GPT-OSS-120B (Frontier) | 76,20 % | 83,60 % | 95,20 % | 93,80 % | 1287,9 |
| Qwen3.8-27B (Frontier) | 76,00 % | 83,80 % | 89,60 % | 96,80 % | 471,9 |
| google/gemma-4-26b-a4b-it (base) | 58,40 % | 75,60 % | 82,80 % | 100,00 % | 1378,7 |
| Gemma-4-31B-IT (Frontier) | 53,20 % | 53,20 % | 99,20 % | 99,20 % | 491,3 |

El autor destaca una mejora de +41,60 puntos en All-Pass@1 respecto al modelo base (58,40 % → 100,00 %). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Los datos proceden del propio autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 16,8 GB en Q4_K_M; se recomienda al menos 20 GB de VRAM o RAM combinada para cargar el modelo con margen para la ventana de contexto.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) y RTX 3090 (24 GB) pueden ejecutar la cuantización Q4_K_M con holgura; GPUs de 16 GB pueden requerir descarga parcial a RAM.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y modelos con 24 GB o más; en GPUs de 16 GB es posible con offloading a memoria del sistema, a costa de latencia.
- Opciones de despliegue: Ollama, llama.cpp (llama-cli, llama-server), LM Studio; compatible con endpoints tipo OpenAI según la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un MoE con ~4B parámetros activos, el coste por token es inferior al de un modelo denso de 25B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismGitLabCI-GGUF | 25,2B totales / ~4B activos | No disponible | 100,00 % | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it (base) | 25,2B totales / ~4B activos | No disponible | 58,40 % | No disponible | Modelo base |
| DeepSeek-V3.2 | No disponible | No disponible | 88,20 % | No disponible | Frontera |
| Qwen3.6-35B-A3B | ~35B totales / ~3B activos | No disponible | 79,60 % | No disponible | Frontera |
| GPT-OSS-120B | ~120B | No disponible | 76,20 % | No disponible | Frontera |
| Gemma-4-31B-IT | ~31B | No disponible | 53,20 % | No disponible | Frontera |

La comparativa se limita a la métrica del corpus interno del autor; no se dispone de datos de contexto, licencia ni benchmarks generales de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar ajustado solo en inglés y sobre un corpus muy específico de GitLab CI, puede mostrar sesgos hacia patrones concretos de ese corpus.
- Riesgo de alucinación: los resultados del 100 % provienen de un corpus interno del autor (n=500) y no han sido verificados de forma independiente; en configuraciones de CI fuera de la distribución de entrenamiento el rendimiento puede degradarse.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada, lo que impide garantizar el manejo de pipelines muy extensos o conversaciones largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Gemma tiene su propia licencia y términos de uso que deben respetarse al redistribuir o desplegar derivados.
- Caveats para producción: el modelo está especializado en GitLab CI/CD; no debe usarse como asistente generalista. La cuantización Q4_K_M introduce pérdida de precisión respecto al BF16 original, y el autor no publica comparativa de rendimiento entre Q4_K_M y BF16 en el corpus de evaluación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento declarado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGitLabCI-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGitLabCI
- Dataset de entrenamiento: flintglass/PrismGitLabCI-Hard-Corpus (referenciado en la model card; URL no proporcionada)
- Modelo base original: google/gemma-4-26b-a4b-it (referenciado en la model card; URL no proporcionada)
- Ejecución con Ollama: `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismGitLabCI-GGUF:Q4_K_M`

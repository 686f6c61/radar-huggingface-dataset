# flintglass/PrismTest-27B-GGUF

## Resumen

PrismTest-27B-GGUF es la distribucion en formato GGUF del modelo PrismTest-27B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje de 27.320.697.856 parametros (unos 27,3 mil millones) afinado especificamente para una tarea muy concreta: la generacion de tests unitarios de casos limite (edge cases) y la deteccion de mutantes en codigo. El modelo parte de una base no afinada que la model card identifica como Qwen3.8-27B, sobre la que se ha aplicado un ajuste fino orientado a testing de mutaciones.

La relevancia del modelo reside en su especializacion: frente a asistentes de codigo generalistas, PrismTest-27B esta optimizado para producir suites de tests compactas y con alta capacidad de deteccion de fallos. Segun los datos del autor, alcanza una tasa de eliminacion de mutantes del 68,00 % en el corpus PrismTest-Hard, frente al 19,45 % de la base sin afinar, con un promedio de 22,3 lineas de test frente a 68,9.

Esta version GGUF esta pensada para inferencia local en llama.cpp, Ollama, LM Studio y asistentes de codigo como Cline o Continue. El repositorio ocupa 59,1 GB e incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q6_K). La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles completos no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (15,84 GB), Q5_K_M (18,29 GB), Q6_K (20,89 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 59,1 GB); el modelo base se distribuye presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-27B mas alla de su naturaleza transformer y su tamano de 27,3 mil millones de parametros. El ajuste fino se realizo mediante LoRA sobre ese modelo base, segun se desprende de la nota de evaluacion de la model card, que menciona que las metricas se midieron sobre el modelo LoRA fusionado en BF16. El dataset de entrenamiento es flintglass/PrismTest-Hard-Corpus, orientado a modulos con mutantes ocultos.

No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal no es arquitectonica sino de especializacion: el modelo aprende a generar tests que matan mutantes con menos lineas y menos tokens, lo que reduce el coste de ejecucion en pipelines de integracion continua.

## Capacidades

- Generacion de tests unitarios orientados a casos limite y condiciones de error.
- Testing de mutaciones: produccion de suites capaces de detectar mutantes introducidos en el codigo.
- Generacion de codigo en el contexto de testing (asserts, fixtures, mocks).
- Integracion como agente de codigo en herramientas como Cline, Continue y LM Studio.
- Formato conversacional (tag conversational en el Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion.
- Multilingue: limitado a ingles.

## Casos de uso

- Generacion de suites de tests en CI/CD: el modelo puede producir tests compactos (22,3 lineas de media) que se ejecutan en cada pull request, reduciendo el tiempo de pipeline frente a suites generadas por modelos generalistas (68,9 lineas de media).
- Auditoria de cobertura por mutaciones: integrado en herramientas como Stryker o PIT, el modelo genera tests dirigidos a los mutantes que sobreviven, aumentando la tasa de eliminacion sin inflar el numero de tests.
- Asistencia en el IDE para desarrolladores: mediante Continue o Cline en local con llama.cpp, el modelo sugiere tests para la funcion que se esta escribiendo, sin enviar codigo a la nube.
- Refuerzo de tests en proyectos legacy: dado un modulo sin cobertura, el modelo propone casos limite (valores nulos, limites de rango, errores de tipo) que documentan el comportamiento real.
- Evaluacion de calidad de codigo en revisiones: el modelo puede generar tests que expongan comportamientos no intencionados antes de fusionar una rama.
- Formacion y docencia: uso en entornos con GPU de consumo para ensenar testing de mutaciones con ejemplos generados localmente.
- Despliegue en entornos air-gapped: al ser GGUF y Apache-2.0, puede ejecutarse en maquinas sin conexion, util en sectores regulados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (PrismTest-Hard, n = 500 modulos / 2.000 mutantes ocultos, evaluacion en BF16):

| Modelo | Tasa de eliminacion de mutantes (clean) | All-4 Kill@1 | Tasa de aprobacion (clean) | Lineas de test medias | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismTest-27B (BF16) | 68,00 % (+48,55 pts) | 52,40 % | 75,60 % | 22,3 | 213,0 (-72,1 %) |
| Qwen3.8-27B (base sin afinar) | 19,45 % | 16,20 % | 38,00 % | 68,9 | 764,7 |

Nota del autor: las metricas se midieron sobre el modelo LoRA fusionado en BF16; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), por lo que el rendimiento en Q4_K_M, Q5_K_M y Q6_K puede diferir del dato BF16. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para Q4_K_M, 18-19 GB para Q5_K_M y 21-22 GB para Q6_K, mas el overhead de contexto y de la cache KV.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores con contexto amplio.
- GPU de consumo: Q4_K_M puede caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado; Q6_K requiere 24 GB o mas y deja poco margen.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, y servidores compatibles con la API de OpenAI (tag endpoints_compatible).
- vLLM y TGI: no se confirma soporte GGUF en la informacion; para BF16 seria necesario el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTest-27B-GGUF | 27,3 B | No disponible | Testing de mutaciones | Apache-2.0 | GGUF en HF |
| Qwen3.8-27B (base) | 27,3 B | No disponible | Proposito general | No disponible | Base del modelo |
| Asistentes de codigo generalistas (p. ej. variantes de 30 B) | ~30 B | Variable | Codigo general | Variable | Variable |

La comparacion directa solo es posible con el modelo base Qwen3.8-27B, que segun el autor obtiene 19,45 % de eliminacion de mutantes frente al 68,00 % de PrismTest-27B. No se dispone de datos de otros modelos especializados en testing de mutaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Especializacion estrecha: el modelo esta afinado para testing de mutaciones; su rendimiento en tareas generales de codigo o conversacion puede degradarse respecto al base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir tests que compilan pero no verifican el comportamiento correcto, o que dependen de APIs inexistentes.
- Datos de benchmark limitados: las metricas provienen de un unico corpus (PrismTest-Hard) y de una evaluacion en BF16; las cuantizaciones GGUF solo se probaron con smoke tests.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar su uso en modulos grandes.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias; conviene revisar las condiciones del modelo base Qwen3.8-27B si se redistribuye.
- Fecha de creacion futura (2026-12-14) en los metadatos del Hub: dato anomalo que conviene verificar antes de confiar en la trazabilidad del repositorio.
- Sin descargas ni likes en el momento de la consulta: ecosistema practicamente inexistente, sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismTest-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismTest-27B
- Dataset: flintglass/PrismTest-Hard-Corpus (referenciado en la model card; URL no proporcionada)
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.

# flintglass/PrismTest-9B-GGUF

## Resumen

PrismTest-9B-GGUF es la distribucion en formato GGUF del modelo PrismTest-9B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B), ajustado especificamente para la generacion de tests unitarios de casos limite (edge cases) y para tareas de mutation testing dentro de flujos de desarrollo asistido por agentes de codigo. El modelo base es flintglass/PrismTest-9B, un fine-tuning sobre una base no especificada en la informacion disponible, y esta pensado para ejecutarse localmente mediante llama.cpp, Ollama, Cline, Continue y LM Studio.

La propuesta de valor del modelo es concreta: segun la model card, sobre el corpus PrismTest-Hard (500 modulos y 2.000 mutantes ocultos, evaluacion en BF16) alcanza una tasa de eliminacion de mutantes en codigo limpio del 40,00%, frente al 2,20% de la base Qwen/Qwen3.5-9B sin ajustar, con una tasa de acierto All-4 Kill@1 del 27,60% y una tasa de exito en codigo limpio del 48,20%. Ademas genera tests notablemente mas cortos (22,3 lineas y 225,2 tokens de media frente a 63,6 lineas y 763,9 tokens de la base), lo que reduce coste de inferencia y ruido en los pipelines.

El modelo se publica bajo licencia Apache-2.0, esta etiquetado unicamente para ingles y su repo GGUF ocupa 21,7 GB, con tres cuantizaciones disponibles. Es relevante ahora porque cubre un nicho poco atendido por los modelos generalistas: la generacion de tests que detecten mutaciones reales, una tarea donde los modelos base sin ajuste rinden muy por debajo segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin detalle en la model card) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); evaluacion de referencia en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni la composicion del dataset de preentrenamiento. Lo que si se conoce es que PrismTest-9B es un ajuste fino (la model card menciona explicitamente una etapa LoRA y su fusion en BF16 para la evaluacion) sobre una base de 9B, y que el dataset utilizado es flintglass/PrismTest-Hard-Corpus. El ajuste esta orientado a una tarea muy concreta: generar tests unitarios que maten mutantes, es decir, tests que fallen cuando se introduce un cambio semantico en el codigo (mutation testing) y que pasen sobre el codigo original.

La innovacion principal no es arquitectonica sino de especializacion: el modelo aprende a producir suites de test compactas y de alta capacidad de deteccion, reduciendo drasticamente la longitud media de los tests generados (225,2 tokens frente a 763,9 de la base) sin sacrificar, segun el autor, la tasa de eliminacion de mutantes. No se documentan en la informacion disponible detalles sobre RLHF, DPO, numero de tokens de entrenamiento ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de tests unitarios de casos limite (edge cases) en ingles, con enfasis en mutation testing.
- Generacion de codigo de test compacto: media de 22,3 lineas y 225,2 tokens por salida segun la evaluacion del autor.
- Integracion como coding agent en herramientas como Cline, Continue y LM Studio.
- Ejecucion local via llama.cpp y Ollama (formato GGUF).
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-step y modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo es solo texto).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Generacion de tests de regresion en CI/CD: el modelo puede producir suites de test que se ejecutan en cada pull request para detectar mutaciones introducidas por cambios de codigo, aprovechando su tasa de eliminacion de mutantes del 40,00% en el corpus de referencia.
- Mutation testing asistido: integrado en pipelines que generan mutantes automaticamente (por ejemplo con herramientas tipo mutmut o Stryker), el modelo propone tests dirigidos a matar los mutantes supervivientes, reduciendo el coste de escribir tests manualmente.
- Asistente de codigo en el IDE: mediante Cline o Continue, el desarrollador puede pedir tests para una funcion concreta y el modelo devuelve una suite corta (unas 22 lineas de media) que se revisa y acepta rapidamente.
- Refuerzo de cobertura en modulos legacy: para codigo sin tests, el modelo genera casos limite que cubren ramas no ejercitadas, con un coste de tokens bajo (225 tokens de media) que hace viable procesar cientos de modulos en una sola ejecucion.
- Evaluacion de calidad de tests existentes: el modelo puede proponerse como generador de tests complementarios que se comparan con la suite actual para medir la capacidad de deteccion de fallos del proyecto.
- Ejecucion local en portatil de desarrollo: con la cuantizacion Q4_K_M (5,29 GB) el modelo cabe en GPUs de consumo, lo que permite generar tests sin enviar codigo propietario a servicios en la nube.
- Formacion y docencia: como ejemplo practico de mutation testing y de generacion de tests con modelos locales en cursos de ingenieria del software.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (PrismTest-Hard, n = 500 modulos, 2.000 mutantes ocultos, evaluacion en BF16):

| Modelo | Clean Mutation Kill Rate | All-4 Kill@1 | Clean Pass Rate | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismTest-9B (BF16) | 40,00% (+37,80 pts) | 27,60% | 48,20% | 22,3 | 225,2 (-70,5%) |
| Qwen/Qwen3.5-9B (base sin ajustar) | 2,20% | 2,20% | 17,00% | 63,6 | 763,9 |

Nota: las metricas se midieron sobre el modelo fusionado en BF16 / LoRA; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), por lo que no hay datos de rendimiento especificos para las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para Q4_K_M, 6,1 GB para Q5_K_M y 8,9 GB para Q8_0 (tamanos de archivo; la VRAM real depende del contexto y del backend).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M; para Q8_0 se recomienda 12 GB o mas. En entornos de servidor, A100 o H100 permiten ejecutar el modelo en BF16 (aproximadamente 18 GB de pesos) con mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB, usando las cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base BF16 podria servirse con vLLM o TGI si se dispone de la VRAM suficiente, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La reduccion del 70,5% en tokens de salida frente a la base sugiere un menor tiempo de generacion por test, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTest-9B-GGUF | ~9B | no disponible | Generacion de tests y mutation testing | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base sin ajustar) | ~9B | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| Modelos generalistas de codigo de ~7-9B | ~7-9B | variable | Codigo general | variable | Hugging Face |

La comparativa directa disponible se limita a la base Qwen/Qwen3.5-9B sin ajustar, sobre la que PrismTest-9B mejora en todas las metricas reportadas (kill rate, kill@1 y pass rate) generando ademas tests mucho mas cortos. No se han publicado comparaciones con otros modelos especializados en generacion de tests en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- La tasa de exito en codigo limpio es del 48,20%, lo que implica que mas de la mitad de los tests generados pueden no pasar sobre el codigo original y requerir revision manual.
- La tasa de eliminacion de mutantes del 40,00% deja un 60% de mutantes supervivientes; el modelo no sustituye a una suite de tests revisada por humanos.
- Riesgo de alucinacion en APIs, imports y aserciones no documentadas; los tests generados deben ejecutarse y validarse antes de integrarse.
- Los benchmarks proceden del propio autor y se midieron sobre el modelo BF16 fusionado; las cuantizaciones GGUF solo se probaron con smoke tests, por lo que su rendimiento real puede diferir.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de modulos grandes.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el modelo base subyacente y sus posibles restricciones no se detallan en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion muy reciente y sin validacion independiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismTest-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismTest-9B
- Dataset de evaluacion: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Modelo de referencia Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B

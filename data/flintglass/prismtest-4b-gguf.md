# flintglass/PrismTest-4B-GGUF

## Resumen

PrismTest-4B-GGUF es la distribucion en formato GGUF del modelo PrismTest-4B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) especializado en la generacion de tests unitarios de casos limite (*edge cases*) y en la deteccion de mutantes en codigo, es decir, en la creacion de pruebas que detecten fallos introducidos deliberadamente en el codigo fuente. El modelo parte de una base Qwen (se compara con Qwen3.5-4B) afinada mediante LoRA y posteriormente fusionada, y se distribuye en cuantizaciones GGUF para su uso local con llama.cpp, Ollama, Cline, Continue y LM Studio.

La relevancia de este lanzamiento reside en su enfoque vertical: en lugar de competir como modelo generalista, se posiciona como herramienta para agentes de programacion que necesitan generar suites de tests compactas y de alta cobertura de mutacion. Segun la model card, el modelo afinado alcanza una tasa de eliminacion de mutantes limpia del 33,55% frente al 0,65% de la base sin afinar, con una reduccion del 73,2% en tokens generados (204,5 frente a 762,8 de media). El contexto, la composicion exacta del dataset y los detalles de la arquitectura no se detallan en la informacion disponible.

La licencia Apache-2.0 facilita su integracion en entornos comerciales y en pipelines de CI/CD, aunque el soporte linguistico declarado se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Qwen, segun la comparativa de la model card) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (el modelo base original se distribuye presumiblemente en safetensors; no confirmado en la informacion disponible) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna mas alla de que el modelo base es PrismTest-4B, afinado con LoRA y posteriormente fusionado (la evaluacion de benchmarks se realizo sobre el modelo fusionado en BF16). La comparativa de la model card lo situa frente a Qwen3.5-4B como base sin afinar, lo que sugiere que la arquitectura subyacente pertenece a la familia Qwen, aunque no se confirma explicitamente.

El entrenamiento se realizo sobre el dataset flintglass/PrismTest-Hard-Corpus, orientado a generacion de tests unitarios y mutacion de codigo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable es el objetivo de entrenamiento: maximizar la tasa de eliminacion de mutantes (*mutation kill rate*) manteniendo suites de test cortas, lo que se refleja en una media de 21,2 lineas y 204,5 tokens por test generado.

## Capacidades

- Generacion de tests unitarios orientados a casos limite y condiciones de borde.
- Razonamiento sobre mutaciones de codigo: el modelo genera pruebas capaces de detectar mutantes ocultos introducidos en el codigo fuente.
- Generacion de codigo en el contexto de suites de test (no se detalla soporte general de programacion mas alla de este dominio).
- Integracion como agente de programacion (*coding agent*) en herramientas como Cline y Continue.
- Compatibilidad con tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y agentes: soportado de forma implicita mediante su uso en asistentes de codigo, aunque no se documenta explicitamente.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: modo de generacion compacta de tests (baja verbosidad, alto kill rate); no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Generacion de tests unitarios en pipelines de CI/CD: el modelo produce suites compactas (media de 21,2 lineas) que pueden insertarse automaticamente en el repositorio y ejecutarse en cada integracion, reduciendo el coste de mantener tests manuales.
- Mejora de cobertura mediante mutation testing: integrado en flujos con herramientas como Stryker o PIT, el modelo genera tests dirigidos a eliminar mutantes que las suites existentes no detectan, elevando la calidad de la cobertura real.
- Asistencia en el IDE para desarrolladores: mediante Cline, Continue o LM Studio, el desarrollador puede solicitar tests de casos limite para una funcion concreta sin salir del editor, con latencia baja al ejecutarse en local.
- Auditoria de codigo legacy: el modelo puede analizar modulos sin tests y proponer suites de prueba que detecten comportamientos no documentados, gracias a su entrenamiento especifico en mutantes ocultos.
- Despliegue en entornos con restricciones de privacidad: al distribuirse en GGUF y ejecutarse en local con llama.cpp u Ollama, el codigo no abandona la maquina del desarrollador, lo que lo hace apto para entornos regulados.
- Educacion y formacion en testing: el modelo puede generar ejemplos de tests de casos limite para ensenar tecnicas de prueba, con suites cortas y legibles.
- Prototipado rapido de suites de prueba en proyectos nuevos: con cuantizacion Q4_K_M (2,55 GB) cabe en portatiles con GPU modesta, permitiendo generar una base de tests en minutos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark PrismTest-Hard (n = 500 modulos, 2.000 mutantes ocultos, evaluacion en BF16):

| Modelo | Clean mutation kill rate | All-4 kill@1 | Clean pass rate | Lineas medias por test | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismTest-4B (BF16) | 33,55% (+32,90 pts) | 24,60% | 38,00% | 21,2 | 204,5 (-73,2%) |
| Qwen/Qwen3.5-4B (base sin afinar) | 0,65% | 0,60% | 20,80% | 69,1 | 762,8 |

Las metricas se midieron sobre el modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con `llama-cli` (*smoke test*), sin resultados de benchmark publicados para las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 2,55 GB de pesos mas overhead de contexto (estimacion practica de 3,5-4 GB); Q5_K_M unos 2,88 GB (4-4,5 GB con contexto); Q8_0 unos 4,17 GB (5-6 GB con contexto).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para Q4_K_M y Q5_K_M; Q8_0 requiere 8 GB o mas. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano, pero permiten mayor throughput con vLLM.
- Cabe en GPU consumer: si, en todas las cuantizaciones indicadas con 8 GB de VRAM o mas; Q4_K_M puede ejecutarse incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Cline, Continue; vLLM y TGI son compatibles con el modelo base en safetensors, no con los ficheros GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismTest-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTest-4B-GGUF | 4,2 B | no disponible | 33,55% kill rate limpio (BF16) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | ~4 B | no disponible | 0,65% kill rate limpio | no disponible en la informacion | Hugging Face |
| Otros modelos especializados en generacion de tests de 4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa publicada se limita a la base sin afinar Qwen3.5-4B; no se han divulgado comparaciones con otros modelos especializados en testing.

## Limitaciones y advertencias

- El modelo esta especializado en generacion de tests; su rendimiento en tareas generales de lenguaje o programacion no se ha evaluado y probablemente sea inferior al de un modelo generalista del mismo tamano.
- Los benchmarks se midieron en BF16 sobre el modelo fusionado; las cuantizaciones GGUF solo se probaron con *smoke tests*, por lo que el rendimiento real de las versiones Q4_K_M, Q5_K_M y Q8_0 puede degradarse respecto a las cifras publicadas.
- El *clean pass rate* es del 38,00%, lo que implica que una mayoria de los tests generados no pasa en limpio; es necesario validar y filtrar los tests antes de integrarlos en produccion.
- Soporte unicamente en ingles; el uso en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion en la generacion de codigo de test: el modelo puede producir aserciones incorrectas o tests que pasan por casualidad sin cubrir el comportamiento real.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de los tests generados; la responsabilidad de validacion recae en el usuario.
- El modelo se creo y actualizo en diciembre de 2026 segun los metadatos del Hub, con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismTest-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismTest-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Modelo de comparacion (base sin afinar): https://huggingface.co/Qwen/Qwen3.5-4B

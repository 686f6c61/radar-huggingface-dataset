# flintglass/Gemma-4-26B-A4B-PrismTest-GGUF

## Resumen

Gemma-4-26B-A4B-PrismTest-GGUF es la distribucion en formato GGUF del modelo flintglass/Gemma-4-26B-A4B-PrismTest, un ajuste fino de la familia Gemma 4 orientado especificamente a la generacion de tests unitarios de casos limite (edge cases) y a la deteccion de mutantes en codigo. Lo desarrolla Flintglass Labs sobre la base google/gemma-4-26b-a4b-it, y su proposito es alimentar agentes de codigo locales (Cline, Continue, LM Studio, Ollama) que necesitan producir suites de test compactas y de alta capacidad de deteccion de fallos sin depender de APIs en la nube.

El modelo conserva la denominacion A4B, que indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parametros activos sobre un total de 25.233.142.046 parametros. Esta distribucion GGUF incluye dos cuantizaciones, Q4_K_M y Q5_K_M, pensadas para inferencia en llama.cpp y Ollama. Segun la model card, el ajuste incrementa la tasa de mutantes detectados en el corpus PrismTest-Hard del 26,90% al 65,05% respecto a la base sin ajustar, manteniendo una tasa de aprobacion de tests limpios del 74,00%.

Su relevancia actual radica en el nicho: no es un modelo generalista, sino una herramienta especializada en testing automatizado y mutation testing, con licencia Apache-2.0 y pesos abiertos que permiten ejecucion local. La informacion disponible sobre arquitectura interna, datos de entrenamiento y contexto es limitada; los datos que no aparecen en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de google/gemma-4-26b-a4b-it; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | aproximadamente 4.000 millones (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB) y Q5_K_M (17,82 GB) en GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos originales en safetensors en el modelo base, no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un transformer con mezcla de expertos de 25.233 millones de parametros totales y unos 4.000 millones activos por token. Sobre esa base, Flintglass Labs aplico un ajuste fino (la model card menciona un modelo LoRA fusionado en BF16 para la evaluacion) orientado a la generacion de tests unitarios de casos limite y a la deteccion de mutantes. El dataset de ajuste es flintglass/PrismTest-Hard-Corpus.

La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus, ni si se emplearon tecnicas de RLHF o DPO. La innovacion declarada es de comportamiento, no arquitectonica: el ajuste reduce la longitud media de los tests generados de 49,9 a 21,2 lineas y el consumo medio de tokens de 710,6 a 230,1 (una reduccion del 67,6%), manteniendo una tasa de aprobacion de tests limpios del 74,00%. Las cuantizaciones GGUF fueron verificadas con llama-cli (smoke test), mientras que las metricas se midieron sobre el modelo BF16 fusionado.

## Capacidades

- Generacion de tests unitarios de casos limite (edge cases) para modulos de codigo, con suites compactas (media de 21,2 lineas).
- Mutation testing: generacion de tests capaces de detectar mutantes ocultos, con una tasa de deteccion del 65,05% en PrismTest-Hard.
- Integracion como agente de codigo en herramientas locales: llama.cpp, Ollama, Cline, Continue y LM Studio.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponible en la informacion.
- Modo de razonamiento extendido o thinking mode: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de tests de regresion en pipelines de CI/CD: el modelo produce suites de test compactas que se pueden insertar automaticamente en el repositorio y ejecutar en cada pull request, reduciendo el coste de revision manual gracias a su baja longitud media de test.
- Mutation testing automatizado: integrado en herramientas como Stryker o mutmut, el modelo genera tests dirigidos a matar mutantes concretos, con una tasa de deteccion medida del 65,05% sobre el corpus PrismTest-Hard.
- Agente de codigo local en el IDE: mediante Cline o Continue sobre Ollama, el modelo sugiere tests para el fichero abierto sin enviar codigo a servicios externos, lo que encaja en entornos con requisitos de confidencialidad.
- Cobertura de casos limite en modulos criticos: el ajuste especifico en edge cases lo hace adecuado para reforzar la cobertura de funciones con validaciones de entrada, limites numericos o estados de error.
- Testing en entornos aislados o air-gapped: al distribuirse en GGUF y ejecutarse en llama.cpp, puede desplegarse en maquinas sin acceso a internet ni a APIs de terceros.
- Reduccion de coste en generacion de tests a gran escala: al consumir una media de 230,1 tokens por test frente a 710,6 de la base, abarata el procesamiento por lote sobre repositorios grandes.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre PrismTest-Hard (n = 500 modulos, 2.000 mutantes ocultos, evaluacion en BF16):

| Modelo | Clean Mutation Kill Rate | All-4 Kill@1 | Clean Pass Rate | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismTest (BF16) | 65,05% (+38,15 pts) | 49,20% | 74,00% | 21,2 | 230,1 (-67,6%) |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 26,90% | 24,20% | 53,80% | 49,9 | 710,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden al modelo BF16 fusionado; las cuantizaciones GGUF solo se verificaron con pruebas de humo en llama-cli, sin medicion de rendimiento publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,64 GB para Q4_K_M y 17,82 GB para Q5_K_M, mas overhead de contexto y cache KV.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegue comodo con contexto largo; RTX 4090 (24 GB) suficiente para Q4_K_M y Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en tarjetas de 16-24 GB para Q4_K_M; en GPUs de 12 GB requeriria cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, Cline y Continue como clientes; vLLM y TGI no estan confirmados para este formato GGUF en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en testing | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismTest | 25,2B totales / ~4B activos | no disponible | 65,05% mutation kill, 74,00% pass rate (PrismTest-Hard) | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it | 25,2B totales / ~4B activos | no disponible | 26,90% mutation kill, 53,80% pass rate (PrismTest-Hard) | licencia Gemma (no confirmada en la informacion) | pesos abiertos en HF |
| Modelos generalistas de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente a su base sin ajustar. No se dispone de resultados de otros modelos especializados en generacion de tests con los que contrastar en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a generacion de tests y mutation testing; su rendimiento en tareas generales de codigo o conversacion puede degradarse respecto a la base.
- Solo ingles declarado: no hay soporte multilingue confirmado, lo que limita su uso en codebases con documentacion o comentarios en castellano.
- Riesgo de alucinacion: como todo modelo generativo, puede producir tests que compilan pero no verifican el comportamiento correcto; la tasa de aprobacion de tests limpios es del 74,00%, es decir, un 26% de tests generados no pasan en limpio.
- Metricas limitadas: los benchmarks se midieron en BF16 sobre un unico corpus (PrismTest-Hard); no hay evaluacion publicada de las cuantizaciones GGUF, que pueden degradar ligeramente el rendimiento.
- Contexto no documentado: se desconoce la longitud de contexto soportada, lo que impide planificar su uso en modulos grandes.
- Procedencia y madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor (flintglass) no es un laboratorio ampliamente contrastado; conviene validar el modelo en el dominio propio antes de produccion.
- Licencia: Apache-2.0 permite uso comercial, pero al derivar de Gemma conviene verificar las condiciones de la licencia de la base original.
- Fecha de publicacion futura en los metadatos (diciembre de 2026): tratar con cautela la trazabilidad y el soporte del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTest-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTest
- Dataset de evaluacion: flintglass/PrismTest-Hard-Corpus (referenciado en la model card)
- Modelo original de Google: google/gemma-4-26b-a4b-it (referenciado en la model card)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

# flintglass/Inkling-2-Mini-PrismTest-GGUF

## Resumen

Inkling-2-Mini-PrismTest-GGUF es la distribucion en formato GGUF del modelo flintglass/Inkling-2-Mini-PrismTest, un ajuste fino (LoRA fusionado) de thinkingmachines/Inkling-2-Mini orientado a la generacion de tests unitarios de casos limite y mutation testing. Lo publica Flintglass Labs bajo licencia Apache-2.0 y esta pensado para su uso local en llama.cpp, Ollama, Cline, Continue y LM Studio como agente de codigo especializado en testing.

El modelo cuenta con 26.070.385.152 parametros (unos 26.000 millones) segun los metadatos del Hub, y se ha entrenado sobre el corpus flintglass/PrismTest-Hard-Corpus. Su propuesta de valor es concreta: frente al modelo base sin ajustar, que obtiene un 0,00% de tasa de eliminacion de mutantes limpios, el ajuste alcanza un 68,05% y reduce el numero medio de tokens generados en un 67,1%, lo que lo hace relevante para pipelines de testing automatizado donde el coste por test generado importa.

La ficha se centra en la version cuantizada en GGUF, que incluye tres ficheros: Q4_K_M (16,28 GB), Q6_K (21,88 GB) y un proyector multimodal mmproj en BF16 (0,60 GB), lo que indica soporte de vision aunque no se detalla en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; arquitectura exacta no especificada) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (16,28 GB), Q6_K (21,88 GB) y proyector mmproj BF16 (0,60 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini en la informacion proporcionada. El modelo PrismTest es un ajuste fino mediante LoRA sobre dicho base, fusionado posteriormente en BF16, tal y como indica la nota de evaluacion de la model card ("measured on the merged BF16 / LoRA model"). El entrenamiento se realizo sobre el dataset flintglass/PrismTest-Hard-Corpus, orientado a generacion de tests unitarios para casos limite y mutantes ocultos.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica especifica (decodificacion especulativa, atencion lineal, etc.). El unico dato diferencial destacable es el objetivo de entrenamiento: producir tests unitarios mas cortos y con mayor tasa de deteccion de mutantes que el modelo base.

## Capacidades

- Generacion de codigo, con especializacion en tests unitarios para casos limite y mutation testing.
- Generacion de tests compactos: 22,0 lineas de media y 253,0 tokens de media frente a 21,9 lineas y 768,0 tokens del modelo base, una reduccion del 67,1% en tokens.
- Integracion como agente de codigo en herramientas como Cline, Continue y LM Studio.
- Soporte de conversacion multi-turno (tag "conversational" en los metadatos del Hub).
- Capacidad multimodal aparente: el repo incluye un proyector mmproj en BF16, aunque la model card no detalla las capacidades de vision.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language del modelo.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de tests unitarios en CI/CD: el modelo puede invocarse desde un paso de pipeline para producir tests de casos limite sobre modulos nuevos, con una tasa de deteccion de mutantes del 68,05% y un coste de 253 tokens por test, lo que reduce el gasto en inferencia frente al modelo base.
- Mutation testing asistido: dado un conjunto de mutantes ocultos, el modelo genera tests dirigidos a matarlos (54,40% de Kill@1 en el benchmark All-4), util para validar la calidad de una suite existente.
- Agente de codigo local en el IDE: integrado en Cline o Continue mediante llama.cpp, el modelo puede generar tests mientras el desarrollador trabaja, sin enviar codigo a servicios externos.
- Refuerzo de cobertura en modulos legacy: el modelo puede analizar funciones sin tests y proponer casos limite concretos, aprovechando su especializacion en edge cases.
- Revision de PRs con foco en testing: un bot puede invocar el modelo para sugerir tests que cubran las lineas modificadas en una pull request.
- Evaluacion comparativa de suites de tests: usar el modelo como generador de referencia para medir la calidad de tests escritos por humanos o por otros modelos, gracias a las metricas publicadas de kill rate y pass rate.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con Ollama o llama.cpp, es apto para equipos que no pueden enviar codigo propietario a APIs externas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark PrismTest-Hard (n = 500 modulos, 2.000 mutantes ocultos, evaluacion en BF16):

| Modelo | Clean Mutation Kill Rate | All-4 Kill@1 | Clean Pass Rate | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Inkling-2-Mini-PrismTest (BF16) | 68,05% | 54,40% | 75,40% | 22,0 | 253,0 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00% | 0,00% | 1,00% | 21,9 | 768,0 |

Nota de la model card: las metricas se midieron sobre el modelo BF16/LoRA fusionado; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), por lo que el rendimiento de las versiones Q4_K_M y Q6_K no esta cuantificado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,3 GB para Q4_K_M y 21,9 GB para Q6_K, mas el proyector mmproj de 0,60 GB si se usa la capacidad multimodal.
- GPU recomendadas: para Q4_K_M, GPUs con 24 GB de VRAM (RTX 4090, RTX 3090, A10G); para Q6_K, se recomienda A100 40GB, H100 o RTX 6000 Ada. En GPUs de 16 GB no cabe la version Q4_K_M completa.
- Cabe en consumer GPU: si, en RTX 4090 o RTX 3090 con la cuantizacion Q4_K_M; no en GPUs de 12 GB o menos sin offload a CPU.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio, Cline, Continue. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que las cuantizaciones GGUF se probaron con llama-cli sin mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismTest-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismTest (GGUF) | ~26,07B | no disponible | 68,05% kill rate, 54,40% Kill@1, 75,40% pass rate | Apache-2.0 | Hugging Face (GGUF) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 0,00% kill rate, 0,00% Kill@1, 1,00% pass rate | no disponible | Hugging Face |
| Otros modelos de generacion de tests | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base sin ajustar, sobre el que PrismTest mejora en 68,05 puntos porcentuales la tasa de eliminacion de mutantes y reduce el consumo de tokens en un 67,1%. No se han encontrado en la informacion proporcionada comparativas con otros modelos especializados en generacion de tests.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de codigo, puede producir tests sintacticamente validos pero semanticamente incorrectos, por lo que conviene ejecutarlos en un entorno aislado.
- Limitacion de idioma: el modelo solo declara soporte de ingles, por lo que su uso con codigo o comentarios en castellano puede degradar la calidad.
- Longitud de contexto: no disponible, lo que impide garantizar el manejo de modulos muy extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base thinkingmachines/Inkling-2-Mini tiene una licencia no especificada en la informacion disponible, lo que conviene verificar antes de un uso comercial.
- Caveat de produccion: las metricas de benchmark corresponden al modelo BF16 fusionado, no a las cuantizaciones GGUF publicadas, que solo se han sometido a smoke test con llama-cli. El rendimiento real de Q4_K_M y Q6_K en tareas de testing no esta verificado.
- El modelo esta especializado en generacion de tests; su uso como asistente general de codigo no esta documentado y probablemente sea inferior al de modelos generalistas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismTest-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Inkling-2-Mini-PrismTest
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.

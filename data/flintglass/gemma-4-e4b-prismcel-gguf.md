# flintglass/Gemma-4-E4B-PrismCEL-GGUF

## Resumen

`flintglass/Gemma-4-E4B-PrismCEL-GGUF` es una cuantizacion GGUF independiente en formato `Q4_K_M` del modelo afinado `flintglass/Gemma-4-E4B-PrismCEL`, que a su vez parte de `google/gemma-4-e4b-it`. El objetivo del ajuste es la generacion de expresiones CEL (Common Expression Language) para politicas de admision en Kubernetes y contextos de seguridad, un dominio muy especifico donde los modelos generalistas fallan con frecuencia. El autor declara una tasa All-12 Pass@1 del 87,20 % en un conjunto de evaluacion sintetico y reservado (`hard_test`, n = 500), frente al 33,40 % del modelo base.

La relevancia practica esta en el empaquetado: al tratarse de un GGUF `Q4_K_M` autonomo de 4,94 GB, puede ejecutarse en local con `llama.cpp` u Ollama sin necesidad de infraestructura GPU de datacenter. El modelo tiene 7.463.013.674 parametros segun los metadatos del Hub, licencia Apache-2.0 y soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de `google/gemma-4-e4b-it`; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-E4B-PrismCEL-Q4_K_M.gguf`, 4,94 GB) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base `google/gemma-4-e4b-it` ni sobre el proceso de ajuste fino (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico documentado es que el modelo deriva de `google/gemma-4-e4b-it` y que se ha afinado sobre el dataset `flintglass/PrismCEL-Hard-Corpus`, orientado a generacion de CEL para dominios sinteticos de seguridad y politicas.

El checkpoint publicado es una cuantizacion `Q4_K_M` de un modelo fusionado (`merged`) en BF16. Las metricas reportadas por el autor se midieron sobre ese checkpoint BF16 fusionado antes de cuantizar, no sobre el GGUF. El autor advierte explicitamente de que el conjunto de evaluacion es sintetico y que los dominios de seguridad/politica del `hard_test` son estrictamente disjuntos respecto al entrenamiento.

## Capacidades

- Generacion de texto en ingles con pipeline `text-generation` y uso conversacional.
- Generacion de expresiones CEL (Common Expression Language) para politicas de admision de Kubernetes.
- Razonamiento sobre reglas de seguridad y politicas declarativas en el dominio CEL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de politicas de admision de Kubernetes en CEL: el modelo produce expresiones CEL validas y con manejo de nulos a partir de una descripcion en lenguaje natural, tarea para la que fue afinado y donde el autor reporta un 99,60 % de CEL valido en `hard_test`.
- Validacion previa en pipelines de CI/CD: integrado via `llama.cpp` u Ollama, puede generar o revisar expresiones CEL de admission webhooks antes de desplegar manifiestos, reduciendo errores de sintaxis y de semantica.
- Asistencia a equipos de plataforma: como copiloto local para redactar reglas de validacion de recursos (labels, annotations, limites, nombres) sin enviar datos a servicios externos.
- Entornos air-gapped: al ser un GGUF de 4,94 GB ejecutable en local, encaja en clusters o estaciones sin acceso a Internet donde no se permite usar APIs de terceros.
- Formacion y documentacion interna: generacion de ejemplos de politicas CEL comentadas para guias de seguridad del equipo.
- Filtrado y auditoria de politicas existentes: pedir al modelo que reescriba una regla CEL dada en una version mas estricta o null-safe, aprovechando su especializacion en el dominio.
- Prototipado rapido con Ollama: despliegue en una sola maquina para experimentar con reglas de admision antes de llevarlas a produccion.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre `flintglass/PrismCEL-Hard-Corpus` `hard_test` (n = 500), medidas sobre el checkpoint BF16 fusionado antes de la cuantizacion:

| Modelo | All-12 Pass@1 | CEL valido | Visible 6/6 | Hidden 6/6 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismCEL` (BF16 fusionado) | 87,20 % | 99,60 % | 93,60 % | 87,80 % | 159,6 |
| `google/gemma-4-e4b-it` (base) | 33,40 % | 86,40 % | 36,40 % | 34,80 % | 196,1 |
| `Qwen3.8-27B` | 90,00 % | 97,60 % | 93,60 % | 90,00 % | 161,3 |
| `Gemma-4-31B-IT` | 88,80 % | 95,80 % | 91,60 % | 89,00 % | 198,3 |
| `DeepSeek-V3.2` | 88,80 % | 99,20 % | 92,60 % | 88,80 % | 173,0 |
| `GPT-OSS-120B` | 75,60 % | 82,80 % | 79,40 % | 75,60 % | 373,4 |
| `Qwen3.6-35B-A3B` | 71,80 % | 95,00 % | 78,00 % | 72,40 % | 161,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a un banco de pruebas sintetico y propio del autor, no a evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF `Q4_K_M` ocupa 4,94 GB; con overhead de contexto y KV cache, el consumo realista ronda los 6-8 GB de VRAM en funcion de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) para ejecucion comoda; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; tambien puede ejecutarse en CPU con `llama.cpp` a costa de mayor latencia.
- Opciones de despliegue: `llama.cpp` (via `llama-cli -hf flintglass/Gemma-4-E4B-PrismCEL-GGUF:Q4_K_M`), Ollama, y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismCEL-GGUF` | 7,46 B | No disponible | 87,20 % (BF16 fusionado) | Apache-2.0 | GGUF en Hugging Face |
| `google/gemma-4-e4b-it` (base) | No disponible | No disponible | 33,40 % | No disponible en la informacion | Hugging Face |
| `google/gemma-4-31b-it` | No disponible | No disponible | 88,80 % | No disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | No disponible | No disponible | 90,00 % | No disponible en la informacion | No disponible |

La comparativa se limita al banco de pruebas sintetico del autor; no hay datos de benchmarks generales que permitan comparar estos modelos en tareas fuera del dominio CEL.

## Limitaciones y advertencias

- El ajuste fino esta especializado en CEL y politicas de Kubernetes; el rendimiento fuera de ese dominio no esta documentado y puede degradarse respecto al modelo base.
- Las metricas proceden de un conjunto sintetico propio del autor (`PrismCEL-Hard-Corpus`), con dominios disjuntos pero generados artificialmente; no equivalen a una evaluacion independiente en produccion.
- Las cifras se midieron sobre el checkpoint BF16 fusionado, no sobre el GGUF `Q4_K_M`; la cuantizacion puede introducir una perdida de precision no cuantificada en la model card.
- Idioma soportado unicamente ingles; no hay garantia de comportamiento en castellano u otros idiomas.
- Longitud de contexto no documentada; no se puede asumir una ventana concreta para politicas CEL extensas.
- Riesgo de alucinacion en expresiones CEL: aunque el autor reporta un 99,60 % de CEL valido, un 0,40 % de salidas invalidas y un 12,80 % de fallos en All-12 implican que toda politica generada debe validarse antes de aplicarse en un cluster.
- Licencia Apache-2.0 declarada en los metadatos, pero el modelo base es de Google; conviene verificar los terminos de uso de `google/gemma-4-e4b-it` antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCEL-GGUF
- Modelo fuente (BF16 fusionado): https://huggingface.co/flintglass/Gemma-4-E4B-PrismCEL
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de ajuste/evaluacion: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus

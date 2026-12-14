# flintglass/Inkling-2-Mini-PrismJQ-GGUF

## Resumen

Inkling-2-Mini-PrismJQ-GGUF es la distribucion en formato GGUF del modelo flintglass/Inkling-2-Mini-PrismJQ, un ajuste fino (LoRA fusionado) del modelo base thinkingmachines/Inkling-2-Mini orientado especificamente a la transformacion de JSON mediante la herramienta de linea de comandos jq. Lo desarrolla Flintglass Labs y esta pensado para ejecutarse localmente con llama.cpp, Ollama y agentes de terminal, cubriendo el nicho de automatizacion DevOps y pipelines de CLI donde se necesita generar filtros jq correctos a partir de instrucciones en lenguaje natural.

El modelo parte de un transformer denso de aproximadamente 26.070 millones de parametros (segun los metadatos del Hub), ajustado sobre el corpus propietario flintglass/PrismJQ-Hard-Corpus. Su propuesta de valor es muy concreta: convertir peticiones en ingles sobre manipulacion de JSON en expresiones jq ejecutables, reduciendo drasticamente el consumo de tokens frente al modelo base sin ajustar.

La relevancia actual radica en que el autor publica cifras de evaluacion muy llamativas en su benchmark PrismJQ-Hard (500 tareas, 1.500 ejecuciones JSON), donde el modelo ajustado pasa del 0% al 62% en Pass@1 estricto y reduce los tokens medios generados un 75,7% respecto al base. La distribucion GGUF facilita su despliegue en entornos sin GPU dedicada o con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la del base thinkingmachines/Inkling-2-Mini; detalles no disponibles) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q6_K (GGUF); pesos BF16 en el modelo original |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini mas alla de que es un modelo de generacion de texto de unos 26.000 millones de parametros. El ajuste PrismJQ se realizo mediante LoRA sobre ese base y posteriormente se fusiono en pesos BF16, segun indica la model card. El entrenamiento se apoyo en el dataset flintglass/PrismJQ-Hard-Corpus, un corpus orientado a tareas dificiles de transformacion JSON con jq.

La innovacion principal no es arquitectonica sino de especializacion: el ajuste busca que el modelo emita directamente expresiones jq validas y concisas, en lugar de razonar extensamente. Los datos de evaluacion del autor muestran una reduccion del 75,7% en tokens generados (de 383,7 a 93,1 de media) manteniendo una tasa de jq valido del 92,2%. No se especifican en la informacion el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de expresiones jq a partir de instrucciones en lenguaje natural sobre transformacion de JSON.
- Generacion de texto general y conversacion (pipeline text-generation, tag conversational).
- Integracion en flujos de CLI y agentes de terminal para automatizacion DevOps.
- Salida concisa orientada a reducir el consumo de tokens (media de 93,1 tokens por tarea en el benchmark del autor).
- Soporte multimodal potencial: el repositorio incluye un proyector mmproj-Inkling-2-Mini-BF16.gguf, lo que sugiere capacidad de vision heredada del base (no confirmado en la model card).
- Ejecucion local via llama.cpp y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Transformacion de JSON en pipelines DevOps: el modelo genera filtros jq para reformatear salidas de APIs, logs o manifiestos de Kubernetes directamente en scripts de shell, evitando escribir expresiones jq a mano.
- Agentes de terminal: integrado en asistentes de CLI que traducen peticiones como "extrae los campos id y status de este array" en comandos jq ejecutables, con salidas breves que reducen coste y latencia.
- Procesamiento de respuestas de API en produccion: en un servicio que normaliza payloads JSON de terceros, el modelo puede generar dinamicamente la expresion jq adecuada segun el esquema de entrada.
- Automatizacion de tareas de CI/CD: generacion de filtros jq para validar o mutar ficheros de configuracion JSON (package.json, configuraciones de despliegue) dentro de jobs de integracion continua.
- Herramientas de analisis de logs: convertir instrucciones sobre campos y condiciones en filtros jq para extraer subconjuntos de logs estructurados en formato JSON Lines.
- Asistencia a desarrolladores en el aprendizaje de jq: el modelo actua como generador de ejemplos de filtros para consultas concretas, util en documentacion interactiva o entornos de formacion.
- Enriquecimiento de editores y plugins: generacion bajo demanda de expresiones jq dentro de extensiones de IDE o editores de terminal, aprovechando el bajo numero de tokens generados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (benchmark PrismJQ-Hard, n = 500 tareas, 1.500 ejecuciones JSON, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de jq valido | Tokens medios |
|---|---:|---:|---:|---:|
| Inkling-2-Mini-PrismJQ (BF16) | 62,00% | 69,00% | 92,20% | 93,1 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00% | 0,00% | 0,00% | 383,7 |

Nota: las metricas se midieron sobre el modelo BF16 con LoRA fusionado; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), por lo que su rendimiento puede diferir del reportado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,3 GB para Q4_K_M y 21,9 GB para Q6_K, mas el proyector mmproj (0,6 GB) si se usa la parte multimodal.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q6_K con contexto amplio; RTX 4090 (24 GB) puede alojar Q4_K_M y Q6_K en el limite.
- GPU de consumo: Q4_K_M cabe en tarjetas de 24 GB (RTX 3090, RTX 4090); en tarjetas de 16 GB requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion; el autor solo reporta el consumo de tokens (93,1 de media), que reduce el tiempo de generacion frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismJQ-GGUF | ~26,07 mil M | no disponible | jq/JSON especializado | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | ~26 mil M (estimado) | no disponible | generacion de texto general | no disponible | Hugging Face |
| Modelos generalistas de ~27B para codigo | variable | variable | codigo general | variable | Hugging Face |

No se dispone de datos de benchmarks publicos de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa con otros modelos de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a jq y JSON; su rendimiento en tareas generales de texto o codigo puede degradarse respecto al base.
- Solo ingles: la model card declara unicamente el idioma en, por lo que no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinacion en expresiones jq: aunque la tasa de jq valido reportada es del 92,2%, existe un 7,8% de salidas invalidas que requieren validacion antes de ejecutarse en produccion.
- Benchmark autodeclarado: las cifras provienen del autor sobre su propio corpus PrismJQ-Hard, sin validacion externa independiente.
- Cuantizaciones solo con smoke test: las versiones GGUF no han sido evaluadas con el benchmark completo, por lo que el rendimiento en Q4_K_M y Q6_K es incierto.
- Contexto desconocido: no se especifica la ventana de contexto, lo que limita la planificacion de cargas con JSON de gran tamano.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide su comportamiento en produccion.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismJQ-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Inkling-2-Mini-PrismJQ
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini

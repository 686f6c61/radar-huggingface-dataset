# flintglass/Gemma-4-26B-A4B-PrismCEL-GGUF

## Resumen

Gemma-4-26B-A4B-PrismCEL-GGUF es una cuantización GGUF `Q4_K_M` standalone del modelo ajustado `flintglass/Gemma-4-26B-A4B-PrismCEL`, derivado a su vez de `google/gemma-4-26b-a4b-it`. Lo publica el usuario flintglass y está especializado en la generación de políticas de admisión de Kubernetes escritas en Common Expression Language (CEL), con énfasis en casos de seguridad y validación null-safe.

El modelo parte de una arquitectura MoE de 25.233.142.046 parámetros totales (el sufijo A4B indica aproximadamente 4.000 millones de parámetros activos por token), empaquetada en un único fichero GGUF de 15,64 GB listo para ejecutarse con `llama.cpp` u Ollama sin necesidad de fusionar pesos. Según la model card, el ajuste aporta +4,00 puntos sobre el modelo base en el conjunto `hard_test` de 500 ejemplos, con un 88,60 % de Pass@1 en las 12 pruebas y un 99,40 % de CEL válido.

Su relevancia es acotada pero concreta: es un modelo pequeño en VRAM para su tamaño nominal, orientado a un dominio muy específico (políticas CEL en Kubernetes) y distribuido con licencia Apache 2.0, lo que facilita su integración en pipelines de validación de clústeres y sistemas de admisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos, según nomenclatura A4B del modelo base) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4.000 millones (inferido del sufijo A4B; no detallado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |
| Modelo base | google/gemma-4-26b-a4b-it |
| Dataset de ajuste | flintglass/PrismCEL-Hard-Corpus |
| Tamaño del repositorio | 16,8 GB |
| Fichero principal | Gemma-4-26B-A4B-PrismCEL-Q4_K_M.gguf (15,64 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de heredarla del modelo base `google/gemma-4-26b-a4b-it`, que es un transformer con mezcla de expertos (MoE) de 25.233.142.046 parámetros totales y aproximadamente 4.000 millones activos por token. El ajuste se realizó sobre el corpus `flintglass/PrismCEL-Hard-Corpus`, un dataset sintético con dominios de seguridad y políticas estrictamente disjuntos respecto al conjunto de test, según la nota de divulgación de la model card.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. La publicación se limita a la cuantización `Q4_K_M` del checkpoint fusionado en BF16; las métricas reportadas se midieron sobre ese checkpoint fusionado antes de cuantizar, no sobre el GGUF.

## Capacidades

- Generación de texto en inglés orientada a un dominio concreto: políticas de admisión de Kubernetes en Common Expression Language (CEL).
- Generación de expresiones CEL null-safe, con una tasa de CEL válido del 99,40 % según la model card.
- Razonamiento de varios pasos implícito en la generación de políticas: la evaluación cubre 6 pruebas visibles y 6 ocultas (All-12), lo que sugiere capacidad de generalizar a restricciones no mostradas en el enunciado.
- Soporte de conversación multi-turno (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints y con el ecosistema `llama.cpp` / Ollama.
- Capacidad multilingüe: limitada al inglés según el campo `language: en`.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Validación de políticas de admisión en Kubernetes: el modelo genera expresiones CEL para `ValidatingAdmissionPolicy` y `ValidatingAdmissionWebhook`, un dominio en el que supera al modelo base en Pass@1 (88,60 % frente a 84,60 %) y reduce el consumo medio de tokens (158,0 frente a 195,5).
- Revisión de seguridad en pipelines de CI/CD: integrado vía Ollama o `llama.cpp` en un job que genere y valide reglas CEL antes de aplicar manifiestos, aprovechando la tasa de CEL válido del 99,40 %.
- Asistente para desarrolladores de plataforma: dado un requisito en lenguaje natural ("rechazar pods sin límites de recursos"), el modelo produce la expresión CEL correspondiente y explicaciones asociadas.
- Generación de tests de admisión: a partir de una política CEL existente, el modelo puede proponer casos de prueba sintéticos que cubran restricciones visibles y ocultas, alineado con la evaluación All-12 de la model card.
- Despliegue en entornos con recursos limitados: al ser un GGUF `Q4_K_M` de 15,64 GB y un MoE con ~4B activos, puede ejecutarse en una única GPU de consumo de gama alta o incluso en CPU con `llama.cpp`, lo que lo hace viable para clústeres on-premise sin aceleradores dedicados.
- Auditoría de políticas existentes: el modelo puede recibir una expresión CEL y señalar riesgos de null-safety o de permisividad, un caso de uso coherente con el énfasis en seguridad del ajuste.
- Chat de soporte técnico especializado: gracias al tag `conversational`, puede gestionar conversaciones multi-turno sobre reglas de admisión y errores de compilación de CEL.

## Benchmarks y rendimiento

Métricas del conjunto `hard_test` (n = 500) medidas sobre el checkpoint fusionado en BF16 antes de la cuantización, según la model card:

| Modelo | All-12 Pass@1 | CEL válido | Visible 6/6 | Hidden 6/6 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismCEL (BF16 fusionado) | 88,60 % | 99,40 % | 96,20 % | 88,60 % | 158,0 |
| google/gemma-4-26b-a4b-it (base) | 84,60 % | 92,00 % | 88,40 % | 85,00 % | 195,5 |
| Qwen3.8-27B | 90,00 % | 97,60 % | 93,60 % | 90,00 % | 161,3 |
| Gemma-4-31B-IT | 88,80 % | 95,80 % | 91,60 % | 89,00 % | 198,3 |
| DeepSeek-V3.2 | 88,80 % | 99,20 % | 92,60 % | 88,80 % | 173,0 |
| GPT-OSS-120B | 75,60 % | 82,80 % | 79,40 % | 75,60 % | 373,4 |
| Qwen3.6-35B-A3B | 71,80 % | 95,00 % | 78,00 % | 72,40 % | 161,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores corresponden exclusivamente al dominio CEL de Kubernetes y a un corpus sintético.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `Q4_K_M` ocupa 15,64 GB, por lo que se necesita al menos ~16-18 GB de VRAM para cargarlo completo en GPU, más overhead de contexto KV.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para ejecución íntegra en GPU; en GPUs de 16 GB (RTX 4080, A4000) puede requerir descarga parcial de capas a CPU.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con 24 GB; en GPUs de 16 GB funciona con offload parcial.
- Opciones de despliegue: `llama.cpp` (comando `llama-cli -hf flintglass/Gemma-4-26B-A4B-PrismCEL-GGUF:Q4_K_M`), Ollama, y servidores compatibles con la API de endpoints del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un MoE con ~4B parámetros activos, el throughput esperado es sustancialmente mayor que el de un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-12 Pass@1 (CEL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCEL-GGUF | 25,2B totales / ~4B activos | No disponible | 88,60 % (BF16 previo a cuantizar) | Apache 2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it | 25,2B totales / ~4B activos | No disponible | 84,60 % | Gemma (según modelo base) | Pesos originales en HF |
| Qwen3.8-27B | 27B (denso, según nombre) | No disponible | 90,00 % | No disponible en la información | No disponible en la información |
| Gemma-4-31B-IT | 31B | No disponible | 88,80 % | No disponible en la información | No disponible en la información |
| DeepSeek-V3.2 | No disponible | No disponible | 88,80 % | No disponible en la información | No disponible en la información |

La comparativa se limita al dominio CEL evaluado en la model card; no hay datos de rendimiento general que permitan comparar estos modelos fuera de ese ámbito.

## Limitaciones y advertencias

- El ajuste está especializado en políticas CEL de Kubernetes; fuera de ese dominio el comportamiento puede degradarse respecto al modelo base y no hay evaluaciones que lo respalden.
- Las métricas publicadas se midieron sobre el checkpoint BF16 fusionado, no sobre el GGUF `Q4_K_M`; la cuantización puede introducir una pérdida de precisión no cuantificada en la model card.
- El corpus de evaluación es sintético (`flintglass/PrismCEL-Hard-Corpus`), con dominios declarados como estrictamente disjuntos, pero no validado contra políticas CEL reales de producción.
- Idioma limitado al inglés; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación en expresiones CEL: aunque la tasa de CEL válido es del 99,40 %, la validez sintáctica no garantiza la corrección semántica de la política.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-26b-a4b-it`, ya que la model card no detalla cómo se combinan ambas licencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No se documentan sesgos conocidos, longitud de contexto soportada ni requisitos de plantilla de chat más allá del tag `conversational`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCEL-GGUF
- Modelo ajustado en BF16: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCEL
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus

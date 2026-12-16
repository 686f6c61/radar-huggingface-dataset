# flintglass/PrismOpenAPI-4B

## Resumen

PrismOpenAPI-4B es un adaptador LoRA PEFT de ajuste supervisado (SFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su propósito concreto es la síntesis de especificaciones REST API en OpenAPI 3.1.0, una tarea de generación estructurada en la que el modelo produce documentos de especificación conformes al esquema y validables mecánicamente.

El modelo se ha entrenado exclusivamente sobre el corpus sintético flintglass/PrismOpenAPI-Hard-Corpus, compuesto por especificaciones OpenAPI 3.1.0 verificadas por ejecución en 14 dominios de API de entrenamiento. La relevancia del proyecto radica en que un modelo de 4B parámetros, tras el ajuste LoRA, alcanza un 92,60% de All-Pass@1 en el conjunto de evaluación PrismOpenAPI-Hard, superando en 57,6 puntos al modelo base sin ajustar y quedando al nivel de modelos frontera de 27B a 120B evaluados zero-shot.

El repositorio distribuye únicamente el adaptador LoRA (adapter_model.safetensors, 0,4 GB), no los pesos fusionados. Para inferencia local autónoma se remite a la versión GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B) con adaptador PEFT LoRA |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B); el adaptador LoRA se distribuye como pesos adicionales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en el repositorio del adaptador; existe version GGUF en flintglass/PrismOpenAPI-4B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen/Qwen3.5-4B y se ajusta mediante un adaptador LoRA PEFT entrenado con supervisión (SFT) sobre el corpus sintético flintglass/PrismOpenAPI-Hard-Corpus. El corpus cubre 14 dominios de API REST y fue generado con un pipeline oráculo dual (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) que valida cada especificación con openapi-spec-validator y Draft202012Validator, de modo que todas las muestras de entrenamiento están verificadas por ejecución.

El checkpoint seleccionado corresponde a la época 2, elegido estrictamente sobre validation.jsonl (300 tareas) con un All-Pass@1 de validación del 92,67%. La evaluación se realizó con temperature=0.0 y max_tokens=1536, aplicando OpenAPIV31SpecValidator, comprobaciones estrictas de higiene OpenAPI 3.1 (cero uso de nullable: true heredado), verificación de contrato estructural y Draft202012Validator sobre 4 payloads de petición/respuesta visibles y 4 ocultos por endpoint.

## Capacidades

- Generación de especificaciones OpenAPI 3.1.0 completas y válidas para APIs REST.
- Generación de esquemas JSON (JSON Schema, Draft 2020-12) para payloads de petición y respuesta.
- Cumplimiento estricto de higiene OpenAPI 3.1: ausencia de construcciones heredadas como nullable: true.
- Salida compacta: media de 434,5 tokens por especificación frente a 1125,9 del modelo base, una reducción del 61,4%.
- Capacidad de generalización a dominios de API no vistos en entrenamiento (4 dominios ocultos en la evaluación).
- Generación de texto conversacional y text-generation (pipeline declarado).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación automática de especificaciones OpenAPI en pipelines de diseño de API: dado un conjunto de endpoints y contratos de datos, el modelo produce el documento OpenAPI 3.1.0 completo, listo para pasar openapi-spec-validator en CI.
- Documentación de APIs existentes: a partir de descripciones de rutas, métodos y modelos de datos, el modelo sintetiza la especificación formal que puede alimentar generadores de clientes, SDK y documentación interactiva.
- Validación y reparación de contratos en CI/CD: integrado como paso de generación o corrección en un pipeline que verifica con OpenAPIV31SpecValidator y Draft202012Validator, el modelo reduce el coste de mantener especificaciones conformes.
- Generación de esquemas JSON para payloads de petición y respuesta: el modelo produce esquemas Draft 2020-12 que pueden usarse para validación en tiempo de ejecución en gateways y servicios.
- Asistencia a desarrolladores en diseño de API: como componente de una herramienta de autocompletado o chat técnico, el modelo propone estructuras de endpoints, parámetros y respuestas conformes a OpenAPI 3.1.
- Prototipado rápido de microservicios: a partir de una descripción funcional breve, generar la especificación que sirva de contrato entre equipos antes de implementar el servicio.
- Evaluación de conformidad de APIs de terceros: el modelo puede reescribir o normalizar especificaciones heredadas (con nullable: true u otras construcciones obsoletas) a OpenAPI 3.1 limpio.

## Benchmarks y rendimiento

Evaluación en PrismOpenAPI-Hard (hard_test, n = 500 especificaciones / 4.000 validaciones de payload, 4 dominios no vistos), temperature=0.0, max_tokens=1536:

| Modelo | All-Pass@1 | Valid 3.1.0 | 3.1 Clean | Vis-4 | Hid-4 | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/PrismOpenAPI-4B (Ep 2) | 92,60% | 99,20% | 99,20% | 97,00% | 93,60% | 434,5 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 35,00% | 85,80% | 64,40% | 65,20% | 49,80% | 1125,9 |
| Qwen3.8-27B | 93,20% | 98,20% | 98,20% | 97,00% | 94,00% | 1107,0 |
| Gemma-4-31B-IT | 89,00% | 94,80% | 94,80% | 92,00% | 89,60% | 1071,6 |
| DeepSeek-V3.2 | 88,60% | 98,60% | 98,40% | 96,00% | 89,80% | 1049,5 |
| GPT-OSS-120B | 88,40% | 98,60% | 98,40% | 94,60% | 89,60% | 1029,7 |
| Qwen3.6-35B-A3B | 7,60% | 68,40% | 67,80% | 8,00% | 7,80% | 1143,8 |

Nota del autor: todos los splits usan dominios REST estrictamente disjuntos; los modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 4B parámetros, por lo que en cuantización de 16 bits requiere aproximadamente 8-10 GB y en cuantizaciones de 4-8 bits cabe en GPUs de consumo de 6-8 GB (estimación general para modelos de 4B, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo base, cualquier GPU con 8 GB o más de VRAM es suficiente en cuantización reducida.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060/4070 y superiores con cuantización GGUF; no confirmado por el autor.
- Opciones de despliegue: PEFT + transformers para el adaptador LoRA; llama.cpp u Ollama para la versión GGUF (flintglass/PrismOpenAPI-4B-GGUF). vLLM y TGI no mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismOpenAPI-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismOpenAPI-4B | 4B (LoRA sobre Qwen3.5-4B) | No disponible | 92,60% | Apache-2.0 | Hugging Face (adaptador LoRA + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 35,00% | No disponible en la informacion proporcionada | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 93,20% | No disponible en la informacion proporcionada | No disponible |
| Gemma-4-31B-IT | 31B | No disponible | 89,00% | No disponible en la informacion proporcionada | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 88,60% | No disponible en la informacion proporcionada | No disponible |
| GPT-OSS-120B | 120B | No disponible | 88,40% | No disponible en la informacion proporcionada | No disponible |

La comparativa relevante es frente al modelo base: el ajuste LoRA añade 57,6 puntos de All-Pass@1 y reduce el número medio de tokens generados un 61,4%, con una especificidad de dominio que los modelos frontera evaluados zero-shot no igualan en eficiencia (434,5 tokens frente a más de 1000).

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para síntesis de especificaciones OpenAPI 3.1.0; su rendimiento en otras tareas de generación de texto no está evaluado y previsiblemente será inferior al del modelo base.
- Sesgo de dominio: el entrenamiento se realizó sobre 14 dominios de API sintéticos generados por un pipeline oráculo; el comportamiento en dominios de API muy alejados de esa distribución no está garantizado.
- Corpus 100% sintético: no hay datos reales de APIs en producción en el entrenamiento; pueden aparecer patrones artificiales o esquemas poco realistas.
- Riesgo de alucinación: como todo modelo generativo, puede producir campos, tipos o restricciones inventadas; la validación con openapi-spec-validator y Draft202012Validator es obligatoria en producción.
- Idioma: solo inglés según la model card; no hay soporte declarado para otros idiomas.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el adaptador depende del modelo base Qwen/Qwen3.5-4B cuyas condiciones de licencia no se detallan en la información proporcionada y deben verificarse antes de uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Longitud de contexto no documentada: no se especifica la ventana de contexto efectiva ni si el ajuste LoRA la modifica.
- No se documentan capacidades de tool calling, agentes ni multilingüismo; no asumirlas en producción.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/PrismOpenAPI-4B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismOpenAPI-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOpenAPI-Hard-Corpus

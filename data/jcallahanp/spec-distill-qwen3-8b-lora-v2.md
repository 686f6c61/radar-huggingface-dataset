# jcallahanp/spec-distill-qwen3-8b-lora-v2

## Resumen

spec-distill-qwen3-8b-lora-v2 es un adaptador LoRA desarrollado por jcallahanp sobre el modelo base Qwen/Qwen3-8B. Su funcion es convertir una transcripcion de una llamada de descubrimiento comercial (sales discovery call) en un registro de requisitos en formato JSON, donde cada requisito queda respaldado por una cita literal, un hablante y una marca temporal. Resuelve un problema concreto de extraccion de requisitos a partir de conversaciones: transformar texto libre y desestructurado en datos validables contra un esquema.

El modelo se entrena mediante destilacion sobre datos sinteticos generados por DeepSeek V4.1 Flash: 410 llamadas ficticias con transcripciones y etiquetas que superaron las comprobaciones deterministas de la herramienta call-to-spec. El adaptador usa LoRA con rango 32 y alpha 64 sobre todas las proyecciones de atencion y MLP, con 3 epocas y perdida solo sobre la completion.

Es relevante por su relacion coste/calidad: alcanza un F1 de requisitos de 0,80 frente al 0,59 del Qwen3-8B sin entrenar, con un coste estimado de 3,80 dolares por cada 1.000 llamadas frente a los 410 dolares de Claude Fable 5.2, aunque con menor precision que este ultimo. El repositorio del adaptador ocupa 0,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B); tamano del adaptador LoRA no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); pesos fusionados disponibles en `jcallahanp/spec-distill-qwen3-8b-merged-v2` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only, y aplica un adaptador LoRA con rango 32 y alpha 64 sobre todas las proyecciones de atencion y MLP. El entrenamiento consistio en 3 epocas con tasa de aprendizaje 1e-4 (programacion coseno), perdida solo sobre la completion, precision bf16 y una unica GPU A100 mediante Hugging Face Jobs.

Los datos de entrenamiento son 410 llamadas ficticias cuyas transcripciones y etiquetas fueron escritas por DeepSeek V4.1 Flash, cuyos terminos permiten entrenar con sus salidas. Todas las etiquetas pasaron las comprobaciones deterministas de call-to-spec y no se uso texto escrito por Claude. La inferencia debe realizarse con la plantilla de chat de Qwen3, `enable_thinking=False` y decodificacion voraz (temperatura 0), permitiendo hasta 12.000 tokens de salida.

## Capacidades

- Extraccion de requisitos: convierte una transcripcion de llamada en un objeto JSON validable contra un esquema.
- Trazabilidad: cada requisito incluye cita literal, hablante y marca temporal.
- Generacion de JSON estructurado con alta tasa de validez (92% en el conjunto de prueba).
- Procesamiento de transcripciones con formato de lineas `[HH:MM:SS] Speaker: text`.
- Ejecucion en modo sin razonamiento explicito (`enable_thinking=False`), optimizada para extraccion directa.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el modelo esta entrenado para una llamada por vez.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Extraccion de requisitos en ventas B2B: el modelo procesa una transcripcion de llamada de descubrimiento y devuelve un registro estructurado de requisitos con citas verificables, adecuado como primer paso de un pipeline de documentacion comercial.
- Generacion de especificaciones funcionales: a partir de una conversacion con un cliente, se obtiene un JSON que alimenta herramientas de gestion de requisitos, con cada punto respaldado por una cita y un timestamp para auditoria.
- Automatizacion de actas y seguimiento: integrado en un sistema de CRM, convierte llamadas grabadas en registros de requisitos que el equipo comercial puede revisar, reduciendo el trabajo manual de toma de notas.
- Preprocesamiento de bajo coste antes de revision humana: dado su coste de 3,80 dolares por 1.000 llamadas, se usa como primera pasada detras de las comprobaciones de call-to-spec, con un reintento y revision humana posterior.
- Validacion de calidad de transcripciones: el modelo puede emplearse para detectar si una transcripcion contiene requisitos claros y citables, ya que genera JSON validable y senala citas inexistentes (0,06 por llamada de media).
- Prototipado de pipelines de extraccion en investigacion: sirve como referencia reproducible (datos, codigo y resultados publicos) para experimentar con destilacion de modelos de 8B en tareas de extraccion estructurada.
- Procesamiento por lotes en una A100: con un rendimiento estimado de unas 658 llamadas por hora en batching sobre una A100, encaja en flujos de procesamiento masivo de grabaciones.

## Benchmarks y rendimiento

Resultados sobre las mismas 50 llamadas de prueba bloqueadas, primer intento de cada modelo, evaluados contra las etiquetas de Claude Fable 5.2:

| Modelo | F1 de requisitos | JSON valido | Citas inventadas por llamada | Coste por 1.000 llamadas |
|---|---|---|---|---|
| Claude Fable 5.2 | 0,89 | 100% | 0,00 | 410 $ |
| Claude Sonnet 5.5 | 0,86 | 98% | 0,00 | 146 $ |
| spec-distill-qwen3-8b-lora-v2 | 0,80 | 92% | 0,06 | 3,80 $ |
| Qwen3 8B sin entrenar | 0,59 | 56% | 0,96 | 4,67 $ |

El coste asume llamadas en batching sobre una A100 a 2,50 dolares la hora (unas 658 llamadas por hora).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 8B en bf16 requiere aproximadamente 16 GB de pesos, mas memoria para KV cache y contexto de 32.768 tokens.
- GPU recomendadas: A100 (usada en el entrenamiento y en el calculo de costes); H100 valida por mayor capacidad; GPU consumer con suficiente VRAM podrian ejecutar el modelo fusionado, aunque no se documenta en la informacion disponible.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; depende de la cuantizacion, que no esta documentada.
- Opciones de despliegue: vLLM, con el comando documentado `vllm serve jcallahanp/spec-distill-qwen3-8b-merged-v2 --max-model-len 32768 --default-chat-template-kwargs '{"enable_thinking": false}' --override-generation-config '{"temperature": 0}'`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput estimados: aproximadamente 658 llamadas por hora en batching sobre una A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de requisitos | JSON valido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| spec-distill-qwen3-8b-lora-v2 | 8B (base) + LoRA | 32.768 | 0,80 | 92% | apache-2.0 | Hugging Face (adaptador y fusionado) |
| Qwen3 8B sin entrenar | 8B | no disponible | 0,59 | 56% | no disponible | Hugging Face |
| Claude Fable 5.2 | no disponible | no disponible | 0,89 | 100% | propietaria | API comercial |
| Claude Sonnet 5.5 | no disponible | no disponible | 0,86 | 98% | propietaria | API comercial |

## Limitaciones y advertencias

- Procesa una sola llamada a la vez; el modo de fusion (actualizar un registro a partir de una llamada de seguimiento) no esta entrenado.
- Entrenado y evaluado con llamadas sinteticas; las llamadas reales seran mas ruidosas y desestructuradas.
- Claude Sonnet y Fable son mas precisos; se recomienda usarlo como extraccion de primera pasada detras de las comprobaciones de call-to-spec, su reintento unico y revision humana.
- Las llamadas con muchos requisitos pueden caer ocasionalmente en un bucle de repeticion (2 de 50 llamadas de prueba).
- Todos los datos de entrenamiento y prueba son ficticios; no hay personas ni empresas reales.
- Riesgo de alucinacion: genera citas inventadas a un ritmo de 0,06 por llamada, por lo que la verificacion de citas es imprescindible en produccion.
- Limitacion de idioma: solo ingles.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y de los datos sinteticos de DeepSeek V4.1 Flash.

## Enlaces

- Adaptador LoRA: https://huggingface.co/jcallahanp/spec-distill-qwen3-8b-lora-v2
- Pesos fusionados: https://huggingface.co/jcallahanp/spec-distill-qwen3-8b-merged-v2
- Repositorio de codigo, datos y resultados: https://github.com/jcallahanp/spec-distill
- Herramienta call-to-spec: https://github.com/jcallahanp/call-to-spec
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

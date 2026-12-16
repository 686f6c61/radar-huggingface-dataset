# flintglass/Gemma-4-26B-A4B-PrismJMESPath-GGUF

## Resumen

`Gemma-4-26B-A4B-PrismJMESPath-GGUF` es una cuantizacion GGUF, publicada por el usuario flintglass, del modelo ajustado `flintglass/Gemma-4-26B-A4B-PrismJMESPath`, derivado de la familia Gemma 4 (variante 26B-A4B, presumiblemente de arquitectura MoE con unos 4.000 millones de parametros activos segun la nomenclatura). El ajuste esta especializado en la generacion de consultas JMESPath para AWS CLI y tareas de DevOps, un nicho tecnico donde los modelos generalistas suelen fallar en la sintaxis exacta y las estructuras de filtrado.

El paquete ofrece una unica cuantizacion Q4_K_M (15,64 GB) lista para `llama.cpp` y Ollama, con licencia Apache-2.0 tanto para el modelo como para la cuantizacion. El autor reporta un 85,20% de All-3-Payload Pass@1 y un 94,80% de JMESPath valido sobre el corpus `flintglass/PrismJMESPath-Hard-Corpus`, lo que supone +30,40 puntos frente al modelo base segun la model card.

Su relevancia radica en que demuestra el patron de especializacion estrecha sobre modelos abiertos para tareas de sintaxis de dominio, y en que la licencia Apache-2.0 permite uso comercial sin las restricciones de la licencia Gemma original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Gemma 4, nomenclatura 26B-A4B) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (inferido de la nomenclatura A4B; no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base; la nomenclatura "26B-A4B" sugiere una arquitectura de mezcla de expertos (MoE) con ~25,2B parametros totales y ~4B activos, pero no hay confirmacion explicita en la informacion disponible. Tampoco se especifican datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO).

El ajuste se realizo presumiblemente sobre el corpus `flintglass/PrismJMESPath-Hard-Corpus`, orientado a consultas JMESPath dificiles para AWS CLI. El autor reporta una mejora de +30,40 puntos en All-3-Payload Pass@1 respecto al modelo base, lo que indica un ajuste supervisado intensivo en sintaxis JMESPath. No se detallan hiperparametros, numero de ejemplos ni metodologia de entrenamiento.

## Capacidades

- Generacion de texto en ingles orientada a tareas tecnicas.
- Generacion de expresiones JMESPath validas para filtrar salidas JSON de AWS CLI.
- Especializacion en flujos DevOps: consultas a `aws ec2 describe-instances`, `aws s3api list-objects`, etc. (inferido de los tags `aws-cli`, `devops`, `jmespath`).
- Soporte conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponible.

## Casos de uso

- Generacion de consultas JMESPath para scripts de AWS CLI: el modelo recibe una salida JSON de ejemplo o una descripcion en lenguaje natural y devuelve la expresion JMESPath correspondiente, reduciendo errores de sintaxis en automatizaciones de infraestructura.
- Automatizacion de pipelines de DevOps: integrado en scripts de shell o Python que construyen comandos `aws ... --query` dinamicamente a partir de parametros de entrada, con validacion posterior de la expresion generada.
- Asistentes internos para equipos de plataforma: un chatbot que ayuda a desarrolladores a filtrar salidas de AWS sin memorizar la sintaxis JMESPath, desplegado via Ollama en estaciones de trabajo o servidores internos.
- Generacion y revision de playbooks de Ansible o scripts de Terraform que consultan inventario AWS: el modelo produce fragmentos de consulta para extraer IDs, tags o estados de recursos.
- Extraccion estructurada de informes JSON en herramientas de observabilidad: el modelo genera filtros JMESPath para transformar respuestas de APIs AWS en campos concretos antes de enviarlos a sistemas de monitorizacion.
- Formacion y documentacion tecnica: generacion de ejemplos comentados de JMESPath a partir de casos reales del corpus, utiles para guias internas de onboarding.
- Validacion asistida en CI/CD: un paso de pipeline que comprueba que las expresiones JMESPath generadas son validas antes de ejecutarlas contra AWS, aprovechando el 94,80% de tasa de validez reportada.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| All-3-Payload Pass@1 | 85,20% | +30,40 pts vs modelo base |
| JMESPath valido | 94,80% | — |

Datos reportados por el autor de la model card sobre `flintglass/PrismJMESPath-Hard-Corpus`. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB con Q4_K_M (15,64 GB de pesos mas overhead de contexto y KV cache). Con contexto largo, prever 18-20 GB.
- GPU recomendadas: A100 40GB, H100, L40S, RTX 6000 Ada; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para Q4_K_M con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas (RTX 3090, 4090). En tarjetas de 16 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismJMESPath-GGUF:Q4_K_M`), y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa; requeririan el modelo base en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismJMESPath-GGUF | ~25,2B totales (~4B activos) | No disponible | Apache-2.0 | GGUF | Especializado en JMESPath/AWS CLI |
| flintglass/Gemma-4-26B-A4B-PrismJMESPath | ~25,2B totales | No disponible | Apache-2.0 | Safetensors (presumible) | Modelo base del ajuste, sin cuantizar |
| Modelo Gemma 4 base | ~26B | No disponible | Licencia Gemma | Safetensors | Base generalista; el ajuste reporta +30,40 pts en JMESPath |
| Modelos generalistas tipo Llama/Qwen en GGUF | Variable | Variable | Variable | GGUF | No disponibles datos comparativos concretos en la informacion |

No se dispone de comparativas cuantitativas con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta especializado en JMESPath y AWS CLI; su rendimiento en tareas generales de generacion de texto puede degradarse respecto al modelo base.
- Solo soporta ingles; no hay evidencia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion en expresiones JMESPath complejas: aunque el autor reporta 94,80% de validez, un 5,20% de expresiones invalidas implica que en produccion debe validarse la sintaxis antes de ejecutarla contra AWS.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo en safetensors; no se han publicado evaluaciones del impacto de la cuantizacion en el rendimiento JMESPath.
- La model card no detalla la arquitectura, el contexto maximo ni el proceso de entrenamiento, lo que dificulta evaluar riesgos y limites.
- Aunque la licencia es Apache-2.0, el modelo deriva de Gemma 4; conviene verificar que la relicencia a Apache-2.0 por parte del autor sea compatible con los terminos originales de Gemma.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia independiente de calidad.
- Fecha de creacion futura (2026-12-16) en los metadatos del Hub: posible inconsistencia o error de registro.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJMESPath-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJMESPath
- Dataset de evaluacion/entrenamiento: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
- Quickstart Ollama: `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismJMESPath-GGUF:Q4_K_M`

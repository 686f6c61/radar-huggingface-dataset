# flintglass/PrismTerraform-4B

## Resumen

PrismTerraform-4B es un adaptador LoRA especializado en la generación de código Terraform HCL2 para infraestructura multi-nube (AWS, GCP y Azure), desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. El adaptador se ha entrenado mediante LoRA SFT sobre el corpus sintético flintglass/PrismTerraform-Hard-Corpus, compuesto por 3.200 ejemplos de entrenamiento, 300 de validación y 500 de prueba en dominios no vistos, todos verificados por un oráculo determinista basado en python-hcl2 que comprueba el AST, el grafo de referencias cruzadas, el endurecimiento de seguridad en la nube y la higiene HCL2 moderna.

El modelo resuelve un problema muy concreto: la generación fiable de HCL2 de producción con referencias correctas entre recursos, cumplimiento de contratos de proveedor y buenas prácticas de seguridad, tareas en las que los modelos generalistas de 4B suelen fallar. Su relevancia radica en que, con solo 0,3 GB de pesos de adaptador y licencia Apache-2.0, iguala en su benchmark interno a modelos frontera de 120B o 35B-A3B en All-Pass@1 (84,20% frente a 87,60% de GPT-OSS-120B y 84,20% de Qwen3.6-35B-A3B), lo que lo hace desplegable en GPU de consumo.

El contexto y la arquitectura subyacente son los del modelo base Qwen/Qwen3.5-4B, y el adaptador se distribuye en formato PEFT safetensors, con una versión GGUF publicada aparte para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador de 0,3 GB; parametros del base no especificados en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismTerraform-4B-GGUF (niveles concretos no especificados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF en el repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango acoplado a Qwen/Qwen3.5-4B, un transformer causal de 4B de parametros. El entrenamiento se realizó mediante LoRA SFT sobre el corpus PrismTerraform-Hard-Corpus, generado de forma sintética por un pipeline de doble modelo con un oráculo determinista basado en python-hcl2 que valida cuatro dimensiones: validez sintáctica del AST HCL2, consistencia del grafo de referencias cruzadas entre recursos, endurecimiento de seguridad en la nube y adherencia a convenciones HCL2 modernas.

Los splits de entrenamiento y de prueba hard_test se sintetizaron con el mismo oráculo, pero sobre dominios de infraestructura AWS, GCP y Azure estrictamente disjuntos, lo que evita fuga de datos entre particiones. El checkpoint se seleccionó exclusivamente por validación (mejor época 1, con All-Pass@1 de 97,67% en validación). La model card no detalla hiperparámetros de LoRA (rango, alpha, target modules), número de tokens de entrenamiento ni si hubo fases de RLHF o DPO; esos datos no están disponibles.

## Capacidades

- Generación de código Terraform HCL2 para AWS, GCP y Azure con referencias cruzadas correctas entre recursos.
- Cumplimiento de contratos de proveedor y buenas prácticas de seguridad en la nube (endurecimiento de buckets, IAM, redes, cifrado).
- Higiene HCL2 moderna: uso de bloques, expresiones y convenciones actualizadas.
- Generación de código de infraestructura como código (IaC) de producción con salida verificable por AST.
- Razonamiento sobre grafos de dependencias entre recursos (salidas, referencias, módulos).
- Capacidades heredadas del modelo base Qwen3.5-4B (generación de texto general, conversación), aunque el adaptador está especializado en Terraform.
- No se documenta soporte explícito de tool calling, function calling ni modo agente multi-paso en la model card.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma.

## Casos de uso

- Generación de módulos Terraform de producción: el modelo produce HCL2 con referencias cruzadas correctas y convenciones modernas, adecuado para scaffolding de módulos reutilizables en AWS, GCP o Azure que luego pasan por terraform validate y revisión humana.
- Revisión y corrección de infraestructura existente: dado un fragmento HCL2 con errores de referencia o de seguridad, el modelo puede reescribirlo cumpliendo el contrato de proveedor y el endurecimiento esperado, gracias a su entrenamiento con oráculo de seguridad.
- Endurecimiento de seguridad en pipelines de IaC: integrado como paso de generación o sugerencia en un pipeline de CI/CD para proponer configuraciones de buckets, IAM y redes con controles de seguridad por defecto.
- Migración entre nubes: al cubrir AWS, GCP y Azure, el modelo puede traducir patrones de infraestructura de un proveedor a otro manteniendo la semántica de recursos y referencias.
- Asistente de desarrollo en IDE: con 0,3 GB de adaptador y cuantización GGUF, puede ejecutarse localmente para autocompletar y explicar HCL2 en entornos de desarrollo sin enviar código a la nube.
- Evaluación automática de IaC: el modelo sirve como generador de referencia en pipelines de evaluación o como baseline para comparar propuestas de infraestructura frente a un oráculo HCL2.
- Formación y documentación técnica: generación de ejemplos de Terraform comentados y conformes a buenas prácticas para documentación interna de equipos DevOps.

## Benchmarks y rendimiento

Resultados en el conjunto hard_test (n = 500 dominios de infraestructura no vistos, decodificación greedy con temperatura 0,0), publicados en la model card:

| Modelo | All-Pass@1 | HCL2 valido | Refs y contrato | Seguridad cloud | Higiene HCL2 | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| PrismTerraform-4B (entrenado) | 84,20% | 92,20% | 86,40% | 91,60% | 90,60% | 1088,0 |
| Qwen/Qwen3.5-4B (base) | 42,20% | 66,00% | 49,80% | 62,00% | 58,20% | 1214,9 |
| GPT-OSS-120B | 87,60% | 90,80% | 88,20% | 90,80% | 90,20% | 1220,3 |
| Qwen3.6-35B-A3B | 84,20% | 87,40% | 85,00% | 87,20% | 86,80% | 1238,1 |
| DeepSeek-V3.2 | 79,40% | 80,80% | 80,20% | 80,80% | 80,00% | 1230,1 |
| Qwen3.8-27B | 72,60% | 75,20% | 73,20% | 75,20% | 74,60% | 1174,0 |
| Gemma-4-31B-IT | 66,20% | 67,80% | 67,00% | 67,80% | 67,00% | 1278,0 |

El adaptador mejora al base en +42,00 puntos de All-Pass@1 y reduce un 10,4% los tokens medios generados. Los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus. En validación, el mejor checkpoint alcanzó 97,67% de All-Pass@1.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un base de 4B, la inferencia en bfloat16 requiere aproximadamente 8-10 GB de VRAM; con cuantización GGUF de 4 bits puede bajar a unos 3-4 GB, aunque los niveles concretos no están especificados.
- GPU recomendadas: A100, H100 o L40S para despliegue de producción con vLLM o TGI; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16 y en tarjetas de 4-6 GB con GGUF cuantizado.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base), llama.cpp y Ollama mediante el repositorio GGUF flintglass/PrismTerraform-4B-GGUF; vLLM y TGI son compatibles con el base y el adaptador, aunque no se documentan configuraciones específicas.
- Latencia y throughput estimados: no disponibles; la model card solo reporta tokens medios generados (1088,0 por muestra en hard_test).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| PrismTerraform-4B | 4B (base) + LoRA | No disponible | 84,20% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 42,20% | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | 84,20% | No disponible | OpenRouter / Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 87,60% | No disponible | OpenRouter / Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 79,40% | No disponible | OpenRouter / Hugging Face |

La comparativa se limita a los datos publicados en la model card; no se dispone de contexto ni de otros benchmarks independientes para estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento es exclusivamente sintético y generado por un oráculo automático, por lo que el modelo puede reproducir los sesgos y patrones del generador del corpus en lugar de reflejar configuraciones reales de producción.
- Riesgo de alucinación: aunque el oráculo filtra el corpus, en dominios fuera de AWS, GCP y Azure o con recursos poco representados el modelo puede inventar atributos o referencias; el 84,20% de All-Pass@1 implica que un 15,80% de las salidas no supera el oráculo.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada y depende del modelo base. El modelo está especializado en Terraform HCL2 y su rendimiento en otras tareas de texto no está evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B antes de desplegar en producción.
- Caveat de producción: el benchmark es interno, sintético y generado por el mismo pipeline que el corpus de entrenamiento (aunque con dominios disjuntos); no hay evaluación independiente publicada. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-4B; no es un modelo autónomo y su tamaño de repo (0,3 GB) no incluye los pesos del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTerraform-4B
- Versión GGUF: https://huggingface.co/flintglass/PrismTerraform-4B-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

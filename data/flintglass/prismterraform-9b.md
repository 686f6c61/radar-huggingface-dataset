# flintglass/PrismTerraform-9B

## Resumen

PrismTerraform-9B es un adaptador LoRA PEFT publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en la síntesis de Terraform HCL2 para infraestructura multi-nube (AWS, GCP y Azure). El adaptador se entrenó mediante LoRA SFT sobre el corpus sintético flintglass/PrismTerraform-Hard-Corpus y está diseñado para producir configuraciones de infraestructura como código (IaC) que pasan una validación determinista basada en AST de python-hcl2, comprobaciones de referencias cruzadas, endurecimiento de seguridad en la nube e higiene de HCL2 moderno.

La propuesta es relevante porque aborda un nicho concreto del ciclo DevOps: la generación automática de Terraform correcto sintácticamente y coherente semánticamente entre recursos, proveedores y variables, algo donde los modelos generalistas fallan con frecuencia. Al ser un adaptador LoRA de 0,5 GB sobre un modelo base de 9B, el coste de despliegue es bajo y la licencia Apache-2.0 permite uso comercial sin restricciones adicionales. El autor reporta una mejora de +16 puntos porcentuales en All-Pass@1 frente al modelo base en un conjunto de test de dominios no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA PEFT sobre Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible (el adaptador pesa 0,5 GB; el modelo base es de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismTerraform-9B-GGUF; el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) y GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-9B, que es un transformer decoder-only de 9.000 millones de parámetros. El adaptador no modifica la arquitectura del modelo base: se inyecta en las capas existentes y requiere cargar primero Qwen/Qwen3.5-9B y después aplicar el adaptador con PeftModel. El repositorio del adaptador ocupa 0,5 GB en formato safetensors.

El entrenamiento se realizó sobre flintglass/PrismTerraform-Hard-Corpus, un corpus sintético con 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test de dominios no vistos (hard_test). El autor indica que tanto el entrenamiento como el test se sintetizaron mediante un pipeline oráculo dual-model basado en AST de python-hcl2, grafo de referencias cruzadas, endurecimiento de seguridad en la nube e higiene de HCL2, sobre dominios de infraestructura AWS, GCP y Azure estrictamente disjuntos. El checkpoint se seleccionó por validación (mejor época 1, All-Pass@1 de validación del 94,67%). No se menciona el uso de RLHF ni DPO, solo LoRA SFT.

## Capacidades

- Generación de Terraform HCL2 para AWS, GCP y Azure con sintaxis válida verificada por AST de python-hcl2.
- Coherencia de referencias cruzadas entre recursos, variables, outputs y proveedores.
- Aplicación de prácticas de endurecimiento de seguridad en la nube (configuraciones seguras por defecto en los recursos generados).
- Higiene de HCL2 moderno (uso de sintaxis actual, bloques y expresiones correctas).
- Generación de texto en inglés; el modelo está orientado a prompts técnicos de infraestructura.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de módulos Terraform para AWS: el modelo produce bloques de recursos, variables y outputs coherentes entre sí, validados por el oráculo de referencias cruzadas, lo que reduce el trabajo de corrección manual en módulos nuevos.
- Migración entre nubes: dado un recurso en AWS, el modelo puede generar su equivalente en GCP o Azure manteniendo la estructura de variables y outputs, gracias a que el corpus cubre los tres proveedores.
- Revisión de seguridad de IaC en pipelines de CI/CD: el adaptador aplica endurecimiento de seguridad en los recursos generados (por ejemplo, configuraciones de red y almacenamiento seguras), por lo que puede usarse como generador previo a un escaneo con herramientas como Checkov o tfsec.
- Scaffolding de infraestructura para entornos de desarrollo: generación rápida de configuraciones de red, cómputo y almacenamiento para prototipos, con la ventaja de que el AST de HCL2 es válido en el 97,6% de los casos según el test del autor.
- Asistente de código en IDE para equipos DevOps: integrado como adaptador PEFT sobre Qwen3.5-9B en un servidor de inferencia, autocompleta y genera bloques HCL2 con menos errores de sintaxis que el modelo base.
- Generación de configuraciones multi-proveedor en un mismo proyecto: el corpus incluye AWS, GCP y Azure, por lo que el modelo puede producir ficheros que combinan proveedores en un mismo stack de Terraform.
- Evaluación comparativa de generadores de IaC: el propio autor lo propone como especialista de referencia frente a modelos generalistas de mayor tamaño en tareas de síntesis de Terraform.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto hard_test (n = 500 dominios de infraestructura no vistos, decodificación greedy con temperatura 0,0). Las métricas son All-Pass@1, HCL2 válido, referencias y contrato, seguridad en la nube e higiene de HCL2.

| Modelo | All-Pass@1 | HCL2 valido | Refs y contrato | Seguridad nube | Higiene HCL2 | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/PrismTerraform-9B (entrenado) | 94,40% | 97,60% | 94,60% | 97,60% | 97,40% | 1074,6 |
| Qwen/Qwen3.5-9B (base) | 78,40% | 86,00% | 79,80% | 85,60% | 85,00% | 1180,3 |
| GPT-OSS-120B | 87,60% | 90,80% | 88,20% | 90,80% | 90,20% | 1220,3 |
| Qwen3.6-35B-A3B | 84,20% | 87,40% | 85,00% | 87,20% | 86,80% | 1238,1 |
| DeepSeek-V3.2 | 79,40% | 80,80% | 80,20% | 80,80% | 80,00% | 1230,1 |
| Qwen3.8-27B | 72,60% | 75,20% | 73,20% | 75,20% | 74,60% | 1174,0 |
| Gemma-4-31B-IT | 66,20% | 67,80% | 67,00% | 67,80% | 67,00% | 1278,0 |

Advertencia del autor: tanto el entrenamiento como el hard_test se sintetizaron con el mismo pipeline oráculo dual-model, sobre dominios de infraestructura AWS, GCP y Azure estrictamente disjuntos. Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste marginal sobre el modelo base de 9B. En bfloat16, el modelo base requiere aproximadamente 18 GB de VRAM; con cuantización de 8 bits, alrededor de 9-10 GB; con cuantización de 4 bits (GGUF), aproximadamente 5-6 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en bfloat16 sin cuantizar; RTX 4090 24 GB o RTX 3090 24 GB para bfloat16 con margen; GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB) para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y en GPUs de 12 GB o más usando GGUF cuantizado del repositorio flintglass/PrismTerraform-9B-GGUF.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre Qwen3.5-9B), llama.cpp y Ollama mediante el repositorio GGUF, vLLM y TGI con soporte de adaptadores LoRA; el autor solo documenta el flujo PEFT + Transformers y el GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTerraform-9B | 9B (base) + LoRA | No disponible | 94,40% | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 78,40% | No disponible | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 87,60% | No disponible | OpenRouter / Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | 84,20% | No disponible | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 79,40% | No disponible | Hugging Face |

La comparativa se limita a los datos publicados por el autor en la model card. No se dispone de información sobre contexto, licencias ni disponibilidad de los modelos frontera más allá de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: el modelo puede generar recursos o atributos de Terraform plausibles pero inexistentes; la validación con AST de python-hcl2 solo garantiza sintaxis, no que el recurso exista en el proveedor real.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial; conviene verificar la licencia del modelo base Qwen/Qwen3.5-9B, que no se detalla en la información disponible.
- Caveat de evaluación: el autor advierte que el corpus de entrenamiento y el hard_test se sintetizaron con el mismo pipeline oráculo, por lo que los resultados pueden no trasladarse íntegramente a infraestructura real ni a dominios fuera de AWS, GCP y Azure.
- El adaptador requiere cargar primero el modelo base Qwen/Qwen3.5-9B; no es un modelo autónomo.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, lo que limita su uso en flujos agénticos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTerraform-9B
- Adaptador GGUF: https://huggingface.co/flintglass/PrismTerraform-9B-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

# flintglass/Gemma-4-E4B-PrismTerraform

## Resumen

`flintglass/Gemma-4-E4B-PrismTerraform` es un adaptador LoRA PEFT sobre el modelo base `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass. Su proposito es la sintesis de Terraform HCL2 de produccion para entornos multi-nube (AWS, GCP y Azure), con enfasis en endurecimiento de seguridad, correccion sintactica verificada por AST y buenas practicas modernas de HCL2.

El adaptador se entrena mediante LoRA SFT sobre el corpus `flintglass/PrismTerraform-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test held-out en dominios no vistos). El checkpoint publicado corresponde a la mejor epoca (epoca 1), seleccionada por All-Pass@1 en validacion (93,67%). El repo ocupa 0,6 GB y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que, con un modelo base de ~4B parametros, alcanza un 88,20% de All-Pass@1 en el test held-out, superando al modelo base en 25,80 puntos y situandose a la par de baselines frontier mucho mayores como GPT-OSS-120B (87,60%) en tareas de generacion de infraestructura como codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-4-E4B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base Gemma-4-E4B; tamano del adaptador no especificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (`flintglass/Gemma-4-E4B-PrismTerraform-GGUF`); otros no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en repo derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado al modelo base `google/gemma-4-e4b-it`, una arquitectura transformer decoder-only de la familia Gemma 4 en su variante E4B. El entrenamiento se realizo mediante LoRA SFT sobre el corpus `flintglass/PrismTerraform-Hard-Corpus`, compuesto por 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test held-out en dominios de infraestructura nube estrictamente disjuntos.

La innovacion tecnica principal es el pipeline de verificacion determinista basado en `python-hcl2` que actua como oraculo de evaluacion: comprueba el AST de HCL2, el grafo de referencias cruzadas entre recursos, el endurecimiento de seguridad en la nube y la higiene de HCL2 moderno. Tanto el corpus de entrenamiento como el split `hard_test` fueron sintetizados por el mismo pipeline dual-modelo Apache-2.0, lo que garantiza consistencia entre entrenamiento y evaluacion, si bien introduce una distribucion sintetica comun que debe tenerse en cuenta al extrapolar a datos reales. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo Terraform HCL2 para AWS, GCP y Azure.
- Sintesis de infraestructura como codigo (IaC) con verificacion sintactica y de referencias cruzadas.
- Aplicacion de endurecimiento de seguridad en configuraciones cloud (politicas IAM, cifrado, redes, etc.).
- Cumplimiento de higiene HCL2 moderna (formato, modularizacion, buenas practicas).
- Generacion de texto en ingles; no se declaran otros idiomas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de modulos Terraform reutilizables: el modelo produce HCL2 valido sintacticamente para recursos AWS, GCP y Azure, verificable con `terraform validate` y `python-hcl2` antes de integrarlo en repositorios de infraestructura.
- Revision y endurecimiento de seguridad de configuraciones existentes: dado un bloque HCL2, el adaptador aplica patrones de seguridad (cifrado en reposo, politicas IAM de minimo privilegio, aislamiento de red) con un 89,80% de acierto en el test held-out.
- Integracion en pipelines de CI/CD para IaC: el modelo puede generar o corregir ficheros `.tf` como paso previo a `terraform plan`, reduciendo iteraciones manuales en equipos DevOps.
- Migracion entre nubes: sintetizar equivalentes de recursos AWS en GCP o Azure manteniendo el grafo de referencias cruzadas, gracias al entrenamiento multi-nube del corpus.
- Asistente de infraestructura en IDE o chat interno: con 1.189 tokens de media por respuesta, encaja en flujos de autocompletado y generacion asistida de configuraciones cloud.
- Prototipado rapido de entornos de desarrollo: generar stacks completos de Terraform para entornos efimeros (VPC, bases de datos, balanceadores) que luego se revisan y ajustan manualmente.
- Evaluacion y benchmarking interno de generacion de IaC: usar el adaptador como referencia Apache-2.0 para comparar contra modelos frontier en tareas de Terraform, ya que iguala a GPT-OSS-120B (88,20% frente a 87,60% All-Pass@1).

## Benchmarks y rendimiento

Resultados en el split held-out `hard_test` (n = 500 dominios de infraestructura no vistos, decodificacion greedy con temperatura 0,0):

| Modelo | All-Pass@1 | Valid HCL2 | Refs & Contract | Cloud Security | HCL2 Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismTerraform` (entrenado) | 88,20% | 90,00% | 88,40% | 89,80% | 90,00% | 1.189,1 |
| `google/gemma-4-e4b-it` (base) | 62,40% | 81,00% | 79,60% | 64,60% | 78,20% | 1.289,7 |
| `openai/gpt-oss-120b` | 87,60% | 90,80% | 88,20% | 90,80% | 90,20% | 1.220,3 |
| `qwen/qwen3.6-35b-a3b` | 84,20% | 87,40% | 85,00% | 87,20% | 86,80% | 1.238,1 |
| `deepseek/deepseek-v3.2` | 79,40% | 80,80% | 80,20% | 80,80% | 80,00% | 1.230,1 |
| `qwen/qwen3.8-27b` | 72,60% | 75,20% | 73,20% | 75,20% | 74,60% | 1.174,0 |
| `google/gemma-4-31b-it` | 66,20% | 67,80% | 67,00% | 67,80% | 67,00% | 1.278,0 |

La mejora sobre el modelo base es de +25,80 puntos en All-Pass@1, +9,00 en HCL2 valido, +8,80 en referencias y contrato, +25,20 en seguridad cloud y +11,80 en higiene HCL2, con una reduccion del 7,8% en tokens medios generados. Los baselines frontier se evaluaron zero-shot sin fine-tuning sobre este corpus.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de ~4B parametros en bfloat16, la inferencia requiere aproximadamente 8-10 GB de VRAM para el modelo base completo sin cuantizar.
- GPU recomendadas: no especificadas en la model card; por tamano del modelo base, cabria en RTX 4090 (24 GB), A100, H100 y GPUs consumer de gama alta con 12 GB o mas en cuantizacion.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090/4090 y GPUs con 12 GB o mas usando cuantizacion GGUF.
- Opciones de despliegue: PEFT + Transformers (uso mostrado en la model card); llama.cpp y Ollama mediante el repo GGUF `flintglass/Gemma-4-E4B-PrismTerraform-GGUF`. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismTerraform` | Adaptador LoRA sobre ~4B | 88,20% | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| `google/gemma-4-e4b-it` (base) | ~4B | 62,40% | No disponible en la informacion | Hugging Face |
| `openai/gpt-oss-120b` | 120B | 87,60% | No disponible en la informacion | Hugging Face |
| `qwen/qwen3.6-35b-a3b` | 35B (MoE, 3B activos) | 84,20% | No disponible en la informacion | Hugging Face |
| `google/gemma-4-31b-it` | 31B | 66,20% | No disponible en la informacion | Hugging Face |

El adaptador iguala en All-Pass@1 a modelos frontier de 35B y 120B con un modelo base de ~4B, a costa de un dominio de especializacion muy estrecho (Terraform HCL2 en ingles). La licencia Apache-2.0 del adaptador es una ventaja frente a modelos cuyo termino de licencia no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy especializado: el adaptador esta entrenado exclusivamente para Terraform HCL2 multi-nube; su rendimiento en tareas generales de texto o codigo fuera de IaC no esta evaluado y previsiblemente degrada respecto al modelo base.
- Solo ingles: el corpus y la evaluacion son en ingles; no hay evidencia de soporte multilingue.
- Distribucion sintetica: tanto el entrenamiento como el test held-out fueron generados por el mismo pipeline sintetico; el rendimiento en configuraciones Terraform reales de produccion puede diferir del 88,20% reportado.
- Riesgo de alucinacion en recursos y proveedores: aunque el oraculo verifica referencias cruzadas, el modelo puede generar atributos o recursos inexistentes en versiones concretas de proveedores cloud; se recomienda validacion con `terraform validate` y `terraform plan` antes de aplicar.
- Sesgo hacia los patrones del oraculo: el modelo aprende las heuristicas de seguridad e higiene del pipeline `python-hcl2` usado para sintetizar el corpus, que pueden no coincidir con las politicas internas de una organizacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse por separado.
- Contexto y cuantizacion: la longitud de contexto no se declara en la informacion proporcionada; el despliegue en GGUF puede introducir perdida de calidad no cuantificada.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion comunitaria ni de validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTerraform
- GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTerraform-GGUF
- Corpus de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
- Modelo base: `google/gemma-4-e4b-it` (no se proporciona URL directa en la informacion disponible)

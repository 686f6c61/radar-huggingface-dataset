# ExemplumLab/granite-4.1-3b-code-config-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-code-config-lora-v1` es un adaptador LoRA de PEFT, no un modelo completo, publicado por ExemplumLab y pensado para tareas acotadas de codigo y configuracion sobre el modelo base `ibm-granite/granite-4.1-3b`. Su ambito concreto cubre la completacion de codigo de una libreria interna, la migracion de imports y configuracion heredadas, y la revision de fragmentos de Terraform, Kubernetes y Ansible.

El adaptador se ha entrenado mediante SFT con LoRA (`sft_lora`) sobre 1350 ejemplos de entrenamiento y 450 de validacion, en tres paquetes de tareas (`code-completion-basics`, `code-migration-basics` e `iac-config-basics`), con un esquema de 60 pasos y tasa de aprendizaje 0,0001. El modelo base declara 3,0 mil millones de parametros y el adaptador se distribuye en bf16.

Su relevancia es practica: es un ejemplo de publicacion de adaptador con evidencia de evaluacion reproducible (hashes SHA-256, manifiesto y ficheros de evaluacion), lo que permite auditar el ajuste antes de integrarlo. No obstante, es un release especializado y no un modelo conversacional general, con descargas y likes nulos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `ibm-granite/granite-4.1-3b`; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | 3,0 B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 declarado; no se incluyen pesos fusionados, GGUF ni MLX |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter/adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con supervisicion (SFT) sobre el modelo base `ibm-granite/granite-4.1-3b`, fijado a la revision `c0650403e44e78ec0262dab1c90914c65b196c4e`. La receta empleada se identifica como `code-config-sft-lora-v1` y el metodo como `sft_lora`. El entrenamiento se realizo durante 60 pasos con una tasa de aprendizaje de 0,0001.

Los datos de entrenamiento proceden de tres paquetes: `code-completion-basics`, `code-migration-basics` e `iac-config-basics`, con 1350 ejemplos de entrenamiento y 450 de validacion. El release incluye hashes SHA-256 del dataset (`106e356b9d76b6002b21f9b93ba584c9481f8c2f669983be74c42c754c77cd95`) y de la validacion (`b99983b83b77d53e20629c55e8d7c54b55292c86a6f58fc67604452563bcd114`), ademas de un `manifest.json` y un fichero `SHA256SUMS` para verificar la integridad. No se detalla la composicion del dataset ni si hubo tecnicas de alineacion adicionales (RLHF, DPO) o innovaciones de decodificacion.

## Capacidades

- Completacion de codigo de una libreria interna, condicionada a la API objetivo incluida en el prompt.
- Migracion de codigo heredado: transformacion de imports y de configuracion a formatos actualizados.
- Revision de fragmentos de infraestructura como codigo: Terraform, Kubernetes y Ansible.
- Generacion de texto orientada a tareas de codigo y configuracion (pipeline `text-generation`).
- Requiere que el prompt incluya la API objetivo, las reglas de politica y el formato de configuracion.
- No es un modelo de proposito general: no se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Completacion asistida de una libreria interna: el adaptador genera fragmentos de codigo coherentes con la API objetivo que se le indica en el prompt, lo que reduce el trabajo manual en repositorios con convenciones propias.
- Migracion de imports y configuracion heredada: permite reescribir bloques de codigo y ficheros de configuracion antiguos hacia las convenciones actuales del proyecto, tarea medida en el paquete `code-migration` con 20/30 aciertos.
- Revision de manifiestos de Kubernetes: el adaptador puede revisar snippets YAML y senalar desviaciones respecto a las reglas de politica incluidas en el prompt, dentro del paquete `iac-config` (26/30 aciertos).
- Revision de modulos de Terraform: util para comprobar convenciones de recursos y parametros antes de aplicar cambios, siempre que se aporte el formato de configuracion esperado.
- Revision de playbooks de Ansible: permite validar estructura y uso de modulos en tareas de automatizacion, con la misma dependencia de reglas explicitas en el prompt.
- Integracion en pipelines de revision de codigo: al ser un adaptador PEFT ligero (repo de 0,1 GB), puede cargarse junto al base en un servicio interno que evalua pull requests de codigo y configuracion.
- Evaluacion reproducible en CI: los ficheros `eval/` y `SHA256SUMS` permiten verificar el release y repetir las mediciones deterministas de los paquetes de desarrollo antes de desplegar.

## Benchmarks y rendimiento

| Pack | Version | Base (p50) | Adaptador (p50) | Aciertos base | Aciertos adaptador | Tasa adaptador | Estado |
|---|---|---:|---:|---:|---:|---:|---|
| `code-completion` | `2027-04` | 870 ms | 616 ms | 11/30 | 20/30 | 66,7% | verified |
| `code-migration` | `2027-04` | 880 ms | 724 ms | 11/30 | 20/30 | 66,7% | verified |
| `iac-config` | `2027-04` | 1005 ms | 621 ms | 26/30 | 26/30 | 86,7% | verified |

Los datos corresponden a mediciones deterministas sobre el split de desarrollo; la evidencia sellada es solo de recuento y no se incluye en el release.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador se distribuye en bf16 sobre un base de 3,0 B, por lo que el requisito dominante es el del modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante PEFT y Transformers (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM`); no se incluyen pesos fusionados, GGUF ni MLX, por lo que no hay ruta directa a llama.cpp, Ollama o MLX sin fusionar el adaptador.
- Latencia: p50 medidos en desarrollo de 616 ms (`code-completion`), 724 ms (`code-migration`) y 621 ms (`iac-config`); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ExemplumLab/granite-4.1-3b-code-config-lora-v1` | 3,0 B (base) + LoRA | No disponible | 66,7% / 66,7% / 86,7% en los tres paquetes de desarrollo | apache-2.0 | Adaptador PEFT en Hugging Face |
| `ibm-granite/granite-4.1-3b` (base) | 3,0 B | No disponible | 11/30, 11/30 y 26/30 en los mismos paquetes | No disponible en la informacion proporcionada | Modelo base en Hugging Face |
| Otros adaptadores LoRA de codigo de 3 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de alcance de tarea, no un modelo de chat general; su uso fuera de completacion de codigo, migracion e IaC puede degradar el rendimiento.
- Las puntuaciones reportadas son medidas deterministas de paquetes de desarrollo, no afirmaciones de capacidad general; la evidencia sellada es solo de recuento y no se incluye.
- No se incluyen pesos fusionados, GGUF ni MLX, por lo que el despliegue exige cargar el adaptador sobre el base fijado.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- La licencia apache-2.0 se declara para el adaptador; debe verificarse la licencia del modelo base antes de uso comercial.
- El release registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion externa.
- Conviene validar el adaptador con los propios prompts, esquemas y entorno de ejecucion antes de llevarlo a produccion, y verificar la integridad con `sha256sum -c SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-code-config-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

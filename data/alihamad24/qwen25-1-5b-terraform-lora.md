# alihamad24/qwen25-1.5b-terraform-lora

## Resumen

Qwen2.5-1.5B-Instruct — Terraform HCL Translator (v2) es un ajuste fino mediante LoRA, fusionado posteriormente en los pesos base, del modelo Qwen/Qwen2.5-1.5B-Instruct. Lo desarrolla Ali Ahmed Hamad en el marco del modulo CE893-7-AU-CO (Generative Artificial Intelligence) de la Universidad de Essex. El objetivo es concreto: convertir descripciones en lenguaje natural de infraestructura cloud en codigo Terraform HCL valido y desplegable, sin cercas de Markdown, prosa adicional ni recursos no solicitados.

El modelo parte de una arquitectura transformer causal de 1.543.714.304 parametros (aproximadamente 1,5B), heredando la ventana de contexto y el tokenizador de Qwen2.5. Se entrena sobre un subconjunto depurado del dataset SASVAAI/terraform-multicloud, con verificacion sintactica de cada bloque HCL mediante python-hcl2 y el CLI oficial terraform fmt. La relevancia practica esta en su tamano reducido: puede ejecutarse en GPU de consumo y ofrece una especializacion vertical en infraestructura como codigo (IaC) que los modelos generalistas no cubren con la misma consistencia de formato.

La licencia es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en safetensors (bf16) y GGUF (F16). El modelo esta pensado exclusivamente para generar configuraciones iniciales de Terraform en entornos multicloud, no como asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Qwen2.5), ajuste fino LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct; el entrenamiento uso max_seq_length de 2048) |
| Tipos de cuantizacion | bf16 (pesos fusionados), GGUF F16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (entrada); salida en HCL/Terraform |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only basado en Qwen2.5-1.5B-Instruct (revision 989aa7980e4cf806f80c7fef2b1adb7bc71aa306). Sobre esa base se aplico un LoRA estandar de 16 bits (sin QLoRA) con r=32, lora_alpha=64, lora_dropout=0.1 y bias="none", apuntando a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El adaptador se fusiono posteriormente en los pesos base, por lo que la distribucion final es un modelo denso de 1,5B parametros en bf16, no un adaptador separado.

El entrenamiento se realizo en precision mixta bf16 con enmascaramiento de perdida solo en el turno del asistente (assistant_only_loss). Se usaron 10.000 ejemplos de entrenamiento, 1.000 de validacion y 1.000 de test, extraidos de un subconjunto depurado de SASVAAI/terraform-multicloud (15.000 registros brutos inspeccionados). El preprocesado elimino cercas de Markdown y verifico cada bloque HCL con python-hcl2 y terraform fmt, descartando los invalidos. La division libre de fuga agrupo prompts casi duplicados (similitud coseno TF-IDF >= 0.90) en componentes conexas antes de separar los conjuntos, de modo que las parafrasis no se filtran entre train, validation y test. Se aplico un schedule coseno con learning_rate=1.5e-4, weight_decay=0.01, warmup_ratio=0.05, batch efectivo de 16 (4 por dispositivo x 4 pasos de acumulacion) y 3 epocas (1.875 pasos de optimizador, aproximadamente 4,70 horas de ejecucion). El mejor checkpoint se selecciono por menor eval_loss (0.4231 en el paso 1.200, epoca 1.92). Semilla fijada a 42.

## Capacidades

- Generacion de codigo Terraform HCL a partir de descripciones en lenguaje natural de infraestructura cloud.
- Salida limpia sin cercas de Markdown ni explicaciones adicionales, orientada a integracion directa en pipelines.
- Cobertura multicloud (el dataset de entrenamiento es multicloud), incluyendo proveedores como AWS en los ejemplos de la model card.
- Generacion de recursos, variables y outputs de Terraform segun lo solicitado, con instruccion explicita de no anadir elementos no pedidos.
- Soporte de plantilla de chat (apply_chat_template) con mensajes de sistema, usuario y asistente.
- Capacidad de decodificacion greedy determinista (do_sample=False) para resultados reproducibles.
- Soporte de tool calling / function calling: no documentado para este ajuste fino.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste esta orientado a generacion de un unico bloque HCL.
- Capacidades multilingues: limitadas al ingles como entrada; el modelo base soporta mas idiomas, pero el ajuste se entreno solo en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de esqueletos de Terraform en AWS: dado un prompt como "crea un bucket S3 llamado my-app-data con ACL privada", el modelo emite el bloque HCL correspondiente sin prosa, listo para pasar por terraform fmt y terraform validate.
- Estandarizacion de plantillas IaC en equipos DevOps: se puede usar como generador de configuraciones iniciales homogeneas que luego se revisan y se integran en repositorios Git, reduciendo el tiempo de escritura manual de bloques repetitivos.
- Prototipado rapido de infraestructura multicloud: al haberse entrenado sobre un dataset multicloud, permite obtener borradores de configuracion para distintos proveedores antes de adaptarlos al entorno real.
- Asistente en IDE o CLI para ingenieros de plataforma: con 1,5B parametros puede desplegarse en una GPU de consumo o incluso en CPU con GGUF, ofreciendo autocompletado de HCL en local sin enviar descripciones de infraestructura a servicios externos.
- Generacion de configuraciones en pipelines de CI/CD: la salida determinista con decodificacion greedy facilita tests de regresion sobre el HCL generado y su validacion automatica con tfsec o checkov antes de cualquier apply.
- Formacion y documentacion interna: sirve para producir ejemplos de Terraform a partir de descripciones en lenguaje natural, utiles en guias de onboarding para equipos que aprenden IaC.
- Preprocesado en herramientas de migracion: dado que traduce lenguaje natural a HCL, puede integrarse en asistentes que convierten documentacion de infraestructura existente en codigo Terraform revisable.

## Benchmarks y rendimiento

La model card documenta una evaluacion propia sobre 1.000 ejemplos de test retenidos, con decodificacion greedy congelada (do_sample=False, max_new_tokens=2048) y un esquema de puntuacion de 3 niveles: puntuacion 2 (totalmente correcto) si pasa python-hcl2 y terraform fmt y coincide con todos los tipos de recurso esperados sin anadidos no soportados; puntuacion 1 (parcialmente correcto) si la sintaxis HCL es valida pero faltan tipos de recurso o se introducen recursos no soportados. El unico dato numerico publicado es que el 28,6% de las salidas de test incluyeron bloques de recurso adicionales no presentes en la configuracion de referencia. No se publican puntuaciones agregadas (porcentaje de score 2, score 1 o exactitud) en la informacion disponible.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB solo para pesos (1,543B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica unos 4-6 GB con contexto moderado.
- VRAM estimada en GGUF F16: similar al bf16 (F16 ocupa 2 bytes por parametro); cuantizaciones menores no estan documentadas, pero al ser un modelo de 1,5B cabria esperar versiones Q8/Q4 en el ecosistema llama.cpp.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en A100 o H100 sobra capacidad y se puede aumentar el batch.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6-8 GB de VRAM; tambien es viable en CPU con llama.cpp u Ollama usando GGUF.
- Opciones de despliegue: transformers (AutoModelForCausalLM con device_map="auto"), llama.cpp y Ollama con el GGUF F16, y potencialmente vLLM o TGI al ser un modelo transformers estandar; no se documentan configuraciones especificas para estos ultimos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (1,5B) se espera latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-1.5b-terraform-lora (este) | 1,543B | no disponible (entrenado a 2048) | Terraform HCL | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Proposito general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible en esta ficha | Codigo general | Apache 2.0 | Hugging Face |

El modelo base Qwen2.5-1.5B-Instruct es la alternativa directa para tareas generales, pero no esta especializado en HCL y tiende a incluir prosa y cercas de Markdown. Qwen2.5-Coder-1.5B-Instruct cubre codigo en general, pero no esta afinado especificamente para Terraform ni para la restriccion de no anadir recursos no solicitados. No se dispone de datos de benchmarks comparativos publicados para este ajuste fino.

## Limitaciones y advertencias

- Deriva de esquemas de proveedor: los argumentos de los proveedores de Terraform evolucionan con frecuencia; el modelo puede emitir atributos obsoletos u omitir campos nuevos obligatorios.
- Valores por defecto inseguros: el HCL generado puede usar configuraciones permisivas (bloques CIDR abiertos, almacenamiento sin cifrar) salvo que el prompt lo restrinja explicitamente.
- Adiciones no solicitadas: segun la model card, el 28,6% de las salidas de test incluyeron bloques de recurso adicionales no presentes en la referencia, incluso tras el ajuste fino y las restricciones de prompt.
- Uso en produccion sin revision: fuera de alcance; toda configuracion debe pasar por terraform validate, terraform plan y un escaner de seguridad (tfsec, checkov) antes de un apply.
- Rendimiento conversacional degradado: el ajuste esta especializado en HCL, por lo que el rendimiento en chat general puede ser inferior al del modelo base.
- Idioma: solo ingles como entrada; el ajuste no cubre instrucciones en castellano ni en otros idiomas.
- Riesgo de alucinacion: puede inventar recursos, atributos o proveedores plausibles pero inexistentes; la validacion sintactica no garantiza correccion semantica.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5; conviene revisar los terminos de Qwen al desplegar en produccion.
- Contexto: no se documenta la ventana nativa del modelo base en esta ficha; el entrenamiento uso 2048 tokens, por lo que prompts muy largos pueden degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alihamad24/qwen25-1.5b-terraform-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/SASVAAI/terraform-multicloud
- Repositorio del modelo fusionado citado en la model card: https://huggingface.co/alihamad24/qwen2.5-1.5b-terraform-merged
- Documentacion de Terraform (HashiCorp): https://developer.hashicorp.com/terraform
- python-hcl2: https://pypi.org/project/python-hcl2/
- tfsec: https://github.com/aquasecurity/tfsec
- checkov: https://github.com/bridgecrewio/checkov

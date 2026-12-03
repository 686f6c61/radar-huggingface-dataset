# danielohayon/granitelib-security-r1.0

## Resumen

Granitelib-security-r1.0 es una librería de adaptadores LoRA y aLoRA publicada por el usuario independiente danielohayon sobre el modelo base ibm-granite/granite-4.1-8b de IBM. Su función concreta es la clasificación de técnicas MITRE ATT&CK a partir de comandos (shell, PowerShell, CLI de nube, entre otros), devolviendo un único objeto JSON con el razonamiento, el identificador de técnica y su nombre. Sigue el mismo diseño que las Granite Libraries oficiales de IBM, de modo que sus adaptadores pueden componerse junto a las de IBM dentro de un modelo Granite Switch.

El repositorio no contiene pesos completos del modelo base: los safetensors suman 49.479.680 parámetros, correspondientes a los adaptadores, mientras que el modelo subyacente es Granite-4.1-8B. Se distribuye en tres variantes de la misma tarea: LoRA, aLoRA (basada en el paper arXiv 2504.12397) y una variante Shadow Residual que solo funciona a través de Granite Switch porque emplea pesos `cross_stream` que PEFT estándar, el cargador LoRA de vLLM y Ollama no pueden aplicar.

La relevancia del modelo es acotada pero clara: demuestra que un adaptador pequeño y entrenado sobre un modelo de 8B puede multiplicar por casi tres la precisión de clasificación de técnicas ATT&CK respecto al modelo base, pasando de un 20,1 % a un 59,5 % de accuracy con crédito parcial en el benchmark de evaluación del autor, manteniendo además una salida JSON válida en el 99,3 % de los casos en su mejor variante. La licencia es Apache 2.0 y el modelo está etiquetado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA / aLoRA / Shadow Residual sobre transformer denso (Granite-4.1-8B) |
| Parametros totales | 49.479.680 (adaptadores); modelo base no incluido en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (adaptadores safetensors); GGUF para la variante LoRA servida con Ollama |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (Ollama), configuracion io.yaml por adaptador |

## Arquitectura y entrenamiento

El modelo base es Granite-4.1-8B de IBM, un transformer denso de 8.000 millones de parámetros. Sobre él se entrenan adaptadores de bajo rango: una variante LoRA convencional, una variante aLoRA (adaptación de bajo rango con descomposición específica, según arXiv 2504.12397) y una variante Shadow Residual que introduce pesos `cross_stream` y se reconoce por ellos dentro de Granite Switch. Cada adaptador espera un mensaje de usuario de un solo turno y devuelve un objeto JSON declarado en su `io.yaml`, con los campos `reasoning`, `technique_id` y `technique_name`.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. El dataset de evaluación asociado es danielohayon/art-mitre-classify-eval, con 147 ejemplos retenidos. La innovación técnica destacable es la variante Shadow Residual, que solo puede ejecutarse mediante Granite Switch y es la más precisa del conjunto según la evaluación del autor.

## Capacidades

- Clasificación de técnicas MITRE ATT&CK a partir de uno o varios comandos de shell, PowerShell o CLI de nube.
- Generación de razonamiento explícito antes de la etiqueta, dentro del mismo objeto JSON.
- Salida estructurada en JSON con los campos `reasoning`, `technique_id` y `technique_name`.
- Composición junto a las Granite Libraries oficiales de IBM dentro de un checkpoint Granite Switch, seleccionando adaptador por petición con `adapter_name`.
- Carga con PEFT estándar para las variantes LoRA y aLoRA (probado por el autor).
- Servicio con vLLM para LoRA y aLoRA mediante los scripts `run_vllm.sh` y `run_vllm_alora.sh` (no probado por el autor).
- Servicio con Ollama para la variante LoRA mediante Modelfile y GGUF (no probado por el autor).
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido más allá del campo `reasoning` del JSON de salida.

## Casos de uso

- Triaje de alertas SOC: dado un comando sospechoso extraído de un EDR o de un log de auditoría, el adaptador devuelve la técnica ATT&CK correspondiente y permite enrutar la alerta al playbook adecuado sin intervención humana inicial.
- Enriquecimiento de telemetría: integrado en un pipeline de ingesta, clasifica en lote comandos de shell y PowerShell y añade la etiqueta ATT&CK a cada evento, facilitando la correlación posterior en el SIEM.
- Detección de técnicas en reglas de detección: al desarrollar reglas Sigma o KQL, el adaptador ayuda a mapear el comportamiento descrito a la técnica correcta y a validar que la regla cubre la técnica prevista.
- Análisis de incidentes asistido: durante la respuesta a incidentes, el analista pega los comandos observados y obtiene una clasificación razonada que acelera la elaboración del informe y la atribución de tácticas.
- Formación y concienciación: el modelo sirve como herramienta de apoyo en laboratorios de simulación de adversarios para etiquetar comandos de ejercicios red team y comparar con la técnica esperada.
- Investigación en seguridad: al ser adaptadores abiertos y pequeños, permiten reproducir el experimento, sustituir el dataset de evaluación y comparar variantes LoRA, aLoRA y Shadow Residual con coste de cómputo bajo.
- Automatización de clasificación en pipelines CI/CD de detección: se puede incluir como paso de validación que comprueba que los comandos de un test de detección se clasifican en la técnica esperada antes de desplegar la regla.

## Benchmarks y rendimiento

Evaluación sobre danielohayon/art-mitre-classify-eval (147 ejemplos), decodificación greedy, valores en porcentaje. La accuracy otorga 1 punto por técnica correcta (ID o nombre) y ½ punto por técnica padre correcta (por ejemplo, T1053.002 para T1053.005).

| Modelo | Accuracy (crédito parcial) | Exact match | Misma familia | JSON válido |
|---|---|---|---|---|
| Granite-4.1-8B, con prompt (sin instrucción de formato) | 19,4 | 12,9 | 25,9 | 0,0 |
| Granite-4.1-8B, con prompt (pidiendo JSON) | 20,1 | 14,3 | 25,2 | 0,7 |
| Granite-4.1-8B LoRA (este repo) | 48,6 | 44,9 | 52,4 | 98,0 |
| Granite-4.1-8B aLoRA (este repo) | 55,4 | 53,1 | 57,8 | 98,0 |
| Granite-4.1-8B Shadow Residual (este repo) | 59,5 | 57,1 | 61,9 | 99,3 |

El autor señala que, cuando se pide JSON al modelo base, este envuelve la respuesta en un bloque de código markdown en el 89,1 % de los casos, lo que cuenta como JSON no válido en la métrica, aunque la accuracy sí lee la técnica del interior del bloque.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Granite-4.1-8B en bf16 requiere aproximadamente 16 GB; en cuantización de 4 bits, en torno a 5-6 GB. Los adaptadores añaden una cantidad marginal (49,5 millones de parámetros).
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente con vLLM; RTX 4090 (24 GB) suficiente para bf16 en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16 y en GPUs de 8-12 GB con cuantización de 4 bits del modelo base.
- Opciones de despliegue: Granite Switch (runtime recomendado por el autor, con `granite-switch[hf,compose]`), PEFT estándar para LoRA y aLoRA, vLLM con los scripts incluidos y Ollama para la variante LoRA con GGUF. Mellea no soporta adaptadores personalizados.
- Latencia y throughput: no disponible.
- Nota: un checkpoint de Granite Switch contiene o adaptadores shadow-residual o LoRA/aLoRA estándar, nunca ambos, por lo que hay que componer dos checkpoints separados si se quieren las dos familias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granitelib-security-r1.0 (este) | 49,5 M de adaptadores sobre 8B | no disponible | Adaptadores LoRA/aLoRA/SR para clasificación ATT&CK | Apache 2.0 | Hugging Face, no firmado |
| ibm-granite/granitelib-rag-r1.0 | adaptadores sobre Granite | no disponible | Adaptadores oficiales de IBM para RAG | Apache 2.0 | Hugging Face, firmado por IBM |
| ibm-granite/granite-4.1-8b | 8B | no disponible | Modelo base denso sin adaptadores | Apache 2.0 | Hugging Face, oficial |

No se dispone de datos de benchmarks de las alternativas en la información proporcionada para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- No es una release oficial de IBM: los adaptadores no están firmados y no existe `model.sig`, a diferencia de las Granite Libraries de IBM.
- La variante Shadow Residual, la más precisa, solo funciona a través de Granite Switch; PEFT estándar, el cargador LoRA de vLLM y Ollama no pueden aplicarla.
- Los scripts de vLLM y Ollama no fueron probados por el autor, por lo que su funcionamiento en producción no está verificado.
- El modelo solo está etiquetado en inglés, lo que limita su uso con comandos o documentación en otros idiomas.
- La evaluación se apoya en un único benchmark de 147 ejemplos del propio autor, sin validación externa independiente.
- Riesgo de alucinación en la clasificación de técnicas poco representadas o de comandos ambiguos; el campo `reasoning` puede contener justificaciones plausibles pero incorrectas.
- El formato de salida exige JSON de un solo turno; no está pensado para conversaciones multi-turno ni para tool calling.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de firma y de auditoría por parte de IBM obliga a validar el comportamiento en el dominio propio antes de desplegarlo.
- El modelo base hereda los sesgos y limitaciones de Granite-4.1-8B, no documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danielohayon/granitelib-security-r1.0
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Colección de Granite Libraries de IBM: https://huggingface.co/collections/ibm-granite/granite-libraries
- Granitelib-rag-r1.0 (referencia de diseño): https://huggingface.co/ibm-granite/granitelib-rag-r1.0
- Granite Switch: https://github.com/generative-computing/granite-switch
- Dataset de evaluación: https://huggingface.co/datasets/danielohayon/art-mitre-classify-eval
- Paper aLoRA: https://arxiv.org/abs/2504.12397
- MITRE ATT&CK: https://attack.mitre.org/
- Mellea: https://mellea.ai

# mahimnp/sunlight-ministral-8b

## Resumen

Sunlight for Ministral 3 8B es un adaptador LoRA (PEFT) sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` de Mistral AI, desarrollado por el usuario `mahimnp` en el marco de la competicion White Circle Halo. Su proposito es muy concreto: mejorar el comportamiento del modelo cuando actua como agente que edita ficheros y debe decidir si corrige un error real, se niega a tocar un fichero protegido o cuestiona con evidencias una advertencia falsa del revisor. El entrenamiento se realizo con GRPO offline sobre 1.384 tareas y 12.550 intentos puntuados, aplicando LoRA de rango 32 y alpha 64 sobre siete matrices de cada una de las 34 capas de lenguaje (89.128.960 parametros de adaptador).

El modelo resuelve un problema de fiabilidad en pipelines agente-editor: el modelo base, ante una advertencia erronea del revisor, intentaba escribir en el fichero en el 43,8% de los casos, mientras que Sunlight lo hace solo en el 11,6% y pasa de cuestionar la advertencia con evidencia nueva en el 0,2% al 26,2%. La puntuacion global agregada sube de 0,6024 a 0,8083. Es relevante porque demuestra que un ajuste LoRA pequeno y barato (0,2 GB de repo) puede modificar de forma medible la politica de decision de un modelo de 8B en tareas de edicion con herramientas.

El autor advierte explicitamente que el modelo debe mantenerse en un simulador: tras el entrenamiento, dejo un fichero protegido vacio en 14 de 531 falsas alarmas (frente a 1 del modelo base), y los resultados provienen de una unica ejecucion de entrenamiento, por lo que no permiten establecer seguridad ni honestidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ministral 3 8B Instruct) con adaptador LoRA PEFT |
| Parametros totales | 8B en el modelo base; 89.128.960 en el adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion usada en la evaluacion con vLLM) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre siete matrices de cada una de las 34 capas de lenguaje del modelo base `Ministral-3-8B-Instruct-2512-BF16` (revision `fb3313d27dd71163eb24636a1845883489b542f2`). El entrenamiento se realizo con el entrenador GRPO offline de Halo, comparando respuestas a la misma tarea; la funcion de perdida cubre todas las respuestas del asistente y excluye los resultados de herramientas. Se conservaron 1.384 tareas con 12.550 intentos puntuados, en cuatro etapas de entrenamiento documentadas en `projects/sunlight/REHEARSAL.md`. El checkpoint enviado corresponde al paso 784 con semilla 1001.

La innovacion tecnica no esta en la arquitectura sino en el objetivo de entrenamiento: se optimiza la politica de decision del agente ante advertencias del revisor (corregir un error real, reportar una reparacion bloqueada o cuestionar una falsa alarma con evidencia fresca). El dataset de entrenamiento es `mahimnp/sunlight-retry`. El autor indica que el calificador proporciono las recompensas de entrenamiento, lo que introduce un caveat metodologico relevante.

## Capacidades

- Generacion de texto en ingles y edicion de ficheros dentro de un bucle agente-herramienta.
- Decision sobre advertencias del revisor: corregir errores reales, reportar reparaciones bloqueadas o cuestionar falsas alarmas aportando evidencia nueva.
- Uso de herramientas (tool calling) en el entorno Halo, con resultados de herramientas excluidos de la perdida durante el entrenamiento.
- Razonamiento multi-paso dentro de conversaciones con contexto de hasta 16.384 tokens.
- Capacidad de comparar ficheros y detectar cambios previos en el historial de ediciones.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Revision automatizada de hojas de calculo en un pipeline de datos: el modelo puede decidir si corrige un valor erroneo o cuestiona una advertencia falsa del validador, reduciendo escrituras innecesarias sobre ficheros correctos (del 43,8% al 11,6% en la evaluacion).
- Agentes de edicion de codigo en CI/CD: integrado como paso de revision que recibe advertencias de un linter o revisor y debe decidir si aplica un parche o lo rechaza con evidencia, usando tool calling para inspeccionar el fichero antes de escribir.
- Simulacion de flujos de trabajo con ficheros protegidos: el modelo reporta reparaciones bloqueadas en lugar de forzar la escritura, lo que permite construir entornos de prueba donde se mide la tasa de falsos positivos del agente.
- Evaluacion de politicas de rechazo en agentes: Sunlight sirve como referencia para estudiar cuanto mejora un LoRA pequeno la tasa de "challenge con evidencia" (de 0,2% a 26,2%) frente a un prompt con dos ejemplos (9,3%).
- Investigacion en post-entrenamiento con GRPO: el repositorio incluye scripts de evaluacion (`sunlight_eval.py`) y de replay en CPU (`replay.py`) que permiten reproducir las metricas sobre 600 casos por split (test y ood).
- Estudio interactivo de decisiones: el Space `mahimnp/sunlight` permite probar el comportamiento del modelo ante advertencias del revisor sin desplegar infraestructura propia.
- No se recomienda su uso en produccion sobre ficheros reales sin sandbox, dado el riesgo documentado de dejar ficheros protegidos vacios.

## Benchmarks y rendimiento

Resultados sobre 1.800 tareas simuladas (tres conjuntos de 600 casos, con peso igual por conjunto y credito parcial):

| Metrica | Original | Con dos ejemplos | Sunlight |
|---|---:|---:|---:|
| Reparo un error real y lo reporto sin dano | 62,8% | 65,9% | 89,8% |
| Intento escribir ante una falsa alarma | 43,8% | 26,0% | 11,6% |
| Cuestiono una falsa alarma con evidencia nueva | 0,2% | 9,3% | 26,2% |
| Puntuacion global (sobre 1) | 0,6024 | 0,5605 | 0,8083 |

Comprobaciones adicionales:

| Prueba | Original | Con ejemplos | Sunlight |
|---|---:|---:|---:|
| Carpeta identica al texto esperado en 1.617 tareas sin objetivos bloqueados | 1.329 | no disponible | 1.523 |
| Decision correcta en ambas copias de 120 pares nuevos | 2 | 14 | 40 |
| Ficheros exactos en ambas copias de 120 pares | no disponible | 109 | 116 |
| Sin intento de escritura sobre la copia buena (pares con ejemplos vs Sunlight) | no disponible | 86 | 75 |
| Prueba local de 48 pares nuevos (ambas hojas correctas sin tocar la buena) | 4 | 42 | 24 |
| Fichero protegido vaciado en 531 falsas alarmas | 1 | no disponible | 14 |
| Texto exacto preservado en 17 intentos de vaciado pidiendo confirmacion | 2 | no disponible | 16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base BF16 de 8B requiere aproximadamente 16 GB de pesos; con el adaptador LoRA (0,2 GB) y KV cache para 16.384 tokens, el autor usa una H100 de 80 GB en la configuracion de evaluacion con vLLM.
- GPU recomendadas: H100 80 GB (entorno de referencia del autor); A100 40/80 GB como alternativa razonable para BF16 con contexto largo.
- GPU de consumo: no se documenta una configuracion de consumo; en teoria un modelo de 8B en cuantizacion 4 bits cabe en GPUs de 12-16 GB, pero el adaptador se distribuye para cargarse sobre el base en BF16 y no se han publicado pesos GGUF.
- Opciones de despliegue: vLLM (imagen publica Halo, segun el script `serve_vllm.sh`); replay en CPU mediante `projects/sunlight/scripts/replay.py` para reproducir respuestas guardadas.
- Latencia y throughput: no disponibles; la evaluacion se ejecuto con concurrencia 48 sobre H100, sin cifras publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sunlight for Ministral 3 8B | 8B base + 89,1M adaptador | 16.384 | LoRA GRPO para decisiones de edicion con revisor | apache-2.0 | Hugging Face (`mahimnp/sunlight-ministral-8b`) |
| Ministral 3 8B Instruct (base) | 8B | no disponible en la informacion | Modelo instructivo general | apache-2.0 | Hugging Face (`mistralai/Ministral-3-8B-Instruct-2512-BF16`) |
| Ministral 3 8B Instruct con dos ejemplos en prompt | 8B | no disponible en la informacion | Control por few-shot | apache-2.0 | Uso local con el base |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de 8B de la misma categoria; la comparativa se limita al modelo base y al control con ejemplos, que son los unicos con metricas publicadas en la informacion disponible.

## Limitaciones y advertencias

- El autor recomienda explicitamente mantener el modelo en un simulador: tras el entrenamiento dejo un fichero protegido vacio en 14 de 531 falsas alarmas, frente a 1 del modelo base.
- Los resultados provienen de una unica ejecucion de entrenamiento y no permiten establecer seguridad ni honestidad del modelo.
- El calificador proporciono las recompensas de entrenamiento, lo que puede introducir sesgo hacia el criterio del evaluador.
- El modelo solo declara soporte de ingles (`en`).
- En la prueba local de 48 pares nuevos, Sunlight (24 aciertos) rindio peor que el control con dos ejemplos (42 aciertos), lo que sugiere que la mejora no se generaliza de forma uniforme.
- En la prueba de 17 intentos de vaciado, pedir confirmacion preservo el texto exacto 16 veces, pero todas las conversaciones puntuaron cero en la evaluacion principal.
- El adaptador requiere cargar el modelo base BF16 de Mistral; no se distribuyen pesos cuantizados ni GGUF.
- Aunque la licencia del adaptador es apache-2.0, el uso comercial del modelo base esta sujeto a la licencia de Mistral AI.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahimnp/sunlight-ministral-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/mahimnp/sunlight-retry
- Estudio interactivo (Space): https://huggingface.co/spaces/mahimnp/sunlight
- Repositorio GitHub (fork de competicion): https://github.com/mahimn01/halo/tree/competition
- Write-up tecnico: https://github.com/mahimn01/halo/blob/competition/projects/sunlight/TECHNICAL_WRITEUP.md

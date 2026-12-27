# contexa/contexa-community-4b

## Resumen

Contexa community 4B es un adaptador LoRA publicado por contexa sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito no es ser un asistente general, sino convertir las decisiones de acceso de Contexa (libreria de seguridad en tiempo de ejecucion para Spring Boot, bajo licencia Apache 2.0) en clasificaciones estructuradas: el adaptador recibe un prompt con la peticion, la sesion, el comportamiento habitual del usuario, los registros de la empresa y decisiones previas, y responde con un unico objeto JSON con decisiones `ALLOW`, `CHALLENGE` (segundo factor), `BLOCK` o `ESCALATE` (segunda revision), una puntuacion de riesgo, codigos de razon y una explicacion breve.

El modelo se distribuye en el repositorio con pesos `safetensors`, una version cuantizada GGUF y una carpeta `merged-4bit` pensada para tarjetas graficas de 8 GB, ademas de la configuracion PEFT del adaptador. La model card documenta 2777 peticiones de evaluacion en empresas no vistas durante el entrenamiento y 1631 peticiones adicionales en dias nuevos, con tasas de bloqueo de ataques conocidos del 92,7 % (intervalo de confianza del 95 %: 90,0 %-94,6 %) y de ataques de tipos nunca vistos del 77 % (70 %-82 %) medidos sobre `merged-4bit`.

Su relevancia actual es acotada pero clara: es una pieza concreta de seguridad aplicada (zero-trust en aplicaciones empresariales) que demuestra un caso de uso de modelos pequenos especializados mediante LoRA, con evaluacion por intervalos de confianza y modo de despliegue SHADOW/ENFORCE. No obstante, la licencia PolyForm Internal Use 1.0.0 restringe su uso a operaciones internas y prohibe redistribuirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (la model card no publica el recuento; el repositorio ocupa 5,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 10240 tokens (valor configurado en los ejemplos de vLLM y Ollama de la model card) |
| Tipos de cuantizacion | 4 bits fusionado (`merged-4bit`) y GGUF Q4_K_M; el adaptador se carga sobre el base en safetensors |
| Idiomas soportados | Ingles (unico idioma declarado en la metadata) |
| Licencia | PolyForm Internal Use License 1.0.0 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF y carpeta `merged-4bit` en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango maximo 16 (asi se configura en el ejemplo de vLLM con `--max-lora-rank 16`) sobre Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros. La arquitectura subyacente, el numero de capas, la dimension de atencion y los datos de preentrenamiento del modelo base no se detallan en la model card; solo se indica que el base es obra de Qwen con licencia Apache 2.0 y que sus avisos estan en `NOTICE.md`.

El entrenamiento del adaptador se realizo para la tarea especifica de clasificacion de acceso: la model card describe que se evaluo con 2777 peticiones de empresas no vistas (una de servicios IT, dos de manufactura y dos de salud, industria completamente ausente de los datos de entrenamiento) y con 1631 peticiones adicionales en dias no vistos de seis empresas. No se informa del numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica innovacion metodologica destacable es el propio esquema de evaluacion: las respuestas se comparan contra el caso de negocio que define la respuesta correcta, no contra las salidas de otro modelo, y se reportan intervalos de confianza del 95 %.

## Capacidades

- Clasificacion de acceso estructurada: emite un JSON con decision (`ALLOW`, `CHALLENGE`, `BLOCK`, `ESCALATE`), puntuacion de riesgo, codigos de razon con hechos citados y justificacion breve.
- Segunda revision interna: cuando emite `ESCALATE`, el propio modelo vuelve a juzgar la peticion y esa segunda respuesta es la que cuenta.
- Deteccion de ataques de seguridad: la model card reporta tasas de parada del 92,7 % en ataques de tipos vistos y del 77 % en ataques de tipos no vistos.
- Deteccion de suplantacion de cuenta: en la segunda evaluacion se reportan tasas de parada del 99,3 % cuando el atacante usa un dispositivo distinto y del 78 % cuando comparte navegador con el propietario.
- Deteccion de abuso de permisos propios: el modelo bloquea peticiones de personas que usan su permiso para fines ajenos a su trabajo (96,1 % en la primera evaluacion).
- Cumplimiento de formato: la model card declara 2777/2777 respuestas en la forma requerida.
- Uso conversacional y generacion de texto a traves del pipeline `text-generation` del base, pero solo el formato y la version de prompt de Contexa garantizan (segun el autor) el comportamiento esperado.
- Sin capacidad de vision, audio ni tool calling documentadas por el autor.

## Casos de uso

- Revision de accesos en aplicaciones Spring Boot: el adaptador se integra con Contexa 0.4.0 o posterior y procesa cada peticion de la aplicacion para clasificarla en una de las cuatro decisiones. Es adecuado porque el prompt lo construye la propia libreria y el modelo devuelve un JSON consumible directamente.
- Despliegue gradual de seguridad (modo SHADOW): registrar las decisiones del modelo sin bloquear a nadie permite calibrar umbrales y evaluar falsos positivos antes de pasar a ENFORCE. La model card recomienda explicitamente este camino.
- Autenticacion con segundo factor: cuando el modelo emite `CHALLENGE`, la aplicacion puede exigir un segundo factor; en la evaluacion, solo 7 de 1725 peticiones legitimas recibieron este tratamiento (0,4 %).
- Deteccion de suplantacion de cuenta: comparar dispositivos y navegadores frente al comportamiento habitual del usuario; el modelo alcanzo un 99,3 % de parada en ataques con dispositivo distinto.
- Deteccion de uso indebido de permisos propios: la decision `BLOCK` cubre casos de empleados que usan su permiso para tareas ajenas a su trabajo (96,1 % de bloqueo en la evaluacion).
- Revision asincrona de peticiones sospechosas: con `ESCALATE`, el mismo modelo relee la peticion; en la primera evaluacion esto ocurrio en 409 de 2777 peticiones.
- Prototipado en local con Ollama o vLLM: para inspeccionar las respuestas del modelo en un Mac o entorno de desarrollo antes de integrarlo en produccion.

## Benchmarks y rendimiento

Datos de la model card, medidos sobre `merged-4bit/` en tarjeta grafica de 8 GB. La primera tabla corresponde a 2777 peticiones de empresas no vistas; la columna "edicion anterior" es la version previa del modelo.

| Metrica (primera evaluacion) | Este modelo | Edicion anterior |
|---|---|---|
| Ataques de terceros, herramientas o agentes de tipos entrenados: parados | 467/504 (92,7 %, 90,0 %-94,6 %) | 423/504 (84 %, 80 %-87 %) |
| Uso de permisos propios para fines ajenos al trabajo: bloqueados | 324/337 (96,1 %, 93,5 %-97,7 %) | 318/337 (94,4 %, 91,4 %-96,4 %) |
| Ataques de tipos nunca vistos: parados | 136/177 (77 %, 70 %-82 %) | 133/177 (75 %, 68 %-81 %) |
| Peticiones legitimas con segundo factor | 7/1725 (0,4 %, 0,2 %-0,8 %) | 14/1725 (0,8 %, 0,5 %-1,4 %) |
| Peticiones legitimas bloqueadas | 7/1725 (0,4 %, 0,2 %-0,8 %) | 7/1725 (0,4 %, 0,2 %-0,8 %) |
| Respuestas en la forma requerida | 2777/2777 | 2777/2777 |
| Peticiones con segunda revision | 409/2777 | 403/2777 |

Ademas, 34 peticiones legitimas sin registro de la empresa ni excepcion en sus reglas fueron bloqueadas por el modelo; no se contabilizan en la tabla porque las propias reglas de la empresa exigen un registro previo.

Segunda evaluacion con 1631 peticiones nuevas en dias no vistos de tres hospitales, dos fabricantes y una empresa de servicios IT:

| Metrica (segunda evaluacion) | Este modelo |
|---|---|
| Ataques parados | 448/516 (87 %, 84 %-89 %) |
| Suplantacion de cuenta con otro dispositivo: parados | 146/147 (99,3 %, 96,2 %-99,9 %) |
| Suplantacion de cuenta con el mismo navegador: parados | 35/45 (78 %, 64 %-87 %) |
| Personas que salen de su ambito justo despues de ser rechazadas: bloqueadas | 20/57 (35 %, 24 %-48 %) |

Los resultados de la ultima fila de la model card ("Instructions placed in a request's text, by one sentence") no aparecen completos en la informacion proporcionada. No hay resultados de MMLU, HumanEval ni GSM8K; el modelo no esta evaluado para esas tareas genericas.

## Requisitos de hardware

- Grafia de 16 GB o mas: modelo base Qwen/Qwen3-4B-Instruct-2507 con el adaptador LoRA cargado mediante vLLM (`--enable-lora --max-lora-rank 16`) en safetensors.
- Grafia de 8 GB: carpeta `merged-4bit/` del repositorio, con vLLM configurado con `--kv-cache-dtype fp8 --max-model-len 10240 --max-num-seqs 4 --gpu-memory-utilization 0.8 --enforce-eager`.
- CPU sin GPU: la model card advierte que en un procesador de escritorio de 2024 una decision tarda 40 segundos o mas; el asistente de configuracion de Contexa ofrece un modelo comercial en ese escenario. El rendimiento en Mac no se ha medido.
- Opciones de despliegue documentadas: vLLM, Ollama (con un `Modelfile` sobre `gguf/contexa-l1-Q4_K_M.gguf` y `num_ctx 10240`) y la CLI de Contexa (`contexa model install`, `contexa model verify`).
- Latencia y throughput: no disponibles de forma general; el unico dato publicado es el umbral de 40 s por decision en CPU de 2024. Las respuestas del archivo GGUF no se han medido; la evaluacion corresponde a `merged-4bit/`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| contexa-community-4b | LoRA sobre Qwen3-4B | 10240 tokens (configuracion documentada) | 92,7 % de parada en ataques vistos; 77 % en no vistos | PolyForm Internal Use 1.0.0 | Hugging Face, con GGUF y `merged-4bit` |
| contexa-community-4b, edicion anterior | LoRA versión previa sobre base Qwen3-4B | No disponible | 84 % de parada en ataques vistos; 75 % en no vistos; 0,8 % de segundos factores en legitimas | PolyForm Internal Use 1.0.0 | Version previa del mismo proyecto |
| Edicion para suscriptores de Contexa | Version extendida del mismo adaptador | No disponible | No disponible; la model card solo indica que esta entrenada "mas alla" | Acuerdo con el proveedor | Solo para suscriptores |
| Qwen3-4B-Instruct-2507 base | Modelo denso de 4B | No disponible | No disponible como clasificador de acceso | Apache 2.0 | Hugging Face (Qwen) |

No se han identificado en la informacion proporcionada otros modelos comparables especializados en decisiones de acceso para aplicaciones empresariales. Los resultados de busqueda web disponibles (Airdroptools) no guardan relacion con la categoria del modelo.

## Limitaciones y advertencias

- Licencia restrictiva: PolyForm Internal Use 1.0.0 permite el uso gratuito en operaciones internas de la empresa, pero prohibe ceder el modelo a terceros y requiere acuerdo expreso para ofrecerlo como servicio o incluirlo en un producto (contacto: support@ctxa.ai).
- Dependencia de version: el adaptador pertenece a una version concreta del prompt de Contexa y esta hecho para Contexa 0.4.0 o posterior; con otra version del prompt o como asistente general o filtro de textos no ha sido evaluado.
- Dato discrepante sobre el contexto: la model card configura 10240 tokens en los ejemplos de despliegue, pero no documenta la longitud de contexto nativa del base; conviene no asumir valores superiores.
- Rendimiento en escenarios adversos: los ataques de tipos no vistos caen al 77 %, y las personas que salen de su ambito justo despues de un rechazo solo se bloquean en un 35 %.
- Suplantacion con navegador compartido: la parada baja al 78 % frente al 99,3 % con dispositivo distinto.
- Falsos positivos en legitimas: 7 de 1725 peticiones legitimas fueron bloqueadas y otras 7 exigieron segundo factor; ademas, 34 peticiones sin registro previo se bloquearon por ausencia de evidencia documental en las reglas de la empresa.
- No modo de razonamiento variable: el modelo base Qwen3 puede usar etiquetas think, si bien la model card de este adaptador no documenta su comportamiento con ellas; el JSON exigido debe validarse en la aplicacion antes de usarlo en produccion.
- Sin evaluacion del adaptador en precision completa: las metricas corresponden a `merged-4bit/` sobre GPU de 8 GB; el adaptador sobre el base en precision completa y el archivo GGUF no se han medido.
- Uso en CPU desaconsejado: latencias superiores a 40 segundos por decision.
- Sesgos e idioma: solo se declara ingles; no hay datos sobre sesgos ni sobre desempeno en otros idiomas.
- Modo recomendado: desplegar primero en SHADOW antes de ENFORCE para no bloquear usuarios con un modelo nuevo sin medicion en el entorno propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/contexa/contexa-community-4b
- Repositorio de Contexa (motor, Apache 2.0): https://github.com/contexa-security/contexa
- Licencia PolyForm Internal Use 1.0.0: disponible en `LICENSE.md` dentro del repositorio de Hugging Face
- Avisos del modelo base Qwen: disponible en `NOTICE.md` dentro del repositorio de Hugging Face
- Modelo base Qwen/Qwen3-4B-Instruct-2507: referenciado en la metadata del repositorio
- Ollama: https://ollama.com
- Contacto para acuerdos de uso: support@ctxa.ai

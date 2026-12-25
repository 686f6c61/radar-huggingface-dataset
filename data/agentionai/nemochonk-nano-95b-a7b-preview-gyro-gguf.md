# agentionai/NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF es una redistribucion cuantizada en GGUF del modelo Mistral AI NemoChonk-Nano-95B-A7B-Preview, un MoE de 95.192.439.439 parametros totales con aproximadamente 6.7B activos por token y una ventana de contexto declarada de 1M de tokens. La publica el usuario agentionai, que aplica su propio codificador propietario ("Gyro") sobre los expertos enrutados para reducir el peso del checkpoint de 58.0 GB a 27.4 GB (Gyro-M) o 23.2 GB (Gyro-S), a cambio de una ligera perdida de fidelidad frente al GGUF de calidad completa.

Su relevancia ahora mismo es de caracter practico: demuestra una via para servir un modelo MoE de 95B con contexto largo en hardware mas modesto, aproximadamente al doble de velocidad de decodificacion que el fichero sin compresion Gyro. El repo incluye, como ficheros opcionales, un proyector de vision en F16 (3.3 GB) y una cabeza de prediccion multi-token (MTP) en Q6_K (1.8 GB) utilizable como borrador especulativo en los motores que la soportan.

La advertencia critica es de soporte: los ficheros emplean tipos de tensor que el llama.cpp upstream no puede cargar, de modo que solo funcionan en el fork agentionai/Strata desde la release v0.2.40-gyro1, con su motor strata-nemochonk. La licencia es la Mistral 5 Ecosystem Open-Weight License, con restricciones comerciales relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tipo Mistral); el MoE de 95.2B con 6.7B activos es heredado del modelo base |
| Parametros totales | 95.192.439.439 |
| Parametros activos | aproximadamente 6.7B (segun la model card; el nombre de fichero indica A7B) |
| Longitud de contexto | 1M de tokens segun la model card; el ejemplo de despliegue usa --ctx 32768 |
| Tipos de cuantizacion | Gyro-M y Gyro-S (codificacion propietaria de expertos enrutados); MTP en Q6_K con expertos en MXFP4; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como "other") |
| Formato de pesos | GGUF |
| Tamano del repo | 106.4 GB |
| Fichero principal | Gyro-M 27.4 GB (NemoChonk-Nano-95B-A7B-Gyro-M-Fast.gguf); Gyro-S 23.2 GB |
| Ficheros opcionales | proyector de vision F16 3.3 GB; cabeza MTP Q6_K 1.8 GB |
| Referencia de calidad completa | GGUF completo, 58.0 GB |
| Motor requerido | agentionai/Strata v0.2.40-gyro1, engine strata-nemochonk (llama.cpp upstream no lo carga) |
| API | estilo OpenAI (/v1/chat/completions) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI: 95.192.439.439 parametros totales de los que aproximadamente 6.7B se activan por token, lo que reduce el coste de decodificacion respecto a un denso del mismo tamano. El checkpoint base, mistralai/NemoChonk-Nano-95B-A7B-Preview, lleva ademas una cabeza de prediccion multi-token (MTP) que permite emitir tres tokens por adelantado y usarse como borrador especulativo. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion de esta redistribucion es el codificador Gyro, aplicado sobre los expertos enrutados: almacena dichos tensores con un esquema propio que reduce el checkpoint de 58.0 GB a 27.4 GB (Gyro-M) o 23.2 GB (Gyro-S), con una decodificacion aproximadamente 2x mas rapida que el GGUF de calidad completa. La fidelidad se midio mediante divergencia KL media de la distribucion del siguiente token y porcentaje de coincidencia en el token top-1 frente al GGUF completo, en cuatro textos de evaluacion con contexto de 2.048 tokens. Ambas codificaciones se re-codificaron in situ en diciembre de 2026 (Gyro-M el dia 21, con reducciones del 19 al 26% en KLD; Gyro-S el dia 22, del 6 al 10%).

## Capacidades

- Generacion de texto conversacional: la model card la declara con el tag conversational y el motor expone API de chat compatible con OpenAI.
- Razonamiento y generacion de codigo en tareas de agente: existe una evaluacion propia del autor sobre 152 tareas de coding agent, aunque sin detalle de resultados por tarea.
- Prediccion multi-token opcional (MTP): cabeza de 3 tokens por adelantado, utilizable como borrador especulativo en motores compatibles.
- Entrada de imagenes: soportada si se carga el proyector de vision opcional mmproj-Nano-95B-A7B-F16.gguf (3.3 GB), el mismo fichero publicado en el repo AP del autor.
- Contexto largo declarado de hasta 1M de tokens para el modelo base.
- Soporte multilingue: no disponible.
- Tool calling y function calling: no disponible como capacidad verificada para esta cuantizacion; el modelo base no documenta detalle en la informacion disponible.
- Modo de razonamiento explicito o etiquetas think: no disponible.

## Casos de uso

- Asistente de codigo de larga duracion: con hasta 1M de tokens de contexto declarados, el modelo puede mantener en ventana un repositorio completo o el historial largode una sesion de refactorizacion, y con el codificador Gyro-M el coste en memoria cae de 58.0 GB a 27.4 GB. La fidelidad medida en codigo es la mejor de las cuatro categorias (KLD 0.0387 en Gyro-M, 95.7% de coincidencia top-1).
- Agente multi-paso con edicion de ficheros: en la prueba propia del autor sobre 152 tareas de agentes de codigo, Gyro-M y Gyro-S pasaron 132 y 131 tareas respectivamente, frente a 129.5 de media del GGUF de calidad completa, con menos tokens de salida (3.523 y 3.626 frente a 4.258 de media). Es decir, el modelo sirve para pipelines de agente sin degradar la tasa de exito.
- Servicio de chat en produccion con restricciones de VRAM: el servidor strata-nemochonk expone /v1/chat/completions compatible con OpenAI, de modo que se puede sustituir un endpoint existente sin reescribir el cliente; con Gyro-S (23.2 GB) cabe en un unico acelerador consumer de gama alta.
- Ingesta de documentos largos y analisis sobre corpus extensos: la ventana de contexto heredada permite procesar contratos, informes o transcripciones de muchas decenas de miles de tokens sin troceado, escenario donde un MoE activo de 6.7B mantiene un coste por token bajo.
- Despliegue sobre AMD y CPU: la model card confirma pruebas end-to-end en GPU AMD con ROCm 7.2 (gfx1151) y en CPU, lo que lo hace candidato para entornos on-premise sin GPUs NVIDIA.
- Evaluacion de modelos en investigacion: por su naturaleza de cuantizacion experimental, sirve para estudiar el compromiso entre tamano de checkpoint, divergencia KL y rendimiento downstream, con datos de KLD publicados por categoria de texto.
- Asistente multimodal ligero: cargando el proyector F16 de 3.3 GB se anade entrada de imagen, util para descripcion de capturas o lectura de documentos escaneados si el motor soporta la ruta multimodal.
- Inferencia acelerada con MTP: en motores que acepten la cabeza MTP de 1.8 GB como borrador especulativo, puede reducir el numero de pasos de decodificacion; el autor advierte que los datos preliminares son mixtos y dependen del prompt.

## Benchmarks y rendimiento

No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si hay mediciones propias del autor frente al GGUF de calidad completa del mismo modelo, con contexto de 2.048 tokens, misma build y misma maquina.

| Texto de evaluacion | Gyro-M KLD medio | Gyro-M top-1 igual | Gyro-S KLD medio | Gyro-S top-1 igual |
|---|---:|---:|---:|---:|
| Texto general (held out) | 0.0781 | 88.2% | 0.1228 | 85.5% |
| Codigo | 0.0387 | 95.7% | 0.0580 | 94.9% |
| Web | 0.0800 | 87.0% | 0.1424 | 82.8% |
| Fuera de dominio | 0.1209 | 87.2% | 0.2114 | 83.2% |

| Metrica | GGUF calidad completa | Gyro-M | Gyro-S |
|---|---:|---:|---:|
| Peso en disco | 58.0 GB | 27.4 GB | 23.2 GB |
| Velocidad de decodificacion | 1x | aproximadamente 2x | aproximadamente 2x |

| Prueba de agentes de codigo (152 tareas) | Tareas superadas | Tokens de salida medios | Mediana |
|---|---:|---:|---:|
| GGUF calidad completa (media de 2 ejecuciones) | 129.5 | 4.258 | 2.586 |
| Gyro-M (1 ejecucion) | 132 | 3.523 | 2.277 |
| Gyro-S (1 ejecucion) | 131 | 3.626 | 1.954 |

El ruido entre ejecuciones en la prueba de agentes es de unas 8 tareas, por lo que las diferencias de 1 a 2 tareas no son significativas. No se publican cifras de velocidad para la cabeza MTP.

## Requisitos de hardware

- VRAM para los pesos: 27.4 GB con Gyro-M y 23.2 GB con Gyro-S (frente a 58.0 GB del GGUF de calidad completa). Hay que sumar el cache KV del contexto elegido y, en su caso, 3.3 GB del proyector de vision y 1.8 GB de la cabeza MTP.
- GPU recomendadas: no hay datos publicados de VRAM total medida. Por tamano de pesos, Gyro-S (23.2 GB) entra en una GPU consumer de gama alta de 24 GB, como una RTX 4090, solo con margen muy justo para pesos y dejando poco o ningun espacio para cache KV en contextos largos; para contextos de decenas de miles de tokens conviene una GPU de 48 GB o superior (A6000, L40S, A100 80GB, H100).
- Soporte probado: GPU AMD con ROCm 7.2 (gfx1151) y CPU, confirmados end-to-end por el autor. Las builds para NVIDIA CUDA 12 y CUDA 13 compilan en CI pero no se han ejecutado en una GPU NVIDIA; el autor pide reportes en GitHub Issues.
- Despliegue: exclusivamente con el fork agentionai/Strata v0.2.40-gyro1 y su motor strata-nemochonk (binarios precompilados Linux x86_64 para CUDA 13, CUDA 12 y ROCm 7.2). llama.cpp upstream no carga estos tipos de tensor; con llama.cpp hay que usar el GGUF de calidad completa del mismo autor.
- Latencia y throughput: unicos datos publicados, decodificacion aproximadamente 2x mas rapida que el GGUF de calidad completa en la maquina de medida del autor, indicada como "mas rapida" pero sin tokens por segundo absolutos. El autor menciona que hay informes tempranos de usuarios con ganancias modestas o incluso ralentizaciones al usar la cabeza MTP segun el prompt y el motor.
- Compatibilidad MTP: ningun motor soporta todavia la cabeza MTP junto con Gyro-S; el autor recomienda usar Gyro-S sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF (Gyro-M/S) | 95.2B totales, ~6.7B activos | 1M (declarado) | 2x velocidad de decodificacion que el GGUF completo; KLD 0.0387-0.2114 segun categoria | mistral-5-ecosystem-open-weight | Hugging Face, requiere fork Strata |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (calidad completa) | 95.2B totales, ~6.7B activos | 1M (declarado) | Referencia de calidad; 58.0 GB | mistral-5-ecosystem-open-weight | Hugging Face, compatible con llama.cpp upstream |
| NemoChonk-Nano-95B-A7B-Preview-AP-GGUF | 95.2B totales, ~6.7B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face, mismo autor |
| Modelo base Mistral AI NemoChonk-Nano-95B-A7B-Preview | 95.2B totales, ~6.7B activos | 1M segun la model card del derivado | no publicado en esta informacion | no disponible en la informacion | Hugging Face (mistralai) |

No se dispone de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Soporte de runtime muy restringido: Gyro-M y Gyro-S solo se cargan en el fork agentionai/Strata v0.2.40-gyro1 con el motor strata-nemochonk; llama.cpp upstream falla al cargarlos. El fork es un proyecto de terceros con una unica release relevante.
- La ruta NVIDIA CUDA (12 y 13) solo ha compilado en CI, sin ejecuciones confirmadas en GPU NVIDIA. Cualquier uso en produccion sobre NVIDIA es, hoy, no validado.
- Perdida de fidelidad cuantificada: la divergencia KL frente al GGUF completo llega a 0.2114 en Gyro-S sobre texto fuera de dominio, con coincidencia top-1 del 83.2%; no es una cuantizacion sin perdida y puede afectar a tareas sensibles.
- Cifras de rendimiento con muestra pequena: la prueba de agentes se hizo con 1 ejecucion por variante Gyro frente a 2 del modelo completo, con ruido de unas 8 tareas; no permite concluir mejoras.
- Sin datos publicados de la cabeza MTP; el propio autor advierte de ralentizaciones en algunos prompts y de que Gyro-S no la soporta todavia.
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License exige licencia comercial separada de Mistral AI para operadores de Model-as-a-Service y para empresas con mas de 1.000 millones de dolares de facturacion. Ademas, la nota de copyright y permiso debe acompanar a cualquier copia.
- Procedencia y trazabilidad: los ficheros Gyro se re-codificaron in situ hasta en dos ocasiones (21 y 22 de diciembre de 2026) manteniendo nombre y tamano, por lo que un mismo identificador de fichero puede corresponder a pesos distintos segun el momento de la descarga; las versiones anteriores solo quedan en el historial del repo.
- Idiomas soportados no documentados, lo que limita la evaluacion del comportamiento fuera del ingles.
- Tamano de repo de 106.4 GB: el autor aloja multiples variantes y ficheros opcionales, lo que complica descargas selectivas y el uso en entornos con cuota de disco.
- No hay informacion disponible sobre sesgos, alucinacion o seguridad del modelo base en la documentacion facilitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF
- GGUF de calidad completa: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Repo AP (proyector de vision): https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-AP-GGUF
- Fork Strata, release v0.2.40-gyro1: https://github.com/agentionai/Strata/releases/tag/v0.2.40-gyro1
- Documentacion de Gyro: https://github.com/agentionai/Strata/blob/v0.2.40-gyro1/docs/GYRO.md
- Issues del fork: https://github.com/agentionai/Strata/issues
- Sitio del autor: https://www.agention.ai/
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Licencia (en el repo): LICENSE.md

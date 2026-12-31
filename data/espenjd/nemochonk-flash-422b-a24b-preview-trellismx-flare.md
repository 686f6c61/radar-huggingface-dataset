# EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE

## Resumen

NemoChonk-Flash 422B TrellisMX for HyperFlare es un paquete de inferencia listo para ejecutar derivado de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo Mixture of Experts (MoE) multimodal de 422.000 millones de parametros totales y 24.000 millones activos, desarrollado por Mistral. El paquete lo publica EspenJD en Hugging Face e incluye los pesos cuantizados en formato TrellisMX, kernels compilados, CUDA graphs y el servidor Flare en una unica carpeta, sin necesidad de Python, PyTorch ni el toolkit de CUDA.

La relevancia de esta publicacion radica en que comprime un modelo de 422B en 179,3 GB de repositorio y lo hace ejecutable sobre dos GPU de consumo profesional (RTX PRO 6000 Blackwell de 96 GB) con tensor parallelism de grado 2, manteniendo una calidad casi identica a la del modelo original segun las metricas KL y de tareas que reporta el autor. Ademas, el paquete aprovecha decodificacion especulativa (drafter activado), alcanzando entre 121 y 640 tokens por segundo segun el numero de peticiones concurrentes, y soporta ventanas de contexto de hasta 1,57 millones de tokens en cache KV.

El modelo resuelve el problema de desplegar un MoE extenso y multimodal (image-text-to-text) en infraestructura que no puede permitirse H100 o clusters completos, a cambio de atarse al runtime propietario Flare/HyperFlare, ya que Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, base Mistral; paquete cuantizado TrellisMX con decodificacion especulativa y tensor parallelism |
| Parametros totales | 422.000 millones (422B, segun el nombre del modelo) |
| Parametros activos | 24.000 millones (24B, segun el nombre del modelo) |
| Longitud de contexto | Hasta 1,57 millones de tokens de cache KV, mas 0,26 millones adicionales mientras no se esta leyendo un prompt |
| Tipos de cuantizacion | TrellisMX (formato propio); no se detallan niveles (4-bit, 8-bit, etc.) en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (Mistral 5 Ecosystem Open-Weight License, 2026 - Mistral) |
| Formato de pesos | Paquete propietario TrellisMX para HyperFlare/Flare (no safetensors ni GGUF); revision `gb202-tp2` de 178 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral con 422B de parametros totales y 24B activos, capacitado para tareas image-text-to-text. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, los detalles de la arquitectura interna ni si hubo RLHF o DPO; esa informacion no esta disponible en el material proporcionado.

Lo que si se documenta es el proceso de cuantizacion y empaquetado: los pesos cuantizados en TrellisMX se generaron antes del build y se publican por separado en el repositorio `EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX`. El paquete final anade kernels compilados, CUDA graphs y el servidor Flare, y esta orientado a GB202 (Blackwell), con tensor parallelism de 2 vias sobre dos RTX PRO 6000 de 96 GB. Destaca el uso de decodificacion especulativa mediante un drafter activado por defecto, que mejora especialmente la generacion de codigo (reportan 171 tokens/s en una web de 55.000 tokens). Tambien se menciona una revision previa de los mismos pesos que localizo codigos ocultos en textos de 107K, 231K, 562K y 945K tokens.

## Capacidades

- Generacion de texto y razonamiento de nivel alto: el pack reporta un 90,0 % de media en cinco tareas frente al 89,9 % del original.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Function calling y tool calling: BFCL live (un turno) con 77,8 % frente a 75,2 % del original; tool-eval-bench con 95/100 puntos.
- Seguimiento de instrucciones en modo estricto: IFEval con 94,3 %.
- Conocimiento general: MMLU-Pro (muestra de todas las materias) con 91,0 %.
- Razonamiento cientifico: GPQA Diamond con 90,4 %.
- Programacion competitiva: LiveCodeBench (AtCoder 2025) con 96,4 %.
- Matematicas: GSM8K completo (1.319 problemas, temperatura 0) con 97,9 %.
- Recuperacion de informacion en contexto muy largo: encontro codigos ocultos en textos de hasta 945K tokens y respondio 500 de 500 consultas de 8K de contexto.
- Decodificacion especulativa (drafter) integrada para acelerar la generacion.
- Soporte de paralelismo tensorial de grado 2 (dos GPU).
- Etiquetas think / modo de razonamiento con "high reasoning effort" (mencionado en los tests).
- Multiidioma: no disponible en la informacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy extensos gracias a la cache KV de 1,57 millones de tokens y a la lectura de prompts a unos 8.000 tokens/s (un prompt de 128K se procesa en 16 s), lo que permite inyectar conocimiento de producto o historial de soporte sin truncar.
- Generacion de codigo en produccion: con un 96,4 % en LiveCodeBench y decodificacion especulativa que favorece el codigo (el autor observa 171 tokens/s escribiendo una web de 55.000 tokens), encaja en pipelines de asistencia de codigo y revision automatica de PRs.
- Agentes con tool calling: el 77,8 % en BFCL live y los 95/100 de tool-eval-bench permiten construir agentes que encadenan llamadas a herramientas y APIs en escenarios de un turno y multi-paso.
- Analisis de documentos extensos (contratos, expedientes, libros tecnicos): la ventana efectiva permite procesar textos de 100K-900K tokens; el pack demostro recuperar hechos y codigos en documentos de hasta 945K tokens.
- Razonamiento cientifico y tecnico asistido: con 90,4 % en GPQA Diamond y 91,0 % en MMLU-Pro, es apto para ayuda en revision de articulos, analisis de datos y consultas tecnicas especializadas.
- Informes y contenidos long-form: la combinacion de contexto largo y throughput alto (hasta 640 tokens/s con 8 peticiones concurrentes) lo hace util para generar documentacion extensa o resumenes de corpus amplios.
- Sistemas multimodales image-text-to-text: la pipeline declarada lo habilita para tareas que combinan imagen y texto (descripcion, VQA, extraccion de informacion de documentos escaneados), aunque la model card no detalla metricas especificas de vision.
- Evaluacion e investigacion sobre cuantizacion: el paquete incluye TESTS.md con KL divergencias y comparativas frente al original, utiles como estudio de caso de impacto de cuantizacion en MoE.

## Benchmarks y rendimiento

Calidad frente al modelo original (pesos de esta cuantizacion comparados token a token):

| Comparacion | Tokens | KL media (IC 95 %) | KL mediana | Mismo top token |
|---|---:|---:|---:|---:|
| Respuestas del original, servidor real (muestra, cota inferior) | 21.000 | 0,0178 (0,0140-0,0219) | 0,0003 | 96,2 % |
| Respuestas del original, solo pesos | 134.415 | 0,0157 (0,0124-0,0193) | 0,0003 | 96,7 % |
| Articulos de Wikipedia, solo pesos | 40.940 | 0,0476 (0,0433-0,0523) | 0,0135 | 92,1 % |
| Prompts y listas de herramientas, solo pesos | 68.341 | 0,49 (0,46-0,52) | 0,0658 | 76,3 % |

Perplejidad de las respuestas: 1,44 en el original y 1,46 en esta cuantizacion.

Tareas comparadas con el original (mismo conjunto de preguntas, high reasoning effort, temperatura 1):

| Tarea | Preguntas | Esta cuantizacion | Original | Diferencia (IC 95 %) |
|---|---:|---:|---:|---:|
| Tool calls (BFCL live, un turno) | 500 | 77,8 % | 75,2 % | +2,6 (+0,4 a +4,8) |
| Seguimiento de instrucciones (IFEval strict) | 541 | 94,3 % | 93,9 % | +0,4 (-1,5 a +2,2) |
| Conocimiento (MMLU-Pro, muestra) | 600 | 91,0 % | 90,5 % | +0,5 (-1,0 a +2,2) |
| Ciencia (GPQA Diamond) | 198 | 90,4 % | 92,4 % | -2,0 (-5,1 a +1,0) |
| Programacion (LiveCodeBench, AtCoder 2025) | 112 | 96,4 % | 97,3 % | -0,9 (-4,5 a +2,7) |
| Media de las cinco | 1.951 | 90,0 % | 89,9 % | +0,1 (-1,1 a +1,3) |

Comprobaciones solo de esta cuantizacion (sin comparacion con el original):

| Comprobacion | Resultado |
|---|---|
| GSM8K, 1.319 problemas, temperatura 0 | 97,9 % (IC 95 % 96,9-98,5 %) |
| Tool calls, 92 escenarios (tool-eval-bench) | 95 de 100 puntos |
| Tres hechos y una suma sobre texto de 8K, 500 veces | 500 de 500 correctos |
| Cinco codigos ocultos en textos de 107K, 231K, 562K y 945K tokens | todos encontrados |

Throughput (tokens/s por peticion, sumando todas las peticiones):

| Contexto por peticion | 1 peticion | 4 peticiones | 8 peticiones |
|---:|---:|---:|---:|
| Vacio | 121 | 434 | 640 |
| 16K | 120 | 387 | 585 |
| 64K | 121 | 360 | 512 |
| 128K | 122 | 355 | 556 |

## Requisitos de hardware

- El paquete documentado esta dimensionado para Linux x86-64 con 2 x RTX PRO 6000 Blackwell 96 GB (tensor parallelism de 2 vias). El autor indica que lo probo con una Workstation Edition (450 W) y una Max-Q (325 W); dos tarjetas iguales no estan probadas.
- Tamano del paquete en disco: 178 GB de pesos (repositorio de 179,3 GB). No cabe en una GPU consumer de 24 GB ni en configuraciones de 40-48 GB.
- No cabe en consumer GPU (RTX 4090, 5090, etc.) por la capacidad de VRAM requerida; requiere GPU de datacenter o workstation profesional.
- VRAM estimada para inferencia: no disponible como cifra explicita; el paquete se ejecuta en 2 x 96 GB = 192 GB de VRAM, con 1,57 millones de tokens de cache KV mas 0,26 millones adicionales.
- Motores de despliegue: unicamente HyperFlare/Flare (servidor incluido en la carpeta; Flare 0.8.0 funciona con el paquete). Transformers, vLLM, SGLang y llama.cpp no soportan este formato.
- Latencia y throughput: lectura de prompts a unos 8.000 tokens/s (64K en 8 s, 128K en 16 s); decodificacion entre 121 y 640 tokens/s segun concurrencia y contexto; generacion de codigo hasta 171 tokens/s con drafter activo.
- Opciones de cuantizacion alternativas: los pesos cuantizados antes del build estan en el repositorio TrellisMX, pero no se describen otros formatos ni cuantizaciones compatibles con motores populares.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de otros MoE multimodales en la informacion proporcionada, por lo que la comparativa se limita a rasgos cualitativos frente al modelo original:

| Aspecto | Este paquete (TrellisMX HF) | mistralai/NemoChonk-Flash-422B-A24B-Preview |
|---|---|---|
| Parametros | 422B totales / 24B activos | 422B totales / 24B activos |
| Contexto declarado | Cache KV de 1,57M tokens | No disponible en la informacion |
| Calidad | KL 0,0178 y 90,0 % de media frente al original | Referencia (perplejidad 1,44) |
| Licencia | Mistral 5 Ecosystem Open-Weight License | Mistral 5 Ecosystem Open-Weight License |
| Formato y motores | Paquete TrellisMX para HyperFlare/Flare | Original para API de Mistral; otros formatos no detallados |
| Requisitos | 2 x RTX PRO 6000 96 GB (192 GB VRAM) | Ejecutado via API de Mistral en los tests |
| Disponibilidad | Repositorio con 0 descargas y 0 likes | Disponible en Hugging Face |

No se han publicado resultados de comparativa con modelos de la competencia en la informacion disponible.

## Limitaciones y advertencias

- Formato propietario: no se puede cargar con Transformers, vLLM, SGLang ni llama.cpp; obliga a depender de Flare/HyperFlare.
- Hardware muy especifico: probado solo con una Workstation Edition y una Max-Q de RTX PRO 6000 Blackwell; dos tarjetas iguales no estan verificadas y el rendimiento puede variar.
- Licencia: la Mistral 5 Ecosystem Open-Weight License exige licencia separada a Mistral para negocios de model-as-a-service y para empresas con mas de 1.000 millones de dolares de ingresos en 12 meses (seccion 2).
- La comparacion frente al original se hizo con la API de Mistral, que no tiene `min_p`, por lo que esta cuantizacion uso `min_p` en 0 en lugar de su valor por defecto 0,005; las diferencias podrian no ser estrictamente equivalentes.
- La ventaja en tool calls (+2,6) no debe interpretarse como superioridad: el propio autor indica que dos tercios de las diferencias se deben a redaccion o valores opcionales donde el checker es estricto.
- El test de calidad tiene sensibilidad limitada: detectaria una perdida media de unos 2 puntos, pero no de 1 punto; los conjuntos individuales son menos precisos (GPQA Diamond tiene un IC de -5,1 a +1,0).
- Perdida notable en prompts y listas de herramientas (KL 0,49, mismo top token solo en 76,3 %), aunque el impacto practico en las tareas evaluadas parece pequeno.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; aplican los riesgos propios de un modelo de 422B sin analisis publicado en la informacion disponible.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingue verificado.
- Calidad en vision: la pipeline es image-text-to-text pero no se publican metricas de vision.
- Estado de publicacion preliminar (Preview): el modelo y el paquete estan en revision preview y el paquete acumula 0 descargas.

## Enlaces

- Hugging Face (paquete HyperFlare): https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Pesos cuantizados pre-build (TrellisMX): https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX
- Instrucciones de ejecucion de la revision `gb202-tp2`: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE/blob/gb202-tp2/README.md
- Licencia: LICENSE.md en el repositorio del paquete (Mistral 5 Ecosystem Open-Weight License)
- Creditos: CREDITS.md en el repositorio del paquete
- Detalles de los tests: TESTS.md en el repositorio del paquete

# bingqingzhang/BenthicSage-Qwen3.5-9B-LoRA

## Resumen

BenthicSage Qwen3.5-9B es un adaptador LoRA para el modelo vision-lenguaje Qwen/Qwen3.5-9B, especializado en el analisis de imagenes bentonicas de arrecifes de coral. Lo desarrolla bingqingzhang y se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con el esquema de clasificacion CATAMI v1.4 que cubre seis tareas de monitorizacion bentonica: identificacion de habitat, cobertura bentonica, presencia de organismos, deteccion de fauna, salud coralina e identificacion de corales.

El modelo resuelve un problema concreto: los modelos vision-lenguaje de proposito general no han aprendido el vocabulario taxonomico CATAMI y, en evaluacion zero-shot, apenas devuelven rutas de etiqueta validas. BenthicSage adapta el modelo base para que responda con etiquetas CATAMI correctas en lugar de descripciones genericas. Se distribuye como adaptador PEFT (0,2 GB) que debe fusionarse con el modelo base Qwen3.5-9B antes de servirse; tambien existe una version con pesos fusionados.

La relevancia actual reside en su aplicacion a la ecologia marina: automatiza tareas de anotacion que tradicionalmente requieren especialistas, con mejoras sustanciales frente al modelo base en todas las tareas evaluadas. La licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (adaptador LoRA sobre Qwen/Qwen3.5-9B) |
| Parametros totales | 9B (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | secuencias de entrenamiento de hasta 10.240 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA aplicado sobre el modelo vision-lenguaje Qwen3.5-9B. El adaptador se entrena con rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales del modelo de lenguaje y del codificador de vision; el proyector multimodal permanece congelado. El entrenamiento usa el split de Benthic-VLBench con 42.526 peticiones (cobertura bentonica y peticiones agrupadas de multiples preguntas), durante 3 epocas con tasa de aprendizaje 1e-4, schedule coseno, 3% de warm-up, batch global de 32 sobre 2 GPUs, precision bf16 y semilla 42.

Las imagenes de entrada se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens. El entrenamiento se realiza con modo thinking desactivado. El framework empleado es LLaMA-Factory con una configuracion versionada (vlb_q35_9b.yaml). La innovacion principal no es arquitectonica sino de dominio: la alineacion del espacio de respuestas del modelo con el esquema taxonomico CATAMI v1.4, lo que convierte un modelo generalista en un anotador con vocabulario controlado.

## Capacidades

- Analisis de imagenes bentonicas con respuestas en formato de etiquetas CATAMI v1.4.
- Identificacion de habitat a partir de imagenes de fondo marino.
- Estimacion de cobertura bentonica en nivel mayor y fino.
- Deteccion de presencia de organismos (occurrence).
- Deteccion y conteo de fauna bentonica.
- Evaluacion de salud coralina (estado de salud y forma).
- Identificacion de genero de coral.
- Procesamiento de conversaciones de un unico turno de usuario con la imagen primero y el texto de la peticion despues.
- Decodificacion greedy con modo thinking desactivado (configuracion recomendada por el autor).
- Capacidades multilingues limitadas al ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Monitorizacion de arrecifes a escala: el modelo permite procesar lotes de imagenes de transectos y obtener etiquetas CATAMI de cobertura bentonica de forma automatica, reduciendo el trabajo manual de anotacion por especialistas. Es adecuado porque el adaptador fue entrenado especificamente sobre ese esquema taxonomico.
- Inventario de biodiversidad bentonica: a partir de imagenes de cuadrantes se obtiene la presencia de organismos y el conteo de fauna, util para estudios de riqueza y abundancia. La tarea de presencia de organismos alcanza balanced accuracy de 0,860.
- Evaluacion de salud de corales: el modelo clasifica el estado de salud y la forma coralina (macro-F1 de 0,854 en estado de salud y 0,873 de exactitud en forma), lo que permite detectar senales de blanqueamiento o enfermedad en campanas de seguimiento.
- Identificacion taxonomica asistida: con una exactitud de genero de 0,701, sirve como primera pasada para etiquetar generos de coral y priorizar la revision de expertos, acelerando la curacion de catalogos.
- Clasificacion de habitat para cartografia marina: la identificacion de habitat alcanza 0,818 de exactitud, suficiente para generar mapas preliminares de unidades bentonicas a partir de imagenes georreferenciadas.
- Integracion en pipelines de investigacion: al fusionarse con Qwen3.5-9B y servirse con vLLM, puede desplegarse como servicio de inferencia por lotes para proyectos de ecologia marina que necesiten procesar miles de imagenes con un unico endpoint.
- Docencia y formacion de anotadores: el modelo puede generar etiquetas de referencia que sirvan como material de entrenamiento o validacion cruzada en programas de capacitacion de anotadores CATAMI.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench, con estimaciones puntuales e intervalos bootstrap del 95% (10.000 remuestreos). Z0 corresponde al modelo base sin ajuste con las mismas peticiones.

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,818 [0,782; 0,852] | 0,006 [0,000; 0,015] |
| Identificacion de habitat | macro-F1 | 0,828 [0,786; 0,866] | 0,027 [0,000; 0,069] |
| Cobertura bentonica | accuracy nivel mayor | 0,792 [0,750; 0,828] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | accuracy nivel fino | 0,480 [0,404; 0,559] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1 nivel mayor | 0,507 [0,467; 0,543] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1 nivel fino | 0,321 [0,285; 0,352] | 0,000 [0,000; 0,000] |
| Presencia de organismos | balanced accuracy | 0,860 [0,828; 0,891] | 0,696 [0,661; 0,729] |
| Presencia de organismos | macro-F1 | 0,852 [0,795; 0,880] | 0,621 [0,549; 0,670] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,303 [0,236; 0,381] | 0,225 [0,165; 0,293] |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,651 [0,509; 0,818] | 0,970 [0,776; 1,202] |
| Salud coralina | macro-F1 estado de salud | 0,854 [0,817; 0,883] | 0,210 [0,180; 0,241] |
| Salud coralina | accuracy de forma | 0,873 [0,822; 0,920] | 0,004 [0,000; 0,015] |
| Identificacion de coral | accuracy de genero | 0,701 [0,626; 0,775] | 0,188 [0,126; 0,253] |
| Identificacion de coral | macro-F1 de genero | 0,638 [0,539; 0,724] | 0,141 [0,096; 0,184] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 9B en bf16 requiere del orden de 18 GB solo para pesos, mas el coste de activaciones y del codificador de vision; la cuantizacion a 8 o 4 bits reduciria ese requisito, pero no se documentan opciones de cuantizacion.
- GPU recomendadas: el entrenamiento se realizo sobre 2 GPUs con batch global 32 en bf16; para inferencia se recomienda al menos una GPU con 24 GB o mas (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16 o con cuantizacion, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: el autor documenta fusion del adaptador con LLaMA-Factory y servicio con vLLM (scripts/serve_vllm.sh). Otras opciones como llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-9B | 9B | 10.240 tokens (entrenamiento) | Vision-lenguaje especializado en bentos y CATAMI | apache-2.0 | Adaptador LoRA y pesos fusionados en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Vision-lenguaje generalista | apache-2.0 | Hugging Face |
| Otros modelos de la coleccion BenthicSage | no disponible | no disponible | Variantes del mismo benchmark sobre otras bases | no disponible | Coleccion en Hugging Face |
| Modelos vision-lenguaje generalistas de tamano similar | no disponible | no disponible | Vision-lenguaje generalista | variable | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles y sobre el vocabulario CATAMI v1.4; fuera de ese dominio sus respuestas no estan calibradas.
- La cobertura bentonica en nivel fino es la tarea mas debil (accuracy 0,480 y macro-F1 0,321), por lo que las etiquetas de grano fino deben tratarse con cautela.
- La deteccion de fauna presenta un F1 a IoU 0,5 de solo 0,303, lo que limita su uso en conteos automatizados sin revision humana.
- Riesgo de alucinacion: el modelo puede devolver rutas CATAMI plausibles pero incorrectas; se recomienda validacion por expertos en flujos de produccion.
- El adaptador no incluye los pesos del modelo base; es necesario descargar Qwen/Qwen3.5-9B y fusionarlo, lo que anade complejidad al despliegue.
- La configuracion recomendada es decodificacion greedy con thinking desactivado y una sola vuelta de usuario; no se documenta soporte para conversaciones multi-turno ni para tool calling.
- Los datos de entrenamiento conservan sus propias licencias, que pueden imponer restricciones adicionales al uso comercial del modelo ajustado; conviene revisar la ficha del dataset Benthic-VLBench.
- No se documentan opciones de cuantizacion ni requisitos de VRAM, lo que dificulta la planificacion de despliegues en hardware limitado.
- El paper asociado aun no esta disponible, por lo que la citation y la validacion externa de los resultados estan pendientes.

## Enlaces

- Modelo LoRA en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B-LoRA
- Pesos fusionados: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Repositorio de codigo: https://github.com/bingqingzhang/BenthicSage
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/bingqingzhang/benthicsage-6b13726ddf931a582625944a
- Paper: pendiente de publicacion (enlace por confirmar)

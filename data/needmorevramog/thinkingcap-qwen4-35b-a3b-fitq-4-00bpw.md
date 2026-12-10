# needmorevramog/ThinkingCap-Qwen4-35B-A3B-FITQ-4.00bpw

## Resumen

ThinkingCap-Qwen4-35B-A3B-FITQ-4.00bpw es una cuantizacion del checkpoint BF16 ThinkingCap-Qwen4-35B-A3B, desarrollado por BottleCap AI y publicado en formato FITQ por el usuario needmorevramog. Se trata de un modelo de arquitectura MoE (mezcla de expertos) derivado de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos de gran capacidad pero bajo coste computacional por inferencia. El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales de imagen y texto.

La relevancia de esta ficha concreta reside en la cuantizacion: FITQ 1.0 aplica precision mixta basada en sensibilidad con un objetivo de 4,00 bits por peso (bpw) en los pesos del decodificador y una tabla de embeddings n-grama de 8 bits, reduciendo el checkpoint a un unico fichero de 40,04 GB. Segun el autor, la cuantizacion mantiene un 95,18% de acuerdo Top-1 con el modelo BF16 de referencia y un KLD medio de 0,042737 nats/token sobre 123.214 posiciones evaluadas.

El modelo base esta pensado para conversacion, razonamiento con modo thinking y tareas multimodales. La licencia Apache 2.0 del checkpoint original se mantiene en esta release cuantizada. No se dispone de informacion publica sobre el numero de descargas ni sobre resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, familia Qwen4 |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 a 4,00 bpw con precision mixta basada en sensibilidad; embeddings n-grama a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (FITQ 1.0); requiere runtime compatible con FITQ y Qwen4-35B-A3B |
| Tamano del fichero | 40,04 GB |
| Calibracion | 625 x 2.048 tokens (128 filas base sin romper, 497 filas de cobertura de expertos) |
| Integridad | 33.166 tensores verificados; sidecar SHA-256 incluido |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La informacion disponible no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion exacta del dataset de entrenamiento del modelo base; tampoco se especifica si se aplicaron fases de RLHF o DPO. El pipeline image-text-to-text confirma que el modelo incorpora capacidad de procesamiento de imagen ademas de texto.

La cuantizacion FITQ 1.0 aplicada por needmorevramog utiliza precision mixta guiada por sensibilidad: asigna distintos niveles de bits a los tensores en funcion de su impacto en la salida, con un objetivo medio de 4,00 bpw para los pesos del decodificador y una tabla de embeddings n-grama a 8 bits. La calibracion se realizo con 625 secuencias de 2.048 tokens, reutilizando la mezcla de prompts original de Qwen4 y generando nuevas respuestas con el GGUF BF16 de ThinkingCap en modo thinking activado y desactivado. El proceso convirtio el checkpoint BF16 en safetensors y verifico 33.166 tensores, publicando un sidecar SHA-256 para validar la integridad de la descarga.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato conversational.
- Razonamiento con modo thinking: la model card menciona explicitamente el uso de thinking on y off durante la calibracion, lo que indica soporte de etiquetas think para razonamiento extendido.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de comprension visual y respuesta multimodal.
- Capacidad de mezcla de expertos con 3B parametros activos, orientada a un buen equilibrio entre calidad y coste de inferencia.
- Soporte de cuantizacion FITQ con runtime compatible, pensado para despliegue con menor huella de memoria que el BF16 original.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o capacidades de audio en la documentacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede gestionar dialogos multi-turno combinando texto e imagen, adecuado para interfaces de atencion al cliente que reciben capturas, documentos escaneados o fotografias junto a la consulta.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de facturas, formularios o graficos, integrandose en pipelines de digitalizacion y validacion.
- Razonamiento con modo thinking para tareas complejas: activando el modo de razonamiento extendido se puede emplear en resolucion de problemas de varios pasos, planificacion o analisis tecnico donde interesa una cadena de pensamiento explicita.
- Despliegue en hardware con memoria limitada: la cuantizacion a 4,00 bpw y 40,04 GB permite ejecutar un modelo MoE de 35B en entornos donde el BF16 no cabria, manteniendo un 95,18% de acuerdo Top-1 con la referencia.
- Generacion asistida en entornos de investigacion: util para experimentar con modelos MoE multimodales y comparar el impacto de la cuantizacion FITQ frente al checkpoint BF16 en tareas de generacion.
- Prototipado de aplicaciones de vision-lenguaje: la combinacion de imagen y texto con bajo coste por token activo facilita iterar en demos de captioning, VQA o descripcion de escenas sin infraestructura de gran escala.
- Evaluacion de tecnicas de cuantizacion: el propio modelo sirve como caso de estudio para medir KLD, perplejidad y tasa de flips de alta confianza frente al original, util en lineas de investigacion sobre compresion de modelos.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Si aporta metricas de fidelidad de la cuantizacion frente al BF16 de referencia sobre 123.214 posiciones de tokens de asistente en 173 filas reservadas:

| Metrica | Resultado |
|---|---:|
| Acuerdo Top-1 | 95,18% |
| Acuerdo Top-5 | 99,87% |
| KLD media | 0,042737 nats/token |
| Perplejidad FITQ | 1,3745 |
| Perplejidad BF16 | 1,3438 |
| Incremento de perplejidad | +2,29% |
| Flips de alta confianza | 0,206% (181 de 88.071 posiciones con probabilidad BF16 >= 90%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Huella en disco: 40,04 GB para el fichero `.fitq` unico, mas el sidecar SHA-256.
- VRAM estimada para inferencia: al tratarse de un MoE con 3B parametros activos y pesos a 4,00 bpw, la memoria necesaria depende del runtime; como referencia, el fichero completo ocupa 40,04 GB, por lo que se requiere al menos esa cantidad de memoria o descarga parcial segun el runtime FITQ.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de checkpoint, encaja en GPU profesionales con 48 GB o mas (A6000, L40S, A100 80 GB, H100) y previsiblemente en configuraciones consumer de 24 GB solo si el runtime permite carga por capas o descarga dinamica de expertos, aspecto no confirmado.
- Opciones de despliegue: runtime compatible con FITQ que soporte Qwen4-35B-A3B. No se indica soporte de vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-FITQ-4.00bpw | 35B | 3B | no disponible | Apache 2.0 | `.fitq` | Cuantizacion 4,00 bpw, 40,04 GB |
| ThinkingCap-Qwen4-35B-A3B (BF16) | 35B | 3B | no disponible | Apache 2.0 | safetensors | Checkpoint original, mayor huella de memoria |
| Modelos Qwen4 MoE de 35B-A3B (variantes) | 35B | 3B | no disponible | segun variante | varios | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento de terceros que permitan una comparativa cuantitativa fiable con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: +2,29% de perplejidad y un 0,206% de flips de alta confianza frente al BF16, lo que puede afectar a tareas sensibles a la precision token a token.
- El formato `.fitq` requiere un runtime especifico compatible con FITQ y Qwen4-35B-A3B; no es un GGUF ni un safetensors estandar, lo que limita la portabilidad a herramientas convencionales.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset ni idiomas soportados del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad factica en la informacion disponible.
- El modelo base es un derivado de Qwen4 publicado por BottleCap AI; conviene verificar el cumplimiento de la licencia Apache 2.0 en el uso comercial, incluida la atribucion correspondiente.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se especifica la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas sin pruebas previas.
- La verificacion de integridad mediante SHA-256 es recomendable antes de cualquier despliegue, dado el tamano del fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/needmorevramog/ThinkingCap-Qwen4-35B-A3B-FITQ-4.00bpw
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Formato y herramientas FITQ: https://github.com/Morrowmake/fitq

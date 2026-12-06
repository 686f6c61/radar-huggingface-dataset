# chenyumo/moziAI-35B-Qwen3.6-A3B-Ornith

## Resumen

MoziAier-35B V4.0 es una compilacion cuantizada de despliegue local del modelo base Qwen4-35B-A3B, un MoE de Alibaba Qwen con 35B parametros totales, 3B activos por token y 256 expertos. El autor, chenyumo (bajo la marca MoziAier), no entrena pesos nuevos: aplica cuantizacion hibrida por niveles (guiada por calibracion imatrix) y anade una capa de protocolo escrita directamente en la plantilla de chat. El resultado es un unico archivo GGUF de 24,68 GiB que carga con unos 16,5 GiB de VRAM y el resto en memoria del sistema.

La propuesta central es ejecutar un MoE de clase 35B en una GPU de consumo de 20 GB manteniendo contexto largo: 256K por defecto, 512K medido y un techo nativo de 1M tokens. Incorpora proyector de vision, decodificacion especulativa MTP integrada en el propio GGUF (activa por defecto) y un protocolo de razonamiento en tres niveles con recuperacion activa y autocorreccion en bucle.

Es relevante porque demuestra un patron de empaquetado: pesos en PTQ puro mas comportamiento inyectado via plantilla, con licencia Apache-2.0 heredada del base y uso comercial libre. La contrapartida es que las capacidades del protocolo no estan en los pesos, por lo que su fiabilidad depende enteramente de la plantilla y del motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 256 expertos |
| Parametros totales | 56.376.690.560 (segun safetensors del repo); el autor declara 35B en la nomenclatura del base |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M nativo; 256K por defecto de fabrica; 512K medido y funcional |
| Tipos de cuantizacion | Hibrida por niveles (MoziSmartBit) guiada por imatrix; KV cache en q4_0 |
| Idiomas soportados | en, zh (cobertura multilingue heredada del base, no evaluada por el autor) |
| Licencia | other (el autor declara uso comercial libre; base Apache-2.0) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo principal | 24,68 GiB (24,02 GiB de pesos efectivos) |
| VRAM en carga | 16,49~16,64 GiB a 256K; 17,99 GiB a 512K |
| Vision | Proyector de vision incluido |
| Decodificacion especulativa | MTP integrada en el GGUF, activa por defecto |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 256 expertos con 3B parametros activos por token sobre un total nominal de 35B. Esta compilacion no introduce entrenamiento adicional; los pesos son post-training quantization puro. La innovacion del autor esta en la cuantizacion por niveles: distintos tensores reciben precision distinta segun su sensibilidad, calibrada con imatrix, lo que permite comprimir el modelo hasta un unico archivo de 24,68 GiB sin colapso evidente de calidad.

La segunda pieza diferencial es el protocolo embebido en la plantilla de chat, no en los pesos. Consta de tres niveles de tipado de tarea: preguntas simples reciben una dimension y respuesta directa; las analiticas se expanden a 3-5 dimensiones; las complejas activan las siete (comprender intencion, recuperar informacion, optimizar la tarea, gestionar proceso, programar recursos, evaluar impacto y riesgo, verificacion cruzada). Sobre esa base se anaden descomposicion de tareas multi-etapa, declaracion de intencion de recuperacion para preguntas sensibles al tiempo y un bucle de autocorreccion ejecutar-evaluar-ajustar-verificar. El autor reporta un 92% de acierto en su propio conjunto de 120 preguntas de protocolo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 512K medidos).
- Razonamiento estructurado por niveles de complejidad mediante el protocolo embebido en la plantilla.
- Descomposicion de tareas complejas en pasos ejecutables antes de responder.
- Declaracion de recuperacion activa: emite intencion y consulta en lugar de responder con datos de entrenamiento cuando la pregunta es sensible al tiempo.
- Autocorreccion en bucle con marcador de finalizacion por ronda.
- Procesamiento de imagen y texto (pipeline image-text-to-text, proyector de vision incluido).
- Decodificacion especulativa MTP para acelerar la generacion.
- Capacidades multilingues limitadas a en y zh segun la model card; el resto de idiomas no esta evaluado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito con etiquetas think: no disponible como capacidad documentada; el razonamiento se articula via plantilla, no via etiquetas.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 20 GB: cargar el GGUF unico en llama.cpp u Ollama y disponer de un MoE de clase 35B sin infraestructura de servidor, con el excedente de pesos en RAM del sistema.
- Analisis de documentos largos: informes, expedientes o bases de codigo de cientos de miles de tokens caben en la ventana de 256K por defecto, con KV cache comprimida en q4_0 para contener el consumo.
- Asistentes con protocolo de razonamiento predefinido: equipos que necesitan un formato estable de identidad, tipado de tarea y declaraciones de recuperacion sin disenar su propia plantilla pueden reutilizar la incluida y validar contra el conjunto de 120 preguntas del autor.
- Procesamiento de documentos escaneados con vision: el proyector permite extraer y razonar sobre contenido de imagenes combinado con texto en la misma conversacion.
- Tareas de analisis con descomposicion multi-etapa: planificacion de proyectos, auditorias o diagnosticos donde el bucle ejecutar-evaluar-ajustar-verificar aporta trazabilidad por rondas.
- Preguntas dependientes de actualidad en pipelines internos: el modelo emite una consulta de recuperacion en lugar de alucinar datos, lo que permite conectarlo a un buscador o base documental propia.
- Prototipado con requisito de licencia permisiva: al declararse uso comercial libre, sirve para integraciones internas y productos comerciales sin negociacion de licencia, manteniendo la atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de evaluacion aportado por el autor es el 92% de acierto en su conjunto propio de 120 preguntas sobre el protocolo de tres niveles, que mide conformidad con la plantilla, no capacidad del modelo.

| Metrica | Valor | Nota |
|---|---|---|
| Protocolo propio (120 preguntas) | 92% | Conjunto del autor, no comparable con benchmarks publicos |
| Contexto medido | 512K tokens | n_ctx_slot = 524288, sin OOM |
| VRAM a 256K | 16,49~16,64 GiB | Medicion del autor |
| VRAM a 512K | 17,99 GiB instantaneo | Demanda total estimada ~30 GiB con KV cache |

## Requisitos de hardware

- VRAM minima practica: 20 GB para contexto completo a velocidad nativa; 16,5 GiB de VRAM mas ~11,5 GiB de pesos en RAM del sistema para el arranque a 256K.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB y H100 para margen amplio; una GPU de 20 GB es el minimo declarado por el autor.
- Cabe en GPU de consumo: si, en tarjetas de 20 GB o mas con el resto de pesos en memoria del sistema; 32 GB o mas da holgura pero no es requisito.
- Contexto 512K: medido en ~18 GB de VRAM instantanea, con demanda total estimada de ~30 GiB entre VRAM y RAM.
- Opciones de despliegue: llama.cpp (libreria declarada) y motores compatibles con GGUF; Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible; la decodificacion especulativa MTP activa por defecto deberia reducir el coste por token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MoziAier-35B V4.0 (esta ficha) | 35B nominales / 56,4B en safetensors | 3B | 1M nativo, 256K por defecto | other (uso comercial declarado) | GGUF | Vision, MTP, protocolo en plantilla |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M nativo | Apache-2.0 | safetensors | Sin cuantizacion ni protocolo; requiere infraestructura mayor |
| Ornith-1.5-35B-A3B (base declarado del repo) | 35B | 3B | no disponible | no disponible | no disponible | Modelo base indicado en los metadatos del repo |

La comparacion con alternativas de otros linajes (por ejemplo, MoE de clase 30B de otros fabricantes) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El protocolo de razonamiento no esta entrenado en los pesos: reside en la plantilla de chat. Cualquier motor o cliente que no respete la plantilla pierde el comportamiento y el 92% reportado deja de ser aplicable.
- El 92% procede de un conjunto propio de 120 preguntas del autor, sin validacion independiente ni comparacion con benchmarks publicos.
- El contexto de 1M es el techo nativo del base y no ha sido probado; 512K es el maximo medido.
- Los pesos en PTQ no incorporan ajuste fino; la calidad respecto al base en cuantizacion hibrida no esta cuantificada con metricas estandar.
- Idiomas: solo en y zh documentados; el resto de la cobertura multilingue se delega al base sin evaluacion propia.
- Licencia: el campo oficial es "other", aunque el autor declara uso comercial libre y atribucion al base Apache-2.0. Conviene verificar los terminos exactos antes de un despliegue comercial.
- Riesgo de alucinacion no mitigado de forma verificable: la recuperacion activa es una convencion de plantilla, no una garantia de que el modelo no responda con datos inventados.
- Sesgos: no se documenta ninguna evaluacion de sesgo en la informacion disponible.
- Dependencia de memoria del sistema: el rendimiento real depende del ancho de banda de la RAM cuando parte de los pesos reside fuera de la VRAM.
- El repositorio mezcla nomenclatura (Qwen4-35B-A3B en la model card, Qwen3.6 en el ID, Ornith-1.5 como base en metadatos), lo que complica la trazabilidad del linaje exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-Qwen3.6-A3B-Ornith
- Modelo base declarado en metadatos: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Model card en espanol referenciada: V4.0/README.es.md (dentro del repositorio)
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

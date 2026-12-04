# IsValorum/Qwen4-35B-A3B-Abliterated-BF16-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-BF16-GGUF es un artefacto de cuantizacion en formato GGUF publicado por IsValorum a partir del modelo base Qwen/Qwen4-35B-A3B. Se trata de una version "abliterated", es decir, un modelo al que se le ha aplicado una modificacion quirurgica del flujo residual para reducir la tasa de rechazos (refusals) ante peticiones que el modelo original declinaria. El autor lo describe como un "APEX preparation artifact", pensado como base para generar posteriores niveles de cuantizacion.

El modelo conserva la arquitectura del base Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que, segun los datos de safetensors del repositorio, cuenta con 55.518.065.792 parametros totales, de los cuales aproximadamente 35.000 millones estarian activos por token (la nomenclatura "35B-A3B" del nombre sugiere 35B activos, aunque este dato no se confirma de forma explicita en la informacion disponible). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La relevancia de esta ficha radica en que documenta un caso de modificacion de alineamiento sobre un modelo grande con licencia Apache 2.0, orientado a desarrolladores que necesitan evaluar el impacto de la abliteracion en la tasa de rechazo y en la divergencia respecto al modelo original antes de desplegarlo en produccion. El repositorio tiene un tamano de 111,1 GB y, en el momento de la consulta, cero descargas y un "me gusta".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el nombre del modelo base; incluye componentes DeltaNet SSM y "hyperconnections" segun la model card |
| Parametros totales | 55.518.065.792 (dato de safetensors) |
| Parametros activos | Aproximadamente 35.000 millones segun la nomenclatura "35B-A3B" del nombre; no confirmado explicitamente en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Este artefacto es BF16 (882 tensores, 40 bloques, sin MTP); el autor indica que los mapas de tensores se publican solo con los niveles cuantizados, que no se detallan |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 111.092.612.416 bytes, SHA256 a26933cbf94a362f80ddf04515730dbe51853e4792f96b010cc3e2341f625759) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 40 bloques y, segun los tensores protegidos que menciona la model card, incorpora modulos de atencion lineal (linear_attn), estados SSM de tipo DeltaNet, "hyperconnections" (hc_*) y embeddings NGRAM (ple). Esta combinacion sugiere una arquitectura hibrida que mezcla atencion clasica con mecanismos de estado recurrente, aunque la informacion proporcionada no detalla la composicion exacta de las capas ni los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO).

La innovacion tecnica documentada en esta ficha es el proceso de abliteracion aplicado por IsValorum mediante el motor Heretic, descrito como un modificador quirurgico conservador del flujo residual (MPOA) ejecutado en BF16 nativo antes de la exportacion a GGUF. Se realizaron 16 pruebas (8 de arranque) con seleccion Optuna TPE sobre el frente de Pareto, priorizando la menor tasa de rechazos. El resultado reportado es una tasa de rechazo del 20,0 % frente al 75,0 % del modelo base (reduccion relativa del 73,3 %), con una divergencia KL de 0,1515. La banda de proyeccion de atencion (attn.o_proj / linear_attn.out_proj) presenta un pico de 2,07 y un suelo de 1,07, mientras que la proyeccion descendente del MLP compartido (mlp.down_proj) se mantiene casi intacta, con un maximo de 0,06 y un minimo de 0,01. Los 256 expertos enrutados, los tensores hc_*, los embeddings ple/NGRAM, los estados SSM de DeltaNet y los routers quedaron protegidos sin modificar. La normalizacion de filas es "full" y la direccion ortogonalizada esta activada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que habilita tareas de descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Reduccion de rechazos: la abliteracion baja la tasa de rechazo del 75,0 % al 20,0 %, lo que amplia el rango de peticiones que el modelo respondera sin declinar.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y abliteracion: el modelo sirve como referencia para medir el efecto de la modificacion del flujo residual sobre la tasa de rechazo (20,0 % frente a 75,0 %) y la divergencia KL (0,1515), permitiendo comparar tecnicas de ablacion en modelos MoE de gran tamano.
- Generacion de niveles de cuantizacion: al ser un artefacto BF16 de 111 GB, se usa como base para producir cuantizaciones GGUF de menor precision con llama.cpp, que despues se desplegaran en hardware mas modesto.
- Conversacion multimodal en prototipos: con pipeline image-text-to-text, puede emplearse para construir asistentes que respondan a preguntas sobre imagenes en entornos de investigacion donde la licencia Apache 2.0 facilita la experimentacion.
- Evaluacion de robustez conversacional: la reduccion de rechazos permite estudiar como responde el modelo a peticiones limite y comparar el comportamiento con el base sin modificar.
- Analisis de arquitecturas hibridas: los tensores protegidos (DeltaNet SSM, hyperconnections, routers) permiten estudiar como la abliteracion afecta selectivamente a la atencion y no a los mecanismos recurrentes.
- Despliegue local con llama.cpp: al estar en formato GGUF, puede cargarse en entornos de inferencia local compatibles con llama.cpp para pruebas de integracion antes de elegir un nivel de cuantizacion definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas del proceso de abliteracion: tasa de rechazo (20,0 % frente a 75,0 % del base), divergencia KL (0,1515), pico y suelo de la banda de proyeccion de atencion (2,07 y 1,07) y rango de perturbacion del MLP compartido (0,06 y 0,01).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero BF16 ocupa 111,09 GB, por lo que la inferencia en esta precision requiere al menos 112 GB de memoria, ya sea en VRAM o en memoria del sistema con offloading.
- GPU recomendadas para BF16: configuraciones multi-GPU con A100 80 GB (2 unidades), H100 80 GB (2 unidades) o GPUs con 141 GB como H200 en una sola unidad; no cabe en una RTX 4090 de 24 GB en esta precision.
- GPU de consumo: solo sera viable con niveles de cuantizacion posteriores (que el autor no detalla en este repositorio) o mediante offloading parcial a RAM con llama.cpp.
- Opciones de despliegue: llama.cpp es el runtime nativo del formato GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia, aunque no se especifica cuales.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Tasa de rechazo | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-BF16-GGUF (este) | 55,5 B (MoE) | No disponible | 20,0 % | Apache 2.0 | GGUF BF16 |
| Qwen/Qwen4-35B-A3B (base) | 55,5 B (MoE) | No disponible | 75,0 % | Apache 2.0 | Safetensors |
| Otras variantes abliterated de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con alternativas de la misma categoria (otros modelos abliterated o MoE de tamano similar) no esta disponible en la informacion proporcionada. El unico contraste documentado es con el modelo base, que parte de una tasa de rechazo del 75,0 % y una divergencia KL nula por definicion.

## Limitaciones y advertencias

- La abliteracion altera el comportamiento de alineamiento: el modelo responde a un 80,0 % de peticiones que el base rechazaria, lo que puede incluir contenido danino, sesgado o inapropiado. No es adecuado para produccion sin filtros externos.
- La divergencia KL de 0,1515 indica una desviacion no trivial respecto a la distribucion del modelo base; puede degradar la coherencia o la calidad en tareas sensibles.
- La tasa de rechazo residual del 20,0 % implica que el modelo aun declina una de cada cinco peticiones en el conjunto de prueba del autor, con criterio de medicion basado en palabras clave (KeywordRate), lo que no equivale a una evaluacion semantica completa.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web sin filtrado adicional, hereda los sesgos del base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe asumirse el del modelo base, que tampoco se detalla.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados, lo que impide planificar su uso en escenarios multilingues o de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la model card del modelo base para los terminos de uso; conviene verificar que la modificacion no introduce restricciones adicionales.
- El repositorio tiene cero descargas y un unico "me gusta", sin validacion externa ni mapas de tensores adjuntos, lo que reduce la trazabilidad de la modificacion.
- El artefacto esta pensado como base para cuantizar, no como entrega final; su tamano de 111 GB lo hace inviable para la mayoria de entornos sin cuantizacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de abliteracion Heretic: no disponible en la informacion proporcionada
- Paper o blog del modelo base Qwen4: no disponible en la informacion proporcionada
- Repositorio de llama.cpp: no disponible en la informacion proporcionada

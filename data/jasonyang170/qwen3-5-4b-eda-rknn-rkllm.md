# JasonYANG170/Qwen3.5-4B-EDA-RKNN-RKLLM

## Resumen

Qwen3.5-4B-EDA-RKNN-RKLLM es un paquete de despliegue para placas Rockchip con NPU (RK3576 y RK3588, Linux ARM64) de un modelo multimodal de 4.000 millones de parametros especializado en tareas de diseno electronico (EDA). Lo publica el usuario JasonYANG170 como derivado de su propio checkpoint base, JasonYANG170/Qwen3.5-4B-EDA, que a su vez parte de la familia Qwen3.5. El repositorio no contiene pesos en safetensors ni GGUF, sino artefactos ya convertidos para el runtime propietario de Rockchip: un codificador visual en formato RKNN y un modelo de lenguaje en formato RKLLM, acompanados de un script de inferencia en Python.

La relevancia practica del paquete es que permite ejecutar un modelo multimodal de 4B en hardware embebido de bajo consumo con cuantizacion W4A16 (RK3576) o W4A8 (RK3588), con un total de ficheros de 4,26 GB y 4,13 GB respectivamente. El modelo cubre tareas muy concretas de ingenieria electronica: lectura de diagramas de pines, extraccion de dimensiones de encapsulados, transcripcion de cotas y seleccion entre propuestas de layout, routing, capas, pares diferenciales y vias.

Conviene advertir desde el principio que el autor indica explicitamente que la conversion esta hecha pero no se ha validado con inferencia extremo a extremo sobre placa fisica, y que no hay evaluacion independiente de precision. Es, por tanto, un artefacto experimental orientado a quien quiera reproducir el pipeline de conversion en su propio hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto: codificador visual (RKNN) + modelo de lenguaje transformer (RKLLM); detalles de arquitectura interna no disponibles |
| Parametros totales | 4B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (maximo de inferencia configurado) |
| Tipos de cuantizacion | W4A16_G128 (RK3576, 2 nucleos NPU) y W4A8 (RK3588, 3 nucleos NPU) |
| Idiomas soportados | No disponible (la model card esta en chino; no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (vision) y RKLLM (lenguaje), especificos de Rockchip; no hay safetensors ni GGUF |
| Tamano del repositorio | 8,4 GB (incluye ambos conjuntos de conversion y el runtime) |
| Ficheros por plataforma | 4,26 GB en RK3576; 4,13 GB en RK3588 |
| Entrada de imagen | Redimensionado con relleno manteniendo proporcion a 448 x 448 |
| Generacion maxima | 256 tokens por defecto |
| Toolkits de conversion | RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0 |

## Arquitectura y entrenamiento

El modelo sigue un esquema multimodal clasico de dos torres: un codificador visual congelado, convertido a RKNN para ejecutarse en la NPU, y un modelo de lenguaje de 4B convertido a RKLLM con cuantizacion de 4 bits en pesos. El preprocesado de imagen escala manteniendo la relacion de aspecto y rellena hasta 448 x 448 pixeles. El modo de razonamiento extendido (etiquetas think) esta desactivado durante el entrenamiento.

El ajuste se hizo con LoRA sobre las capas del modelo de lenguaje, manteniendo el codificador visual congelado. Segun el autor, cada variante de parametros parte de forma independiente de su checkpoint general de Qwen3.5 correspondiente y las cuatro tareas se entrenan de forma conjunta sobre el mismo conjunto de adaptadores LoRA. El conjunto de entrenamiento tiene 16.097 ejemplos e incluye la misma imagen con preguntas distintas, ademas de datos aumentados. El reparto de frecuencia por tarea y la version de modelo base usada por cada una se documentan en el fichero `training.json` del repositorio. No se detalla el numero de tokens totales, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Como innovaciones tecnicas destacables, el paquete incorpora una biblioteca puente para Linux ARM64 compilada y con codigo fuente, necesaria para enlazar el runtime de Rockchip, y separa los artefactos por chip para evitar mezclar conversiones entre RK3576 y RK3588. El runtime procede del repositorio oficial `airockchip/rknn-llm` en un commit concreto y conserva las notas de copyright y licencias de terceros en `LICENSE.rockchip`.

## Capacidades

- Generacion de texto y conversacion de un solo turno o multiturno corta, con hasta 2048 tokens de contexto y 256 tokens de respuesta por defecto.
- Comprension de imagenes tecnicas: diagramas de pines, dibujos de encapsulados recomendados (footprint), planos con cotas y esquemas de layout de PCB.
- Extraccion estructurada en JSON: nombres de pines ordenados por numero (`symbol`), numero de pads, separacion entre pads de la misma fila, separacion entre filas y dimensiones de ancho y largo (`footprint`).
- Transcripcion de cotas con distincion entre distancia interna, externa y de centro (`callouts`).
- Lectura de dimensiones mecanicas en milimetros para encapsulados duales, cuadrados y pequenos (`dual`, `quad`, `small`).
- Seleccion entre dos propuestas graficas A y B para tareas de layout, routing, asignacion de capa, pares diferenciales, vias y estilo, con opcion de devolver C (rechazo) en las tareas que lo permiten.
- Conversacion solo de texto si se omite el fichero de imagen en la llamada.
- Preguntas personalizadas mediante el parametro `--prompt`.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.

## Casos de uso

- Digitalizacion de librerias de componentes: a partir de la imagen de un diagrama de pines se obtiene un JSON con los nombres ordenados por numero de pin, que despues se importa en la herramienta de captura de esquematicos para crear el simbolo. Encaja porque la tarea `symbol` esta entrenada especificamente para producir esa salida estructurada.
- Generacion asistida de footprints: dada la imagen del encapsulado recomendado del fabricante, el modelo devuelve numero de pads, pitch, separacion entre filas y dimensiones del pad, que el ingeniero revisa y traslada a la libreria de PCB.
- Extraccion de cotas de planos mecanicos: la tarea `callouts` transcribe las cotas visibles distinguiendo distancia interna, externa y de centro, lo que acelera la transcripcion manual de dibujos de encapsulados.
- Revision de propuestas de layout: en un flujo donde se generan dos alternativas graficas de una zona de PCB, el modelo elige A o B, o rechaza ambas, para tareas de routing, asignacion de capa, pares diferenciales, vias y estilo. Es util como filtro previo antes de la revision humana.
- Asistente de documentacion en placa embebida: el modelo corre sobre la propia RK3588 o RK3576 y puede responder preguntas sobre una imagen de plano o encapsulado sin enviar datos a la nube, algo relevante en entornos con confidencialidad de diseno.
- Validacion cruzada de lecturas: al procesar la misma imagen con distintos prompts se pueden contrastar resultados de `footprint` y `callouts` antes de pasar a la comprobacion DRC.
- Extraccion de dimensiones mecanicas para modelado 3D: las tareas `dual`, `quad` y `small` devuelven las medidas en milimetros en JSON, que se usan como entrada en la herramienta de modelado mecanico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta version no cuenta con evaluacion independiente de precision y que la inferencia extremo a extremo no se ha medido sobre placa fisica.

## Requisitos de hardware

- Plataformas soportadas: RK3576 (2 nucleos NPU, cuantizacion W4A16_G128, 4,26 GB de ficheros) y RK3588 (3 nucleos NPU, cuantizacion W4A8, 4,13 GB de ficheros), ambas sobre Linux ARM64 con controlador RKNPU.
- Memoria: el autor advierte que el tamano de los ficheros no equivale al consumo real de memoria; hay que sumar el sistema operativo, la cache KV y las bibliotecas en tiempo de ejecucion.
- Dependencias en placa: `libstdc++6` y `libgomp1`, mas la biblioteca puente ARM64 incluida en el repositorio.
- Dependencias en Python: `Pillow>=9.1` y `numpy`.
- No esta pensado para GPU de consumo (RTX 4090, etc.) ni para A100/H100: los pesos estan en formatos propietarios de Rockchip y no hay versiones GGUF ni safetensors publicadas.
- Despliegue: script `run_rk.py` con `--platform rk3588` o `--platform rk3576`, `--prompt` para preguntas personalizadas y la tarea como argumento posicional (`symbol`, `footprint`, etc.). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones en placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Validacion en hardware |
|---|---|---|---|---|---|
| Qwen3.5-4B-EDA-RKNN-RKLLM | 4B | 2048 | RKNN + RKLLM para RK3576/RK3588 | Apache 2.0 | No realizada por el autor |
| JasonYANG170/Qwen3.5-4B-EDA | 4B (mismo base) | No disponible | Checkpoint base del que deriva este paquete | Apache 2.0 | No disponible |
| Familia Qwen3.5 general (checkpoint de partida) | 4B | No disponible | Pesos generales, sin especializacion EDA | No disponible | No disponible |

No se dispone de datos de rendimiento comparado con otras alternativas de la misma categoria, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Inferencia no validada: el autor indica que los ficheros de conversion estan generados pero no se ha completado la inferencia extremo a extremo en placa fisica.
- Sin evaluacion de precision: no hay metricas independientes de acierto en ninguna de las tareas EDA.
- Contexto corto: 2048 tokens maximos y 256 tokens de generacion por defecto, insuficiente para esquematicos completos o conversaciones largas.
- Alcance funcional limitado: las tareas de PCB solo comparan propuestas A y B ya generadas; el modelo no produce ficheros de PCB completos.
- Las tareas de dibujo mecanico devuelven lecturas numericas, no geometria lista para fabricacion; hace falta una herramienta de modelado para materializar el resultado.
- Riesgo de alucinacion en lecturas de cotas y nombres de pines: el propio autor recomienda verificar contra el datasheet del fabricante y ejecutar DRC antes de usar los resultados.
- No se declara lista de idiomas soportados; la model card esta en chino y el comportamiento multilingue no esta documentado.
- Artefactos no portables: los pesos RKNN y RKLLM no se pueden cargar en GPUs ni en runtimes genericos; el paquete queda atado al ecosistema Rockchip y a las versiones concretas de RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0.
- No se deben mezclar los directorios de conversion entre RK3576 y RK3588.
- Licencia Apache 2.0 en el repositorio, pero el runtime de Rockchip incluido conserva sus propios terminos y licencias de terceros, que hay que revisar por separado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de encontrar soporte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EDA-RKNN-RKLLM
- Modelo base: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EDA
- Runtime de Rockchip (rknn-llm, commit referenciado): https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b

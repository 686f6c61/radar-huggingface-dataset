# huggingface12341/zsf-h29b

## Resumen

zsf-h29b es un modelo de lenguaje de 8.392 millones de parametros (8,39B) publicado por el usuario huggingface12341 en Hugging Face. No se trata de un entrenamiento desde cero, sino de un merge de pesos (weight merge) construido mediante la tecnica TIES sobre cuatro modelos fuente: jwcwn/zl-flash-body-1, 1lock/zils-flash-3006, OmniJev/OneJev1.6-9B y morriszjm/Tacit-9B. El modelo padre de referencia de todos ellos es Qwen/Qwen3.5-9B, segun declara la propia model card.

El modelo esta etiquetado como "decision-model" dentro del ecosistema "Zils subnet 127 d3-flash pool", lo que sugiere que su proposito es servir como modelo de decision o enrutamiento dentro de una infraestructura de agentes o subnet tipo Bittensor, aunque la informacion publica no detalla esa integracion. La relevancia actual es limitada: se publico el 29 de noviembre de 2026, cuenta con cero descargas y cero likes, y no incluye pipeline declarado ni idiomas soportados.

La ficha se basa unicamente en los metadatos del repositorio y en el README del autor. No hay informacion sobre datos de entrenamiento, benchmarks ni evaluaciones, por lo que muchos campos se marcan como "no disponible". La licencia es Apache-2.0, lo que facilita su uso comercial, pero la ausencia de validacion publica exige cautela antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B, segun model card); detalles no disponibles |
| Parametros totales | 8.392.695.024 (8,39B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento. Segun la model card, se construyo con el metodo TIES (density 0.25, lambda 0.6) a partir de un "soup" (media uniforme de jwcwn/zl-flash-body-1 y 1lock/zils-flash-3006) al que se le suma una media recortada y seleccionada por signo de los vectores de tarea (OneJev1.6-9B - Qwen3.5-9B) y (Tacit-9B - Qwen3.5-9B). Los vectores de tarea se calculan sobre los pesos de lenguaje, y la torre de vision se hereda del modelo base.

Esto implica que la arquitectura subyacente es la de Qwen/Qwen3.5-9B, un transformer de ~9B parametros. El resultado del merge tiene 8,39B parametros, ligeramente por debajo del padre, probablemente por diferencias en el recuento de pesos o por la composicion del merge. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; al ser un merge, esas fases no aplican directamente, pero tampoco se documentan las de los modelos fuente. La innovacion tecnica destacable es el propio metodo TIES con poda por densidad y seleccion de signo, orientado a reducir interferencias entre vectores de tarea.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-9B y de los modelos fusionados, aunque sin evaluacion publica que lo confirme.
- Codigo y matematicas: presumiblemente presentes por la base Qwen, pero no verificadas en la informacion disponible.
- Vision: la model card indica que la torre de vision se hereda del modelo base, por lo que podria procesar imagenes si el padre lo hace; no confirmado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: la etiqueta "decision-model" sugiere uso en enrutamiento o toma de decisiones, pero no se documenta.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Enrutamiento de peticiones en pipelines de agentes: el modelo podria actuar como clasificador o decisor dentro de la subnet d3-flash, eligiendo que herramienta o submodelo invocar; su tamano de 8,39B permite desplegarlo en una GPU de gama alta.
- Experimentacion con merges de pesos: util como referencia para investigadores que quieran reproducir el metodo TIES con densidad 0.25 y lambda 0.6 sobre modelos de la familia Qwen3.5.
- Evaluacion comparativa de tecnicas de fusion: sirve como punto de partida para medir como afecta el merge a las capacidades del padre Qwen3.5-9B en tareas de razonamiento y codigo.
- Prototipado de asistentes conversacionales: si se confirma el contexto largo del padre, podria gestionar conversaciones multi-turno, aunque sin benchmarks no hay garantia.
- Generacion de codigo en entornos controlados: por herencia de Qwen, podria usarse en autocompletado o generacion de scripts, siempre con revision humana.
- Investigacion sobre modelos de decision en subnets: el modelo documenta un caso concreto de merge orientado a un pool de decision, util para estudiar la viabilidad de este enfoque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- VRAM en cuantizacion 8 bits: en torno a 8,4 GB de pesos; en 4 bits, alrededor de 4,2 GB, aunque no se publican ficheros GGUF oficiales.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090 o 4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con FP16 y en GPUs de 8-12 GB con cuantizacion 4/8 bits, siempre que se generen los pesos cuantizados.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para servido en FP16; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zsf-h29b | 8,39B | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Merge TIES de 4 modelos |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | Hugging Face | Modelo padre de referencia |
| OmniJev/OneJev1.6-9B | ~9B | no disponible | Apache-2.0 (segun card) | Hugging Face | Fuente del merge |
| morriszjm/Tacit-9B | ~9B | no disponible | Apache-2.0 (segun card) | Hugging Face | Fuente del merge |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo sin validacion publica: cero descargas y cero likes en el momento de la consulta; no hay evaluaciones independientes.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks no se puede acotar.
- Sesgos conocidos: no documentados; al heredar de Qwen3.5-9B y de merges, podria arrastrar los sesgos de sus fuentes.
- Limitaciones de contexto e idioma: no disponibles; no se declara ventana de contexto ni lista de idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE y las licencias de los modelos fuente.
- Caveat para produccion: al ser un merge TIES, puede presentar degradaciones o interferencias no detectadas; se recomienda evaluacion propia antes de desplegar.
- Fecha de publicacion futura (2026) y autor con nomenclatura generica: verificar la procedencia y la integridad de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/huggingface12341/zsf-h29b
- Modelo padre: https://huggingface.co/Qwen/Qwen3.5-9B
- Fuente 1: https://huggingface.co/jwcwn/zl-flash-body-1
- Fuente 2: https://huggingface.co/1lock/zils-flash-3006
- Fuente 3: https://huggingface.co/OmniJev/OneJev1.6-9B
- Fuente 4: https://huggingface.co/morriszjm/Tacit-9B

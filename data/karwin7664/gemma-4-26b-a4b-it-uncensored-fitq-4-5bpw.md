# karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw

## Resumen

`gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw` es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) publicado por el usuario karwin7664. Deriva de `TrevorJS/gemma-4-26B-A4B-it-uncensored`, a su vez una variante sin censura de `google/gemma-4-26B-A4B-it`, un modelo MoE multimodal de 26 000 millones de parámetros totales con 4 000 millones activos por token según la nomenclatura A4B.

El checkpoint aplica una cuantizacion trellis con una tasa media objetivo de 4,5 bits por peso en el tronco y cuantizacion int8 del codificador de vision, generando un unico fichero `model.fitq` de 15 911 903 360 bytes (14,82 GiB) con 12 625 tensores verificados. La propuesta principal del formato FITQ 1.0 es la portabilidad de hardware: el mismo fichero es determinista y se ejecuta sin reconversion en CUDA (sm_70 hasta sm_120) y en Apple Metal mediante el runtime CUDAXceed.

Su relevancia ahora radica en que permite desplegar un modelo MoE multimodal de 26B con vision en GPUs de consumo y estaciones Apple Silicon con un unico artefacto, algo que los formatos cuantizados dependientes de arquitectura no ofrecen. El repositorio no registra descargas ni likes en el momento de la consulta y la libreria de inferencia `fitq` es de nicho, por lo que la validacion independiente de calidad es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision, pipeline image-text-to-text) |
| Parametros totales | 26B (segun nomenclatura del modelo base 26B-A4B) |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 trellis a 4,5 bpw en el tronco; int8 en el codificador de vision |
| Idiomas soportados | ingles, coreano, chino simplificado, japones |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | `.fitq` (FITQ 1.0, fichero unico de 14,82 GiB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `gemma-4-26B-A4B-it` de Google, un transformer de mezcla de expertos con 26B parametros totales y 4B activos, con capacidad de entrada de imagen y texto. El checkpoint no se ha entrenado desde cero: es una conversion cuantizada del derivado sin censura `TrevorJS/gemma-4-26B-A4B-it-uncensored`, que a su vez parte del instructivo oficial. No se dispone de informacion en la model card sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en ninguna de las etapas.

La innovacion tecnica del artefacto es el empaquetado FITQ 1.0: cuantizacion trellis con receta exacta `fitq quantize --model TrevorJS/gemma-4-26B-A4B-it-uncensored --bpw 4.5 --quality max --vision int8`, ejecutada con `fitq v1.0.2`. El fichero declara 12 625 tensores, cabecera con metadatos de 4 claves y una carga util de 15 905 525 068 bytes, con verificacion de integridad mediante SHA-256 (`7a5bc1127c34746a44e76ffba534bd550b2a5b4e5ec399916c9b2f4d6825db4c`) y `python -m fitq.verify` en estado PASS. El formato es determinista y neutral respecto al hardware, de modo que el mismo `model.fitq` funciona en CUDA `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`, y en Apple Metal, a traves de CUDAXceed. No hay informacion sobre tecnicas de decodificacion especulativa ni sobre atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`), con plantilla de chat propia (`chat_template.jinja`).
- Comprension de imagenes y texto combinados: el pipeline declarado es `image-text-to-text`, por lo que admite entradas de vision junto con instrucciones textuales.
- Razonamiento y generacion de codigo y matematicas: no disponible informacion especifica en la model card; las capacidades se heredan del modelo base pero no se documentan.
- Soporte multilingue declarado para ingles, coreano, chino simplificado y japones.
- Variante sin censura: el finetuning upstream elimina parte de las restricciones de rechazo del modelo instructivo oficial; la model card no detalla las modificaciones aplicadas.
- Tool calling y function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Analisis de documentos escaneados con preguntas en lenguaje natural: el modelo combina el codificador de vision en int8 con el tronco MoE de 4B parametros activos, de modo que puede transcribir y razonar sobre facturas, informes o capturas dentro de un rango de VRAM propio de una GPU de consumo.
- Atencion al cliente multilingue en Asia-Pacifico: al cubrir ingles, coreano, chino y japones en un unico checkpoint, permite un mismo despliegue para cuatro mercados sin modelos separados; la longitud de contexto debe consultarse en la configuracion del modelo base porque no se publica en la tarjeta.
- Despliegue en estaciones de trabajo Apple Silicon: el fichero `.fitq` es hardware-neutral y se ejecuta en Metal via CUDAXceed sin reconversion, lo que simplifica un flujo de desarrollo en macOS y produccion en Linux CUDA con el mismo artefacto.
- Investigacion sobre cuantizacion trellis: con `fitq_stats.json` (1,75 MiB de estadisticas de conversion) y `--quality max` como referencia, sirve para evaluar objetivamente la perdida de calidad de FDQ a 4,5 bpw frente a cuantizaciones GGUF de bits similares.
- Despliegue en nodos con varias GPU heterogeneas: al no requerir recompilacion por arquitectura (sm_70 a sm_120), el mismo fichero sirve en una flota que mezcle V100, A100, H100 y RTX 40/50.
- Generacion de contenido creativo o de investigacion sin filtros de rechazo: la variante sin censura reduce las interrupciones por politicas al redactar textos sensibles o discutir temas controvertidos, algo relevante para analisis de contenido y redaccion editorial.
- Inferencia de bajo coste en servidor de un solo nodo: con 4B parametros activos por token y 14,82 GiB de pesos, la huella en memoria permite alojo en una A100 40 GB o H100 80 GB con margen para KV cache, o en RTX 4090/5090 en configuraciones ajustadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card informa unicamente de verificaciones de integridad del formato (SHA-256, `python -m fitq.verify` en estado PASS y salida de `vx inspect`), sin metricas de MMLU, HumanEval, GSM8K ni comparaciones de calidad con otros formatos cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 15,91 GB solo para los pesos (`model.fitq` ocupa 14,82 GiB); con KV cache y overhead de ejecucion, el rango practico es de 18 a 20 GB para contextos moderados y crece con la longitud de contexto, que no se publica.
- GPUs recomendadas: NVIDIA A100 40 GB, H100 80 GB o H200 para despliegue server-side con contexto amplio y batch; no hay datos de rendimiento especificos para estas GPU.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 5090 (32 GB) con cuantizacion completa y margen limitado para KV cache; en tarjetas de 16 GB no cabe, salvo desabastecimiento por memoria en CPU, opcion no documentada.
- Apple Silicon: soportado nativamente en Metal via CUDAXceed, aunque no se especifican chips concretos ni memoria unificada minima; se asume un impacto equivalente al de la VRAM (unos 16 GB o mas).
- Opciones de despliegue: el README documenta unicamente el runtime FITQ/CUDAXceed (`vx serve ./model.fitq`, inspeccion con `vx inspect`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no publicarse GGUF ni safetensors, esos motores no son aplicables sin conversion adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parameters | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw` | 26B totales, 4B activos | no disponible | sin benchmarks publicados | Apache 2.0 | HF, formato `.fitq` unico |
| `TrevorJS/gemma-4-26B-A4B-it-uncensored` | 26B totales, 4B activos | no disponible | sin benchmarks publicados | Apache 2.0 | HF, safetensors sin cuantizar (preciso) |
| `google/gemma-4-26B-A4B-it` | 26B totales, 4B activos | no disponible | sin datos en la informacion disponible | licencia Gemma (no verificada aqui) | HF, modelo oficial con filtros |
| Cuantizaciones GGUF de 4,5 bpw del mismo modelo | 26B totales, 4B activos | no disponible | sin datos en la informacion disponible | Apache 2.0 heredada | no disponible en esta ficha |

La comparacion principal es entre el modelo original de TrevorJS y la version FITQ: la diferencia es el formato y la portabilidad hardware, no la arquitectura. No se dispone de datos para comparar el FITQ 4,5 bpw con cuantizaciones GGUF o AWQ equivalentes en perplejidad ni en exactitud de tareas.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se ha documentado evaluacion sobre hallucinations, y la variante sin censura puede responder con mayor confianza en dominios sensibles, lo que aumenta el riesgo de afirmaciones no contrastadas.
- Sesgos conocidos: la model card no menciona evaluaciones de sesgo o toxicidad; al partir de un modelo sin censura, se deben asumir controles externos de moderacion en produccion.
- Idioma: solo se declara soporte para ingles, coreano, chino y japones; no hay soporte declarado para castellano, y la calidad en otros idiomas no esta evaluada.
- Contexto: la longitud de contexto no se documenta en la tarjeta, dato imprescindible para dimensionar KV cache y para aplicaciones de documento largo.
- Licencia: se hereda Apache 2.0 del modelo upstream, lo que permite uso comercial, pero el modelo base original de Google lleva su propia licencia (Gemma) que no se verifica en esta tarjeta; conviene revisar el modelo raiz antes de distribuir.
- Dependencia de libreria: la inferencia requiere el runtime `fitq` (version `v1.0.2` o compatible) y `vx`; no hay pesos en safetensors ni GGUF, lo que limita el uso en herramientas estandar del ecosistema (vLLM, llama.cpp, TGI, Ollama).
- Formato nuevo y poco probado: FITQ 1.0 es un formato emergente; el repositorio tiene 0 descargas y 0 likes, sin evaluaciones independientes de calidad, estabilidad ni throughput.
- Uso en produccion: la ausencia de benchmarks, de datos de contexto y de soporte para motores de alto rendimiento es una caveat importante; no recomendable para entornos regulados sin validacion previa.

## Enlaces

- Repositorio del modelo: https://huggingface.co/karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw
- Modelo base sin cuantizar: https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper o repositorio de FITQ: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada

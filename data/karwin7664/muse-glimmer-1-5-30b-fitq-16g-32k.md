# karwin7664/Muse-Glimmer-1.5-30B-FITQ-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-FITQ-16G-32k es un checkpoint cuantizado del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario karwin7664 dentro del ecosistema de cuantizacion FITQ (Fewest-Instruction Trellis Quantization, version 1.0) y distribuido con la libreria `fitq`. Su proposito es reducir el modelo original de 30B a un presupuesto de 16 GiB de VRAM manteniendo una ventana de contexto de 32k, con un bitrate efectivo de 2,93 bits por peso y un tamano de repositorio de 13,86 GB.

El modelo resuelve el problema de ejecutar un modelo vision-lenguaje de gran tamano en una GPU de gama profesional de 16 GB, en concreto la NVIDIA RTX A4000 (sm_86), mediante un formato portable entre arquitecturas CUDA (sm_70 en adelante) y Apple Metal. Es relevante porque permite desplegar pipelines image-text-to-text con contexto largo en hardware de escritorio o servidor de coste moderado, sin recurrir a GPUs de 80 GB.

Segun los metadatos del Hub, los pesos completos del checkpoint ocupan 2.772.159.744 parametros, dato que no concuerda con los 30B que indica el nombre del modelo; el autor no aclara esta discrepancia en la model card, por lo que conviene verificarla antes de dimensionar el despliegue. Los idiomas soportados no estan declarados en la ficha del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el modelo base es Muse-Glimmer-1.5-30B) |
| Parametros totales | no disponible con fiabilidad: 30B segun el nombre del modelo; 2.772.159.744 segun los metadatos de pesos del Hub |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 32.000 tokens (32k, objetivo declarado de la conversion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 2,93 bpw; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.fitq` (formato propio de la libreria `fitq`); el Hub etiqueta el repositorio tambien como `gguf` |
| Tamano del repositorio | 15,3 GB (13,86 GB de checkpoint declarados) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Perfil de calidad de conversion | `--quality fast` |
| Verificacion de integridad | `fitq verify PASS` (SHA-256 parcial: 829d924d39596ccb4b348ff2..., en SHA256SUMS.txt) |
| Publicacion | 2026-12-20 04:12:56 UTC (actualizado el 2026-12-28) |
| Descargas / likes | 244 descargas, 0 likes |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la informacion proporcionada: la model card de esta derivada no detalla si se trata de un transformer denso, un modelo con mezcla de expertos o una arquitectura hibrida, ni describe datos de entrenamiento, numero de tokens, composicion del dataset o uso de RLHF/DPO. Tampoco se documenta si el modelo base dispone de un codificador visual especifico, mas alla de que el pipeline declarado es `image-text-to-text`.

La innovacion tecnica documentada corresponde exclusivamente al proceso de cuantizacion: FITQ 1.0 (Fewest-Instruction Trellis Quantization), descrito como una cuantizacion trellis de minimo numero de instrucciones, generada de forma automatica y verificada en la "EPYC2 FITQ Model Factory". El formato `.fitq` se presenta como deterministico y neutral respecto al hardware, ejecutable sobre CUDA sm_70 o superior, sm_80 o superior y Metal. El autor declara compatibilidad con los motores de la familia Xceed (CUDAXceed, AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, HopperXceed, BlackwellXceed) y con el cuantizador `fitq-Volta`, pero no se aportan datos de perplejidad, perdida de calidad ni comparativas frente al modelo sin cuantizar.

## Capacidades

- Generacion de texto y conversacion multiturno: el pipeline declarado es `image-text-to-text` y la etiqueta de tarea es `conversational`.
- Comprension de imagenes combinada con texto: el modelo procesa entradas de imagen y texto para producir respuestas, segun el pipeline del Hub.
- Contexto largo de hasta 32.000 tokens, apto para documentos extensos o historiales de conversacion amplios.
- Capacidad multilingue: no disponible; el Hub no declara idiomas.
- Tool calling y function calling: no disponible; no se documenta soporte.
- Uso como agente y razonamiento multi-paso: no disponible; no se documenta.
- Modo de razonamiento con etiquetas think: no disponible; la model card no menciona ninguna variante de thinking.
- Generacion de codigo y matematicas: no disponible; no se documenta ni se aportan benchmarks.

## Casos de uso

- Analisis de documentos escaneados en servidor de 16 GB: el modelo acepta imagen y texto con una ventana de 32k tokens, por lo que puede extraer y resumir contenido de paginas escaneadas o capturas en una GPU RTX A4000, sin necesidad de GPUs de 80 GB.
- Atencion al cliente con soporte visual: un asistente que recibe capturas de pantalla o fotos del producto junto con el historial de conversacion y responde en varios turnos dentro de los 32k tokens de contexto.
- Accesibilidad y descripcion de imagenes en pipelines internos: generacion de descripciones y alt-text para catalogos de productos o repositorios documentales, ejecutada en un nodo con GPU consumer de 16 GB.
- Clasificacion y enrutado de tickets con adjuntos: el modelo puede leer una imagen adjunta y el texto inicial del ticket para asignar categoria o prioridad, aunque el soporte de salida estructurada no esta documentado.
- Investigacion academica con presupuesto limitado: evaluacion de un VLM cuantizado a 2,93 bpw para medir degradacion de calidad frente al modelo base en tareas de vision-lenguaje, gracias a la verificacion de integridad SHA-256 incluida.
- Prototipado local en estacion de trabajo: pruebas de concepto de conversacion multimodal en una maquina con RTX 30, RTX 40 o Apple Metal, aprovechando la portabilidad del formato `.fitq` entre arquitecturas.
- Despliegue edge en Apple Silicon: el autor declara ejecucion sobre Metal, lo que permite llevar el modelo a portatiles Mac para tareas de analisis de imagen sin conexion, siempre que se disponga de un runtime compatible con `.fitq`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente certifica que la conversion paso la verificacion de integridad (`fitq verify PASS`) y declara un bitrate efectivo de 2,93 bpw, sin aportar perplejidad, MMLU, HumanEval, GSM8K ni metricas multimodales.

## Requisitos de hardware

- VRAM estimada: 16 GiB para inferencia con KV cache cuantizada en q8 y contexto de 32k, segun el presupuesto declarado por el autor.
- GPU de referencia: NVIDIA RTX A4000 16 GB (sm_86), arquitectura Ampere.
- GPUs compatibles segun el ecosistema declarado: CUDA sm_70 o superior (Volta V100, Turing T4/2080 Ti, Ampere A100 y RTX 30, Ada RTX 40 y L40S, Hopper H100/H200, Blackwell B200/RTX 50) y Apple Metal.
- Cabe en GPU consumer de 16 GB, como la RTX 4060 Ti 16 GB o la RTX 4070 Ti Super 16 GB; en GPUs de 8-12 GB no hay datos que confirmen que encaje a 32k de contexto.
- Opciones de despliegue: motores de la familia Xceed (CUDAXceed como hub unificado y los forks por arquitectura: VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.fitq` es propio y no GGUF estandar, pese a la etiqueta `gguf` del repositorio.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-16G-32k | 30B segun nombre (metadatos: 2.772.159.744) | 32k | `.fitq` (FITQ 1.0, 2,93 bpw) | Apache-2.0 | Cuantizacion de 16 GB para RTX A4000 y otros; 244 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B segun nombre | no disponible | no disponible | Apache-2.0 (heredada) | Modelo base sin cuantizar; referencia de calidad |
| Otras cuantizaciones de Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas FITQ o GGUF en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la relacion de herencia de licencia.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: los metadatos del Hub indican 2.772.159.744 parametros frente a los 30B del nombre del modelo, sin explicacion del autor; conviene verificar el modelo base antes de desplegar.
- Perdida de calidad por cuantizacion no cuantificada: la conversion usa `--quality fast` y 2,93 bpw, pero no se publican metricas de degradacion frente al modelo original.
- Formato propietario: `.fitq` requiere los motores Xceed; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad real fuera del ecosistema del autor.
- Idiomas no declarados: no se puede asumir cobertura multilingue ni calidad en castellano.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion ni evaluacion de fidelidad multimodal.
- Etiquetas y metadatos contradictorios: el repositorio incluye la etiqueta `gguf` junto a `fitq`, lo que puede provocar expectativas erroneas de compatibilidad con herramientas GGUF.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial con atribucion y conservacion del aviso de licencia, pero la model card no detalla terminos adicionales del autor del modelo base.
- Comunidad muy reducida: 244 descargas y 0 likes en el momento de la consulta, sin discusiones ni informes independientes de uso.
- Verificacion de integridad parcial: el SHA-256 aparece truncado en la model card (829d924d39596ccb4b348ff2...); la comprobacion completa depende del archivo SHA256SUMS.txt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-16G-32k
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador interactivo de configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Suite completa MoE + Dense: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md

# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw es un checkpoint cuantizado del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664 el 22 de diciembre de 2026. Utiliza el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion por trellis (enrejado) disenado para ser portable entre hardware CUDA y Apple Metal sin reconversion por arquitectura. El objetivo declarado es caber en 24 GiB de VRAM con una tasa efectiva de 4,50 bpw y un presupuesto de contexto de 128k, tomando como referencia una NVIDIA GeForce RTX 3090 (sm_86) con KV cache en q8.

El modelo base es de 30B de parametros (los metadatos del Hub reportan 2.772.159.744 parametros de pesos completos, cifra que no coincide con la nomenclatura 30B del nombre, lo que constituye una discrepancia no resuelta en la informacion disponible). El pipeline declarado es image-text-to-text, lo que indica capacidad multimodal de imagen y texto. La licencia es Apache 2.0, heredada del modelo upstream.

Su relevancia practica reside en ofrecer una via para ejecutar un modelo de 30B multimodal en GPUs de consumo de 24 GB, con un drafter especulativo DFlash-2 incluido en el repositorio (1,49 GB, 5 capas, B=16) para decodificacion especulativa sin perdida mediante los runtimes AmpereXceed-Dense y VoltaXceed-Dense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de la arquitectura no publicados en la informacion disponible) |
| Parametros totales | 30B segun la nomenclatura del modelo; los metadatos del Hub indican 2.772.159.744 parametros de pesos (discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (presupuesto de calidad objetivo declarado para la cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 con 4,50 bpw efectivos; KV cache en q8; drafter DFlash-2 en VTQ_T4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | FITQ (.fitq) como formato principal; GGUF (VTQ_T4) para el drafter especulativo |

Datos adicionales de empaquetado: tamano del repositorio 20,3 GB; tamano del checkpoint cuantizado 18,81 GB; drafter 1,49 GB (1,39 GiB); verificacion de integridad `fitq verify PASS` con SHA-256 documentado en SHA256SUMS.txt.

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B-Uncensored (tipo de transformer, atencion, datos de entrenamiento, uso de RLHF o DPO). Lo que si se documenta es la capa de cuantizacion: FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion por enrejado que produce checkpoints deterministas y neutrales respecto al hardware. Segun la especificacion del formato, el mismo archivo .fitq se ejecuta en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, asi que tambien en Apple Metal, sin necesidad de reconversion especifica por arquitectura. La asignacion de cuantizacion se determina unicamente por el presupuesto de VRAM (24 GiB), el contexto (128k) y el tipo de dato de la KV cache (q8).

La conversion se realizo en EPYC2 (3x Tesla V100, sm_70) con el fork publico fitq-Volta, derivado de Morrowmake/fitq bajo Apache 2.0. El repositorio incluye ademas un drafter especulativo DFlash-2 (`muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf`, 5 capas, B=16, VTQ_T4) para decodificacion especulativa sin perdida (flag `--no-relax`) en los runtimes AmpereXceed-Dense (axd) y VoltaXceed-Dense (vxd). El mismo drafter es compatible tanto con el checkpoint original como con la variante Uncensored.

## Capacidades

- Generacion de texto conversacional en modo chat, segun el tag conversational del repositorio.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de descripcion, extraccion y analisis visual con salida textual.
- Contexto de hasta 128k tokens segun el presupuesto de calidad declarado.
- Ejecucion via decodificacion especulativa con el drafter DFlash-2 incluido, sin perdida de calidad con `--no-relax`.
- El modelo es una variante "uncensored", es decir, derivada de un modelo base sin las restricciones de rechazo habituales; no se especifican detalles adicionales.
- Soporte de tool calling, function calling o capacidades de agente: no disponible en la informacion proporcionada.
- Idiomas concretos soportados: no disponible.

## Casos de uso

- Atencion al cliente multimodal de largo alcance: el modelo procesa imagenes junto con texto y mantiene hasta 128k tokens de contexto, lo que permite hilos largos con capturas de pantalla o documentos adjuntos. La cuantizacion a 4,50 bpw hace viable el despliegue en una unica GPU de 24 GB.
- Analisis de documentacion tecnica con imagenes: para revisiones de diagramas de arquitectura, planos o capturas de error, el modelo combina la lectura de la imagen con el razonamiento textual en una unica llamada.
- Generacion de codigo asistida por capturas: dado el ejemplo de uso incluido en la model card (escribir una busqueda binaria iterativa en Python), el modelo resulta adecuado para convertir capturas de consola, fragmentos de documentacion o diagramas en codigo funcional.
- Despliegue en estaciones de trabajo con RTX 3090: con un presupuesto verificado de 24 GiB de VRAM y sm_86, el checkpoint permite pruebas locales de un modelo de 30B multimodal sin depender de GPUs de centro de datos.
- Inferencia acelerada en produccion: la combinacion del checkpoint FITQ con el drafter DFlash-2 y los runtimes axd/vxd reduce la latencia por token manteniendo salida sin perdida con `--no-relax`, util para servicios de generacion interactiva.
- Experimentacion con cuantizacion por trellis: para equipos de investigacion interesados en comparar calidad y rendimiento de cuantizacion entre formatos (FITQ frente a GGUF o cuantizaciones tradicionales) sobre el mismo modelo base cuantizado resulta un artefacto reproducible, con hashes SHA-256 verificables.
- Portabilidad entre GPUs y Apple Metal: gracias a la neutralidad de hardware del formato, el mismo archivo sirve para desarrollo en Mac con Metal y despliegue en GPU CUDA Ampere, Ada, Hopper o Blackwell sin conversiones adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: presupuesto objetivo de 24 GiB. El checkpoint FITQ ocupa 18,81 GB en disco a 4,50 bpw; la KV cache en q8 y el contexto de 128k condicionan el consumo restante. El drafter anade 1,49 GB.
- GPU de referencia: NVIDIA GeForce RTX 3090 24GB (sm_86), segun los tags y el presupuesto declarado.
- Compatibilidad CUDA: sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120 (Ampere, Ada, Hopper, Blackwell), ademas de Apple Metal y el fork Volta sm_70 usado para la conversion.
- GPU de centro de datos indicadas en la documentacion del formato: A100 (Ampere), H100 (Hopper), V100 (Volta, via fork). No se dan cifras de rendimiento por GPU.
- Cabe en GPU de consumo: si, explicitamente disenado para 24 GB (RTX 3090 y tarjetas equivalentes).
- Opciones de despliegue: runtimes AmpereXceed-Dense (axd) y VoltaXceed-Dense (vxd) con el formato .fitq. No se menciona soporte en la informacion disponible de vLLM, llama.cpp, Ollama ni TGI para el archivo .fitq.
- Latencia y throughput: no disponibles. Se indica que la decodificacion especulativa con DFlash-2 es sin perdida, pero sin cifras de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw | 30B (nomenclatura) | 128k | FITQ (.fitq) + drafter GGUF | 4,50 bpw, KV q8 | Apache 2.0 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B (nomenclatura) | no disponible | no disponible | pesos completos | Apache 2.0 |
| Muse-Glimmer-1.5-30B original | 30B (nomenclatura) | no disponible | no disponible | pesos completos | no disponible |

La informacion disponible no incluye datos de rendimiento del modelo base ni del checkpoint cuantizado, por lo que no es posible una comparativa cuantitativa. El drafter DFlash-2 es compatible con ambas variantes (original y Uncensored) segun la model card.

## Limitaciones y advertencias

- El estado "Uncensored" implica que el modelo no aplica mecanismos de rechazo; en produccion expone a contenido que un modelo filtrado evitaria y exige controles de moderacion externos.
- La discrepancia entre la nomenclatura 30B y los parametros reportados en los metadatos del Hub (2.772.159.744) no se aclara en la informacion disponible; conviene verificar el modelo base antes de dimensionar recursos.
- Riesgo de alucinacion: no se han publicado datos de calidad ni benchmarks del checkpoint cuantizado, por lo que no hay evidencia publica de que 4,50 bpw mantenga la fidelidad del modelo original.
- La cuantizacion FITQ tiene un ecosistema de runtimes limitado (axd, vxd y fork de Volta segun la documentacion); no se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers.
- El presupuesto de calidad `--quality fast` a 128k sugiere compromisos de calidad en contextos muy largos que no se cuantifican.
- No se especifican los idiomas soportados ni sesgos conocidos; el checkpoint no cuenta con datos de evaluacion publicados.
- Licencia Apache 2.0: permite uso comercial y modificaciones, con obligaciones de atribucion y conservacion del aviso de licencia. Al ser una derivacion cuantizada, las condiciones del modelo upstream se mantienen.
- Repositorio con 134 descargas y 0 likes en el momento de la consulta; no existe validacion de terceros sobre el estado integrado mas alla de la verificacion SHA-256 del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Runtime AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Runtime VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense

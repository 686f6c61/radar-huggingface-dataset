# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ2-5.5bpw es un checkpoint cuantizado en formato FITQ 2.0 (trellis quantized a 5,50 bits por peso) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un fine-tune sin censura de Muse-Glimmer-1.5-30B orientado a tareas de imagen-texto a texto y conversacion. Lo publica el usuario karwin7664 dentro del ecosistema CUDAXceed, junto con el cuantizador abierto Morrowmake/fitq (v2.0.1). Su objetivo es reducir el modelo base a un perfil de "flagship casi sin perdida" pensado para GPUs de 24 GB de VRAM.

El modelo combina pesos de texto (18,32 GiB en GPU) y una torre de vision fq6 (1,35 GiB), sumando 19,67 GiB de pesos en GPU. La cuantizacion se hizo con redondeo trellis bilateral H_out y se evaluo frente al modelo BF16 original mediante `fitq eval`. El repositorio ocupa 21,1 GB y los metadatos del Hub reportan 6.556.744.592 parametros de pesos completos, una cifra que no concuerda con el nombre "30B" y que conviene verificar antes de confiar en cualquier estimacion de tamano.

Es relevante para quienes quieren ejecutar un modelo cabecera de ~30B con capacidades multimodales en hardware de 24 GB sin licencias restrictivas (Apache-2.0), aunque el soporte nativo de inferencia FITQ 2.0 en los motores CUDAXceed esta anunciado como objetivo para la version v1.1, todavia no disponible. Los datos de la model card son escasos: no se describen arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `muse_glimmer`; no se detalla transformer, MoE o hibrida) |
| Parametros totales | 6.556.744.592 segun metadatos del Hub; el nombre indica 30B, discrepancia no aclarada |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible (la model card menciona una cache KV de 32k como referencia) |
| Tipos de cuantizacion | FITQ 2.0 (trellis) a 5,50 bpw; pesos de texto en 5,5 bpw y torre de vision en fq6 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base, `LICENSE` preservado) |
| Formato de pesos | safetensors (libreria `trellis`, tag `fitq2`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B-Uncensored: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimension oculta o cabezas de atencion. Los tags indican que es un modelo multimodal de tipo imagen-texto a texto y conversacional. Tampoco se detallan los datos de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o tecnicas equivalentes; unicamente se sabe que es un fine-tune "uncensored" que elimina o relaja las restricciones de rechazo del modelo original.

La innovacion tecnica del repositorio reside en la cuantizacion FITQ 2.0 (v2.0.1) de Morrowmake/fitq, una tecnica trellis con redondeo bilateral sobre H_out que se aplica con la intencion de mantener una precision casi identica al BF16 a 5,50 bpw. Segun la model card, el checkpoint se verifico y se evaluo directamente contra el modelo BF16 original. El soporte nativo de inferencia para este formato en CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed) esta planificado para v1.1.

## Capacidades

- Generacion de texto y conversacion multi-turno, con etiqueta de pipeline `image-text-to-text`.
- Comprension de imagenes y texto: el modelo base es multimodal y el repo incluye una torre de vision cuantizada en fq6.
- Comportamiento "uncensored": el fine-tune relaja los rechazos del modelo original, lo que permite generar contenido que los modelos alineados habitualmente declinan.
- Razonamiento y generacion de codigo: no disponible como capacidad verificada en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas en el repositorio.
- Modo de pensamiento o etiquetas think: no disponible (la model card no las menciona).

## Casos de uso

- Despliegue multimodal en GPU de 24 GB: el checkpoint ocupa 19,67 GiB de pesos en GPU, de modo que cabe en una RTX 3090 (24 GB), una RTX 4090, un RTX 6000 Ada o una RTX PRO 6000, dejando margen para cache KV (0,241 GiB en int8 a 32k) y overhead de runtime.
- Descripcion de imagenes y generacion de texto asistida por vision: la torre de vision fq6 permite procesar imagenes junto con texto, aplicable a altas automaticas, moderacion inversa o etiquetado de contenidos.
- Investigacion de seguridad y sesgos: el caracter "uncensored" lo hace util para estudiar que contenidos genera un modelo sin alineacion estricta, dentro de un entorno controlado.
- Generacion creativa sin filtros: escritura de ficcion, guiones o escenarios donde el usuario necesita que el modelo no rechace temas sensibles.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta la evaluacion frente al BF16 original con `fitq eval`, por lo que sirve como caso de estudio de cuantizacion trellis a 5,50 bpw.
- Conversacion con cache KV de 32k: con 0,241 GiB de cache en int8 para una ventana de 32k, es viable mantener sesiones largas en GPU consumer de 24 GB.
- Prototipado en el ecosistema CUDAXceed: quienes planean usar los forks AdaXceed o AmpereXceed pueden preparar su infraestructura mientras llega el soporte nativo FITQ 2.0 previsto en v1.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el checkpoint se evaluo con `fitq eval` frente al modelo BF16 original, pero no se publican numeros concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,67 GiB de pesos en GPU (18,32 GiB de texto + 1,35 GiB de vision) mas cache KV de 0,482 GiB FP16 o 0,241 GiB INT8 para 32k de contexto.
- GPU recomendadas: RTX 3090 / RTX 4090 / RTX 6000 Ada / RTX PRO 6000 (24 GB o mas); tambien A100 40/80 GB o H100 si se usa el formato FITQ en un fork CUDAXceed compatible (AmpereXceed, AdaXceed, BlackwellXceed).
- GPUs consumer: cabe en tarjetas de 24 GB como RTX 3090, RTX 4090, RTX 5090 (32 GB) y RTX PRO 6000 Blackwell; en tarjetas de 16 GB no cabe con este presupuesto de bits.
- Opciones de despliegue: los motores CUDAXceed y sus forks por arquitectura, con soporte nativo FITQ 2.0 anunciado para v1.1; las herramientas Morrowmake/fitq (v2.0.1) permiten verificar el checkpoint y ejecutar evaluaciones. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 6,56B segun Hub (nombre 30B) | FITQ 2.0, 5,5 bpw, ~19,7 GiB | 32k en cache de referencia | Apache-2.0 | HF karwin7664; inferencia FITQ en v1.1 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | BF16 de origen | no disponible | Apache-2.0 | HF, modelo base |
| Otros modelos "uncensored" de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento ni parametros exactos con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub reportan 6,56B frente a los 30B del nombre; debe verificarse antes de planificar despliegues.
- Sin datos de entrenamiento ni arquitectura: no se puede evaluar la composicion del dataset ni si el modelo utiliza MoE.
- Sin benchmarks publicados: el rendimiento real frente al BF16 o a modelos comparables no esta documentado.
- Riesgo de alucinacion y sesgos: inherente a cualquier modelo sin datos de evaluacion; el fine-tune "uncensored" puede agravar la generacion de contenido sesgado o inapropiado en produccion.
- Idiomas no especificados: no hay garantia de rendimiento multilingue.
- Soporte de inferencia incompleto: las herramientas CUDAXceed con inferencia nativa FITQ 2.0 estan anunciadas para v1.1; hoy solo estan disponibles las utilidades de verificacion y evaluacion de Morrowmake/fitq.
- Licencia Apache-2.0 permisiva para uso comercial, pero la responsabilidad sobre el contenido generado sin alineacion recae en el desplegador.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-5.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Ecosistema CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Configurador y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador y verificador FITQ: https://github.com/Morrowmake/fitq
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense , https://github.com/wjsghk7664/TuringXceed-Dense , https://github.com/wjsghk7664/AmpereXceed-Dense , https://github.com/wjsghk7664/AdaXceed-Dense , https://github.com/wjsghk7664/BlackwellXceed-Dense
- X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

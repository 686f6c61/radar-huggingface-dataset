# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw es un checkpoint cuantizado del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664 dentro del ecosistema CUDAXceed/FITQ. Utiliza el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), una cuantizacion trellis a 5,50 bits por peso que reduce el peso a unos 21,95 GB, pensada para caber en una GPU de 24 GiB de VRAM como la RTX 3090 (`sm_86`) manteniendo una ventana de contexto objetivo de 32k.

El modelo cubre el pipeline image-text-to-text, es decir, entrada de imagen y texto con salida conversacional, y hereda la licencia Apache 2.0 del modelo base. Su relevancia practica radica en que permite ejecutar un modelo de la familia de 30B multimodales en hardware consumer Ampere (RTX 3090) con el runtime CUDAXceed, que ofrece kernels nativos para distintos niveles de arquitectura CUDA (`sm_61` a `sm_121a`).

La informacion disponible procede principalmente de los metadatos del Hub y de la model card del propio repositorio de cuantizacion; no se han publicado fichas de arquitectura detalladas, composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); arquitectura interna no disponible |
| Parametros totales | Metadatos del Hub: 2.772.159.744 (el nombre del repositorio indica 30B; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k (valor objetivo declarado en la conversion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis), 5,50 bpw; KV cache en `q8` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`); el repo incluye tags `gguf`, pero la model card declara el formato `.fitq` |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo base. El pipeline declarado es image-text-to-text, lo que implica un backbone de lenguaje combinado con un codificador visual, pero no se especifican el tipo de transformer, el numero de capas, la dimension de los cabezales ni el mecanismo de fusion multimodal.

El checkpoint cuantizado se ha generado automaticamente en el EPYC2 FITQ Model Factory mediante cuantizacion trellis FITQ 1.0 a 5,50 bpw, con verificacion de integridad (`fitq verify`). El runtime CUDAXceed, en sus distintos forks (AmpereXceed, HopperXceed, BlackwellXceed, etc.), permite ejecutar el modelo en GPU NVIDIA con decodificacion a velocidad nativa de Tensor Cores. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, la etapa de alineacion (RLHF/DPO) ni innovaciones de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32k tokens.
- Procesamiento de imagen como entrada (pipeline image-text-to-text).
- Razonamiento multimodal sobre imagenes, descripcion de contenido visual y respuesta a preguntas sobre imagenes.
- Ejecucion en GPU Ampere consumer (RTX 3090, 24 GiB) mediante CUDAXceed.
- Compatibilidad con multiplicidad de hardware CUDA `sm_70` en adelante y Metal (formato portatil).
- Soporte de KV cache cuantizado en `q8`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente visual local en estacion de trabajo: el modelo, a 5,50 bpw y con 22 GB, cabe en una RTX 3090 y permite describir imagenes y mantener conversaciones multi-turno sobre ellas sin depender de APIs externas.
- Analisis de capturas de pantalla en pipeline de QA: integrado en CUDAXceed, se puede usar para revisar imagenes generadas o capturas de interfaz y devolver texto descriptivo o diagnosticos, con el modelo cargado en una sola GPU.
- Prototipado de sistemas multimodal en investigacion: con contexto de 32k, permite pruebas de razonamiento multimodal y estudio de calidad post-cuantizacion frente al modelo base.
- Generacion de descripciones para conjuntos de imagenes: procesado por lotes de imagenes en una sola GPU con KV cache `q8` para reducir memoria en sesiones largas.
- Evaluacion de tecnicas de cuantizacion trellis: el checkpoint FITQ 1.0 sirve como referencia practica para estudiar la degradacion de calidad a 5,50 bpw en tareas image-text-to-text.
- Despliegue de demo publica en Vast.ai o RunPod: la model card incluye plantillas de despliegue en la nube con gate de hardware (GPU de 24 GiB), pensadas para servir el modelo como endpoint de inferencia.
- Educacion y experimentacion en universidades: hardware Ampere accesible (RTX 3090) y runtime CUDAXceed con forks para distintas arquitecturas reducen la barrera para experimentar con modelos multimodales de ~30B cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica la verificacion de integridad `fitq verify` y los parametros de conversion (5,50 bpw, 21,95 GB, contexto objetivo 32k, `--quality fast`).

## Requisitos de hardware

- VRAM estimada: 24 GiB segun la model card (peso de 21,95 GB mas espacio de activaciones y KV cache `q8` para contexto de 32k). La RTX 3090 de 24 GB es la referencia de sm_86.
- GPU recomendadas (nativas): RTX 3090 (AmpereXceed-Dense, sm_86), V100 (VoltaXceed-Dense, sm_70), RTX 6000/8000 o T4 (TuringXceed-Dense, sm_75), RTX 40/L40S/RTX 6000 Ada (AdaXceed-Dense, sm_89), H100/H200 (HopperXceed-Dense, sm_90a), B200/RTX 50/RTX PRO 6000 (BlackwellXceed-Dense, sm_100a/103a/120a/121a).
- GPUs consumer: cabe en una RTX 3090 de 24 GB, que es el objetivo declarado. No hay confirmacion para GPUs consumer con menos VRAM (RTX 4090 de 24 GB seria compatible funcionalmente por capacidad, aunque no esta listada como objetivo declarado).
- Opciones de despliegue: runtime CUDAXceed y sus forks por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, HopperXceed, BlackwellXceed), tooling FITQ (`fitq-Volta`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato / bpw | VRAM objetivo | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw (este) | FITQ 1.0, 5,50 bpw | 24 GiB | 32k objetivo | Apache 2.0 | Cuantizado con CUDAXceed, 980 descargas, 1 like |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | Pesos originales (preciso) | No disponible | No disponible | Apache 2.0 | Modelo base; no hay datos de bench ni de arquitectura en la informacion disponible |
| Otras alternativas de modelos image-text-to-text de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos de modelos similares en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (VLMs de unos 30B) no esta disponible en la informacion recopilada.

## Limitaciones y advertencias

- El apodo "Uncensored" proviene del modelo base y probablemente implica un ajuste para reducir rechazos en contenidos sensibles; no hay documentacion disponible sobre los criterios de ese ajuste ni de las salvaguardas.
- El numero de parametros declarado en los metadatos del Hub (2.772.159.744) no concuerda con el nombre del repositorio ("30B") ni con un peso de 21,95 GB a 5,50 bpw; conviene verificar el modelo base antes de usarlo en produccion.
- El formato FITQ 1.0 es propietario del ecosistema CUDAXceed: no hay evidencia de soporte en runtimes estandar (llama.cpp, vLLM, Ollama, TGI), lo que limita su portabilidad fuera de ese toolchain.
- Riesgo de alucinacion propio de modelos cuantizados a 5,50 bpw; no hay mediciones de degradacion frente al modelo base.
- No se indican los idiomas soportados; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 heredada permite uso comercial, pero el autor no declara atribuciones adicionales requeridas; revisar el fichero LICENSE del repo.
- El contexto de 32k es un objetivo de calidad de la conversion (`--quality fast`) y no necesariamente el maximo del modelo base; no hay mediciones de calidad a distintas longitudes de contexto.
- La model card incluye enlaces a la nube (Vast.ai, RunPod) con codigos de referido; no constituyen requisito tecnico del modelo.
- No hay benchmarks publicados que respalden el rendimiento en tareas reales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-5.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantillas de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov

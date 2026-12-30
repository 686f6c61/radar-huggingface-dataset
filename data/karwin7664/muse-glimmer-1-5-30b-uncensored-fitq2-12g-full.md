# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full es una version cuantizada del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por karwin7664. El checkpoint usa el formato de cuantizacion FITQ 2.0 (tambien etiquetado como FITQ o FITQ2) basado en trellis y orientado a tareas de image-text-to-text: recibe texto e imagenes y produce respuestas conversacionales.

La relevancia practica del artefacto es su huella en VRAM: segun la model card, el checkpoint ocupa unos 9,78 GiB en GPU (8,43 GiB de pesos de texto y 1,35 GiB de vision en formato fq6), con un tamano de repositorio de 10,5 GB. El objetivo declarado es ejecutar tanto el modelo de lenguaje como el codificador de vision en GPUs de 12 GB, dejando margen para cache KV de 32k tokens o mas y activaciones.

El ID del repositorio indica "30B", pero los parametros de pesos completos reportados por los metadatos del Hub son 3.636.022.416. No hay disponible informacion que explique la discrepancia, por lo que las cifras de tamano devem interpretarse con prudencia y verificarse en el propio repositorio antes de planificar despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; la model card no detalla la arquitectura del backbone) |
| Parametros totales | 3.636.022.416 segun metadatos del Hub; el nombre del repositorio indica 30B (discrepancia sin explicar en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; la model card indica margen para cache KV de 32k+ tokens en una GPU de 12 GB |
| Tipos de cuantizacion | FITQ 2.0 (v2.0.1), cuantizacion trellis de 15 codigos, 2.12 bpw ("12G-Full"), vision en fq6 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, formato FITQ 2.0) |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura del backbone del modelo base; solo se indica que es un modelo multimodal de tipo image-text-to-text. El checkpoint es una cuantizacion del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, etiquetado como "uncensored", lo que en la practica suele implicar un ajuste alineado para reducir rechazos o filtros de contenido, aunque la informacion proporcionada no detalla el proceso de ajuste.

El proceso de cuantizacion destaca por dos tecnicas: redondeo trellis bilateral sobre H_out y una comprobacion de "scale healing" con +0 B por fila (opcion --heal). Segun la model card, el post-procesado redujo la KL de validacion un 14,12% (14,87% en la metrica macro). La evaluacion se realizo con la herramienta fitq eval comparando directamente contra el modelo original en BF16. La cuantizacion se genero con Morrowmake/fitq v2.0.1 (codigo Apache-2.0, especificacion de formato CC BY 4.0).

## Capacidades
- Generacion de texto conversacional en formato multimodal.
- Comprension de imagenes combinada con instrucciones de texto (pipeline image-text-to-text).
- Vision integrada: el checkpoint incluye pesos de vision cuantizados en fq6 (1,35 GiB).
- Modelo etiquetado como "uncensored" por el autor del modelo base, orientado a reducir rechazos en conversacion.
- Compatibilidad declarada con el ecosistema CUDAXceed (sdks y forks por arquitectura de GPU) mediante FITQ 2.0 nativo, orientado a v1.1.
- Soporte de tool calling, agentes, razonamiento multi-paso, thinking mode, audio o generacion de codigo: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de imagenes en GPU de 12 GB: el checkpoint cabe completo en VRAM con pesos de texto y vision residentes, lo que permite describir imagenes, extraer informacion de capturas o documentos escaneados sin descargar a CPU.
- Chat multimodal local en estaciones de trabajo: el margen de memoria permite caches KV de 32k+ tokens, adecuado para conversaciones largas que alternan texto e imagenes.
- Prototipado con GPUs de consumo: los pesos de 9,78 GiB permiten experimentar con modelos multimodales en tarjetas como RTX 3060 12 GB, RTX 4070/4070 Super 12 GB o RTX 4080 sin recurrir a servidores.
- Evaluacion de modelos sin censura: el ajuste "uncensored" del modelo base lo hace apto para estudios sobre comportamiento de modelos ante contenido sensible, en entornos controlados.
- Integracion con CUDAXceed: para equipos que ya usan el ecosistema CUDAXceed, el checkpoint ofrece ejecucion nativa FITQ 2.0 con kernels por arquitectura (Turing, Ampere, Ada, Hopper, Blackwell).
- Benchmarking reproducible de cuantizacion: al incluir resultados de evaluacion KL frente al modelo BF16 y herramientas fitq eval, sirve como referencia para validar la perdida de calidad de FITQ 2.0 en un modelo multimodal real.
- Despliegue en notebooks o entornos edge con GPU dedicada: el repo de 10,5 GB se descarga y se carga en una sola GPU de 12 GB, lo que simplifica demos y pruebas de concepto frente a modelos de 30B en BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de calidad es el descenso de la KL de validacion del 14,12% (macro -14,87%) tras el scale healing de +0 B, medido con fitq eval contra el modelo BF16 original.

## Requisitos de hardware
- VRAM estimada: unos 9,78 GiB en GPU con pesos de texto (8,43 GiB) y vision (1,35 GiB) residentes; el tamano del repositorio es de 10,5 GB.
- Orientado a GPUs de 12 GB de VRAM, con margen para cache KV de 32k+ tokens y activaciones.
- GPU recomendadas segun ecosistema: soporte nativo por arquitectura en T4, Quadro RTX 6000/8000, 2080 Ti (Turing); A100, RTX 30 (Ampere); RTX 40, L40S, RTX 6000 Ada (Ada); H100, H200, GH200 (Hopper); B200, B300, RTX PRO 6000, RTX 50 (Blackwell).
- Cabe en GPU de consumo de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4070 Super, RTX 4080); en tarjetas de 8 GB no caben ambos dominios completos.
- Opciones de despliegue: CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) con soporte FITQ 2.0; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full | 3.636.022.416 (metadatos Hub) | 32k+ con margen en 12 GB | image-text-to-text | Apache-2.0 | Cuantizado FITQ 2.0, 10,5 GB |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | No disponible | No disponible | image-text-to-text | Apache-2.0 | Modelo base en BF16 |
| Otros modelos multimodales | No disponible | No disponible | image-text-to-text | No disponible | Sin datos en la informacion proporcionada |

No hay datos suficientes en la informacion disponible para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias
- Riesgo de alucinacion: es un modelo de lenguaje multimodal sin benchmarks publicados en la informacion disponible; la calidad frente al BF16 solo se mide por KL, no por tareas.
- Sesgos: el ajuste "uncensored" puede reducir filtros y aumentar respuestas problematicas o sesgadas; requiere evaluacion propia antes de uso en produccion.
- Discrepancia de tamano: el nombre indica 30B pero los metadatos del Hub reportan 3.636.022.416 parametros; verificar el contenido real de los shards antes de planificar recursos.
- Idiomas soportados: no disponibles; no hay garantia de calidad multilingue.
- Contexto: no se documenta la longitud maxima oficial; el dato de 32k+ proviene del margen de VRAM estimado, no de una especificacion del modelo.
- Licencia: Apache-2.0 permite uso comercial, pero el checkpoint deriva de un modelo "uncensored" cuyas implicaciones legales y de contenido deben revisarse segun la jurisdiccion.
- Compatibilidad restringida: el formato FITQ 2.0 solo tiene soporte declarado en CUDAXceed (v1.1 objetivo); no hay indicacion de soporte en ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI.
- Dependencia de kernel nativo: el rendimiento depende de los kernels por arquitectura de GPU de CUDAXceed; sin ellos la ejecucion puede no ser posible o degradarse.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) de CUDAXceed: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq: https://github.com/Morrowmake/fitq

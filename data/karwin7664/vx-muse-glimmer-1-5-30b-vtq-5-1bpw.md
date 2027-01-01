# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw es una cuantizacion de precision casi sin perdidas del modelo multimodal Muse-Glimmer-1.5-30B (autor original `meta-models`), publicada por el usuario `karwin7664`. Utiliza el formato propietario VTQ_T5 a 5,125 bits por peso (bpw) con un SQNR medio declarado de 28,37 dB, orientado especificamente a GPUs NVIDIA Volta (Tesla V100, `sm_70`) y a tarjetas con 24 GB o mas de VRAM.

El paquete incluye cuatro artefactos GGUF: el backbone principal de 30B (16,64 GiB), un drafter especulativo DFlash-2 de 5 capas (1,39 GiB), el proyector multimodal de la torre de vision de 50 capas (1,15 GiB) y un fichero adicional. Segun la model card, el conjunto completo (30B + DFlash-2 + vision F16 + KV de 32K) cabe en una unica V100 de 32 GB.

Su relevancia radica en que propone una via de ejecucion nativa para hardware Volta, mapeando VTQ a los Tensor Cores `m8n8k4` en FP16, con mejoras declaradas de +27-55 % en prefill y +25-35 % en decode frente a Q4_K o FITQ-128. El modelo trabaja la tarea image-text-to-text y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de texto + torre de vision de 50 capas); decodificacion especulativa con DFlash-2 de 5 capas |
| Parametros totales | 2.772.159.744 segun metadatos del Hub (etiquetado como 30B en el nombre y en la model card; discrepancia no resuelta) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K KV segun la model card (no se detalla la ventana nominal del modelo base) |
| Tipos de cuantizacion | VTQ_T5 a 5,125 bpw (backbone y mmproj), VTQ_T4 + Q8_0 (drafter DFlash-2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3) con cuantizacion vectorial/lattice VTQ; repo de 21,6 GB |

Ficheros incluidos:

| Fichero | Precision / rol | Tamano |
|---|---|---:|
| `muse_glimmer_1_5_30b_vtq_t5.gguf` | Backbone 30B, VTQ_T5, SQNR medio 28,37 dB | 16,64 GiB |
| `muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf` | Drafter especulativo DFlash-2 de 5 capas (VTQ_T4 + Q8_0) | 1,39 GiB |
| `muse_glimmer_1_5_30b_mmproj_vtq_t5.gguf` | Torre de vision de 50 capas, mmproj VTQ_T5, SQNR 28,36 dB | 1,15 GiB |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un modelo vision-language de arquitectura densa con un backbone de lenguaje y una torre de vision de 50 capas conectada mediante un proyector multimodal (`mmproj`). Sobre esa base, esta publicacion anade un drafter especulativo DFlash-2 de 5 capas que acelera la decodificacion mediante decodificacion especulativa.

La cuantizacion emplea VTQ (vector/lattice quantization) en su variante 1.0, descrita por el autor como *calibration-free*. El backbone usa VTQ_T5 a 5,125 bpw con un SQNR medio de 28,37 dB y el proyector de vision VTQ_T5 con 28,36 dB. El motor de ejecucion es VoltaXceed-Dense (`vxd` v0.1.1), con forks compatibles para Turing, Ampere, Ada, Hopper y Blackwell dentro del ecosistema CUDAXceed.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones de atencion (atencion lineal, SSM, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`) mediante la torre de vision de 50 capas y su proyector multimodal.
- Decodificacion especulativa con el drafter DFlash-2 de 5 capas, pensada para reducir la latencia de generacion.
- Ejecucion nativa en Tensor Cores FP16 de Volta (`m8n8k4`), lo que segun el autor mejora prefill y decode frente a cuantizaciones genericas.
- Compatibilidad con el ecosistema de motores Xceed (CUDAXceed y forks por arquitectura de GPU).
- Razonamiento, codigo, matematicas, tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un VLM de 30B en infraestructura Volta existente: el paquete permite ejecutar backbone, drafter y torre de vision en una unica V100 de 32 GB, lo que evita migrar a Ampere o Hopper para servir un modelo multimodal de este tamano.
- Descripcion y extraccion de informacion de imagenes en pipelines documentales: el modelo recibe imagen y texto y devuelve texto, adecuado para generar descripciones o extraer campos de documentos escaneados mediante `mmproj`.
- Servicio de chat multimodal con contexto largo: la model card indica espacio para 32K de KV cache en la misma GPU, lo que permite conversaciones multi-turno con varias imagenes o historial extenso.
- Aceleracion de inferencia interactiva: el drafter DFlash-2 de 5 capas se usa en decodificacion especulativa para reducir la latencia percibida en generaciones largas, relevante en aplicaciones de asistencia en tiempo real.
- Integracion en entornos con CUDAXceed: los repositorios del ecosistema ofrecen builds nativos para Turing, Ampere, Ada, Hopper y Blackwell, de modo que el mismo GGUF puede desplegarse en flotas heterogeneas con un unico artefacto.
- Evaluacion comparativa de cuantizaciones en Volta: con SQNR de 28,37 dB a 5,125 bpw, el modelo sirve como referencia para medir la perdida de fidelidad frente a FP16 en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara metricas de fidelidad de la cuantizacion y mejoras relativas de velocidad:

| Metrica | Valor declarado |
|---|---|
| SQNR medio del backbone (VTQ_T5, 5,125 bpw) | 28,37 dB |
| SQNR del mmproj (VTQ_T5) | 28,36 dB |
| Mejora de prefill en Volta frente a Q4_K / FITQ-128 | +27-55 % |
| Mejora de decode en Volta frente a Q4_K / FITQ-128 | +25-35 % |

No hay cifras de MMLU, HumanEval, GSM8K ni de benchmarks multimodales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el autor indica que el conjunto completo (backbone 16,64 GiB + drafter 1,39 GiB + mmproj 1,15 GiB + KV de 32K) cabe en una V100 de 32 GB; el objetivo secundario son GPUs de 24 GB o mas.
- GPU objetivo principal: NVIDIA Tesla V100 (32 GB, `sm_70`), donde VTQ se mapea a Tensor Cores FP16 `m8n8k4`.
- GPUs compatibles segun los forks del ecosistema: Turing (T4, Quadro RTX 6000/8000, 2080 Ti), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, RTX PRO 6000, RTX 50).
- GPU de consumo: cabe en tarjetas de 24 GB o mas (por ejemplo RTX 4090 o RTX 3090) segun el requisito declarado de 24 GB+, aunque el motor principal esta optimizado para Volta.
- Opciones de despliegue: CUDAXceed (hub unificado) y los forks VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y BlackwellXceed-Dense. No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican valores absolutos; solo las mejoras relativas del +27-55 % en prefill y +25-35 % en decode en Volta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw | 30B etiquetados (2.772.159.744 en metadatos del Hub) | 32K KV | GGUF + VTQ 5,125 bpw | Apache 2.0 | Optimizado para Volta `sm_70`; incluye drafter DFlash-2 y mmproj |
| Muse-Glimmer-1.5-30B (modelo base) | 30B etiquetados | No disponible | Pesos originales del modelo base | No disponible | Referencia de fidelidad frente a la version cuantizada |
| Q4_K / FITQ-128 sobre el mismo backbone | 30B etiquetados | No disponible | GGUF | No disponible | Segun el autor, entre un 27 y un 55 % mas lentos en prefill en Volta y con menor SQNR |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cognitivo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre y la model card hablan de 30B, mientras que los metadatos del Hub indican 2.772.159.744 parametros de pesos completos. Conviene verificar el conteo real antes de planificar capacidad.
- Fichero incompleto: la tabla de ficheros de la model card queda truncada en un cuarto artefacto (`muse_glimmer_1_5_30b`), cuyo contenido y tamano no se detallan.
- Dependencia del ecosistema propio: la ejecucion optimizada requiere CUDAXceed o sus forks; no se documenta soporte en llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad.
- Optimizacion especifica para Volta: las mejoras de velocidad declaradas aplican a `sm_70`; en otras arquitecturas el comportamiento de VTQ no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion: no cuantificado por el autor; el modelo es un VLM de proposito general y no se publican evaluaciones de fidelidad factual.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificar.
- Sesgos: no se documentan sesgos conocidos ni analisis de seguridad en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los pesos originales deben cumplir tambien sus propios terminos, no detallados aqui.
- Estado de mantenimiento: 1 like y 6.145 descargas en el momento de la consulta; el repositorio se actualizo por ultima vez el 30 de diciembre de 2026, por lo que conviene revisar cambios recientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw
- Model card en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw/blob/main/README.ko.md
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense (motor principal): https://github.com/wjsghk7664/VoltaXceed-Dense
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla y guia de hardware en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- X / Twitter: https://x.com/CudaXceed

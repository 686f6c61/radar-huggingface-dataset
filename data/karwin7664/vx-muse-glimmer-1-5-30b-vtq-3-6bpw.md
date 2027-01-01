# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw es una cuantizacion de 3,625 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664 bajo el formato GGUF con el esquema de cuantizacion propietario VTQ (VoltaXceed Tensor Quantization). Incluye el backbone de 30B en VTQ_T3P5, un borrador especulativo DFlash-2 de 5 capas y un proyector multimodal (mmproj) de 50 capas para la torre de vision, lo que permite ejecutar el modelo completo en una unica Tesla V100 de 16 GB segun el autor.

El modelo base es un vision-language model de 30B de parametros, y esta variante anade soporte nativo para GPUs Volta (`sm_70`) mediante tensores cuantizados que se mapean a los Tensor Cores `m8n8k4` en FP16. El autor afirma mejoras de entre un 27 % y un 55 % en prefill y de entre un 25 % y un 35 % en decode frente a Q4_K o FITQ-128 en Volta, asi como una relacion senal-ruido (SQNR) media de 18,93 dB en el backbone y 28,36 dB en el mmproj.

La relevancia practica reside en que permite desplegar un modelo multimodal de 30B con contexto de 32K en hardware datacenter de generacion anticuada (V100) sin sacrificar el uso de Tensor Cores, algo que las cuantizaciones GGUF convencionales no consiguen con la misma eficiencia. El repositorio ocupa 16,4 GB y acumula 5.945 descargas desde su publicacion a finales de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense (vision-language model, backbone transformer denso segun tags `voltaxceed-dense` y `dflash2`) |
| Parametros totales | 2.772.159.744 (metadatos del Hub); el nombre y la model card indican 30B en el backbone |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; el autor menciona 32K KV Cache \
| Tipos de cuantizacion | VTQ_T3P5 (3,625 bpw) en backbone, VTQ_T4 + Q8_0 en DFlash-2, VTQ_T5 en mmproj |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3, esquema VTQ) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B emplea una arquitectura transformer densa con una torre de vision de 50 capas conectada mediante un proyector multimodal (`mmproj`). Esta variante anade tres componentes cuantizados independientes: el backbone de 30B en VTQ_T3P5 (11,77 GiB), un borrador especulativo DFlash-2 de 5 capas en VTQ_T4 + Q8_0 (1,39 GiB) y el proyector de vision en VTQ_T5 (1,15 GiB). El esquema VTQ, descrito por el autor como una cuantizacion vectorial/de red sin calibracion en GGUF v3, mapea los tensores a los Tensor Cores `m8n8k4` de Volta.

No se dispone de informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La model card no detalla estos aspectos del modelo base. Los unicos datos de rendimiento reportados por el autor son la SQNR media (18,93 dB en el backbone, 28,36 dB en el mmproj) y el uso de memoria en inferencia.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional (pipeline `image-text-to-text`).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base 30B; no detalladas de forma especifica en la model card).
- Vision-lenguaje: procesamiento conjunto de imagenes y texto mediante la torre de vision de 50 capas.
- Decodificacion especulativa nativa mediante el borrador DFlash-2 incluido en el repositorio.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modos especiales: no se menciona modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Despliegue en GPUs Volta (Tesla V100 de 16 GB o 32 GB): el modelo completo (backbone + vision + borrador especulativo) cabe en una V100 de 16 GB con unos 651,5 MiB de VRAM libre segun el autor, lo que permite reutilizar hardware datacenter antiguo para cargas multimodales.
- Atencion al cliente con imagenes: el pipeline `image-text-to-text` permite responder consultas sobre capturas, documentos escaneados o fotos de producto, con el modelo ejecutandose en una unica GPU de gama media.
- Extraccion estructurada de informacion: el autores reporta 304,6 tok/s en generacion estructurada, adecuado para parsear facturas, formularios o tickets con salida JSON.
- Preguntas y respuestas sobre imagenes (VQA): el autor reporta 146,9 tok/s en modo VLM Q&A, suficiente para asistencia visual interactiva.
- Copiloto de documentacion tecnica: procesamiento de manuales con imagenes y diagramas, con la ventana de contexto extendida mediante el KV Cache de 32K que el autor menciona.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible del esquema VTQ y del borrador DFlash-2 para estudios de decodificacion especulativa en arquitecturas antiguas.
- Despliegue en cloud GPU con plantillas preconfiguradas: el autor enlaza plantillas 1-Click para Vast.ai y RunPod, orientadas a demos y evaluaciones rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos reportados por el autor son los siguientes:

| Metrica | Valor |
|---|---|
| SQNR medio (backbone VTQ_T3P5) | 18,93 dB |
| SQNR del mmproj (VTQ_T5) | 28,36 dB |
| Velocidad VLM Q&A | 146,9 tok/s |
| Velocidad generacion estructurada | 304,6 tok/s |
| VRAM libre en V100 16 GB | 651,5 MiB |
| Mejora prefill en Volta frente a Q4_K/FITQ-128 | +27 % a +55 % |
| Mejora decode en Volta frente a Q4_K/FITQ-128 | +25 % a +35 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,3 GiB en total (backbone 11,77 GiB + DFlash-2 1,39 GiB + mmproj 1,15 GiB), mas KV Cache de 32K. El autor afirma que cabe en una Tesla V100 de 16 GB con 651,5 MiB libres.
- GPU recomendadas (segun el autor): Tesla V100 (`sm_70`) como objetivo nativo principal; tambien compatibles Turing (T4, RTX 6000/8000, 2080 Ti), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50).
- Consumer GPU: si cabe en tarjetas con 16 GB o mas de VRAM, aunque el esquema VTQ esta optimizado para Volta; en RTX 40/50 se recomienda usar el fork correspondiente (AdaXceed-Dense / BlackwellXceed-Dense).
- Motores de despliegue: CUDAXceed (hub unificado), VoltaXceed-Dense (nativo Volta), y forks especificos por generacion de GPU; el autor no menciona compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 146,9 tok/s en VLM Q&A y 304,6 tok/s en generacion estructurada, medidos por el autor en una V100 de 16 GB.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda proporcionada. El autor compara esta variante unicamente con cuantizaciones alternativas del mismo modelo (Q4_K, FITQ-128), indicando mejoras de prefill (+27-55 %) y decode (+25-35 %) en Volta, pero sin datos de modelos rivales de tamano o categoria similares.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw | 30B (backbone) | 32K (segun autor) | Apache 2.0 | GGUF VTQ |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | no disponible |
| Alternativas de 30B (VLMs) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El esquema VTQ es propietario del autor (repositorio VTQ y ecosistema CUDAXceed/VoltaXceed); no funciona con llama.cpp, Ollama ni vLLM por defecto, lo que limita su portabilidad.
- La cuantizacion a 3,625 bpw introduce degradacion inevitable frente al modelo original; el autor reporta SQNR de 18,93 dB en el backbone, pero no cuantifica el impacto en calidad generativa.
- El repositorio no documenta los idiomas soportados ni datos de evaluacion estandar (MMLU, HumanEval, etc.).
- La model card contiene afirmaciones de rendimiento no verificadas de forma independiente (146,9 tok/s, 651,5 MiB libres).
- Las etiquetas de la model card mencionan el uso en GPU no Volta (Turing, Ampere, Ada, Hopper, Blackwell), pero el rendimiento optimizado es especifico de Volta.
- La licencia Apache 2.0 no impone restricciones al uso comercial, pero el codigo de inferencia (CUDAXceed) tiene su propia licencia y condiciones no detalladas en la informacion proporcionada.
- Existen riesgos de alucinacion inherentes a los modelos de 30B sin evaluacion especifica publicada; no se dispone de estudios sobre sesgos del modelo base.
- Los enlaces externos del autor (Vast.ai, RunPod, sponsor) incluyen parametros de afiliacion, algo a tener en cuenta al evaluar la neutralidad de las recomendaciones de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw
- README en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw/blob/main/README.ko.md
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador interactivo de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Plantilla cloud (RunPod): https://github.com/wjsghk7664/cudaxceed-cloud

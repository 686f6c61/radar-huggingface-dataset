# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw

## Resumen
VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw es una cuantizacion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario karwin7664 en Hugging Face. Utiliza el esquema de cuantizacion vectorial VTQ_T5 con 5.125 bits por peso y un SQNR medio de 28,37 dB, pensado para ejecutar un modelo de lenguaje y vision de 30.000 millones de parametros en GPUs con 24 GB de VRAM o mas, incluida la Tesla V100 de 32 GB (arquitectura Volta, sm_70).

La motivacion principal es el soporte nativo para Volta: según el autor, VTQ se mapea directamente a los Tensor Cores FP16 m8n8k4 de la V100, frente a esquemas Q4_K o FITQ-128, con incrementos declarados de velocidad del 27-55 % en prefill y del 25-35 % en decode. El paquete incluye el backbone de 30B en GGUF, un drafter especulativo DFlash-2 (5 capas) y dos variantes del tower de vision mmproj, de modo que el conjunto cabe en una sola V100-32GB junto con 32K de KV cache.

Es relevante ahora porque demuestra que es posible servir modelos multimodales de tamano 30B en hardware Volta, que no cuenta con soporte oficial en los stacks de inferencia habituales (vLLM, llama.cpp con kernels actuales), mediante motores especificos como VoltaXceed-Dense o el hub CUDAXceed. Nota: los metadatos del Hub indican 2.772.159.744 parametros de pesos, dato que no coincide con el tamano de 30B declarado en el nombre y la model card.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Dense transformer, modelo vision-lenguaje (image-text-to-text); no disponible el detalle de capas o atencion |
| Parametros totales | 30B (segun model card); 2.772.159.744 segun metadatos del Hub (discrepancia no aclarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K KV mencionado en la model card; longitud de contexto nativa del modelo base no disponible |
| Tipos de cuantizacion | VTQ_T5 (5.125 bpw) en backbone; VTQ_T4 + Q8_0 en drafter; VTQ_T5 y VTQ_T4 en mmproj |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3); ficheros: backbone 16,64 GiB, drafter 1,39 GiB, mmproj VTQ_T5 1,15 GiB, mmproj VTQ_T4 954 MiB |

## Arquitectura y entrenamiento
El modelo base, Muse-Glimmer-1.5-30B, es un modelo de vision y lenguaje de tipo image-text-to-text; la model card de la cuantizacion no documenta la arquitectura interna (atencion, capas, dimension del tower de vision) ni los datos de entrenamiento, regimen de RLHF/DPO o longitudes de contexto. Lo que sí detalla es la cuantizacion: un esquema vectorial/lattice VTQ 1.0 sin calibracion, con 5,125 bits por peso (VTQ_T5) para el backbone, aplicado tambien al tower de vision de 50 capas (mmproj), que alcanza 28,36 dB de SQNR en T5 y 22,30 dB en T4.

La innovacion practica de esta ficha no esta en el base model sino en la combinacion con el ejecutor VoltaXceed-Dense (vxd v0.1.1) y el drafter especulativo DFlash-2 de 5 capas, que permiten decodificacion especulativa sobre GPU Volta. El autor recomienda usar siempre VTQ nativo en sm_70 en lugar de esquemas genericos, afirmando ganancias de rendimiento y mayor fidelidad. No se dispone de informacion sobre composicion del dataset ni tecnicas de post-entrenamiento del modelo original.

## Capacidades
- Modelo multimodal de entrada imagen y texto: segun el pipeline image-text-to-text y el tower de vision incluido (mmproj de 50 capas).
- Generacion de texto condicionada por imagenes (descripcion, respuestas visuales, VQA).
- Decodificacion especulativa con DFlash-2, que acelera la generacion en GPU Volta.
- Compatibilidad con los motores del ecosistema Xceed: VoltaXceed-Dense (primario para V100/Titan V), CUDAXceed (hub, sm_61..sm_121a) y forks por arquitectura (Turing, Ampere, Ada, Hopper, Blackwell).
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion.
- Cobertura multilingue: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso
- Despliegue de un VLM de 30B en flotas de Tesla V100: repositorios como este hacen viable ejecutar el backbone, el drafter y el tower de vision en una sola tarjeta V100-32GB con 32K de KV, sin migrar a GPUs Ampere o superiores; el componente de cuantizacion reduce a 16,64 GiB el backbone.
- Analisis de documentos escaneados y facturas: el modelo combina entrada de imagen y texto, por lo que puede transcribir y responder preguntas sobre capturas o PDFs rasterizados en un pipeline de extraccion de datos.
- Asistente de inspeccion visual en laboratorio o industria: con el tower de vision mmproj cargado en GPUs con 24 GB, se pueden hacer preguntas por lotes sobre imagenes (contaje, deteccion de defectos basicos). Requiere validacion, dado que el SQNR declarado corresponde a la cuantizacion, no a la precision de la tarea.
- Generacion acelerada de respuestas sobre imagen en entornos con latencia exigente: el drafter DFlash-2 permite decodificacion especulativa con un coste adicional de solo 1,39 GiB de VRAM, util en atencion por chat sobre imagenes.
- Evaluacion e investigacion en hardware legacy: caso de uso natural para investigadores que conservan V100 en clústeres y quieren probar modelos multimodales recientes sin comprar aceleradores nuevos.
- Entorno educativo o de pruebas de cuantizacion: el repositorio separa backbone, drafter y dos variantes de mmproj, lo que permite comparar fidelidad (28,36 dB frente a 22,30 dB) y huella de memoria en un mismo setup.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es el SQNR medio tras cuantizacion: 28,37 dB en el backbone VTQ_T5 y 28,36 dB / 22,30 dB en el mmproj VTQ_T5 / VTQ_T4. El autor afirma además mejoras de velocidad de prefill del 27-55 % y de decode del 25-35 % frente a Q4_K o FITQ-128 en Volta, pero no se aportan cifras absolutas de tokens por segundo ni comparaciones con MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: el conjunto completo ocupa aproximadamente 19,2 GiB de pesos (16,64 + 1,39 + 1,15 GiB) y, segun el autor, cabe en una Tesla V100-32GB junto con 32K de KV cache.
- GPU recomendadas: Tesla V100 32GB como target principal (sm_70); con el hub CUDAXceed el rango cubre sm_61..sm_121a (Ampere, Ada, Hopper, Blackwell), y existen forks especificos para Turing (T4, 2080 Ti), Ampere (A100), Ada (RTX 40, L40S), Hopper (H100/H200) y Blackwell (B200, RTX 50).
- GPUs de consumo: plausible en RTX 3090/4090 (24 GB) solo con cuantizaciones compactas y ventanas de contexto reducidas; no se aportan requisitos verificados para 24 GB.
- Opciones de despliegue: VoltaXceed-Dense v0.1.1 (binarios Linux x86_64 sm_70), CUDAXceed como hub unificado y los forks por arquitectura; no se documenta compatibilidad con vLLM, llama.cpp estandar, Ollama ni TGI.
- Latencia y throughput: no disponibles (solo las mejoras relativas declaradas frente a otros esquemas en Volta).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw | 30B (card) / 2.772 M (metadatos) | 32K KV declarado | GGUF VTQ_T5, 5.125 bpw | Apache 2.0 | Enfocado a V100, con drafter DFlash-2 y mmproj |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | Safetensors u otro formato original | Apache 2.0 (base de la cuantizacion) | Sin cuantizar; requiere mas VRAM y kernels no orientados a sm_70 |
| Otras cuantizaciones GGUF Q4_K del mismo modelo | 30B | no disponible | GGUF Q4_K | Apache 2.0 | El autor indica menor rendimiento y SQNR en Volta frente a VTQ |

No se dispone de alternativas comparables verificadas con datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias
- Discrepancia de parametros: el nombre y la model card hablan de 30B, pero los metadatos del Hub informan 2.772.159.744 parametros; conviene verificar el config del modelo base antes de planificar recursos.
- Requiere motores no estandar (VoltaXceed-Dense o CUDAXceed); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion en stack de produccion habitual.
- Las ventajas de rendimiento (+27-55 % prefill, +25-35 % decode) son afirmaciones del autor sin benchmark publico reproducible en esta ficha.
- La cuantizacion VTQ de 5.125 bpw puede introducir degradaciones en tareas sensibles (razonamiento numerico, OCR fino); no hay datos de MMLU, HumanEval ni GSM8K para cuantificarlo.
- La variante mmproj VTQ_T4 baja a 22,30 dB de SQNR, con perdida visible respecto a T5 (28,36 dB); para uso productivo se recomienda T5.
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se cumplan los terminos de la licencia y de los componentes del ecosistema Xceed.
- Riesgo de alucinacion comun a modelos generativos; no hay política de seguridad ni evaluacion de sesgos documentada.
- Idiomas soportados no disponibles; no se garantiza correcto funcionamiento en castellano.
- Modelo de autor individual con 5.774 descargas y 1 me gusta; mantenimiento y soporte limitados.

## Enlaces
- Repositorio HF: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw
- README en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw/blob/main/README.ko.md
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor primario: https://github.com/wjsghk7664/VoltaXceed-Dense
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Setup y simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Forks por arquitectura: https://github.com/wjsghk7664/TuringXceed-Dense · https://github.com/wjsghk7664/AmpereXceed-Dense · https://github.com/wjsghk7664/AdaXceed-Dense · https://github.com/wjsghk7664/HopperXceed-Dense · https://github.com/wjsghk7664/BlackwellXceed-Dense
- X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

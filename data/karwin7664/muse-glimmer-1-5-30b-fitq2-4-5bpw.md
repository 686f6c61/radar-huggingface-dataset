# karwin7664/Muse-Glimmer-1.5-30B-FITQ2-4.5bpw

## Resumen
Muse-Glimmer-1.5-30B-FITQ2-4.5bpw es una versión cuantizada con FITQ 2.0 (formato trellis) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `karwin7664`. El checkpoint usa 4,50 bits por peso (perfil "24 GB Balanced High-Precision") con redondeo trellis bilateral `H_out` y ocupa 18,0 GB en el repositorio de Hugging Face, con 5.504.723.856 parámetros registrados en los metadatos del Hub.

El pipeline declarado es `image-text-to-text`, de modo que el modelo acepta entradas de imagen y texto y genera texto. La cuantización está pensada para que los pesos de GPU sumen aproximadamente 16,74 GiB (15,39 GiB en modo solo texto, con 1,35 GiB correspondientes a la visión fq6), dejando margen para caché KV de contexto largo en GPU de 24 GB. Es relevante ahora porque permite ejecutar un modelo de 30B con capacidad visual en tarjetas consumer de gama alta y en GPUs de centro de datos de 24 GB, y porque introduce un formato de cuantización (FITQ 2.0, cuantizador trellis de 15 códigos) con su propia cadena de herramientas de inferencia (CUDAXceed).

La licencia es Apache-2.0, heredada del modelo base, y el repositorio se actualizó el 30 de diciembre de 2026. La model card está redactada principalmente en inglés, coreano, chino y japonés, e incluye enlaces promocionales a servicios de alquiler de GPU (Vast.ai, RunPod) y a repositorios del ecosistema CUDAXceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); el detalle de la arquitectura interna no está disponible en la información proporcionada |
| Parametros totales | 5.504.723.856 según metadatos del Hub; el nombre del modelo indica 30B y la model card lo describe como 30B, por lo que existe discrepancia entre nombre y metadatos |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 (v2.0.1), 4,50 bpw, trellis de 15 códigos con redondeo bilateral `H_out`; visión en fq6; existen otros niveles de bpw en la familia FITQ 2.0, pero no se detallan aquí |
| Idiomas soportados | No disponibles (el campo de idiomas del Hub está vacío) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `trellis`) |
| Tamaño del repositorio | 18,0 GB |
| Peso en GPU (según model card) | 16,74 GiB totales; 15,39 GiB en modo solo texto; 1,35 GiB de visión en fq6 |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (relación: quantized) |
| Herramienta de cuantización | Morrowmake/fitq v2.0.1 (código Apache-2.0, especificación de formato CC BY 4.0) |
| Motor de inferencia | CUDAXceed v1.1 y sus forks por arquitectura de GPU |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo base: no se especifica si es un transformer denso, MoE o híbrido, ni el número de capas, cabezas o dimensión oculta. El pipeline `image-text-to-text` y la mención de un componente de visión cuantizado en fq6 (1,35 GiB) confirman que se trata de un modelo multimodal con codificador visual y torre de texto, pero no se detallan los componentes ni su configuración.

Tampoco se aportan datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas del modelo original. La única información técnica concreta corresponde al proceso de cuantización: el checkpoint se generó con FITQ 2.0 (`v2.0.1`), un cuantizador trellis de 15 códigos con redondeo bilateral `H_out`, y fue evaluado directamente contra el modelo BF16 original mediante `fitq eval`. La model card indica que la cuantización se realizó en el nivel de 4,50 bpw ("24 GB Balanced High-Precision"), con la parte de visión en fq6.

## Capacidades
- Generación de texto condicionada por imagen y texto (pipeline `image-text-to-text`), es decir, descripción de imágenes, respuesta a preguntas visuales y conversación multimodal.
- Conversación multi-turno: el tag `conversational` está presente en el repositorio.
- Ejecución en GPU NVIDIA mediante el ecosistema CUDAXceed, con soporte nativo para el formato FITQ 2.0 a partir de la versión v1.1.
- Compatibilidad declarada con todos los rangos de GPU NVIDIA desde `sm_61` hasta `sm_121a` a través del hub CUDAXceed y sus forks (Volta, Turing, Ampere, Ada, Hopper y Blackwell).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, audio, visión adicional): solo se confirma visión por imagen; no se detallan otras.

## Casos de uso
- Descripción y etiquetado automático de imágenes en catálogos de producto: el modelo recibe imagen y texto y genera descripciones; al pesar unos 16,74 GiB en GPU, permite procesar lotes en una única RTX 4090 o L40S sin fragmentar el modelo entre varias tarjetas.
- Atención al cliente con soporte visual: un usuario envía una captura de pantalla o una foto de un defecto y el modelo responde en conversación multi-turno (tag `conversational`). La ventana de contexto no está documentada, por lo que habría que validarla antes de usarlo con historiales largos.
- Accesibilidad: generación de descripciones alternativas para imágenes en plataformas web, ejecutando el modelo en una GPU de 24 GB con el perfil 4,50 bpw para mantener la precisión en texto.
- Extracción de información de documentos escaneados: preguntas y respuestas sobre recibos, formularios o capturas de pantalla, aprovechando el modo solo texto (15,39 GiB) cuando no se necesita el codificador visual.
- Prototipado e investigación en un único servidor: evaluación de un modelo multimodal de 30B en una máquina con una GPU de 24 GB (RTX 4090, L4, A10G) sin recurrir a cuantizaciones agresivas de 3-4 bits.
- Despliegue en infraestructura existente con CUDAXceed: si la organización ya usa el hub CUDAXceed o alguno de sus forks por arquitectura (VoltaXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed), este checkpoint se ejecuta de forma nativa en el formato FITQ 2.0 a partir de v1.1.
- Despliegue en la nube bajo demanda: la model card ofrece plantillas de un clic para Vast.ai y RunPod, útil para pruebas puntuales de inferencia multimodal sin aprovisionar hardware propio.

## Benchmarks y rendimiento
La model card indica que el checkpoint fue evaluado con `fitq eval` contra el modelo BF16 original, pero no publica los resultados numéricos de esa evaluación. No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas multimodales como MMMU o DocVQA).

| Benchmark | Este modelo | Modelo base BF16 | Referencia |
|---|---|---|---|
| MMLU | No disponible | No disponible | No disponible |
| HumanEval | No disponible | No disponible | No disponible |
| GSM8K | No disponible | No disponible | No disponible |
| Métricas multimodales | No disponible | No disponible | No disponible |

## Requisitos de hardware
- VRAM para inferencia: 16,74 GiB totales según la model card, de los cuales 15,39 GiB corresponden a solo texto y 1,35 GiB al codificador de visión en fq6. A ello hay que sumar la caché KV, cuyo tamaño depende de la longitud de contexto (no documentada).
- GPU recomendadas: RTX 4090, RTX 3090/3090 Ti, L4, L40S, A10G, A100, H100, H200, B200 y RTX PRO 6000, siempre que dispongan de al menos 24 GB de VRAM para el modelo completo más la caché KV.
- Compatibilidad con GPU consumer: sí, en tarjetas de 24 GB (RTX 4090, RTX 3090). En tarjetas de 16 GB no cabe el checkpoint completo en una sola GPU con el perfil 4,50 bpw; sería necesario un perfil de cuantización inferior o repartir el modelo.
- Motores de despliegue: CUDAXceed v1.1 (hub principal) o sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, y las variantes MoE+Dense). La librería declarada en el Hub es `trellis`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican cifras de tokens por segundo ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-4.5bpw | 30B según nombre (5.504.723.856 según metadatos del Hub) | No disponible | Apache-2.0 | FITQ 2.0 (trellis, safetensors); CUDAXceed v1.1 | Hugging Face, 2546 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 30B | No disponible | Apache-2.0 | BF16; motor no especificado | Hugging Face |
| Otros modelos multimodales de 30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de contexto para comparar el checkpoint cuantizado con el base BF16 en términos de calidad, más allá de la afirmación de que fue evaluado con `fitq eval` contra el original sin resultados publicados.

## Limitaciones y advertencias
- No hay resultados de benchmarks publicados: no se puede verificar la pérdida de calidad introducida por la cuantización de 4,50 bpw respecto al modelo BF16 original, más allá de la afirmación de que existe una evaluación.
- Discrepancia en el número de parámetros: el nombre y la model card indican 30B, mientras que los metadatos del Hub registran 5.504.723.856 parámetros. Conviene verificar las dimensiones reales del checkpoint antes de planificar la memoria de GPU.
- Longitud de contexto no documentada: impide dimensionar la caché KV y evaluar si el modelo es adecuado para casos de uso con entradas largas (documentos, historiales extensos).
- Idiomas no declarados: no hay lista de idiomas soportados, por lo que no se puede asumir un rendimiento fiable en castellano sin una evaluación previa.
- Motor de inferencia restringido: el formato FITQ 2.0 requiere CUDAXceed v1.1 o sus forks; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita su integración en pilas de despliegue estándar.
- Riesgo de alucinación: no se documenta; como en cualquier modelo generativo, debe validarse en producción, especialmente en tareas visuales del tipo extracción de datos.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con aviso de licencia y cambios. El repositorio conserva la licencia del modelo base. No obstante, la model card contiene enlaces de afiliado y plantillas de despliegue de terceros que no forman parte de la licencia del modelo.
- Repositorio de terceros: el checkpoint lo publica un usuario independiente (`karwin7664`), no el autor del modelo base, por lo que la cadena de custodia del proceso de cuantización depende de la reputación de ese publicador (0 likes en el Hub en el momento de la consulta).
- La model card está orientada a la promoción del ecosistema CUDAXceed; la documentación técnica del modelo base no está incluida en este repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizador FITQ (herramienta y especificación): https://github.com/Morrowmake/fitq
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Configurador interactivo y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Forks por arquitectura (en la model card): https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X del proyecto: https://x.com/CudaXceed
- Repositorio de plantillas y hardware gate para la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Plantillas de despliegue en la nube (enlaces de la model card): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FMuse-Glimmer-1.5-30B-FITQ2-4.5bpw y https://runpod.io?ref=f5b5tjov

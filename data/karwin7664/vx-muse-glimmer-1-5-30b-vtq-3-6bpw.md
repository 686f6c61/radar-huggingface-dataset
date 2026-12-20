# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw es una cuantización de precisión ultrabaja (3,625 bits por peso) del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664. El paquete incluye el backbone de 30B en formato GGUF con codificación nativa VTQ_T3P5, un borrador especulativo DFlash-2 de 5 capas y dos variantes del proyector visual (mmproj) de 50 capas, todo ello orientado a ejecutarse íntegramente en VRAM en una única Tesla V100 de 16 GB (arquitectura Volta, sm_70).

El modelo resuelve un problema muy concreto: desplegar un VLM de 30B con ventana de 32K y decodificación especulativa en hardware Volta de 16 GB, donde las cuantizaciones estándar como Q4_K o FITQ-128 no aprovechan los Tensor Cores FP16 m8n8k4 de esa generación. La cuantización VTQ se mapea directamente a esas instrucciones, lo que según el autor aporta entre un 27% y un 55% más de velocidad en prefill y entre un 25% y un 35% más en decode, además de mayor SQNR.

Es relevante porque demuestra que es posible mantener un modelo de 30B con visión y contexto de 32K en GPUs Volta de segunda mano, con tasas de generación de 96 a 362 tok/s gracias al drafter especulativo, siempre que se use el motor VoltaXceed-Dense v0.1.1 que acompaña a la publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de texto de 30B + torre de visión de 50 capas + drafter especulativo DFlash-2 de 5 capas); detalles internos no disponibles |
| Parametros totales | 30B nominales (modelo base Muse-Glimmer-1.5-30B); 2.772.159.744 parámetros reportados en metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K KV cache, según la model card) |
| Tipos de cuantizacion | VTQ_T3P5 (3,625 bpw) para el backbone; VTQ_T4 + Q8_0 para el drafter; VTQ_T5 o VTQ_T4 para el mmproj |
| Idiomas soportados | No disponibles en metadatos; la model card incluye benchmarks en inglés (EN) y coreano (KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (VTQ nativo, requiere el motor VoltaXceed-Dense v0.1.1) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sus datos de entrenamiento. Lo que sí detalla es la composición del paquete cuantizado: un backbone de texto de 30B en VTQ_T3P5 (11,77 GiB, SQNR medio de 18,93 dB), un drafter especulativo DFlash-2 de 5 capas en VTQ_T4 más Q8_0 (1,39 GiB) y un proyector multimodal de 50 capas en dos variantes, VTQ_T5 (1,15 GiB, SQNR 28,36 dB) y VTQ_T4 (954 MiB, SQNR 22,30 dB).

La innovación técnica destacable es la cuantización VTQ, diseñada específicamente para mapear los pesos a los Tensor Cores FP16 m8n8k4 de Volta (sm_70). El autor afirma que VTQ ofrece mayor SQNR y mejor rendimiento que Q4_K o FITQ-128 en esa arquitectura. El paquete incorpora además decodificación especulativa con el drafter DFlash-2, con modos de relajación adaptativa (`--relax` y `--relax-prose`) que permiten acelerar la generación a costa de relajar la verificación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano (idiomas verificados en los benchmarks del autor).
- Comprensión de imágenes y texto (pipeline image-text-to-text); el proyector visual de 50 capas procesa la entrada de imagen.
- Decodificación especulativa acelerada mediante el drafter DFlash-2 incluido en el paquete.
- Modo de razonamiento configurable mediante `--reasoning-effort auto` (etiquetas think gestionadas por el motor).
- Generación estructurada: los benchmarks del autor miden salidas de tipo Structured, Code, JSON Free, JSON Guided y Prose, lo que indica soporte para formatos estructurados y guiado de salida.
- Servidor HTTP/SSE compatible con la API de OpenAI y Web UI integrada en el motor VoltaXceed-Dense.
- Modo de visión automático (`--vision-mode auto`) para alternar entre procesamiento de imagen y texto.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones con imágenes adjuntas (capturas, fotos de producto) y contexto de hasta 32K tokens, con 146,9 tok/s en preguntas y respuestas VLM según el autor, lo que permite respuestas interactivas en una sola V100 de 16 GB.
- Descripción y etiquetado automático de imágenes en lote: usando el mmproj VTQ_T5 y el modo visión, se pueden generar descripciones concisas de fotos con `--max-tokens 256` y temperatura 0,0 para obtener salidas deterministas.
- Generación de código en pipelines internos: los benchmarks de Code alcanzan 260,21 tok/s en inglés y 247,76 tok/s en coreano con DFlash-2, adecuado para autocompletado o generación de fragmentos en herramientas de desarrollo.
- Salida JSON estructurada para integración con APIs: los modos JSON Free y JSON Guided (149–195 tok/s según idioma y relajación) permiten generar respuestas parseables para backends que consumen JSON.
- Despliegue de servidor compatible con OpenAI en hardware heredado: el comando `vxd serve` expone un endpoint HTTP/SSE en el puerto 8080, útil para sustituir APIs en entornos con GPUs Volta sin acceso a GPUs más modernas.
- Prototipado de investigación en visión-lenguaje: la combinación de backbone 30B, torre de visión de 50 capas y contexto de 32K en 16 GB facilita experimentos de VLM en laboratorios con presupuesto limitado.
- Generación de prosa y resúmenes en inglés y coreano: el modo Prose alcanza 96,94 tok/s en inglés y 63,53 tok/s en coreano con DFlash-2 lossless, suficiente para resúmenes y redacción asistida.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una única Tesla V100-SXM2-16GB (sm_70, 300 W TDP) con la cuantización All-VTQ_T4 (4,125 bpw), contexto de 32K, 100% en VRAM, temperatura de 0,0 y mejor de 3 ejecuciones. No son benchmarks de calidad tipo MMLU o HumanEval, sino mediciones de rendimiento del motor.

| Metrica | Valor |
|---|---|
| Prefill 4K | 1.462,8 tok/s (2,80 s) |
| Prefill 16K | 1.327,7 tok/s (12,34 s) |
| Prefill 32K | 1.168,2 tok/s (28,05 s) |
| Autoregresivo puro (M=1, sin drafter) | 39,54 – 39,83 tok/s |
| DFlash-2 EN Structured | 362,92 tok/s (E[τ]=15,94) |
| DFlash-2 EN Code | 260,21 tok/s (E[τ]=11,09) |
| DFlash-2 EN JSON Free | 156,39 tok/s (E[τ]=6,54) |
| DFlash-2 EN JSON Guided | 149,36 tok/s (E[τ]=6,71) |
| DFlash-2 EN Prose | 96,94 tok/s (E[τ]=3,75) |
| DFlash-2 KO Structured | 359,35 tok/s (E[τ]=15,94) |
| DFlash-2 KO Code | 247,76 tok/s (E[τ]=10,62) |
| DFlash-2 KO JSON Free | 182,70 tok/s (E[τ]=7,73) |
| DFlash-2 KO JSON Guided | 179,79 tok/s (E[τ]=8,23) |
| DFlash-2 KO Prose | 63,53 tok/s (E[τ]=2,43) |
| DFlash-2 Adaptive Relax KO JSON Free | 195,65 tok/s |
| DFlash-2 Adaptive Relax EN JSON Free | 173,59 tok/s |
| DFlash-2 Adaptive Relax EN Prose | 103,86 tok/s |
| DFlash-2 Adaptive Relax KO Prose | 78,26 tok/s |

El autor indica que el prefill con VTQ es entre un 26,6% y un 54,9% más rápido que FITQ-128 en la misma V100. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para esta cuantización: el backbone VTQ_T3P5 ocupa 11,77 GiB, el drafter 1,39 GiB y el mmproj VTQ_T5 1,15 GiB, lo que suma aproximadamente 14,3 GiB de pesos; con 32K de KV cache cabe en una V100 de 16 GB con 651,5 MiB libres según el autor.
- GPU recomendadas: Tesla V100 de 16 GB (objetivo principal, sm_70); para la variante VTQ_T4 (4,125 bpw) el autor la señala como punto óptimo en V100 16 GB con 14,87/15,21 GiB usados; la variante VTQ_T5 (5,125 bpw) requiere V100 de 32 GB o GPUs de 24 GB o más.
- Cabe en GPU consumer: no se documenta compatibilidad con GPUs consumer; el motor está compilado para sm_70 (Volta) y la cuantización VTQ se describe como específica de Volta, por lo que no hay datos para RTX 4090 u otras arquitecturas.
- Opciones de despliegue: exclusivamente VoltaXceed-Dense v0.1.1 (`vxd run` para CLI y `vxd serve` para servidor HTTP/SSE compatible con OpenAI con Web UI en el puerto 8080). No se menciona compatibilidad con llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput: prefill de 1.168,2 tok/s a 32K y 1.462,8 tok/s a 4K; decode autoregresivo de 39,54–39,83 tok/s; con DFlash-2 entre 63,53 y 362,92 tok/s según tarea e idioma; 146,9 tok/s en VLM Q&A y 304,6 tok/s en Structured según el resumen de la model card.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card únicamente compara esta cuantización con otras variantes del mismo modelo base y con la cuantización FITQ-128 en términos de velocidad:

| Variante | Precision | Tamano GGUF principal | SQNR medio | GPU recomendada |
|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw | All-VTQ_T3P5 (3,625 bpw) | 11,77 GiB | 18,93 dB | V100 16 GB con visión VTQ_T5 |
| VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw | All-VTQ_T4 (4,125 bpw) | 13,39 GiB | 22,33 dB | V100 16 GB (punto óptimo) |
| VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw | All-VTQ_T5 (5,125 bpw) | 16,64 GiB | 28,37 dB | V100 32 GB o 24 GB+ |

No hay comparación con modelos de otros autores.

## Limitaciones y advertencias

- La cuantización a 3,625 bpw con SQNR medio de 18,93 dB implica pérdida de calidad respecto al modelo base; el autor recomienda VTQ_T4 (22,33 dB) como punto óptimo y VTQ_T5 (28,37 dB) para uso casi sin pérdida.
- El motor VoltaXceed-Dense v0.1.1 es el único soportado; no hay evidencia de compatibilidad con llama.cpp, vLLM u otros runners, lo que limita la portabilidad.
- La cuantización VTQ está diseñada para Volta (sm_70); el autor advierte explícitamente de no usar Q4_K ni FITQ-128 en V100, pero no documenta comportamiento en otras arquitecturas.
- Los benchmarks publicados son de rendimiento del motor, no de calidad del modelo; no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de alucinación.
- Los idiomas soportados no están declarados en metadatos; solo hay evidencia de inglés y coreano en los benchmarks, por lo que el rendimiento en castellano no está verificado.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines de agentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de meta-models/Muse-Glimmer-1.5-30B y no se detallan posibles restricciones adicionales del modelo original.
- El repositorio tiene 0 likes y 1.576 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El tamaño del repo (16,4 GB) incluye todos los archivos del paquete (backbone, drafter, dos mmproj y licencia), no solo el GGUF principal.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw
- README en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw/blob/main/README.ko.md
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Binarios VoltaXceed-Dense v0.1.1 (Linux x86_64 sm_70): https://github.com/wjsghk7664/VoltaXceed-Dense/releases/download/v0.1.1/voltaxceed-dense-v0.1.1-linux-x86_64-sm70.tar.gz
- Variante VTQ_T4 (4,125 bpw): https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw
- Variante VTQ_T5 (5,125 bpw): https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en metadatos; no se proporciona URL directa)

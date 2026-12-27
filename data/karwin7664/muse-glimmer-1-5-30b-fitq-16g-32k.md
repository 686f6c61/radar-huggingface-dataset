# karwin7664/Muse-Glimmer-1.5-30B-FITQ-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-FITQ-16G-32k es una cuantizacion de punto de control del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664 en Hugging Face. Utiliza el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion con trellis disenado para ser independiente del hardware y ejecutarse en GPU CUDA de arquitecturas Volta, Turing, Ampere, Ada, Hopper y Blackwell, asi como en Apple Metal, sin reconvertir el archivo.

El checkpoint ocupa 15,3 GB en el repositorio y el autor declara una tasa efectiva de 2,93 bits por peso (13,86 GB de pesos) con un presupuesto objetivo de 16 GiB de VRAM y una ventana de contexto de 32k tokens, pensado para tarjetas como la NVIDIA RTX A4000 de 16 GB (sm_86). El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal (texto e imagen), aunque la model card no detalla el componente de vision ni los idiomas soportados.

Su relevancia actual es practica: permite ejecutar un modelo de la clase 30B con contexto de 32k en una GPU consumer o de gama profesional de 16 GB, algo que exigiria 60 GB en fp16. La ficha debe leerse con cautela: los metadatos del Hub indican 2.772.159.744 parametros de pesos, una cifra muy inferior a los 30B que sugiere el nombre del checkpoint, y la informacion publicada no incluye benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada) |
| Parametros totales | 30B segun el nombre del checkpoint; los metadatos del Hub declaran 2.772.159.744 parametros de pesos (discrepancia no aclarada) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (32k) |
| Tipos de cuantizacion | FITQ 1.0 (Fewest-Instruction Trellis Quantization), 2,93 bpw, KV cache q8, opcion `--quality fast` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0, hardware-neutral); el tag incluye tambien `gguf`, aunque el fichero descrito es `.fitq` |

Datos adicionales del repositorio: tamano 15,3 GB, 161 descargas, 0 likes, creado el 2026-12-20 y actualizado el 2026-12-26. Libreria declarada: `fitq`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. El pipeline `image-text-to-text` indica que acepta imagenes y texto como entrada, pero la model card no describe el codificador visual ni el mecanismo de fusion multimodal.

Respecto al entrenamiento, la informacion disponible no incluye numero de tokens, composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento. Lo unico documentado es la cuantizacion: el checkpoint se genero con FITQ 1.0 en el denominado EPYC2 FITQ Model Factory (3x Tesla V100 sm_70), con verificacion de integridad `fitq verify PASS` y un SHA-256 parcial publicado en `SHA256SUMS.txt`. La innovacion tecnica del adaptador es la cuantizacion trellis de instrucciones minimas con asignacion determinista dependiente solo del presupuesto de VRAM, el contexto y el dtype del KV cache, lo que permite reutilizar el mismo archivo entre generaciones de GPU.

## Capacidades

- Generacion de texto conversacional (`pipeline: image-text-to-text`, tag `conversational`).
- Procesamiento de imagen junto con texto (pipeline multimodal declarado), aunque no se detallan tareas concretas como captioning, VQA u OCR.
- Ventana de contexto de 32k tokens, adecuada para documentos largos o historiales de conversacion extensos.
- Cuantizacion portable: el mismo `.fitq` funciona en CUDA sm_70/80/86/89/90/100/120 y Apple Metal segun la especificacion FITQ 1.0.
- Ejecucion en GPUs de 16 GiB de VRAM con KV cache q8.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni audio.
- No se documenta que el modelo sea multilingue; el campo de idiomas figura como no disponible.

## Casos de uso

- Atencion al cliente multimodal en GPU de gama media: con 32k tokens de contexto se pueden mantener conversaciones multi-turno con historial amplio en una RTX A4000 de 16 GB, sin recurrir a servidores con A100.
- Asistente de analisis de documentos con imagen: el pipeline image-text-to-text permite enviar capturas, diagramas o paginas escaneadas junto a preguntas de texto y obtener respuestas razonadas en un unico contexto de 32k.
- Prototipado en estaciones de trabajo con grafica consumer: investigadores que dispongan de RTX 30/40 o V100 pueden evaluar un modelo de clase 30B en local gracias a la cuantizacion a 2,93 bpw.
- Despliegue en entornos con restricciones de memoria: el formato FITQ 1.0 fija el presupuesto en 16 GiB, por lo que encaja en contenedores o nodos edge con una sola GPU de 16 GB.
- Evaluacion comparativa de la calidad de cuantizacion: el checkpoint sirve como referencia para medir la degradacion de un modelo 30B cuantizado a menos de 3 bits frente al original en fp16.
- Base para ajuste fino ligero o LoRA sobre variantes cuantizadas: el repositorio incluye pesos y licencia permisiva (Apache 2.0), lo que facilita pruebas de adaptacion en dominios concretos, siempre que el formato `.fitq` admita exportacion a otros formatos.
- Inferencia local a traves de los motores CUDAXceed (AmpereXceed-Dense, VoltaXceed-Dense, AdaXceed-Dense, etc.), pensados para la familia completa de GPUs NVIDIA desde Volta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de cuantizacion (2,93 bpw, 13,86 GB, presupuesto 16 GiB, contexto 32k, `--quality fast`), sin metricas de calidad como MMLU, HumanEval, GSM8K, VQAv2 o similares, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: 16 GiB segun el autor (presupuesto objetivo), con KV cache en q8 y contexto de 32k. Los pesos ocupan aproximadamente 13,86 GB.
- GPU de referencia: NVIDIA RTX A4000 16 GB (sm_86).
- GPU compatibles declaradas: Volta (V100, Titan V, sm_70), Turing (T4, RTX 2080 Ti, Quadro RTX, sm_75), Ampere (A100, RTX 30, sm_80/86), Ada (RTX 40, L40S, RTX 6000 Ada, sm_89), Hopper (H100, sm_90) y Blackwell (RTX 50, RTX PRO 6000, DGX Spark, sm_120/121a). Tambien Apple Metal.
- GPU consumer: cabe en tarjetas de 16 GB o superiores, como RTX 4070 Ti Super, RTX 4080, RTX 4090, RTX 5070 Ti o superiores. No cabe en tarjetas de 8, 10 o 12 GB con el presupuesto documentado.
- Opciones de despliegue: motores de la familia CUDAXceed (hub unificado y forks por arquitectura: AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI con el formato `.fitq`.
- Latencia y throughput: no disponibles.
- Herramienta de conversion y verificacion: fitq-Volta (FITQ 1.0 / FITQ-128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-16G-32k | 30B (nombre); 2,77B segun metadatos del Hub | 32k | FITQ 1.0, 2,93 bpw, 16 GiB VRAM | Apache 2.0 | No disponible | Hugging Face, 161 descargas |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (presunto) | No disponible | Pesos originales (presumiblemente safetensors) | Apache 2.0 | No disponible | Hugging Face |
| Alternativas de 30B cuantizadas a <3 bpw (por ejemplo, builds GGUF Q2) | ~30B | Variable, normalmente 4k-32k | GGUF | Depende del base | No disponible | Amplia en Hugging Face |

No se dispone de informacion sobre modelos comparables concretos (nombres, parametros verificados y benchmarks) en la documentacion proporcionada. La comparativa se limita, por tanto, al modelo base del que deriva y a la categoria generica de cuantizaciones de 30B por debajo de 3 bits.

## Limitaciones y advertencias

- Inconsistencia de parametros: los metadatos del Hub reportan 2.772.159.744 parametros de pesos, mientras que el nombre del checkpoint declara 30B. Es imprescindible verificar con el repositorio del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas; las cuantizaciones por debajo de 3 bits suelen degradar el razonamiento, la fidelidad factual y el seguimiento de instrucciones respecto al modelo en fp16.
- Idiomas: no se documentan; no se puede asumir soporte correcto de castellano ni de otras lenguas.
- Capacidades multimodales sin detalle: el pipeline image-text-to-text no garantiza tareas concretas como VQA u OCR; conviene validar con casos propios.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base; se recomienda revisar el archivo `LICENSE` del repositorio y la licencia del modelo original para confirmar terminos y atribucion.
- Ecosistema de ejecucion restringido: el formato `.fitq` depende de los motores CUDAXceed y de la libreria `fitq`; no hay evidencia de integracion con vLLM, llama.cpp, Ollama o TGI.
- Trazabilidad: el autor es un usuario individual (karwin7664) y el modelo procede de un repositorio `meta-models` no verificado en la informacion disponible; la verificacion de integridad se limita a un SHA-256 parcial.
- Contexto efectivo: los 32k tokens se declaran con KV cache q8; la calidad de atencion en ventanas muy largas con cuantizacion agresiva no esta medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-16G-32k
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantizacion FITQ: https://github.com/wjsghk7664/fitq-Volta
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Sumas de verificacion: SHA256SUMS.txt (en el repositorio de Hugging Face)

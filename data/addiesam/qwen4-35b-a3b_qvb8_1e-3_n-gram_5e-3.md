# addiesam/Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3

## Resumen

Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3 es un paquete de pesos comprimidos del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario addiesam bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una cuantizacion certificada del checkpoint original en bf16 (113,6 GB) que lo reduce a 55,7 GB en disco mediante el formato propietario QVB8. El objetivo es permitir que un modelo MoE de gran tamano se ejecute en hardware modesto con una cota de error garantizada por peso.

La innovacion central es la compresion con cota L-infinito: para cada peso restaurado, el error maximo frente al valor original queda acotado por tau (0,001 general, 0,005 para la tabla n-gram), y ese maximo se verifica tensor a tensor tras el empaquetado y se registra en el manifiesto. Esto contrasta con la cuantizacion tradicional, que se evalua por medias (perplejidad o benchmarks) y puede ocultar errores graves en pesos aislados que provocan fallos puntuales de generacion.

El paquete solo es cargable con el motor de inferencia QVB8 (version 1.5.1 o superior), que decodifica los pesos comprimidos en kernels CUDA propios, por lo que no funciona con transformers ni con otras librerias. Segun los datos de safetensors, el checkpoint contiene 828.760.723 parametros, un dato que no concuerda con el nombre del modelo base (35B-A3B), probablemente porque el empaquetado agrupa los tensores de forma distinta. La relevancia actual reside en su enfoque de compresion verificable para despliegues con restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion dispersa con indexer, 4 flujos de residual con compuertas y tabla n-gram hasheada |
| Parametros totales | 828.760.723 segun safetensors (el nombre indica 35B; discrepancia no aclarada en la informacion) |
| Parametros activos | no disponible (el nombre sugiere A3B, es decir, unos 3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible (la atencion dispersa limita cada token a 2.048 tokens pasados) |
| Tipos de cuantizacion | QVB8 con tau 0,001 general y tau 0,005 para la tabla n-gram; media de 7,71 bits por peso (8,5 en la tabla n-gram); routers MoE, pesos de residual con compuertas, proyecciones de atencion lineal, normas, compuertas y torre de vision en bf16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QVB8 (no cargable en transformers); tensores exactos en model.safetensors; manifiesto en manifest.json |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con componentes novedosos: atencion dispersa con un indexer que limita la lectura a 2.048 tokens pasados por token, cuatro flujos de residual con compuertas, una tabla n-gram hasheada de 20B pesos repartida en 128 fragmentos y un drafter MTP integrado en el checkpoint. El paquete comprimido conserva exactos los routers MoE, los pesos de residual con compuertas, las proyecciones in_proj_a e in_proj_b de la atencion lineal, las normas, las compuertas y la torre de vision; los 21.435 tensores restantes (incluidas las 20.992 matrices de expertos y los 128 fragmentos de la tabla n-gram) se comprimen con QVB8.

No hay informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada. El proceso de compresion si esta descrito: cada matriz de pesos se empaqueta con un ancho de bits por fila y se verifica tras el empaquetado, registrando el error maximo por tensor en manifest.json. El paquete esta certificado para fp16 (restore: fp16) y el motor lo ejecuta con activaciones bf16. La tabla n-gram se mantiene por defecto en RAM del host (NGRAM_DEVICE=cpu), con la misma velocidad que en la tarjeta.

## Capacidades

- Generacion de texto conversacional y de prosa nueva (unos 21 tok/s en una DGX Spark GB10 con 8 borradores n-gram_with_mtp).
- Generacion y reescritura de codigo (unos 33 tok/s en el mismo hardware).
- Entrada de imagen: la torre de vision se almacena exacta en bf16 y funciona con --vision on en el motor v1.5.1.
- Razonamiento multi-paso mediante el drafter MTP incluido, que combina borradores del MTP con copia de texto previo cuando coinciden.
- Decodificacion especulativa integrada (n-gram_with_mtp) para acelerar la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en hardware de gama unica con VRAM limitada: el paquete ocupa unos 31 GiB en la tarjeta con la tabla n-gram en RAM del host (51,5 GiB con la tabla en la GPU), frente a los 113,6 GB del checkpoint bf16, lo que permite ejecutar un MoE grande en una sola DGX Spark GB10.
- Generacion de codigo en pipelines de desarrollo: con 33 tok/s reescribiendo codigo y decodificacion especulativa, es adecuado para tareas de refactorizacion o completado asistido donde se prioriza el throughput sobre la latencia minima.
- Procesamiento de imagenes con texto: la torre de vision exacta permite describir o analizar imagenes en flujos de documentacion tecnica o inspeccion visual, activando --vision on.
- Servicio conversacional de baja concurrencia: con dos peticiones simultaneas mantiene 15-20 tok/s por peticion, suficiente para un asistente interno con pocos usuarios concurrentes.
- Investigacion en compresion de modelos: el paquete sirve como referencia reproducible de compresion con cota L-infinito (KL 0,077, acuerdo top-1 del 90,7 % frente al original), util para estudiar el impacto del error maximo por peso en la calidad de generacion.
- Evaluacion de motores de inferencia alternativos: al requerir el motor QVB8, permite comparar su rendimiento (prefill de unos 1.570 tok/s) frente a vLLM o llama.cpp con el mismo modelo en bf16.
- Prototipado de agentes con contexto largo: la atencion dispersa con indexer y la tabla n-gram permiten mantener conversaciones multi-turno, aunque la ventana efectiva de contexto no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos medidos que proporciona el autor son de fidelidad y velocidad, no de calidad de tarea:

| Metrica | Valor |
|---|---|
| Fidelidad vs original bf16 (texto de 3.232 tokens) | KL 0,077; acuerdo top-1 90,7 % |
| Referencia CPU vs GPU solo por redondeo bf16 | KL 0,070; top-1 91,6 % |
| Generacion de prosa nueva (1 peticion, 8 borradores) | ~21 tok/s |
| Reescritura de codigo (1 peticion) | ~33 tok/s |
| Dos peticiones simultaneas | 15-20 tok/s cada una |
| Prefill | ~1.570 tok/s |
| Tabla n-gram en RAM vs en GPU | 30,7 vs 51,5 GiB en tarjeta, misma velocidad |

## Requisitos de hardware

- VRAM estimada: unos 31 GiB en la GPU con la tabla n-gram en RAM del host (configuracion por defecto); 51,5 GiB con la tabla en la tarjeta. El paquete en disco ocupa 55,7 GB.
- GPU recomendadas: DGX Spark (GB10) es el hardware de referencia medido. No hay datos para A100, H100 o RTX 4090.
- GPU de consumo: no disponible; el footprint de 31 GiB supera la VRAM de una RTX 4090 (24 GB), por lo que no cabe en ella segun los datos del autor.
- Opciones de despliegue: exclusivamente el motor QVB8 v1.5.1 o superior, con el script scripts/qwen4_server.sh; no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: ~21 tok/s en prosa y ~33 tok/s en codigo con una peticion; 15-20 tok/s por peticion con dos simultaneas; prefill de ~1.570 tok/s en DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3 | 828,7 M segun safetensors (nombre: 35B-A3B) | no disponible | QVB8 (solo motor QVB8) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (original bf16) | 35B-A3B segun nombre | no disponible | safetensors bf16 (113,6 GB) | Apache 2.0 (segun el paquete) | Hugging Face |
| Otros paquetes QVB8 del mismo modelo | no disponible | no disponible | QVB8 | Apache 2.0 | Solo se lista un paquete en la model card |

No se dispone de datos de rendimiento del modelo original ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- El paquete no carga en transformers ni en otros motores: requiere el motor QVB8 v1.5.1 o superior, lo que limita la portabilidad y crea dependencia de un unico proyecto.
- La cota L-infinito cubre solo los pesos almacenados: no garantiza que las respuestas sean identicas al original ni correctas; diferencias de motor, tamano de lote u orden de operaciones en coma flotante producen salidas distintas.
- El modelo es sensible al redondeo bf16: dos ejecuciones correctas en bf16 ya difieren en KL 0,070, y el paquete anade menos de 0,01.
- Discrepancia de parametros: safetensors declara 828.760.723 parametros frente a los 35B-A3B del nombre, sin explicacion en la model card; conviene verificar antes de planificar recursos.
- Sin datos de benchmarks de calidad de tarea, idiomas soportados ni ventana de contexto, lo que impide evaluar su idoneidad para tareas concretas sin pruebas propias.
- Cero descargas y cero likes en el momento de la ficha: no hay validacion de la comunidad.
- La tabla n-gram por defecto reside en RAM del host; si se mueve a la GPU, el consumo de VRAM sube a 51,5 GiB.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor QVB8 deben revisarse por separado para confirmar compatibilidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/addiesam/Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia QVB8: https://github.com/addiesam/qvb8
- Release del motor v1.5.1: https://github.com/addiesam/qvb8/releases/tag/v1.5.1

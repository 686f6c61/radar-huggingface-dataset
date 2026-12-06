# Fin1k0/Qwen4-35B-A3B-Uncensored-SmoothQuant-GPTQ-W6A8

## Resumen

Qwen4-35B-A3B-Uncensored-SmoothQuant-GPTQ-W6A8 es un checkpoint cuantizado de forma mixta del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen4-35B-A3B original de Alibaba. Lo publica el usuario Fin1k0 y su objetivo es permitir servir un modelo MoE de gran tamano en hardware NVIDIA Turing (SM75), en concreto en tres Tesla T10 de 16 GiB, un escenario que normalmente queda fuera del alcance de los modelos de esta categoria por falta de memoria.

La innovacion principal es la combinacion de SmoothQuant con GPTQ simetrico INT6 para los expertos enrutados del MoE, con grupo de 128 y sin reordenacion de activaciones, usando activaciones INT8 en tiempo de inferencia mediante el runtime Humming. La torre de vision y los pesos MTP se copian sin recuantizar, y los embeddings n-gram por capa proceden de un checkpoint FP8. El resultado son 55 shards safetensors que suman 53,80 GB (50,10 GiB).

Es relevante ahora porque demuestra una receta de despliegue reproducible para modelos MoE multimodales con contexto muy largo en GPUs antiguas, validada con pruebas de recuperacion de aguja en 262.112 tokens de entrada y entradas multimodales de 306.784 tokens. El modelo hereda el comportamiento "uncensored" del checkpoint base, por lo que puede generar contenido inseguro o inexacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y pesos MTP |
| Parametros totales | 54.809.995.923 (53,8 GB en disco) |
| Parametros activos | no disponible (nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | validado hasta 306.784 tokens de entrada en pruebas de humo |
| Tipos de cuantizacion | W6A8: pesos INT6 GPTQ simetrico (grupo 128) + activaciones INT8 en expertos; vision y MTP en precision original; embeddings n-gram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (55 shards) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con capacidad multimodal image-text-to-text, heredado de la familia Qwen4. Incluye una torre de vision y pesos MTP (multi-token prediction) que se copian sin recuantizar desde el checkpoint BF16 base. Los embeddings n-gram por capa provienen de un checkpoint FP8 independiente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La contribucion tecnica de este checkpoint es la cuantizacion: los expertos enrutados usan SmoothQuant con GPTQ simetrico INT6, grupo de 128 y sin reordenacion de activaciones, mientras que la inferencia aplica activaciones INT8 en los expertos mediante Humming. La receta de servicio validada usa tres Tesla T10 de 16 GiB con pipeline parallelism de 3, tensor parallelism de 1 y reparto de capas 13/14/13, con PLE offloaded a RAM del host, KV cache FP8, kernels GDN para SM75 y computo FP16 en las rutas no cuantizadas. No se usa decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento sobre contextos muy largos (validado con 262.112 tokens de entrada).
- Procesamiento de imagenes: entrada image-text-to-text con respuesta correcta en prueba de color sintetica.
- Entrada multimodal larga: 306.784 tokens incluyendo una imagen, con 32 tokens generados.
- Uso de herramientas (tool calling): llamada estructurada y seguimiento con resultado sintetico de herramienta.
- Comportamiento "uncensored" heredado del checkpoint base, con menor filtrado de contenido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de modelos MoE grandes en hardware Turing legacy: permite ejecutar un modelo de ~55B parametros en tres Tesla T10 de 16 GiB mediante pipeline parallelism y cuantizacion W6A8, un escenario imposible con pesos BF16.
- Analisis de documentos extensos: la ventana validada de mas de 300.000 tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada.
- Procesamiento de documentos escaneados con imagen: la torre de vision sin recuantizar permite extraer informacion de capturas, formularios o diagramas junto al texto.
- Pipelines de agentes con tool calling: la validacion de llamadas estructuradas y seguimiento con resultados de herramienta lo hace apto para flujos multi-paso con APIs externas.
- Recuperacion aumentada sobre corpus masivos: la prueba de aguja en 262.112 tokens respalda su uso en RAG con contexto muy largo.
- Experimentacion en investigacion de seguridad y alineacion: al ser un modelo uncensored, sirve para estudiar comportamientos sin filtrado en entornos controlados.
- Despliegue en laboratorios con GPUs de segunda mano: la receta reproducible con vLLM parcheado y Humming facilita montar inferencia en infraestructura de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye pruebas de humo:

| Prueba | Resultado observado |
|---|---|
| Recuperacion de texto largo | Aguja sintetica recuperada con 262.112 tokens de entrada y 32 generados |
| Entrada de imagen unica | Respuesta de color sintetica correcta |
| Uso de herramientas | Llamada estructurada y seguimiento con resultado sintetico |
| Entrada multimodal larga | 306.784 tokens de entrada con una imagen, mas 32 generados |

No se ha evaluado la precision frente a BF16, la capacidad con contextos largos concurrentes ni el rendimiento en otro hardware o backend.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 53,80 GB en disco; la receta validada lo sirve en 3 x 16 GiB (48 GiB) con PLE offloaded a RAM del host y KV cache FP8.
- GPU recomendadas: tres Tesla T10 de 16 GiB con pipeline parallelism 3 (unica configuracion validada). Otras GPUs SM75 o superiores no han sido evaluadas.
- GPU consumer: no hay datos de que quepa en una sola GPU consumer; el reparto de capas 13/14/13 sugiere que se necesita agregar memoria de varias GPUs.
- Opciones de despliegue: vLLM 0.34.0 parcheado (basado en vLLM 2080 Ti Definitive Edition v0.3.3) con Humming 0.1.19, Python 3.13.5 y PyTorch 2.14.0+cu132. Requiere kernels GDN SM75 y overlay SM75 a nivel de proceso. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Fin1k0) | 54,8B | validado a 306.784 tokens | W6A8 (INT6/INT8) | Apache 2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 | no disponible en la informacion | Hugging Face |
| cloud19/Qwen4-35B-A3B-Uncensored-FP8 | no disponible | no disponible | FP8 | no disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | original | no disponible en la informacion | Hugging Face |

Los datos de rendimiento comparativo entre estas variantes no estan disponibles; la model card indica explicitamente que la precision frente a BF16 no se ha evaluado.

## Limitaciones y advertencias

- Modelo "uncensored": hereda el comportamiento sin filtrado del checkpoint base y puede generar material inseguro o inexacto.
- Etiqueta not-for-all-anchored audiences: no apto para todas las audiencias.
- Precision no verificada: no se ha medido la degradacion frente al checkpoint BF16; la cuantizacion W6A8 puede introducir perdida de calidad.
- Validacion limitada: solo pruebas de humo en un unico stack (3 x T10, vLLM parcheado, Humming); no se ha evaluado capacidad concurrente en contexto largo ni otros backends.
- Dependencia de un fork: requiere soporte de Qwen4 en un fork concreto de vLLM y un loader Humming compatible con W6A8, lo que complica el mantenimiento.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/Fin1k0/Qwen4-35B-A3B-Uncensored-SmoothQuant-GPTQ-W6A8
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/15ce532f46dc7bf6a542b48f87fc869454c16046
- Checkpoint FP8 de embeddings: https://huggingface.co/cloud19/Qwen4-35B-A3B-Uncensored-FP8/tree/d2f8f01cd27a06dc3f77879f3aab8fa7e2344650
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de reproduccion en 3 x T10: REPRODUCE-3XT10.md (en el repositorio del modelo)

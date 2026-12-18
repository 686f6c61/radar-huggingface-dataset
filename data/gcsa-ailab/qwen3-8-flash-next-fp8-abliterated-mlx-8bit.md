# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit es una derivada comunitaria no oficial de Qwen3.8-Flash-Next-FP8, publicada por GCSA-AiLab. El modelo base es un mixto multimodal experimental de Qwen que anticipa la arquitectura de Qwen4: un backbone de lenguaje MoE de 48 capas y 125B de parametros con 6B activos por token, mas 51B adicionales para embeddings de n-gram y 4B para prediccion multi-token (MTP). Esta variante aplica cuantizacion MLX de 8 bits y el proceso Abliterix, que modifica el comportamiento de rechazo del modelo original.

La relevancia de esta ficha radica en que combina tres transformaciones simultaneas sobre un modelo de frontera: cuantizacion a 8 bits en formato MLX para ejecucion en Apple Silicon, ajuste de rechazos mediante Abliterix y soporte de entrada imagen-texto y video. El contexto nativo es de 262.144 tokens, extensible hasta 1.000.000 con YaRN, lo que lo orienta a tareas de analisis de documentos largos, codigo y video.

Es importante senalar que se trata de un derivado no oficial, con 93 descargas y 0 likes en el momento de la consulta, y que el propio autor advierte de que las puntuaciones de benchmarks oficiales solo aplican al modelo sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de 48 capas con atencion dispersa y MTP |
| Parametros totales | 125B en el backbone de lenguaje + 51B (embeddings n-gram) + 4B (MTP) |
| Parametros activos | 6B por token |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); el checkpoint fuente es FP8 |
| Idiomas soportados | Multilingue (sin lista detallada disponible) |
| Licencia | Qwen Community License 1.0 (licencia "other" en HF) |
| Formato de pesos | MLX safetensors (275 archivos de pesos, ~220,662 GiB) |

## Arquitectura y entrenamiento

El backbone es un transformer MoE de 48 capas con atencion dispersa que selecciona pasajes relevantes en bloques pequenos para reducir el coste de procesar entradas largas. El modelo activa 6B de los 125B parametros del backbone por token. Ademas, incorpora dos componentes separados: 51B de parametros para embeddings de n-gram y 4B para prediccion multi-token (MTP), que habilita decodificacion especulativa cuando el runtime lo soporta. El modelo base es multimodal (entrada texto, imagen y video; salida texto, codigo o peticiones de tool call) y permite ajustar el esfuerzo de razonamiento.

Esta variante concreta aplica dos transformaciones sobre el checkpoint FP8 original: cuantizacion MLX a 8 bits y Abliterix, una tecnica de modificacion de pesos orientada a alterar el comportamiento de rechazo. El autor no publica datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El componente MTP se distribuye por separado y conserva su precision original, pero el loader `qwen4_exp` de MLX todavia no lo utiliza.

## Capacidades

- Generacion de texto, razonamiento y codigo en un modelo de lenguaje de gran escala con 6B parametros activos.
- Entrada multimodal: texto, imagenes y video; salida de texto, codigo o peticiones de tool call.
- Analisis de codigo a traves de multiples documentos.
- Interpretacion de graficos y videos.
- Soporte de tool calling / function calling y peticiones de llamada a herramientas.
- Esfuerzo de razonamiento ajustable (control configurable del nivel de razonamiento).
- Capacidades multilingues (sin lista de idiomas detallada).
- Prediccion multi-token (MTP) disponible como componente separado para decodificacion especulativa, pendiente de soporte en el loader MLX.
- Comportamiento de rechazo modificado mediante Abliterix (no implica mayor precision ni capacidades intactas, segun el propio autor).

## Casos de uso

- Analisis de documentacion de API y codigo: el modelo puede comparar varias versiones de una API con clientes concretos, listar parametros obsoletos, sus sustituciones y los tests a anadir, gracias a su contexto de 262.144 tokens y a la capacidad de analizar codigo entre documentos.
- Revision de repositorios y pipelines de CI/CD: con tool calling puede consultar el estado de un pipeline, leer logs y proponer parches, integrándose como agente en un flujo automatizado.
- Analisis de graficos e informes: al aceptar imagenes como entrada, puede extraer datos de graficos y tablas y generar resumenes estructurados o codigo que reproduzca las visualizaciones.
- Procesamiento de video para documentacion tecnica: interpreta videos de entrada y puede generar transcripciones, resumenes o descripciones de pasos de interfaz.
- Atencion al cliente multilingue con contexto largo: el contexto de hasta 1.000.000 tokens con YaRN permite mantener historiales extensos de conversacion multi-turno y consultar politicas internas largas.
- Asistente de investigacion sobre corpus extensos: con atencion dispersa y contexto de 262.144 tokens puede resumir y responder preguntas sobre libros tecnicos, papers o expedientes completos sin trocear.
- Despliegue local en Apple Silicon: al estar en formato MLX 8-bit, es util para prototipado y evaluacion en Mac con memoria unificada, sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las puntuaciones oficiales de benchmarks solo aplican al modelo sin modificar, y que no se reportan tasas de rechazo comparables ni puntuaciones de capacidad general para esta version Abliterix.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 236,9 GB en disco y los 275 archivos de pesos suman aproximadamente 220,662 GiB; la memoria en ejecucion depende del runtime y de la longitud de contexto. No hay estimaciones oficiales de VRAM publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el formato MLX esta orientado a Apple Silicon con memoria unificada, pero no se especifica un minimo de memoria.
- Opciones de despliegue: runtime MLX con soporte `qwen4_exp` (requisito explicito del autor); el componente MTP se distribuye aparte y el loader MLX aun no lo aprovecha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (base oficial) | 125B MoE (6B activos) + 51B n-gram + 4B MTP | 262.144 (1M con YaRN) | Qwen Community License 1.0 | Oficial en Hugging Face |
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit (esta ficha) | Igual al base, cuantizado a 8 bits MLX | Igual al base | Qwen Community License 1.0 | Derivada comunitaria, 93 descargas |
| Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive | Igual al base, en GGUF | Igual al base | Qwen Community License 1.0 | Derivada comunitaria (mismo autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Derivada no oficial: no es un lanzamiento del proveedor del modelo base; el autor la publica para investigacion de comportamiento y evaluacion autorizada.
- Abliterix modifica los salvaguardas del modelo base: el propio autor advierte de que reduce rechazos y que esto no implica mayor precision ni capacidades intactas. Requiere validar las salidas y las medidas de seguridad en el entorno de uso.
- Riesgo de alucinacion: el autor indica que las salidas pueden ser inexactas.
- La version GGUF del autor carece de proyector de vision separado; en esta version MLX no se detalla si el proyector esta incluido, por lo que conviene verificar las capacidades multimodales antes de usarla.
- El componente MTP se distribuye aparte y el loader MLX `qwen4_exp` todavia no lo utiliza, por lo que la decodificacion especulativa no esta operativa en este runtime.
- Requisito de runtime especifico: necesita soporte `qwen4_exp` en MLX; no se garantiza compatibilidad con otros backends.
- Contexto efectivo: los 262.144 tokens nativos y el millon con YaRN son especificaciones del modelo base; el contexto usable depende de los archivos, el runtime y la memoria disponible.
- Licencia Qwen Community License 1.0: hay que leer los terminos originales y conservar los avisos de copyright y atribucion al redistribuir; el uso comercial esta sujeto a dicha licencia.
- Lista de idiomas no detallada: solo se indica "multilingue".
- Uso prohibido: el autor prohibe usos ilegales o que causen dano a terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Componente MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP
- Archivo fuente MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive
- Notas tecnicas MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
- Archivo fuente GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive
- Notas tecnicas GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/README.md
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit/blob/main/docs/en.md

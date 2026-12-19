# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive es la distribucion en formato GGUF de un modelo vision-lenguaje de arquitectura mixta (mixture of experts, MoE) publicado por GCSA-AiLab, derivado del modelo oficial Qwen/Qwen4-35B-A3B-FP8 y ajustado para retirar las capas de rechazo ("uncensored"). El modelo esta pensado para documentos largos, generacion de codigo y tareas de varios pasos, y combina atencion lineal con atencion dispersa (sparse attention) para reducir el coste de cache en secuencias muy largas.

El backbone de lenguaje tiene 35.000 millones de parametros con 3.000 millones activos por token (de ahi el sufijo A3B), y se complementa con 20.000 millones de parametros adicionales en embeddings de n-gramas y 2.000 millones en un modulo de prediccion multi-token (MTP) opcional. La ventana de contexto nativa es de 1.048.576 tokens. El repositorio empaqueta tres cuantizaciones GGUF (Q4_K_M, Q6_K y Q8_0) en 22 ficheros cada una, con un proyector de vision separado para entrada de imagen.

Su relevancia practica radica en que permite ejecutar localmente un modelo multimodal de contexto millonario con runtime compatible con GGUF (llama.cpp y derivados), sin necesidad de descargar los pesos FP8 originales. La licencia Apache 2.0 facilita su uso comercial, aunque el ajuste "uncensored" introduce riesgos de seguridad que deben evaluarse antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas con atencion alterna lineal y dispersa; vision-lenguaje |
| Parametros totales | 55.518.065.792 (35B backbone de lenguaje + 20B embeddings de n-gramas + 2B MTP) |
| Parametros activos | ~3B por token en el backbone de lenguaje |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); proyector de vision en Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21 shards por variante + fichero mmproj para vision + MTP opcional) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer MoE de 40 capas. El backbone de lenguaje activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, lo que reduce el coste computacional por token frente a un modelo denso equivalente. A esto se suman dos componentes separados: un modulo de embeddings de n-gramas de 20.000 millones de parametros y un modulo de prediccion multi-token (MTP) de 2.000 millones, disponible como fichero opcional para runtimes que lo soporten. La atencion alterna capas de atencion lineal y dispersa para contener el crecimiento de la cache KV en secuencias de hasta 1.048.576 tokens.

El modelo original es Qwen/Qwen4-35B-A3B-FP8 y la variante publicada por GCSA-AiLab aplica un ajuste "uncensored" sobre el checkpoint base. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta el proceso concreto de "uncensoring" ni el metodo de cuantizacion empleado para generar los ficheros GGUF.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento multi-paso con control del esfuerzo de razonamiento: el modelo permite ajustar el nivel de razonamiento o solicitar una respuesta directa.
- Entrada multimodal: texto, imagenes y video como entrada; texto o codigo como salida.
- Comparacion de capturas de interfaz con codigo fuente (por ejemplo, analizar una captura movil frente a CSS y proponer correcciones).
- Procesamiento de documentos largos gracias a la ventana de 1.048.576 tokens.
- Soporte de conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Prediccion multi-token (MTP) opcional para acelerar la decodificacion en runtimes compatibles.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Revision de interfaz frente a codigo: cargar una captura de pantalla junto con el CSS o el componente correspondiente y pedir al modelo que identifique discrepancias, como un boton de checkout oculto, y proponga el arreglo minimo y un test para pantallas estrechas. El soporte de imagen y la ventana de contexto larga permiten incluir el fichero completo.
- Analisis de documentos extensos: contratos, informes tecnicos o expedientes de cientos de miles de tokens que caben en la ventana de 1.048.576 tokens sin troceado ni recuperacion externa, con preguntas y resumenes sobre el documento completo.
- Asistente de programacion local: generacion y refactorizacion de codigo en un entorno de desarrollo sin conexion, ejecutando la cuantizacion Q4_K_M o Q6_K en una GPU de consumo o en una estacion de trabajo con 48 GB de VRAM.
- Procesamiento de video y capturas para QA: extraccion de texto y descripcion de contenido de fotogramas o videos para tareas de accesibilidad, catalogacion o control de calidad.
- Atencion al cliente en ingles y chino: conversaciones multi-turno con historial largo, aprovechando el contexto extendido para mantener el estado de la conversacion sin resumenes intermedios.
- Pipelines de analisis de codigo en CI: integracion del modelo via runtime GGUF para revisar diffs, explicar cambios o generar pruebas, siempre que se valide el comportamiento del ajuste "uncensored" en el dominio concreto.
- Investigacion sobre modelos sin rechazo: uso academico para estudiar el efecto del ajuste "uncensored" en el comportamiento del modelo frente al checkpoint original Qwen/Qwen4-35B-A3B-FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una evaluacion FP8 en el repositorio `GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive`, pero los valores no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32,6 GiB para Q4_K_M, 39,1 GiB para Q6_K y 46,4 GiB para Q8_0, segun el tamano de descarga indicado; hay que sumar memoria para la cache de contexto y el runtime, que crece con la longitud de secuencia.
- El proyector de vision (`mmproj-Qwen4-35B-A3B-Uncensored-Q8_0.gguf`) se incluye en el tamano de descarga; el fichero MTP opcional anade 1,880 GiB en Q4_K_M.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para las tres cuantizaciones con contexto largo; A6000/RTX 6000 Ada (48 GB) o RTX 4090 (24 GB) solo para Q4_K_M con contexto reducido y offload parcial a RAM.
- En GPU de consumo: Q4_K_M puede ejecutarse en tarjetas de 48 GB; en 24 GB no cabe completo y requiere descarga de capas a memoria del sistema, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; la model card menciona soporte de MTP en runtimes que lo implementen. No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (GGUF) | 55,5B (35B LM + 20B n-gram + 2B MTP) | ~3B | 1.048.576 | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B-FP8 | 35B LM (+ componentes) | ~3B | 1.048.576 | Apache 2.0 | FP8 |
| Qwen4-35B-A3B-Uncensored-MLX-Archive | no disponible | ~3B | 1.048.576 | Apache 2.0 | MLX |

El checkpoint original Qwen/Qwen4-35B-A3B-FP8 es la referencia directa: misma arquitectura y contexto, pero sin el ajuste "uncensored" y en formato FP8, lo que exige hardware con soporte FP8 y no es directamente cargable en llama.cpp. La variante MLX del mismo autor cubre el ecosistema Apple Silicon. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina o reduce los mecanismos de rechazo del modelo original; puede generar contenido inapropiado, peligroso o ilegal y no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La ventana de 1.048.576 tokens es nativa, pero la cache KV a esa longitud exige memoria adicional considerable; el uso practico dependera del hardware.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazo recae en el desplegador.
- El repositorio es un archivo de 101,9 GB con tres variantes; hay que descargar una sola variante completa (21 shards) y el `mmproj` correspondiente para vision.
- No se documenta el proceso de cuantizacion ni posibles degradaciones de calidad respecto al checkpoint FP8.
- No hay informacion sobre sesgos especificos ni sobre el dataset de ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- MTP opcional Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Modelo base (archive): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Evaluacion FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
- Variante MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Modelo oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json

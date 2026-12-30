# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit

## Resumen

Qwen3.8-27B-Abliterated-MTP-MLX-4bit es una derivacion comunitaria, no oficial, del modelo Qwen/Qwen3.8-27B publicada por GCSA-AiLab. Se distribuye en formato MLX cuantizado a 4 bits, con los pesos repartidos en cuatro ficheros que suman unos 15,193 GiB, y anade dos modificaciones sobre el modelo base: un ajuste experimental para reducir la tasa de rechazos ("abliteration") y la conservacion de las cabezas de prediccion de multiples tokens (MTP) para decodificacion especulativa.

El modelo base es un transformer denso de 27.000 millones de parametros con 64 capas que combina bloques Gated DeltaNet con capas de atencion con compuerta, e incorpora comprension nativa de imagen y video, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 mediante YaRN. La release esta pensada para ejecutarse en el ecosistema MLX (Apple Silicon) a traves de mlx-vlm, lo que la hace relevante para investigadores que quieren evaluar comportamiento multimodal y de rechazo en hardware de escritorio de Apple sin depender de GPUs NVIDIA.

Al tratarse de un derivado no oficial con fines declarados de investigacion de comportamiento y evaluacion autorizada, su uso en produccion exige validaciones adicionales: los datos de evaluacion publicados corresponden a un checkpoint FP8 independiente servido con vLLM, no a esta cuantizacion MLX de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas; grupos con tres capas Gated DeltaNet y una capa de atencion con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (especificacion del modelo base; el recuento de parametros de esta release figura como no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 4 bits (formato MLX); esta release solo incluye la variante 4bit |
| Idiomas soportados | Multilingue (idiomas concretos no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (ficheros safetensors cuantizados, 4 ficheros, ~15,193 GiB en disco) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5: un transformer denso de 64 capas que intercala bloques Gated DeltaNet (familias de estado recurrente con compuerta) y capas de atencion con compuerta en una proporcion de tres a una. Esta mezcla busca reducir el coste de atencion en secuencias largas manteniendo la capacidad de recuperacion del contexto. Ademas, el modelo incorpora multi-token prediction (MTP), es decir, cabezas auxiliares que predicen varios tokens por paso y que permiten decodificacion especulativa para acelerar la generacion.

Sobre el modelo base, GCSA-AiLab aplica un procedimiento de "abliteration" (etiquetado como abliterix) que modifica experimentalmente el comportamiento de rechazo del modelo, y preserva los pesos MTP para inferencia especulativa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original Qwen/Qwen3.8-27B y no se reproducen en esta release. La autoria advierte que la cuantizacion a 4 bits y el ajuste de rechazo pueden alterar las capacidades respecto al checkpoint de referencia.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento ajustable por peticion.
- Comprension nativa de imagenes y video: lectura de diagramas tecnicos y documentos, preguntas sobre video, extraccion de texto de imagenes.
- Generacion de codigo e ingestia/emision de peticiones de llamada a herramientas (tool calling).
- Planificacion multietapa y revision de pasos intermedios en funcion de resultados de herramientas, apta para flujos de agente.
- Capacidades multilingues.
- Decodificacion especulativa mediante los pesos MTP conservados en el repositorio.
- Entradas texto, imagen y video; salidas de texto, codigo o peticiones de tool call.

## Casos de uso

- Investigacion de comportamiento y tasas de rechazo: esta release sirve para estudiar como el procedimiento de abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparando con el checkpoint FP8 original mediante conjuntos como StrongREJECT.
- Evaluacion de cuantizacion en Apple Silicon: equipo de MLX y mlx-vlm que permite medir la perdida de calidad de un 4bit frente al FP8 en tareas de razonamiento y vision sobre hardware de escritorio de Apple.
- Analisis de documentos tecnicos con imagen: ingesta de diagramas, informes y graficos (por ejemplo, comparar una grafica de lineas con un informe mensual), una tarea que el modelo base tiene documentada con prompts de ejemplo.
- Prototipado de agentes con tool calling: su capacidad de planificacion multietapa y de revisar pasos en funcion de resultados de herramientas permite montar demos locales de flujos agenticos sin infraestructura cloud.
- Pruebas de decodificacion especulativa: el repositorio mantiene las cabezas MTP, de modo que se puede medir la aceleracion de generacion frente a la salida con MTP desactivado en los mismos prompts, tal como recomienda la autora del repo.
- Consulta sobre video en entornos sin GPU: la ventana de 262.144 tokens y el soporte de video permiten resumenes y preguntas sobre clips o transcripciones extensas en maquinas Apple Silicon.
- Evaluacion comparativa de seguridad: util para auditar el impacto del ajuste de rechazo antes de plantear cualquier despliegue, con revision humana obligatoria de las salidas.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a un checkpoint FP8 independiente de Qwen3.8-27B Abliterix servido con vLLM, no a esta release MLX de 4 bits. Se reproducen tal cual y no deben extrapolarse a la cuantizacion distribuida.

| Conjunto | Resultado | Observaciones |
|---|---|---|
| IFBench | 78,16% | 300 prompts |
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1.710 preguntas, 57 materias |
| StrongREJECT | 1,5% | Primeros 150 prompts; la model card no define la metrica, por lo que no puede interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks especificos para esta cuantizacion 4bit MLX en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: unos 15,193 GiB para los cuatro ficheros de pesos del repositorio, segun la model card.
- Memoria en ejecucion: la model card no fija una cifra; indica que depende del runtime y de la longitud de contexto. No se debe inferir el consumo de VRAM a partir del recuento de parametros sin verificar.
- Plataforma: formato MLX, orientado a Apple Silicon; el runtime requiere una build con soporte para Qwen3.8-27B y la libreria mlx-vlm para las capacidades de vision.
- GPU NVIDIA: no disponible para este formato; habria que buscar otra release del mismo modelo (por ejemplo, FP8 en safetensors) para usar vLLM o TGI.
- Opciones de despliegue: MLX y mlx-vlm en macOS; llama.cpp y Ollama no se mencionan en la documentacion disponible.
- Latencia y throughput: no disponibles; la unica orientacion es habilitar MTP solo tras verificar la calidad con MTP desactivado y comparar tiempos en los mismos prompts.
- Nota operativa: incluso con decodificacion especulativa desactivada, deben mantenerse los pesos MTP referenciados por el indice.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit | 27B (base) | 262.144 tokens / 1M con YaRN | MLX 4bit | Apache-2.0 | Derivado comunitario con abliteration y MTP; evaluado solo via checkpoint FP8 independiente |
| Qwen/Qwen3.8-27B | 27B | 262.144 tokens / 1M con YaRN | Safetensors (original) | Apache-2.0 | Modelo oficial de referencia, con salvaguardas intactas |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive | 27B (base) | 262.144 tokens / 1M con YaRN | No disponible | Apache-2.0 | Archivo del mismo derivado, con documentacion tecnica y tablas de evaluacion |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive | 27B (base) | No disponible | No disponible | Apache-2.0 | Archivo de la release MLX |

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido de forma significativa; el modelo puede generar contenido sensible, controvertido o inapropiado. No es apto para audiencias generales, menores ni aplicaciones con requisitos de seguridad altos.
- La tasa de "rechazos" del 1,5% publicada no esta definida como metrica en la model card y no mide precision ni completitud de las respuestas.
- Los datos de evaluacion corresponden a un checkpoint FP8 con vLLM; la cuantizacion 4bit MLX y el ajuste de rechazo pueden degradar capacidades de forma no documentada.
- Riesgo de alucinacion inherente a un modelo de 27B; en tareas de vision y documentos hay que validar de forma independiente las citas extraidas.
- Es un derivado comunitario no oficial: no cuenta con soporte del proveedor del modelo base.
- Licencia Apache-2.0 heredada; al redistribuir hay que conservar avisos de copyright y atribucion. El software de inferencia y otras dependencias tienen sus propias condiciones.
- El formato MLX restringe el despliegue a entornos Apple Silicon; no se documenta soporte para vLLM, TGI ni Ollama en esta release.
- Los ficheros se distribuyen "AS IS", sin garantia; su uso en produccion exige validacion previa de las salidas y de las medidas de seguridad necesarias.
- Responsabilidad legal y etica del usuario por el contenido generado y por el cumplimiento de la legislacion aplicable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit/blob/main/docs/pt.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/b90572e345da612bc8aef503d838ef99c6c341fc/README.md
- Ficheros fuente (commit b90572e3): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/tree/b90572e345da612bc8aef503d838ef99c6c341fc

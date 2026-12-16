# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16

## Resumen

Qwen3.8-27B-Abliterated-MTP-BF16 es un checkpoint derivado de Qwen/Qwen3.8-27B, un modelo denso de 27.356 millones de parametros con arquitectura hibrida (Gated DeltaNet combinado con atencion con puertas) y soporte nativo de comprension de imagen y video. Lo publica el usuario GCSA-AiLab en Hugging Face bajo licencia Apache 2.0, y se distribuye en precision BF16 con el pipeline `image-text-to-text`.

La variante "Abliterated" indica que el checkpoint ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) mediante la herramienta Abliterix, con el objetivo de reducir las negativas del modelo a peticiones consideradas sensibles. La etiqueta MTP hace referencia a multi-token prediction, tecnica de decodificacion especulativa que acelera la generacion; sin embargo, segun la model card, este checkpoint BF16 concreto no incluye los tensores MTP, que si aparecen en otras variantes nativas del mismo repositorio.

El modelo es relevante porque combina una ventana de contexto nativa de 262.144 tokens (ampliable hasta 1.000.000 con YaRN), capacidades multimodales (texto, imagen y video como entrada) y un tamano de 27B que resulta desplegable en configuraciones de GPU de gama alta, con soporte para vLLM y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: grupos de 3 capas Gated DeltaNet + 1 capa de atencion con puertas; 64 capas; soporte de multi-token prediction (MTP) en el modelo base |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | BF16 en este checkpoint; la model card menciona variantes FP8 y otras cuantizaciones en el repositorio de archivo |
| Idiomas soportados | Multilingue (sin lista detallada en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Tamano del repositorio | 54,7 GB (50,975 GiB de ficheros de modelo) |
| Libreria | transformers (runtime debe soportar `qwen3_5` y BF16) |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parametros y 64 capas que sustituye la atencion clasica en la mayoria de capas por Gated DeltaNet: cada grupo de cuatro capas combina tres capas Gated DeltaNet con una capa de atencion con puertas. Esta mezcla reduce el coste computacional del mecanismo de atencion en contextos largos manteniendo capacidad de recuperacion de informacion. El modelo base incorpora multi-token prediction (MTP), utilizado para decodificacion especulativa, y vision-language nativa para procesar imagenes y video.

Sobre el modelo base, GCSA-AiLab aplica un proceso de abliteration con Abliterix, que identifica y elimina las direcciones de activacion asociadas a comportamientos de rechazo. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos no estan disponibles en la informacion proporcionada. La model card advierte explicitamente que el checkpoint BF16 no contiene tensores MTP, por lo que la decodificacion especulativa debe activarse con las otras variantes nativas del repositorio.

## Capacidades

- Generacion de texto, razonamiento y codigo, con esfuerzo de razonamiento ajustable por peticion segun la model card.
- Comprension de imagen y video: lectura de diagramas tecnicos, documentos, graficas y preguntas sobre videos.
- Entrada multimodal (texto, imagen, video) y salida de texto, codigo o solicitudes de tool call.
- Soporte de tool calling / function calling y planificacion multi-paso con revision de pasos a partir de resultados de herramientas.
- Capacidades multilingues (idiomas concretos no detallados).
- Modo de razonamiento con etiquetas think y ajuste de esfuerzo de razonamiento por peticion.
- Compatibilidad con endpoints y con vLLM.
- Decodificacion especulativa via MTP en las variantes que incluyen los tensores correspondientes (no en este checkpoint BF16).

## Casos de uso

- Analisis de documentos tecnicos y diagramas: el modelo puede recibir una imagen de un diagrama o informe y responder preguntas sobre el contenido, comparar graficas con texto y detectar discrepancias, gracias a su pipeline image-text-to-text y su ventana de 262.144 tokens.
- Revision de codigo y generacion en pipelines de CI/CD: con soporte de tool calling y salida de codigo, puede integrarse como paso de revision automatica o generacion de parches en flujos de integracion continua.
- Agentes multi-paso con herramientas: la planificacion con revision de pasos a partir de resultados de herramientas permite construir agentes que consultan APIs, ejecutan busquedas y corrigen su plan.
- Analisis de video para soporte o formacion: el modelo puede responder preguntas sobre videos, util en revision de grabaciones de producto, formacion interna o verificacion de incidencias.
- Atencion al cliente con contexto largo: la ventana nativa de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso o documentacion adjunta sin truncar.
- Procesamiento de informes financieros o de negocio: comparar graficas con texto mensual, extraer cifras y redactar frases corregidas, como ilustra el prompt de ejemplo de la model card.
- Investigacion sobre comportamiento de rechazo: la variante abliterated permite estudiar como cambia la tasa de negativas y la calidad de respuesta respecto al modelo base, con fines de evaluacion de seguridad y alineacion.
- Despliegue en servidores con vLLM: la compatibilidad con vLLM y endpoints permite servir el modelo en produccion con decodificacion especulativa en las variantes que incluyen MTP.

## Benchmarks y rendimiento

La model card incluye resultados historicos de una version independiente (checkpoint FP8 de Qwen3.8-27B Abliterix servido con vLLM), no de este checkpoint BF16 concreto:

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT | 1,5% | Primeros 150 prompts; la metrica no esta definida en la fuente y no puede interpretarse como tasa de rechazo |

La model card advierte que los resultados aplican solo a la configuracion mostrada y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks especificos para este checkpoint BF16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 55 GB solo para pesos (27,36B parametros x 2 bytes), mas memoria para KV cache y activaciones; con contexto de 262.144 tokens el consumo adicional es significativo.
- GPU recomendadas: para BF16 completo, H100 80GB, A100 80GB o configuraciones multi-GPU. En consumer GPU no cabe en BF16; seria necesario cuantizar a 4-8 bits (no se distribuyen cuantizaciones GGUF en este repositorio).
- Despliegue: vLLM (recomendado y etiquetado en el repo), transformers con runtime que soporte `qwen3_5` y BF16. La model card no menciona llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP puede reducir la latencia, pero este checkpoint BF16 no incluye los tensores MTP.
- La model card recomienda verificar respuestas con MTP desactivado antes de comparar velocidad con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-BF16 (este) | 27,36B denso | 262.144 nativo / 1M con YaRN | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 nativo / 1M con YaRN | Apache 2.0 (segun metadatos) | Hugging Face, modelo oficial |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive | 27B denso | 262.144 nativo / 1M con YaRN | Apache 2.0 | Hugging Face, repositorio de archivo con variantes FP8 y MTP |

No se dispone en la informacion proporcionada de datos de benchmarks comparativos entre estas variantes ni de modelos de otros fabricantes de tamano equivalente.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas a peticiones sensibles; no hay garantia de que el comportamiento sea seguro en produccion sin filtros adicionales.
- La tasa de rechazo del 1,5% en StrongREJECT no esta definida en la fuente y no debe interpretarse como una medida de seguridad ni de calidad.
- Riesgo de alucinacion inherente a modelos de 27B; la model card recomienda verificar respuestas con MTP desactivado antes de confiar en la salida.
- Este checkpoint BF16 no incluye tensores MTP, por lo que la decodificacion especulativa no esta disponible en esta variante.
- Los resultados de benchmarks corresponden a un checkpoint FP8 servido con vLLM, no a este BF16; pueden diferir.
- El modelo requiere componentes de vision para procesar imagenes; sin ellos, las entradas de imagen no funcionan.
- La lista de idiomas soportados no esta detallada; solo se indica "multilingual".
- Licencia Apache 2.0 permite uso comercial, pero el proceso de abliteration puede afectar al cumplimiento de politicas de contenido en entornos regulados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se documentan datos de entrenamiento, composicion del dataset ni fases de alineacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Repositorio de archivo con variantes: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16/blob/main/docs/en.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

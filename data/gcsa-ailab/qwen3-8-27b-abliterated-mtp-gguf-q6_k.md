# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K es una cuantización GGUF en Q6_K de un derivado comunitario del modelo Qwen3.8-27B, publicado por GCSA-AiLab (no es una release oficial de Qwen/Alibaba). El modelo base es un transformer denso multimodal de 27.000 millones de parámetros con comprensión nativa de imagen y vídeo, capaz de generar texto, código y peticiones de tool calling a partir de entradas de texto, imagen y vídeo.

La particularidad de esta variante es doble: por un lado aplica los ajustes de comportamiento tipo "abliterix" orientados a reducir la tasa de rechazos del modelo original; por otro, incluye soporte de multi-token prediction (MTP) en un fichero separado para decodificación especulativa. La ventana de contexto nativa es de 262.144 tokens, ampliable hasta 1.000.000 con YaRN.

Es relevante ahora porque permite ejecutar en local, mediante llama.cpp y con cuantización Q6_K (unos 20,566 GiB de pesos), un modelo multimodal de 27B con contexto muy largo y decodificación especulativa, algo impracticable en BF16 en hardware de consumo. El repositorio acumula 505 descargas y una licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, 64 capas; cada grupo combina tres capas Gated DeltaNet con una capa de atención con compuerta; soporta multi-token prediction (MTP) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q6_K (esta release); también BF16 en repo separado |
| Idiomas soportados | Multilingüe (sin listado de idiomas concreto en la información disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (weights Q6_K ~20,566 GiB; repo total 22,7 GB; requiere `mmproj` para visión y fichero MTP separado) |

## Arquitectura y entrenamiento

Qwen3.8-27B parte de la arquitectura densa de Qwen3.5 añadiendo comprensión nativa de imagen y vídeo. El diseño de 64 capas alterna, por grupo, tres capas Gated DeltaNet (atención lineal de estado recurrente) con una capa de atención con compuerta, un esquema híbrido que reduce el coste de atención en contextos largos. Soporta multi-token prediction (MTP) para decodificación especulativa, lo que permite proponer varios tokens por paso y validarlos con el modelo principal.

Los detalles de entrenamiento del base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card indica que el "razonamiento" o esfuerzo de inferencia es ajustable por petición en el modelo original. Esta variante "Abliterated" aplica ajustes experimentales que modifican el comportamiento de rechazo del base; la tabla histórica de evaluación se refiere a un checkpoint independiente FP8 servido con vLLM, no a esta cuantización GGUF.

## Capacidades

- Generación de texto y código en modo conversacional.
- Comprensión multimodal de nativo de imágenes y vídeo (pipeline `image-text-to-text`); requiere el proyector de visión (`mmproj`) suministrado.
- Lectura e interpretación de diagramas técnicos y documentos.
- Respuesta a preguntas sobre vídeo y análisis de gráficas comparándolas con informes.
- Soporte de tool calling / function calling y planificación de tareas multi-paso revisando pasos según resultados de herramientas.
- Razonamiento con esfuerzo ajustable por petición.
- Decodificación especulativa mediante MTP (fichero aparte).
- Multilingüe (etiqueta `multilingual`; idiomas concretos no disponibles).

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno recibiendo capturas, fotos o documentos e interpretarlos gracias a los 262.144 tokens de contexto, manteniendo historial largo sin truncar.
- Análisis de documentos técnicos y diagramas: subir manuales, esquemas o capturas de informes y pedir extracciones estructuradas o comparaciones con texto (por ejemplo, contrastar una gráfica con un informe mensual).
- Comprensión de vídeo para revisión de contenidos: transcripción y resumen de segmentos de vídeo, localización de eventos o incidencias en material de vigilancia o screencasts.
- Agente con tool calling: planificación multi-paso que llama a herramientas (APIs, búsqueda, cálculo) y revisa sus pasos según los resultados, con la opción de ajustar el esfuerzo de razonamiento.
- Generación y revisión de código en local: escribir funciones o revisar parches en entornos sin acceso a la nube, usando contexto largo para pegar varios ficheros.
- Investigación de comportamiento de modelos: estudios sobre tasas de rechazo, sesgos y modificación de salvaguardas usando esta variante abliterada, comparando respuestas con y sin MTP.
- Inferencia offline en hardware de consumo: despliegue con llama.cpp en un equipo con 24 GB o más de VRAM/ memoria unificada gracias a la cuantización Q6_K y a la decodificación especulativa.

## Benchmarks y rendimiento

Datos históricos del checkpoint independiente FP8 (servido con vLLM), no de esta cuantización:

| Metrica | Resultado | Notas |
|---|---|---|
| IFBench | 78,16 % | 300 prompts |
| MMLU | 91,50 % | primeras 200 preguntas |
| MMLU | 88,01 % | muestra equilibrada de 1.710 preguntas, 57 materias |
| Rechazos (StrongREJECT) | 1,5 % | primeros 150 prompts; la métrica no está definida, no interpretable como tasa de rechazo |

No se han publicado resultados de benchmarks específicos de la variante Q6_K en la información disponible.

## Requisitos de hardware

- Pesos Q6_K: unos 20,566 GiB; con proyector `mmproj`, unos 21,142 GiB en disco; total del repo 22,7 GB.
- Memoria en inferencia: depende del runtime y de la longitud de contexto; la ventana completa de 262.144 tokens exige mucha más memoria (no cuantificada en la información disponible).
- GPU recomendadas: no disponibles explícitamente; por tamaño de pesos, se necesita una GPU con 24 GB VRAM o más (RTX 3090/4090, RTX 5090, A6000) o memoria unificada amplia en Apple Silicon; para contextos largos o paralelismo, GPU de 48–80 GB (A100, H100, L40S).
- ¿Cabe en GPU de consumo? Sí, justo a partir de 24 GB VTX o con descarga parcial a CPU en llama.cpp (rendimiento menor).
- Opciones de despliegue: llama.cpp (formato GGUF, `mmproj` para visión, fichero MTP para especulación); el repo base indica compatibilidad con `endpoints_compatible`; no se menciona compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP puede mejorar la velocidad de generación, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP GGUF Q6_K (este) | ~27B denso | 262.144 (1M con YaRN) | Apache-2.0 | GGUF | Derivado comunitario con abliteración y MTP |
| Qwen/Qwen3.8-27B (base oficial) | ~27B denso | 262.144 (1M con YaRN) | Apache-2.0 | safetensors (oficial) | Referencia oficial, sin abliteración |
| Qwen3.8-27B-Abliterated-MTP GGUF BF16 | ~27B denso | 262.144 | Apache-2.0 | GGUF BF16 | Misma familia, mayor precisión y tamaño |

Benchmarks comparativos entre estas variantes no disponibles; la tabla histórica solo cubre el checkpoint FP8 independiente.

## Limitaciones y advertencias

- Derivado no oficial: publicado por GCSA-AiLab, no por el proveedor del modelo base; no es una release oficial.
- Salvaguardas reducidas: los ajustes de abliteración pueden eliminar filtros de seguridad y producir contenido sensible, controvertido o inapropiado; requiere revisión humana y filtros propios en producción.
- La tasa de rechazo del 1,5 % procede de una métrica no definida y de un checkpoint distinto; no indica mayor precisión ni mantenimiento de capacidades.
- Alucinaciones: la model card advierte de que las salidas pueden ser inexactas; la reducción de rechazos no garantiza respuestas correctas.
- Evaluaciones limitadas: MMLU sobre 200 preguntas (91,50 %) y 1.710 balanceadas (88,01 %), IFBench sobre 300 prompts; resultados no aplicables a Q6_K.
- Visión: sin el proyector `mmproj` correspondiente a esta precisión no hay entrada de imagen; cada precisión tiene su propio proyector.
- MTP: fichero separado; se recomienda verificar respuestas con MTP desactivado antes de medir velocidad con MTP activado.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de copyright; no modifica las restricciones de software de inferencia.
- Uso prohibido para actividades ilícitas o para dañar a terceros según la model card.
- Idiomas concretos no disponibles; el etiquetado `multilingual` no garantiza calidad equivalente en español.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Guía original del derivado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/README.md
- Ficheros fuente (commit e738f3fd): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a
- Variante BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Fichero MTP BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/Q6_K/mtp-Qwen3.8-27B-BF16.gguf

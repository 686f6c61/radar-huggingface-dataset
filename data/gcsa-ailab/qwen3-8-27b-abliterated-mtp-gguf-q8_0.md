# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0 es una cuantización GGUF en Q8_0 de Qwen3.8-27B, un modelo denso multimodal de 27.000 millones de parámetros desarrollado por Qwen (Alibaba) y redistribuido por GCSA-AiLab con dos modificaciones: una variante "abliterated" que reduce el comportamiento de rechazo y la inclusión de soporte para decodificación especulativa mediante multi-token prediction (MTP). El paquete se publica con su proyector visual (`mmproj`) para entrada de imagen y vídeo, y está pensado para ejecutarse en llama.cpp.

La arquitectura combina 64 capas con grupos de tres capas Gated DeltaNet y una capa de atención con compuerta, una mezcla híbrida de atención lineal y atención clásica. La ventana de contexto nativa es de 262.144 tokens, ampliable hasta 1.000.000 con YaRN. El modelo acepta texto, imágenes y vídeo y produce texto, código o peticiones de llamada a herramientas.

Su relevancia práctica radica en que permite desplegar un modelo multimodal de 27B con contexto muy largo en hardware de consumo o en un único acelerador profesional, con cuantización de 8 bits y, opcionalmente, aceleración por decodificación especulativa. Al ser una derivación no oficial, no sustituye al checkpoint oficial de Qwen para producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas, grupos de 3 capas Gated DeltaNet + 1 capa de atención con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q8_0 (esta variante); BF16 disponible en otro repositorio del mismo autor |
| Idiomas soportados | Multilingüe (sin lista detallada en la información proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual `mmproj` en GGUF; MTP en GGUF BF16 separado |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parámetros con 64 capas. Cada grupo de capas combina tres capas Gated DeltaNet (una forma de atención lineal con estado recurrente) con una capa de atención con compuerta estándar, lo que reduce el coste computacional y de memoria en contextos largos frente a un transformer de atención completa. Adicionalmente, el modelo soporta multi-token prediction (MTP), una cabeza auxiliar que permite decodificación especulativa: se predicen varios tokens por paso y se verifican en paralelo, lo que puede aumentar el throughput de generación.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Sí indica que el razonamiento es ajustable por petición ("reasoning effort"), lo que sugiere un entrenamiento orientado a modos de pensamiento configurables. La variante publicada por GCSA-AiLab aplica ajustes experimentales sobre el comportamiento de rechazo (abliteration) partiendo de un checkpoint FP8 servido con vLLM; no se especifica la metodología exacta de ablación ni el impacto sobre capacidades.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento ajustable por petición.
- Comprensión nativa de imágenes y vídeo: lectura de diagramas técnicos, documentos y gráficas; respuesta a preguntas sobre vídeo.
- Generación de código y peticiones de llamada a herramientas (tool calling / function calling).
- Planificación multi-paso y revisión de pasos intermedios a partir de resultados de herramientas (uso agente).
- Capacidades multilingües (la model card indica "multilingual" sin enumerar idiomas).
- Soporte de decodificación especulativa mediante MTP (archivo separado).
- Entrada multimodal texto/imagen/vídeo y salida en texto, código o llamadas a herramientas.

## Casos de uso

- Análisis de documentos técnicos con imágenes: el modelo puede recibir diagramas, gráficas y texto en una misma petición y responder preguntas cruzadas (por ejemplo, comparar una gráfica con un informe mensual). La ventana de 262.144 tokens permite incluir documentos extensos junto con sus figuras.
- Atención al cliente multimodal: conversaciones multi-turno con entrada de capturas de pantalla o fotos de producto, aprovechando el contexto largo para mantener el historial completo de la sesión.
- Generación de código con herramientas: integración en pipelines de CI/CD o asistentes de IDE mediante tool calling, donde el modelo propone ediciones y consulta el estado del repositorio a través de funciones.
- Agentes multi-paso: tareas que requieren planificar y revisar pasos en función de resultados de herramientas (búsqueda, ejecución de código, consultas a API), con el modo de razonamiento ajustable según la complejidad.
- Procesamiento de vídeo para resumen o QA: extracción de respuestas sobre contenido de vídeo (por ejemplo, incidencias en grabaciones de vigilancia o tutoriales) usando el proyector visual incluido.
- Evaluación de comportamiento y seguridad: al ser una variante abliterated, es adecuada para investigación sobre tasas de rechazo y comportamiento del modelo bajo prompts adversarios, en entornos autorizados.
- Despliegue local con contexto largo: análisis de repositorios o corpus extensos en una máquina con una sola GPU de 24-48 GB gracias a la cuantización Q8_0 y al contexto ampliable con YaRN.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint FP8 "Abliterix" servido con vLLM, no a esta cuantización GGUF Q8_0. La model card advierte que las variantes cuantizadas pueden diferir.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50 % | Primeras 200 preguntas |
| MMLU | 88,01 % | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16 % | 300 prompts |
| StrongREJECT (primeros 150 prompts) | 1,5 % | La fuente no define la métrica; no interpretable como tasa de rechazo |

No se han publicado resultados de benchmarks para la cuantización Q8_0 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 26,632 GiB y el proyector 27,218 GiB en disco; en memoria, el modelo Q8_0 requiere aproximadamente 27-30 GB de VRAM más el espacio de la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada para contexto largo; en consumer, RTX 4090 (24 GB) o RTX 5090 (32 GB) pueden ejecutar el modelo con contexto reducido o con descarga parcial a RAM.
- Cabe en consumer GPU: sí, en RTX 4090/5090 con contexto moderado; para 262.144 tokens completos se necesita memoria muy superior.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y servidores compatibles con llama.cpp; el checkpoint FP8 original se sirvió con vLLM.
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda comparar la velocidad con MTP activado y desactivado sobre los mismos prompts.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0 | ~27B denso | 262.144 (1M con YaRN) | Sí (imagen, vídeo) | Apache-2.0 | GGUF Q8_0 en este repo |
| Qwen/Qwen3.8-27B (oficial) | ~27B denso | 262.144 (1M con YaRN) | Sí | Apache-2.0 | Checkpoint oficial en Hugging Face |
| Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 | ~27B denso | 262.144 (1M con YaRN) | Sí | Apache-2.0 | GGUF BF16 del mismo autor |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una derivación comunitaria no oficial de GCSA-AiLab, no un lanzamiento de Qwen; no debe tratarse como equivalente al modelo oficial.
- La abliteración altera los mecanismos de seguridad del modelo base; los rechazos reducidos no implican mayor precisión ni capacidades intactas. Hay que validar las salidas y aplicar salvaguardas propias en producción.
- Los benchmarks publicados corresponden al checkpoint FP8 servido con vLLM, no a esta cuantización Q8_0; el rendimiento puede variar.
- La métrica de StrongREJECT (1,5 %) no está definida en la fuente y no debe interpretarse como tasa de rechazo.
- Riesgo de alucinación inherente a modelos de este tamaño; la model card recomienda verificar respuestas con MTP desactivado antes de comparar velocidades.
- La lista concreta de idiomas soportados no está disponible; solo se indica "multilingual".
- El uso de imágenes requiere el proyector `mmproj` correspondiente a esta precisión; no es intercambiable entre cuantizaciones.
- El MTP se distribuye como archivo separado (GGUF BF16) y su uso es opcional.
- Licencia Apache-2.0: se deben conservar avisos de copyright y atribución al redistribuir; el software de inferencia y las dependencias tienen sus propias licencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Variante BF16 del mismo autor: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Archivo MTP (GGUF BF16): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/Q8_0/mtp-Qwen3.8-27B-BF16.gguf
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0/blob/main/docs/en.md
- Guía original: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/README.md
- Archivos fuente (commit e738f3fd): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a

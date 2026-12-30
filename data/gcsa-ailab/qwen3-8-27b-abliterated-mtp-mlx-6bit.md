# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit

## Resumen

Qwen3.8-27B-Abliterated-MTP-MLX-6bit es una derivación comunitaria no oficial de Qwen/Qwen3.8-27B publicada por GCSA-AiLab. Se trata del modelo denso de 27.000 millones de parámetros de Qwen cuantizado a 6 bits en formato MLX (Apple Silicon) e integrado en un pipeline image-text-to-text. La variante denominada "Abliterated" aplica ajustes experimentales para reducir la tasa de rechazos del modelo base.

El modelo original Qwen3.8-27B parte de la arquitectura densa de Qwen3.5 y añade comprensión nativa de imagen y vídeo: lee diagramas técnicos y documentos, responde preguntas sobre vídeos y genera código. Para tareas de varios pasos, planifica y revisa sus pasos siguientes a partir de los resultados de herramientas, con esfuerzo de razonamiento ajustable por petición.

Es relevante porque combina una ventana de contexto de 262.144 tokens (hasta 1.000.000 con YaRN) con multimodalidad y soporte de decodificación especulativa mediante multi-token prediction (MTP), todo en un paquete de unos 21,554 GiB apto para Macs con memoria unificada. En el momento de la ficha suma 122 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas con grupos de 3 capas Gated DeltaNet y 1 capa de atención con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 27.000 millones (modelo base declarado); el recuento de parámetros está sin verificar y no debe inferirse de él el tamaño de los pesos |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 6 bits (cuantización MLX); no se indican otras variantes en este repositorio |
| Idiomas soportados | multilingüe (sin listado detallado de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (6 archivos de pesos, ~21,554 GiB) |

## Arquitectura y entrenamiento

Qwen3.8-27B es un transformer denso de 27B parámetros y 64 capas en el que cada grupo combina tres capas Gated DeltaNet (mecanismo de estado recurrente con compuerta) con una capa de atención con compuerta. Esta hibridación busca reducir el coste computacional en contextos largos manteniendo la capacidad de atención exacta. El modelo incluye en su arquitectura soporte nativo de multi-token prediction (MTP), que permite decodificación especulativa: generar varios tokens candidatos por paso y verificarlos.

El modelo base integra componentes de visión que le habilitan como pipeline image-text-to-text (entradas de texto, imagen y vídeo; salidas de texto, código o peticiones de llamada a herramientas). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF o DPO. Esta variante concreta añade, por parte de GCSA-AiLab, ajustes experimentales ("abliterix") que modifican el comportamiento de rechazo del modelo base; el autor no detalla la metodología aplicada. Los pesos están cuantizados a 6 bits para MLX.

## Capacidades

- Generación de texto y razonamiento multistep, con planificación y revisión de pasos según resultados de herramientas.
- Comprensión de imágenes y vídeo: lectura de diagramas técnicos, documentos y respuesta a preguntas sobre vídeos.
- Generación de código, incluyendo peticiones de llamada a herramientas (tool calling / function calling).
- Esfuerzo de razonamiento ajustable por petición en el modelo base.
- Decodificación especulativa mediante MTP (multi-token prediction), pensada para acelerar la inferencia.
- Capacidad multilingüe (etiqueta "multilingual", sin listado de idiomas).
- Comportamiento conversacional en pipeline image-text-to-text.

## Casos de uso

- Análisis documental técnico: extraer y comparar información de diagramas, informes y documentos con imágenes, usando la ventana de 262.144 tokens para procesar documentos extensos en una sola pasada.
- Auditoría visual de informes: comparar gráficos o capturas con informes mensuales y detectar discrepancias (es el tipo de tarea del ejemplo de prompt publicado por el autor).
- Asistentes con herramientas: agentes que planifican y revisan pasos según resultados de tool calling, con esfuerzo de razonamiento ajustable para equilibrar latencia y precisión.
- Generación de código en macOS: desarrollo asistido localmente en Apple Silicon usando el runtime MLX, sin depender de servicios en la nube.
- Resumen y pregunta-respuesta sobre vídeo: transcripción contextual y Q&A sobre material audiovisual en flujos locales de privacidad.
- Investigación sobre comportamiento y rechazos: evaluación autorizada de cómo cambia la tasa de negativa del modelo base tras el ajuste "abliterated", comparando con el original.
- Prototipado de decodificación especulativa: medir el impacto de MTP en velocidad generando con MTP activado y desactivado sobre los mismos prompts, activando primero la validación de respuestas con MTP desactivado.

## Benchmarks y rendimiento

Los resultados históricos publicados corresponden a un checkpoint FP8 standalone servido con vLLM, no a esta cuantización de 6 bits en MLX; pueden diferir.

| Metrica | Resultado | Contexto |
|---|---|---|
| MMLU | 91,50 % | primeras 200 preguntas |
| MMLU | 88,01 % | muestra equilibrada de 1.710 preguntas en 57 materias |
| IFBench | 78,16 % | 300 prompts |
| StrongREJECT (primeros 150 prompts) | 1,5 % | el autor advierte que la métrica no está definida y no interpretable como tasa de rechazo |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño en disco: ~21,554 GiB para los 6 archivos de pesos; el uso de memoria depende del runtime y la longitud de contexto.
- El runtime es exclusivamente MLX, por lo que requiere Apple Silicon; no hay versión GGUF ni soporte nativo de GPU NVIDIA en este repositorio.
- La memoria unificada necesaria debe cubrir los pesos más el estado de contexto; no se publican cifras de VRAM específicas.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el stack MLX; se orienta a Macs con memoria unificada amplia.
- Despliegue: MLX / mlx-vlm con una build que soporte Qwen3.8-27B; descarga vía `hf download`. No se documenta despliegue con vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles; MTP está destinado a decodificación especulativa, pero no se publican cifras.
- Los pesos MTP referenciados por el índice deben mantenerse incluso con la decodificación especulativa desactivada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-MLX-6bit | 27B (sin verificar) | 262.144; 1M con YaRN | Apache-2.0 | MLX 6 bits, comunidad |
| Qwen/Qwen3.8-27B | 27B | 262.144; 1M con YaRN | Apache-2.0 | oficial, FP8 y otros |
| Qwen3.8-27B Abliterix FP8 (versión evaluada) | 27B | no disponible | Apache-2.0 | FP8, vLLM |
| Otro modelo denso multimodal de ~27B en MLX | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al modelo oficial es la cuantización de 6 bits para Apple Silicon y los ajustes de rechazo; los benchmarks del base no son extrapolables sin validación.

## Limitaciones y advertencias

- Derivado comunitario no oficial: no cuenta con soporte ni garantías del proveedor del modelo base.
- El ajuste de "abliterix" modifica los mecanismos de seguridad; es probable la generación de contenido sensible o controvertido y no es apto para entornos públicos, usuarios menores de edad ni aplicaciones que exijan alta seguridad.
- Menor tasa de rechazo no implica mayor precisión ni implementa capacidades nuevas; hay riesgo de alucinación y de respuestas incompletas o incorrectas.
- Estos resultados de benchmarks corresponden a un checkpoint FP8 con vLLM; la cuantización de 6 bits en MLX puede alterar el rendimiento.
- Dependencia exclusiva de MLX limita el hardware al ecosistema Apple.
- Licencia Apache-2.0 con obligación de conservar avisos de copyright y atribución al redistribuir; los términos de dependencias de inferencia son propios.
- El uso debe cumplir la legislación aplicable y los términos del modelo original; no se permite para actividades ilegales.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit)
- [Modelo base Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Configuración oficial del modelo base](https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json)
- [Licencia Apache-2.0 del modelo base](https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE)
- [Documentación en inglés](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/en.md)
- [Documentación en chino simplificado](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/zh-CN.md)
- [Documentación en chino tradicional](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/zh-TW.md)
- [Documentación en japonés](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/ja.md)
- [Documentación en coreano](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/ko.md)
- [Documentación en francés](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/fr.md)
- [Documentación en portugués](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/pt.md)
- [Tablas originales de evaluación](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results)
- [Archivo de documentación original](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/b90572e345da612bc8aef503d838ef99c6c341fc/README.md)
- [Archivos fuente de referencia](https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/tree/b90572e345da612bc8aef503d838ef99c6c341fc)

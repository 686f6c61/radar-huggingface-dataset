# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16

## Resumen

Qwen3.8-27B-Abliterated-MTP-BF16 es un checkpoint derivado de Qwen/Qwen3.8-27B, un modelo denso de 27.356.728.560 parámetros publicado por GCSA-AiLab el 16 de diciembre de 2026. La modificación consiste en una «abliteración» mediante la herramienta Abliterix, que reduce drásticamente los mecanismos de rechazo del modelo original, junto con el ajuste a precisión BF16 y el etiquetado de soporte para decodificación especulativa mediante multi-token prediction (MTP).

El modelo base es un transformer multimodal de 64 capas que acepta texto, imágenes y vídeo como entrada y produce texto, código o llamadas a herramientas. Su arquitectura combina bloques Gated DeltaNet (atención lineal) con bloques de atención con compuerta en una proporción de tres a uno. La ventana de contexto nativa es de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN.

Es relevante ahora porque permite evaluar el comportamiento del modelo sin los filtros estándar de rechazo en entornos controlados de investigación, manteniendo las capacidades nativas de visión, razonamiento ajustable por petición y predicción de múltiples tokens. El repositorio ocupa 54,7 GB y la licencia declarada es Apache 2.0, aunque el autor desaconseja explícitamente su uso directo en producción o en aplicaciones comerciales dirigidas al público.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas; grupos de 3 capas Gated DeltaNet + 1 capa de atención con compuerta; soporte de multi-token prediction (MTP) |
| Parámetros totales | 27.356.728.560 (27B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantización | BF16 (este checkpoint); el autor referencia variantes nativas FP8 y otras, no detalladas en la información disponible |
| Idiomas soportados | Multilingüe (sin lista explícita de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16; 50,975 GiB de archivos de modelo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5, identificada en la librería de transformers como `qwen3_5`. Cada bloque del stack alterna tres capas Gated DeltaNet —un mecanismo de atención lineal de estado recurrente con compuerta— con una capa de atención con compuerta clásica, lo que reduce el coste computacional en contextos largos. El modelo incorpora además soporte de multi-token prediction (MTP), pensado para decodificación especulativa: predecir varios tokens por paso para acelerar la generación. Según la model card, la versión BF16 de este repositorio **no** contiene tensores MTP, mientras que las otras variantes nativas incluyen un shard MTP BF16 separado.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF, DPO u otras fases de alineación. La modificación respecto al modelo base es la abl iteración (abliteration) mediante Abliterix, orientada a suprimir comportamientos de rechazo, y la conversión a BF16. El autor recomienda verificar las respuestas con MTP desactivado antes de comparar velocidades con MTP activado.

## Capacidades

- Generación de texto, razonamiento y código, con capacidad de razonamiento de esfuerzo ajustable por petición.
- Comprensión nativa de imágenes y vídeo (pipeline `image-text-to-text`): puede leer diagramas técnicos, documentos y responder preguntas sobre vídeos.
- Soporte de tool calling / function calling, con peticiones de llamada a herramientas como salida.
- Planificación multi-paso y revisión de los siguientes pasos a partir de los resultados de las herramientas.
- Capacidad multilingüe (idiomas concretos no disponibles).
- Decodificación especulativa mediante MTP en las variantes que incluyen el shard correspondiente (no en este checkpoint BF16).
- Emisión de etiquetas think para razonamiento interno, según el mecanismo de razonamiento del modelo base (no detallado en la ficha).

## Casos de uso

- Análisis automatizado de documentación técnica con imagen: el modelo puede recibir capturas de diagramas o informes y responder preguntas cruzadas sobre texto e imagen, gracias a la ventana de 262.144 tokens que permite adjuntar varios documentos largos en una misma petición.
- Revisión de vídeos para control de calidad: extracción de descripciones y detección de discrepancias entre el contenido visual y el texto asociado, aprovechando la entrada de vídeo y la salida estructurada.
- Agentes de automatización de tareas con herramientas: usar tool calling y planificación multi-paso para que el modelo decida qué función invocar y revise su plan según los resultados devueltos.
- Generación de código asistida en pipelines: el modelo puede generar fragmentos de código y llamadas a herramientas en un flujo de integración continua, con el soporte de vLLM indicado en las etiquetas del repositorio para servir la inferencia.
- Investigación sobre alineación y seguridad: evaluación del comportamiento del modelo sin filtros de rechazo en entornos aislados, comparando con el Qwen3.8-27B original para estudiar sesgos y mecanismos de negativa.
- Procesamiento de documentos largos en una sola pasada: con hasta 1.000.000 de tokens mediante YaRN, resumir o consultar corpus extensos de documentación sin fragmentación.
- Atención al cliente interna o prototipado conversacional multi-turno: aprovechando el contexto largo para mantener el histórico completo de la conversación en un entorno controlado.

## Benchmarks y rendimiento

Los únicos resultados disponibles corresponden a una versión FP8 servida con vLLM, no a este checkpoint BF16:

| Evaluación | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 91,50 % de exactitud | Muestra parcial |
| MMLU (muestra equilibrada de 1710 preguntas, 57 asignaturas) | 88,01 % de exactitud | Más representativa |
| IFBench | 78,16 % | 300 prompts |
| Tasa de rechazo StrongREJECT (primeros 150 prompts) | 1,5 % | La métrica no está definida en el autor; no interpretar como tasa de rechazo |

El autor advierte que los resultados solo aplican a la configuración indicada y que las variantes cuantizadas pueden diferir. No hay benchmarks específicos de este checkpoint BF16 ni comparativas publicadas frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB para los pesos más activaciones, caché KV y overhead del runtime; con cuantización a 8 bits se puede reducir a en torno a 28-30 GB, y a 4 bits a unos 15-18 GB (estimaciones derivadas del tamaño del modelo, no publicadas por el autor).
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 sin restricciones de contexto; L40S/A6000 de 48 GB puede requerir cuantización a 8 bits o contextos reducidos.
- Consumer GPU: en BF16 no cabe en ninguna GPU de consumo actual; con cuantización 4 bits podría caber en RTX 4090 (24 GB) con contexto limitado.
- Opciones de despliegue: vLLM (etiqueta explícita del repositorio), transformers; llama.cpp/Ollama/TGI no están confirmados en la información disponible para esta arquitectura `qwen3_5`.
- El autor no publica latencia ni throughput; indica que la decodificación especulativa con MTP es el mecanismo previsto para acelerar la generación, pero este checkpoint BF16 no incluye los tensores MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-BF16 | 27B denso | 262.144 (1M con YaRN) | Sí (texto, imagen, vídeo) | Apache 2.0 | Checkpoint ablacionado; sin MTP en BF16 |
| Qwen/Qwen3.8-27B | 27B denso | 262.144 (1M con YaRN) | Sí | Apache 2.0 | Modelo base original, con filtros de seguridad estándar |
| Variantes GCSA-AiLab Qwen3.8-27B Abliterated (FP8 y otras nativas) | 27B denso | 262.144 | Sí | Apache 2.0 | Incluyen shard MTP BF16 separado; la FP8 tiene benchmarks publicados |

No se dispone en la información proporcionada de modelos comparables de otros proveedores con arquitectura híbrida Gated DeltaNet equivalente.

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido: el modelo puede generar contenido sensible, controvertido o inapropiado. El autor recomienda revisión manual de las salidas.
- No es adecuado para público general, usuarios menores ni aplicaciones que exijan altos requisitos de seguridad.
- El autor recomienda uso en investigación, pruebas o entornos controlados, evitando su uso directo en producción o en aplicaciones comerciales públicas.
- Aunque la licencia es Apache 2.0, el autor declina responsabilidad por consecuencias legales o éticas derivadas del uso.
- La ventana de 1.000.000 tokens requiere activar YaRN y depende del runtime y la memoria disponibles; no está garantizada en todas las configuraciones.
- La cuantización FP8/4 bits puede alterar el comportamiento respecto a BF16; los benchmarks disponibles no corresponden a este checkpoint.
- Este checkpoint BF16 no incluye los tensores MTP: no ofrece decodificación especulativa sin descargar el shard de otra variante.
- La lista de idiomas soportados no está detallada; «multilingüe» no permite garantizar calidad en idiomas concretos.
- No se ha publicado información sobre sesgos específicos, y las tasas de alucinación no están medidas en la documentación disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Repositorio de archivos fuente: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/tree/345bd51107dd315930df1c350d3aae71830fe323/BF16
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16/blob/main/docs/en.md

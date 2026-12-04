# kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4

## Resumen

Qwen4-35B-A3B-PLE-Ngram4 es un artefacto de cuantización publicado por kusuriya-labs que contiene exclusivamente las tablas de embeddings PLE (Per-Layer Embedding, en la práctica embeddings N-gram por capa) del modelo base Qwen/Qwen4-35B-A3B, comprimidas a 4 bits mediante cuantización de Lloyd-Max con escalas FP16 por fila. No es un modelo autónomo: no puede ejecutar inferencia por sí solo y debe combinarse con una versión cuantizada del modelo principal, como kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw.

El artefacto cubre una única capa PLE (identificador de capa 2), con 16 cabeceras —8 para bigramas y 8 para trigramas—, cada fila de dimensión 128 y un total de 160.003.086 filas. El repositorio ocupa 10,6 GB (9,83 GiB de tablas empaquetadas), lo que da una idea del peso que estas tablas aportan al conjunto del modelo cuantizado.

Su relevancia es práctica: permite reducir el coste de almacenamiento y de ancho de banda de memoria de las tablas de embeddings N-gram, que son un componente voluminoso en arquitecturas con PLE, manteniendo un error relativo L2 de aproximadamente 0,091 medido sobre muestras. Está pensado para el runtime shelf, que implementa el formato `ngram-q` versión 1 con perfil `ngram4`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tablas de embeddings PLE N-gram cuantizadas (artefacto auxiliar, no modelo completo) |
| Parámetros totales | No disponible (el artefacto contiene 160.003.086 filas × 128 dimensiones en 16 tablas) |
| Parámetros activos | No aplica (artefacto de embeddings; el modelo base es MoE con 35B totales y 3B activos según su denominación) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits Lloyd-Max con escala FP16 por fila (códec `lloyd-row-f16`), 64 bytes empaquetados + 2 bytes de escala por fila |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con formato `ngram-q` v1, perfil `ngram4` (16 shards `table_0000`–`table_0015` más `ngram_manifest.json`) |

## Arquitectura y entrenamiento

Este repositorio no entrena nada: es una conversión post-hoc de las tablas PLE del modelo Qwen/Qwen4-35B-A3B (revisión `849378c`) en precisión BF16. La conversión aplica cuantización escalar de 4 bits con cuantiles de Lloyd-Max por fila y una escala FP16 independiente por fila, lo que produce un empaquetado de 64 bytes de datos más 2 bytes de escala para cada vector de 128 dimensiones. Las tablas se organizan en una capa PLE (la capa 2), con 8 cabeceras de bigramas y 8 de trigramas, sumando 160.003.086 filas.

La innovación técnica reside en el formato `ngram-q` y en el runtime shelf, que incluye verificación fail-closed del bundle (`shelf_ngram_verify_bundle`) y una herramienta de conversión y validación (`ngram_quantize.py`). No hay información sobre datos de entrenamiento, tokens, RLHF o DPO en este repositorio, porque no es un modelo entrenado sino un artefacto de compresión derivado.

## Capacidades

- No es un modelo ejecutable de forma autónoma: no genera texto, no razona y no responde a prompts por sí mismo.
- Proporciona las tablas de embeddings N-gram que el modelo base Qwen4-35B-A3B utiliza en su capa PLE, habilitando el uso de la variante cuantizada del modelo completo.
- Compatible con el runtime shelf en su versión con soporte de PLE Ngram4.
- Verificación de integridad mediante SHA-256 (`SHA256SUMS.txt`) y comprobación de formato C++ fail-closed.
- Almacenamiento optimizado: reduce las tablas a aproximadamente 9,83 GiB, lo que facilita su despliegue en entornos con memoria limitada.
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de razonamiento por sí mismo; esas capacidades dependen del modelo base con el que se combine.

## Casos de uso

- Despliegue de Qwen4-35B-A3B cuantizado en producción: se copian `ngram_manifest.json` y los 16 shards en el directorio del modelo principal (por ejemplo, la variante EXL3-INT8-4bpw) para que shelf cargue las tablas PLE comprimidas y el modelo pueda ejecutar inferencia con menor huella de almacenamiento.
- Inferencia en servidores con VRAM ajustada: al reducir las tablas PLE a 4 bits, el conjunto del modelo cuantizado ocupa menos memoria y permite usar GPUs de gama alta con menos VRAM que la necesaria para BF16.
- Validación de pipelines de cuantización: el repositorio sirve como referencia verificable del formato `ngram-q`, útil para equipos que quieran reproducir la conversión o auditar la integridad de sus propios bundles.
- Investigación sobre embeddings N-gram: permite estudiar el impacto del error de cuantización (L2 relativo medio de 0,0911) en la calidad final del modelo, comparando con la versión BF16.
- Distribución de artefactos en entornos con ancho de banda limitado: los 10,6 GB del repositorio son manejables para descargas en CI/CD y para replicar el modelo en múltiples nodos.
- Integración en pipelines de CI/CD con verificación criptográfica: el uso de `sha256sum -c` y `ngram_quantize.py verify` permite validar automáticamente que las tablas no se han corrompido durante la transferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de fidelidad de la cuantización:

| Métrica | Resultado |
|---|---|
| Error relativo L2 medio (16 cabeceras, 1.024 filas por cabecera) | 0,0911 |
| Error relativo L2 mínimo | 0,0905 |
| Error relativo L2 máximo | 0,0915 |
| Verificación de formato C++ (16 tablas, dim=128, 4 bits) | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este artefacto por separado; depende del modelo base cuantizado con el que se combine.
- Almacenamiento: se recomienda NVMe SSD por el patrón de lectura aleatoria de las tablas; el autor desaconseja HDD.
- GPU recomendadas: no disponibles en la información proporcionada; vendrán determinadas por el modelo principal (Qwen4-35B-A3B en su variante EXL3-INT8-4bpw).
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base y de la cuantización del mismo.
- Opciones de despliegue: runtime shelf (versión con soporte de PLE Ngram4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor remite a los benchmarks del modelo principal.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de tablas PLE N-gram cuantizadas para otros modelos.

## Limitaciones y advertencias

- No es un modelo autónomo: intentar cargarlo sin el modelo base cuantizado y sin el runtime shelf fallará.
- Requiere una versión del runtime shelf que soporte PLE Ngram4; versiones anteriores no podrán leer el formato.
- El error de cuantización es medible (L2 relativo medio de 0,0911); puede degradar ligeramente la calidad respecto a las tablas BF16 originales, aunque el impacto final debe evaluarse con el modelo completo.
- El rendimiento en lectura aleatoria depende del almacenamiento: usar HDD puede provocar latencias muy altas.
- No se especifican idiomas soportados ni sesgos; esas características dependen del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0, igual que el modelo original; se debe revisar el archivo LICENSE incluido para confirmar los términos aplicables al uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo cuantizado principal recomendado: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Especificación del formato de cuantización N-gram: https://github.com/kusuriya-labs/shelf/blob/main/docs/developer/ngram_quantization.md

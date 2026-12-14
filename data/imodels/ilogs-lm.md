# imodels/ilogs-lm

## Resumen

ilogs-lm es el modelo por defecto del compresor sin pérdidas ilogs, desarrollado por imodels (proyecto alojado en el repositorio de voyage-ai). No es un modelo generativo al uso: combina un transformer pequeño derivado de Qwen3-0.6B-Base con codificación aritmética para comprimir logs y texto. En un H100 alcanza una ratio de compresión de 12,7x sobre una mezcla de logs de agentes de código y Wikipedia, a 8 minutos por GB para comprimir y 12 minutos por GB para descomprimir.

El modelo conserva 13 de las 28 capas de Qwen3-0.6B-Base (hidden size 1024, 16 cabezas de consulta y 8 de clave-valor, MLP 3072, embeddings atados) con 368M parámetros. Cada capa atiende mediante ventana deslizante de 53 a 1.024 tokens más 4 tokens sink, de modo que el coste por token no crece con el contexto. Los pesos se distribuyen en un formato entero propietario (int8 con escalas de punto fijo y tablas de búsqueda) que la librería ilogs ejecuta con aritmética entera, garantizando descompresión bit-exacta en cualquier máquina.

Su relevancia actual radica en que ofrece ratios de compresión muy superiores a zstd o xz (5,2x y 5,3x respectivamente) con tiempos de ejecución manejables, algo crítico para archivar logs de agentes de código y trazas de sistemas que crecen rápidamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B-Base (13 de 28 capas, ventana deslizante 53-1.024 tokens + 4 sink tokens) |
| Parametros totales | 368M (385.500.743 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de 2K, 8K o 16K tokens (por defecto 16K por encima de 4 MiB) |
| Tipos de cuantizacion | Formato entero propietario ilogs-int-v3: int8 en pesos y activaciones con escalas estáticas de potencia de dos, claves/valores int8, flujo residual Q16 |
| Idiomas soportados | Multilingüe (15 idiomas en datos de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato entero ilogs (no safetensors estándar, no carga en transformers); diccionario de pares de tokens en `pairs/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base y conserva las capas 0, 1, 2, 6, 10, 11, 16, 19-22, 26 y 27. Cada capa usa atención de ventana deslizante entre 53 y 1.024 tokens más 4 tokens sink, lo que mantiene el coste por token constante independientemente de la longitud del contexto. Además, la entrada admite 4.096 pares de tokens frecuentes como posiciones únicas mediante un embedding de pares aprendido, y un token extra solo de entrada (id 151669) marca repeticiones largas que el motor copia en lugar de codificar.

El entrenamiento consistió en fine-tuning completo sobre 11,9B tokens (unos 15.000 pasos, aproximadamente una pasada) durante 39 horas de H100 en 16 H100. Se usó AdamW con tasa de aprendizaje 1,2e-4, 100 pasos de calentamiento y decaimiento coseno hasta el 10%, filas de 16.512 tokens cortadas en unidades de 5.120, destilación de conocimiento desde un modelo ilogs anterior (peso 0,5) y quantization-aware training alineado con el formato entero a lo largo de todo el proceso.

Los datos de entrenamiento (Mix v7, 11,7B tokens de 131 fuentes públicas) se reparten así: 50% logs de agentes de código (101 datasets de trazas de agentes), 20% logs de sistemas (aplicación, nube, CI, seguridad; 20 datasets), 11% prosa (FineWeb-Edu), 8% código (Stack v2, solo archivos con licencia permisiva), 6% datos estructurados JSON/YAML/XML/CSV (Stack v2) y 6% prosa multilingüe en 15 idiomas (FineWeb-2). Todas las fuentes tienen licencias permisivas (Apache-2.0, MIT, CC-BY-4.0, CC0, ODC-By); se excluyeron copyleft, no comerciales y fuentes con marcas canary.

## Capacidades

- Compresión sin pérdidas de logs y texto mediante codificación aritmética guiada por el modelo.
- Descompresión bit-exacta garantizada en cualquier máquina gracias a la aritmética entera (independiente de GPU, batch size y kernel tiling).
- Modelado de secuencias de logs de agentes de código (OpenCode, Claude Code, Codex), logs de sistemas y trazas de tool calls.
- Soporte multilingüe en 15 idiomas.
- Manejo de repeticiones largas mediante copia directa (token marcador id 151669) sin codificar.
- Segmentación configurable en 2K, 8K o 16K tokens para equilibrar ratio y velocidad.
- No es un modelo de generación de texto: no soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Archivado de logs de agentes de código: el modelo está entrenado con un 50% de trazas de agentes (OpenCode, Claude Code, Codex) y alcanza ratios de 20,3x sobre logs en ficheros de retención, reduciendo drásticamente el almacenamiento de trazas de ejecución.
- Compresión de logs de sistemas y CI/CD: con un 20% del entrenamiento dedicado a logs de aplicación, nube, CI y seguridad, es adecuado para archivar salidas de pipelines y registros de auditoría que deben conservarse a largo plazo.
- Almacenamiento de transcripciones de chat: en ficheros de prueba independientes logra 13,8x sobre transcripciones de chat, útil para archivar conversaciones de soporte o interacciones con asistentes.
- Compresión de código fuente y JSON: ratios de 15,5x en código y 14,3x en JSON permiten archivar repositorios, configuraciones y respuestas de API con una fracción del espacio de zstd o xz.
- Archivado de documentación técnica: 11,7x en documentación, adecuado para conservar wikis, manuales y referencias que crecen de forma continua.
- Compresión de CSV y datos estructurados: 9,9x en CSV, útil para archivar exportaciones de bases de datos y datasets tabulares con licencia permisiva.
- Cumplimiento normativo y retención legal: la descompresión bit-exacta verificable (sha256 de pesos y self-test del motor) permite garantizar que los archivos archivados se recuperan íntegros años después, independientemente del hardware.

## Benchmarks y rendimiento

Los resultados publicados por el autor miden ratio de compresión (bytes de entrada / bytes de archivo) y tiempo por GB en un H100 con 8 núcleos de CPU sobre la mezcla de benchmarks del informe ilogs (logs de agentes de código ponderados 3/4, enwik8 1/4). Todos los archivos decodificaron exactamente.

| Compresor | Ratio | Zip por GB | Unzip por GB |
|---|---:|---:|---:|
| ilogs-lm, segmentos de 16K tokens (por defecto > 4 MiB) | 12,7 | 8 min | 12 min |
| ilogs-lm, segmentos de 8K tokens | 12,6 | 8 min | 12 min |
| ilogs-lm, segmentos de 2K tokens | 11,7 | 8 min | 11 min |
| ilogs-lm-long (16K) | 14,6 | 27 min | 1,7 h |
| llama-zip (Llama-3.1-8B) | 15,0 | 19 días | no disponible |
| cmix v21 | 9,4 | 18,6 h | 17,6 h |
| paq8px -8 | 8,7 | 4,1 h | 3,9 h |
| xz -9e | 5,3 | 33 s | no disponible |
| zstd -19 --long | 5,2 | 23 s | no disponible |

Ratios en ficheros de otros tipos (held-out): logs 20,3; código 15,5; JSON 14,3; transcripciones de chat 13,8; documentación 11,7; código minificado 10,3; CSV 9,9; prosa multilingüe 7,7.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB libres en GPU NVIDIA (requisito indicado por el autor para ejecutar ilogs).
- GPU recomendadas: NVIDIA H100 (referencia de los benchmarks); cualquier GPU NVIDIA con al menos 12 GB libres.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090).
- Requisitos adicionales: Linux, compilador de C y la librería `ilogs` (`pip install --pre ilogs`).
- Opciones de despliegue: no se soporta vLLM, llama.cpp, Ollama ni TGI; el único runtime es el motor ilogs, que carga el formato entero propietario.
- Latencia y throughput: 8 minutos por GB para comprimir y 12 minutos por GB para descomprimir en un H100 con 8 núcleos de CPU (segmentos de 16K tokens).
- Tamaño del archivo de pesos: 405 MB (sha256 `034f5cc8c83be1b2c9042ca94592b327ad9120c16722a1d963bcc3b032070d3d`).

## Comparativa con modelos similares

| Modelo / Compresor | Tipo | Ratio | Zip por GB | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ilogs-lm (16K) | LM + codificación aritmética | 12,7 | 8 min | Apache-2.0 | Hugging Face, pip ilogs |
| ilogs-lm-long (16K) | LM + codificación aritmética | 14,6 | 27 min | Apache-2.0 | Hugging Face |
| llama-zip (Llama-3.1-8B) | LM + compresión | 15,0 | 19 días | Llama 3.1 | Repositorio público |
| cmix v21 | Compresor contextual | 9,4 | 18,6 h | no disponible | Repositorio público |
| paq8px -8 | Compresor contextual | 8,7 | 4,1 h | no disponible | Repositorio público |
| xz -9e | Compresor LZMA | 5,3 | 33 s | Dominio público | Estándar |
| zstd -19 --long | Compresor LZ | 5,2 | 23 s | BSD | Estándar |

ilogs-lm ofrece el mejor equilibrio entre ratio y velocidad de la tabla: supera a cmix y paq8px en ratio con tiempos de dos a tres órdenes de magnitud menores, y supera ampliamente a xz y zstd en ratio a costa de mayor tiempo. Frente a llama-zip, ilogs-lm sacrifica ratio (12,7 frente a 15,0) pero es aproximadamente 3.400 veces más rápido en compresión.

## Limitaciones y advertencias

- No es un modelo de generación de texto: no carga en `transformers` y no debe usarse para tareas generativas, tool calling ni razonamiento.
- Requiere Linux, GPU NVIDIA con unos 12 GB libres y compilador de C; no hay soporte para CPU ni para macOS/Windows documentado.
- El formato de pesos es propietario (ilogs-int-v3); no es interoperable con safetensors estándar ni con otros runtimes.
- La ratio de compresión depende del tipo de contenido: 20,3x en logs frente a 7,7x en prosa multilingüe, por lo que el beneficio es menor en texto general.
- El tiempo de compresión es de 8 minutos por GB en H100, muy superior a zstd o xz (segundos por GB), lo que limita su uso en flujos de compresión en línea.
- La licencia Apache-2.0 del modelo no cubre necesariamente los datos de entrenamiento subyacentes; el autor indica que solo se usaron fuentes permisivas, pero la verificación completa de las 131 fuentes recae en el usuario.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de fallo de compresión si el contenido se aleja mucho de la distribución de entrenamiento (logs de agentes, sistemas, código, prosa).
- La descompresión exige el modelo exacto que nombra el archivo; si el repositorio o el modelo dejan de estar disponibles, los archivos no se pueden recuperar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imodels/ilogs-lm
- Modelo de alto ratio: https://huggingface.co/imodels/ilogs-lm-long
- Repositorio ilogs: https://github.com/voyage-ai/ilogs
- Datos de evaluación: https://github.com/voyage-ai/ilogs/blob/main/research/compress_v1/data/benchmarks/eval_data/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Stack v2: https://huggingface.co/datasets/common-pile/stackv2
- Dataset PairLogs: https://huggingface.co/datasets/zanwenfu/PairLogs
- enwik8 / enwik9: https://mattmahoney.net/dc/textdata.html

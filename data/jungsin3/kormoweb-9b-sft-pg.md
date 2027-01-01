# jungsin3/kormoweb-9b-sft-pg

## Resumen

`jungsin3/kormoweb-9b-sft-pg` es un ajuste fino supervisado (SFT) de un modelo de la familia Qwen, publicado por el usuario `jungsin3` en Hugging Face el 31 de diciembre de 2026. El tag `qwen3_5` apunta a una arquitectura de la familia Qwen, y el nombre del repositorio sugiere un ajuste orientado a coreano ("kormoweb") o a un dominio web, con el sufijo `sft-pg` indicando entrenamiento supervisado. Los pesos completos declarados en los metadatos del Hub suman 9.409.813.744 parámetros, lo que sitúa al modelo en la categoría de 9B.

El interés de esta ficha es acotado: se trata de un modelo recién publicado, con cero descargas, un solo "like" y acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo. No hay model card con especificaciones, licencia ni idiomas declarados, por lo que la evaluacion tecnica debe basarse en los metadatos del repositorio y en la arquitectura de referencia de la familia Qwen.

Es relevante para desarrolladores que curan modelos regionales o de nicho y quieren valorar si un SFT comunitario de ~9B parámetros sobre base Qwen puede sustituir a modelos generalistas en tareas de coreano o contenido web, siempre con la cautela de que faltan datos de entrenamiento, benchmarks y licencia explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen (tag `qwen3_5`); detalles de capas no disponibles |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (el nombre sugiere coreano; no confirmado en metadatos) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos del Hub indican una arquitectura de la familia Qwen mediante el tag `qwen3_5`, con 9.409.813.744 parámetros en pesos completos. No se especifica en la información disponible el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea decodificación especulativa o atención lineal. Tampoco consta que sea un modelo mixto (MoE): con ~9,4B parámetros activos explícitos en los pesos, lo más probable es un transformer denso.

El sufijo `sft` del identificador indica un ajuste fino supervisado sobre una base preentrenada, y `kormoweb` y `pg` son etiquetas del autor sin definición pública. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otro método de alineamiento, ni sobre hiperparámetros. El tamaño del repositorio es de 18,8 GB, coherente con pesos en precisión de 16 bits para ~9,4B parámetros.

## Capacidades

No hay model card ni información explícita sobre capacidades. A partir de la familia base y del formato no se puede confirmar ninguna función:

- Generación de texto y razonamiento: probable por la base Qwen, no verificado.
- Generación de código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el nombre "kormoweb" sugiere coreano, sin confirmación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

Al no haber documentación de capacidades, los casos de uso son hipótesis que el equipo debe validar mediante evaluación propia:

- Atención al cliente en coreano: si el ajuste SFT apunta a coreano, el modelo podría gestionar conversaciones multi-turno; requiere validar calidad y longitud de contexto real.
- Procesamiento de contenido web en coreano: extracción, resumen y clasificación de páginas o artículos; el nombre "kormoweb" sugiere este enfoque, pero no hay datos que lo confirmen.
- Generación de texto en producción con `safetensors`: carga en frameworks de alto rendimiento (vLLM, TGI) sin conversión a cuantización, si la compatibilidad con la arquitectura Qwen se confirma.
- Ajuste posterior (fine-tuning) por equipos que necesiten una base de ~9B en coreano; el formato estándar de safetensors facilita el continue training.
- Evaluación comparativa de modelos comunitarios: útil como caso de estudio de SFT de bajo presupuesto sobre base Qwen.
- Búsqueda y ranking de documentos en coreano: si el modelo mantiene capacidades de comprender instrucciones, podría usarse en pipelines de reranking, aunque no hay evidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

Estimaciones basadas en los 9.409.813.744 parámetros y en el tamaño del repositorio (18,8 GB), sin datos de rendimiento publicados:

- VRAM para inferencia en bf16/fp16: aproximadamente 19-20 GB de pesos, más activaciones y KV cache; mínimo práctico ~24 GB.
- VRAM con cuantización de 8 bits: ~9,4 GB de pesos, más overhead; cabe en GPUs de 12-16 GB.
- VRAM con cuantización de 4 bits: ~5-6 GB de pesos; cabe en GPUs consumer de 8 GB.
- GPU recomendadas: A100 40GB/80GB, H100 para inferencia en precisión completa; RTX 4090 (24GB) para bf16 ajustado; RTX 3090 (24GB) como alternativa.
- GPUs consumer: sí, con cuantización 8 o 4 bits en RTX 4080/4090, o 8-bit en 16 GB; no consta soporte oficial de cuantización (no se publican GGUF/AWQ/GPTQ, habría que generarlas).
- Opciones de despliegue: vLLM y TGI si la arquitectura Qwen es compatible; llama.cpp u Ollama solo tras conversión manual a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparativa es meramente estructural. Se identifican alternativas de tamaño similar de la familia Qwen y de modelos abiertos de 8-9B, sin datos de rendimiento verificables:

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| jungsin3/kormoweb-9b-sft-pg | 9,41B | no disponible | no disponible | gated |
| Qwen 3 (9B, base) | ~9B | no disponible en esta ficha | no disponible | abierto |
| Llama 3.1 8B | ~8B | no disponible en esta ficha | no disponible | abierto |
| Gemma 2 9B | ~9B | no disponible en esta ficha | no disponible | abierto |

No se han proporcionado datos de rendimiento que permitan comparar calidad entre estas opciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el ajuste en coreano podría introducir sesgos específicos del dominio de entrenamiento.
- Riesgo de alucinación: no evaluado; al ser un SFT sin alineamiento documentado, el riesgo es indeterminado.
- Limitaciones de contexto e idioma: contexto desconocido; el idioma principal no está declarado.
- Licencia: no disponible, lo que impide verificar el uso comercial; el acceso gated exige aceptar condiciones en Hugging Face antes de cualquier uso.
- Modelo recién publicado con cero descargas y sin model card: la reproducibilidad y la calidad no están acreditadas.
- Repositorio de 18,8 GB: consumo de almacenamiento y transferencia elevados; la cuantización no está incluida en el repositorio.
- Caveat de producción: no usar sin evaluación propia y sin aclarar la licencia con el autor.

## Enlaces

- Hugging Face: https://huggingface.co/jungsin3/kormoweb-9b-sft-pg
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.

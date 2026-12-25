# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-FLARE

## Resumen

Gemma-4-12B-it-FITQ2-3.5bpw-FLARE es un paquete de integración publicado por abliter8-ai que deriva del checkpoint cuantizado Gemma-4-12B-it-FITQ2-3.5bpw. Se presenta como un "HyperFlare integration kit": incluye el checkpoint padre, una extensión CUDA, código fuente y parches de receta, además de 331 proyecciones FITQ2 empaquetadas en formato `exl3` sobre safetensors.

El nombre indica que el checkpoint padre usa una asignación de aproximadamente 3,5 bits por peso (bpw) sobre un modelo Gemma 4 de 12 mil millones de parámetros en variante instruct (`it`). Los pesos completos ocupan 8,032 GiB en disco y el repositorio total pesa 8,7 GB. Los metadatos del Hub informan de 3.302.972.464 parámetros en los pesos.

Su relevancia es experimental antes que operativa: el autor solo documenta una comparación en B200 de tres proyecciones (primera entrada de atención, una proyección feed-forward y la cabeza de salida) frente a una reconstrucción en FP64, y advierte de que la generación completa y el throughput con HyperFlare siguen sin verificarse. No hay pipeline declarado, ni licencia, ni idiomas, ni datos de benchmarks publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer tipo Gemma 4 (formato `gemma4_unified`); detalles internos no disponibles |
| Parametros totales | 3.302.972.464 (metadatos del Hub); el nombre indica un modelo base de 12B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 a ~3,5 bpw en 331 proyecciones, formato `exl3` sobre safetensors |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`gemma4_unified`, `exl3`), más extension CUDA, codigo fuente y parches de receta |

## Arquitectura y entrenamiento

El paquete es una integración de cuantización, no un modelo entrenado desde cero. El autor indica que contiene 331 proyecciones FITQ2 y que la codificación nativa "puede cambiar la calidad": los valores de perplejidad y KL del checkpoint padre solo aplican a ese checkpoint, no a esta variante. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapa de alineación (RLHF/DPO) en la información disponible.

La particularidad técnica es el kit HyperFlare: junto con los pesos se distribuye una extensión CUDA, su código fuente y parches de receta. La validación publicada se limita a una comparación en GPU B200 de tres proyecciones concretas frente a reconstrucción FP64, cuyo detalle se remite a `side-consumer/RELEASE_README.md`. El autor declara explícitamente que la generación completa y el throughput con HyperFlare no están verificados. El repositorio incluye un fichero `SHA256SUMS` para comprobar la integridad de todos los ficheros descargados.

## Capacidades

- Generación de texto en variante instruct heredada del checkpoint padre (Gemma-4-12B-it); no se detallan capacidades concretas en este repositorio.
- Razonamiento, código y matemáticas: presumibles por el origen `it` del modelo padre, pero sin documentación ni ejemplos en este paquete.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (etiqueta de idiomas ausente).
- Capacidad diferencial: ejecución mediante la extensión CUDA de HyperFlare con pesos FITQ2 de 3,5 bpw y formato `exl3`.

## Casos de uso

- Evaluación de cuantización extrema: usar el kit para medir cómo afectan 331 proyecciones FITQ2 a la perplejidad y al KL respecto al checkpoint padre, siguiendo la metodología del propio autor (reconstrucción FP64 por proyección).
- Pruebas de integración de la extensión CUDA en un pipeline propio: compilar el código fuente y los parches de receta incluidos y validar la carga de pesos `exl3` sobre safetensors antes de adoptar HyperFlare en producción.
- Investigación sobre decodificación en hardware de gama alta: el autor documenta pruebas en B200, por lo que el escenario realista es la experimentación en aceleradores Blackwell, no el despliegue en GPU de consumo.
- Verificación de integridad de artefactos: usar `sha256sum -c SHA256SUMS` como paso previo obligatorio en cualquier flujo que descargue el paquete, dado que mezcla pesos, binarios CUDA y parches.
- Banco de pruebas de memoria: los pesos nativos ocupan 8,032 GiB y hay que sumar buffers de ejecución y caché KV; sirve para dimensionar presupuestos de VRAM en servidores de inferencia.
- Reproducción de resultados del checkpoint padre: solo si se descarga también el checkpoint `Gemma-4-12B-it-FITQ2-3.5bpw` original, ya que las métricas de perplejidad y KL publicadas pertenecen a ese checkpoint y no a esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una comparación en B200 de tres proyecciones (primera entrada de atención, una proyección feed-forward y la cabeza de salida) frente a reconstrucción FP64, sin cifras de perplejidad, MMLU, HumanEval ni throughput en el repositorio.

## Requisitos de hardware

- VRAM mínima estimada: 8,032 GiB de pesos nativos más buffers de ejecución y caché KV, según el propio autor; el tamaño del repo es de 8,7 GB.
- GPU recomendadas: B200 (única hardware con pruebas declaradas en el kit). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad; el paquete incluye una extensión CUDA sin especificar arquitecturas soportadas.
- Opciones de despliegue: distribución mediante el kit HyperFlare (extensión CUDA propia). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor afirma que el rendimiento de generación completa con HyperFlare no está verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-3.5bpw-FLARE | 3.302.972.464 (metadatos) | no disponible | sin benchmarks; solo test de proyecciones en B200 | no disponible | paquete experimental con extensión CUDA |
| abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw (padre) | no disponible | no disponible | perplejidad y KL propios (no reproducidos aquí) | no disponible | checkpoint del que deriva |
| Gemma-4-12B-it (original) | ~12B según el nombre | no disponible | no disponible en esta información | no disponible en esta información | no verificado |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría (cuantizaciones de 3-4 bits del mismo modelo base): la información disponible no incluye métricas de esta variante.

## Limitaciones y advertencias

- La codificación FITQ2 nativa "puede cambiar la calidad"; los valores de perplejidad y KL del checkpoint padre no son válidos para esta variante.
- La generación completa y el throughput con HyperFlare no están verificados por el autor; la validación publicada cubre solo tres proyecciones en B200.
- Licencia no disponible: sin licencia declarada no se puede asumir uso comercial permitido.
- Sin etiqueta de idiomas ni de pipeline: el soporte multilingüe y la tarea esperada no están confirmados en el repositorio.
- El repositorio incluye código CUDA y parches de receta: hay que revisar el contenido antes de compilarlo o ejecutarlo, y verificar los ficheros con `SHA256SUMS`.
- Riesgo de alucinación y sesgos: no cuantificados en la información disponible; al derivar de un modelo "abliterated" (según el nombre del autor) no se documenta cómo afecta la modificación al comportamiento del modelo padre.
- Descargas y likes a cero, creado y actualizado el mismo día (24 de diciembre de 2026): no hay evidencia de uso ni de validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-FLARE
- Checkpoint padre: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Prueba de proyecciones citada en la model card: `side-consumer/RELEASE_README.md` (ruta dentro del repositorio; sin URL independiente disponible)
- Fichero de verificación: `SHA256SUMS` (incluido en el repositorio)

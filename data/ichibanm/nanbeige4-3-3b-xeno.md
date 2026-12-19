# ichibanm/Nanbeige4.3-3B-XENO

## Resumen

Nanbeige4.3-3B-XENO es una redistribución del modelo base Nanbeige/Nanbeige4.3-3B (3.000 millones de parámetros, licencia Apache 2.0) publicado por el usuario ichibanm, en la que los pesos BF16 originales se han almacenado con un códec de compresión sin pérdida denominado XENO. No es una cuantización: cada tensor se reconstruye bit a bit de forma idéntica al original y su SHA-256 se verifica en la carga, de modo que el modelo resultante es funcionalmente indistinguible del base.

El interés práctico es el ahorro de almacenamiento y ancho de banda: los 8,34 GB de safetensors originales se reducen a 5,53 GB (ratio del 66,35 %), lo que facilita la distribución y el despliegue en entornos con cuotas de disco o transferencia limitadas. El contenedor emplea el formato XNT1 (cabecera JSON con metadatos por tensor más blobs concatenados) y requiere la librería `bahira/xeno` para descomprimir antes de cargar con `transformers`.

Al tratarse de una copia comprimida del base, todas las capacidades, arquitectura y limitaciones del modelo son las de Nanbeige4.3-3B; la ficha no dispone de información adicional sobre el entrenamiento del modelo original más allá de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; transformer de 3B según nomenclatura) |
| Parametros totales | ~3.000 millones (deducido del nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica: compresión sin pérdida XENO sobre BF16 (no es cuantización) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | contenedor XNT1 (`.safetensors.xnt`), dos shards; requiere conversión a safetensors para su uso con transformers |

Datos adicionales del repositorio: tamaño total 5,5 GB; shard 1 de 5,00 GB a 3,32 GB (66,38 %); shard 2 de 3,34 GB a 2,22 GB (66,32 %); total 8,34 GB a 5,53 GB (66,35 %). Pipeline: text-generation. Librería declarada: transformers. Compatible con endpoints.

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Nanbeige4.3-3B en los datos disponibles. Lo único documentado es que los pesos se almacenan en BF16 y que la transformación aplicada por XENO es una compresión sin pérdida: cada tensor conserva su nombre, dtype, forma y bytes originales, y el contenedor incluye el SHA-256 del tensor original para verificación en carga mediante `iter_xnt_tensors(..., verify=True)`.

El formato XNT1 se estructura como: cabecera mágica `XNT1`, longitud de cabecera en uint32 little-endian, cabecera JSON con una entrada por tensor (`name`, `dtype`, `shape`, `method` con valores `bf16` para comprimido o `raw` para almacenado tal cual, longitudes, offset y `sha256`) y blobs concatenados. La descompresión se realiza con la librería `bahira/xeno` (módulo `xnt.py`), que permite tanto extraer tensores a safetensors como cargarlos directamente en un modelo con `load_xnt_into_model(model, shard_dir=...)`.

## Capacidades

- Generación de texto en inglés y otros idiomas: no se especifican idiomas soportados en la información disponible.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base Nanbeige4.3-3B, sin detalle publicado en esta ficha.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compresión sin pérdida verificable: cada tensor incluye hash SHA-256 comprobable en carga, lo que permite validar integridad bit a bit tras la descompresión.

## Casos de uso

- Distribución de modelos con ancho de banda limitado: el contenedor XNT1 reduce el tamaño de 8,34 GB a 5,53 GB (66,35 %), lo que abarata la descarga y el almacenamiento en espejos, CI o entornos con cuotas. Adecuado porque la reconstrucción es bit-exacta y no introduce degradación.
- Despliegue en entornos con disco restringido: permite almacenar el modelo comprimido y descomprimir bajo demanda a safetensors antes de cargarlo con transformers, útil en contenedores o nodos con espacio limitado.
- Verificación de integridad de pesos en pipelines de MLOps: el hash SHA-256 por tensor permite auditar que los pesos desplegados coinciden con los originales, algo relevante en entornos regulados o de reproducibilidad científica.
- Archivado a largo plazo de checkpoints: al ser sin pérdida, es una alternativa válida frente a cuantizaciones agresivas cuando se necesita conservar el modelo exacto para reentrenamiento o evaluación posterior.
- Evaluación comparativa de códecs de compresión: el repositorio sirve como caso de estudio para medir ratios de compresión (66,35 % en este caso) y coste de descompresión sobre pesos BF16 reales de un modelo de 3B.
- Integración en pipelines de generación de texto: una vez descomprimido a safetensors, el modelo se carga con transformers como cualquier modelo de la familia Nanbeige4.3-3B y se usa para generación de texto, aunque las capacidades concretas dependen del modelo base y no están detalladas aquí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de ~3B en BF16, el peso ocupa aproximadamente 6 GB, pero no se confirma en los datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` tras descomprimir a safetensors; la carga directa requiere `bahira/xeno` (`iter_xnt_tensors` o `load_xnt_into_model`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: 5,53 GB comprimido en dos shards; 8,34 GB una vez descomprimido a safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-XENO (este) | ~3B | no disponible | XNT1 comprimido (5,53 GB) | Apache 2.0 | Copia sin pérdida del base, requiere `bahira/xeno` |
| Nanbeige/Nanbeige4.3-3B | ~3B | no disponible | safetensors BF16 (8,34 GB) | Apache 2.0 | Modelo base original, carga directa con transformers |
| Alternativas de ~3B (p. ej. familias Qwen, Llama, Gemma) | ~3B | no disponible | safetensors / GGUF | variable | No se dispone de datos comparativos en la información proporcionada |

La única comparación documentada con precisión es frente al propio modelo base: mismo contenido de pesos, distinto formato de almacenamiento y necesidad de una dependencia adicional para la carga.

## Limitaciones y advertencias

- No es un modelo nuevo: es una copia comprimida del base Nanbeige4.3-3B, por lo que hereda íntegramente sus sesgos, riesgos de alucinación y limitaciones, que no se detallan en la información disponible.
- Requiere la librería `bahira/xeno` para descomprimir; no se carga directamente con `transformers` sin conversión previa a safetensors.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del proceso de compresión/descompresión.
- La verificación SHA-256 por tensor es una garantía declarada por el autor; conviene ejecutarla con `verify=True` en producción para confirmar la integridad.
- No se especifican idiomas soportados, longitud de contexto ni detalles de entrenamiento; cualquier decisión de despliegue debería basarse en la documentación del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribución, pero las obligaciones concretas deben verificarse en el texto de la licencia del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ichibanm/Nanbeige4.3-3B-XENO
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Códec XENO (GitHub): https://github.com/bahira/xeno
- Apoyo al autor del códec: https://ko-fi.com/bahira

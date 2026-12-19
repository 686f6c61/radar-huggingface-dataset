# ichibanm/LFM3-1.7B-XENO

## Resumen

LFM3-1.7B-XENO es una redistribución de los pesos del modelo LiquidAI/LFM3-1.7B, empaquetados con el códec de compresión sin pérdida XENO (formato de contenedor XNT1). No se trata de una cuantización: cada tensor BF16 original se comprime y se reconstruye bit a bit de forma idéntica, con verificación mediante SHA-256 del tensor original almacenado en la cabecera del contenedor. El autor de la conversión es el usuario ichibanm, mientras que el modelo base y su tokenizador y configuración pertenecen a LiquidAI.

El interés práctico reside en la reducción de tamaño sin degradación numérica: el shard `model.safetensors.xnt` pasa de 3,46 GB a 2,30 GB, lo que supone una ratio del 66,52 % respecto al original. Es relevante para entornos con almacenamiento o ancho de banda limitados que necesiten mantener exactamente el comportamiento del modelo base, ya que no introduce error de cuantización ni cambios en los pesos.

El modelo subyacente es un modelo de generación de texto de 1,7 mil millones de parámetros con arquitectura de LiquidAI (familia LFM3), con licencia "other" heredada del modelo base. La información pública de esta ficha se limita a los metadatos de Hugging Face y a la model card del contenedor XENO; no se dispone de detalles adicionales sobre entrenamiento, benchmarks o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; familia LFM3 de LiquidAI) |
| Parametros totales | 1,7 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el contenedor almacena tensores BF16 comprimidos sin pérdida (no es cuantización) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base LiquidAI/LFM3-1.7B) |
| Formato de pesos | contenedor XNT1 (`.safetensors.xnt`) con tensores BF16 comprimidos; requiere conversión a safetensors para su carga en transformers |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base LiquidAI/LFM3-1.7B, de la familia LFM3 de LiquidAI. La model card de esta redistribución no describe la arquitectura interna (transformer, SSM o híbrida), los datos de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

La única innovación técnica documentada en esta ficha es el formato de contenedor XNT1 utilizado para almacenar los pesos: una cabecera con el literal `XNT1`, un entero de 32 bits con la longitud de la cabecera en little-endian, un JSON de cabecera y los blobs concatenados. Cada entrada JSON incluye el nombre del tensor, su dtype, su forma, el método (`bf16` para tensores comprimidos con XENO y `raw` para los almacenados tal cual), las longitudes, el offset en bytes y el SHA-256 de los bytes del tensor original. La carga con `iter_xnt_tensors(..., verify=True)` comprueba esa huella, garantizando la reconstrucción bit-exacta.

## Capacidades

- Generación de texto en el pipeline `text-generation`, heredada del modelo base.
- Razonamiento, código, matemáticas y capacidades multilingües: no disponibles en la información proporcionada; dependen del modelo base y no se documentan aquí.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Verificación de integridad de pesos en carga mediante SHA-256 por tensor (capacidad del contenedor XENO, no del modelo).
- Carga en streaming directa a un modelo mediante `load_xnt_into_model(model, shard_dir=...)`.

## Casos de uso

- Distribución de pesos en entornos con almacenamiento limitado: el contenedor reduce el shard de 3,46 GB a 2,30 GB (66,52 %), lo que facilita el despliegue en discos, imágenes de contenedor o artefactos de CI con cuotas ajustadas, sin alterar los pesos.
- Verificación de integridad en pipelines de MLOps: el SHA-256 por tensor permite auditar que los pesos desplegados coinciden bit a bit con los originales del modelo base, útil en entornos regulados o en cadenas de suministro de modelos.
- Archivado a largo plazo de pesos de referencia: al ser una compresión sin pérdida, sirve para conservar una copia reducida del modelo base recuperable de forma exacta.
- Reproducibilidad de experimentos: investigadores que necesiten garantizar que la inferencia usa exactamente los mismos tensores BF16 que el modelo base pueden usar este contenedor y verificar la huella en cada carga.
- Despliegue en edge o dispositivos con ancho de banda reducido: la menor huella en disco y en transferencia acelera la descarga y el aprovisionamiento de nodos de inferencia.
- Integración en flujos de conversión: el formato XNT1 y la API `iter_xnt_tensors` permiten convertir a safetensors y cargar con transformers como cualquier modelo de la familia, encajando en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el modelo base tiene 1,7 mil millones de parámetros en BF16, lo que implica del orden de 3,4 GB solo en pesos; el contenedor XENO ocupa 2,30 GB en disco, pero debe descomprimirse a BF16 en memoria para la inferencia.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información; por el tamaño de pesos BF16 (aproximadamente 3,4 GB) cabría en GPUs de consumo con 8 GB o más, pero no se documenta soporte ni rendimiento.
- Opciones de despliegue: requiere el repositorio `bahira/xeno` (`xnt.py`) para descomprimir el contenedor XNT1; tras convertir a `model.safetensors`, se carga con transformers como el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ichibanm/LFM3-1.7B-XENO | 1,7 mil millones (base) | no disponible | XNT1 (BF16 sin pérdida) | other | Hugging Face, 0 descargas, 0 likes |
| LiquidAI/LFM3-1.7B | 1,7 mil millones | no disponible | safetensors (BF16) | other | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye otros modelos comparables de la familia LFM3 ni de otros fabricantes.

## Limitaciones y advertencias

- La ficha no documenta sesgos, tasas de alucinación, limitaciones de contexto ni cobertura de idiomas; estos aspectos dependen del modelo base LiquidAI/LFM3-1.7B y deben consultarse en su model card.
- No es una cuantización: no reduce la precisión ni el tamaño en memoria durante la inferencia; la reducción del 66,52 % aplica solo al almacenamiento en disco del contenedor XNT1.
- Requiere una dependencia externa (`bahira/xeno`) para descomprimir; no es un formato cargable directamente por transformers sin conversión previa a safetensors.
- La licencia es "other" y se hereda del modelo base; no se detallan aquí las restricciones de uso comercial, por lo que deben revisarse en la licencia de LiquidAI/LFM3-1.7B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (19 de diciembre de 2026); no hay evidencia pública de uso en producción.
- El autor de la conversión (ichibanm) no es LiquidAI; la atribución del modelo base, tokenizador y configuración corresponde a LiquidAI y el códec XENO a bahira/xeno.

## Enlaces

- Hugging Face: https://huggingface.co/ichibanm/LFM3-1.7B-XENO
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Códec XENO: https://github.com/bahira/xeno
- Apoyo al autor del códec: https://ko-fi.com/bahira

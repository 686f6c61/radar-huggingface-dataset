# ichibanm/Qwen2.5-0.5B-Instruct-XENO

## Resumen

Qwen2.5-0.5B-Instruct-XENO es un reempaquetado del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicado por el usuario ichibanm, en el que los pesos BF16 originales se han almacenado mediante el códec de compresión sin pérdida XENO dentro de un contenedor propietario con extensión `.xnt`. No es una cuantización: la model card afirma que cada tensor BF16 se recupera bit a bit idéntico, con verificación de integridad mediante SHA-256 registrado en la cabecera del contenedor.

El modelo subyacente es un transformer decoder-only de 0,5 mil millones de parámetros con instrucciones afinadas, pensado para inferencia ligera en entornos con recursos limitados. La relevancia de esta variante concreta es logística: reduce el peso del repositorio a 0,66 GB frente a los aproximadamente 0,99 GB del safetensors BF16 original, manteniendo exactitud numérica.

El interés práctico es limitado para producción, ya que requiere un cargador externo (`xnt.py` del repositorio bahira/xeno) y un paso de reconstrucción a `.safetensors` antes de poder usar `transformers`. No aporta mejoras de capacidad, velocidad ni calidad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (aproximadamente 494 M, segun el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32 768 tokens) |
| Tipos de cuantizacion | no es cuantizacion; pesos BF16 comprimidos sin perdida con XENO |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor XNT1 (`.safetensors.xnt`), reconstruible a safetensors BF16 |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención de causalidad completa, normalización RMSNorm, activación SwiGLU y embeddings atados, afinado con instrucciones y datos de preferencia por Qwen. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se documentan en la model card de esta variante.

La única innovación técnica de este repositorio es el formato de empaquetado XNT1: una cabecera con la firma `XNT1`, longitud de cabecera en u32 little-endian, un JSON descriptivo y los blobs concatenados. Cada entrada del JSON incluye `name`, `dtype`, `shape`, `method` (`bf16` para tensores comprimidos con XENO, `raw` para los almacenados tal cual), longitudes, `offset` y el `sha256` de los bytes originales del tensor. La carga se realiza con `iter_xnt_tensors(..., verify=True)` del repositorio `bahira/xeno`, y después hay que reconstruir un `.safetensors` con `safetensors.torch.save_file` para cargar el modelo con `transformers`.

## Capacidades

- Generación de texto en modo instrucción, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y resolución de problemas sencillos, limitado por el tamaño de 0,5 B.
- Generación de código y matemáticas elementales, con calidad inferior a modelos de mayor tamaño.
- Soporte de tool calling y function calling según las capacidades del modelo base.
- Capacidades multilingües según el modelo base (no detalladas en esta model card).
- No incluye visión, audio ni modo de razonamiento extendido.
- Verificación de integridad bit a bit de los pesos mediante SHA-256 al cargar el contenedor.

## Casos de uso

- Prototipado rápido en local: útil para probar pipelines de `transformers` en equipos con poca VRAM o sin GPU, ya que el modelo cabe en unos pocos cientos de megabytes tras reconstruir el safetensors.
- Distribución con integridad verificable: el contenedor XNT1 permite empaquetar pesos con hash por tensor, adecuado para entornos donde se quiere comprobar que los pesos no se han alterado en tránsito.
- Archivado de checkpoints: la compresión sin pérdida reduce el espacio en repositorios y artefactos de CI sin degradar los pesos.
- Clasificación y etiquetado de texto corto: tareas de extracción de entidades, categorización o resumen de frases en las que un modelo de 0,5 B es suficiente.
- Generación asistida en entornos con restricciones de memoria: chatbots simples, autocompletado o asistentes de documentación donde no se requiere razonamiento complejo.
- Evaluación comparativa de códecs de compresión: útil como caso de prueba para medir ratios de compresión y tiempos de carga de XENO frente a safetensors o GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2-1,5 GB incluyendo pesos, caché KV y overhead de runtime.
- VRAM estimada tras cuantización a 8 bits: alrededor de 0,7-0,9 GB; a 4 bits: 0,4-0,6 GB (requiere convertir el safetensors reconstruido a GGUF o AWQ/GPTQ).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer sin problemas; incluso en Raspberry Pi o portátiles antiguos con cuantización a 4 bits.
- Opciones de despliegue: `transformers` tras reconstruir el safetensors; `llama.cpp`, Ollama, vLLM o TGI una vez convertido a los formatos que soportan (el contenedor XNT1 no es directamente compatible con ninguno).
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 0,5 B en BF16 sobre RTX 4090 se espera un throughput alto (cientos de tokens por segundo), pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-XENO | 0,5 B | no disponible (base: 32 768) | apache-2.0 | XNT1 (reconstruible a safetensors) | Pesos BF16 comprimidos sin pérdida, requiere cargador externo |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32 768 | apache-2.0 | safetensors | Modelo base original, carga directa con `transformers` |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 | apache-2.0 | safetensors | Mayor calidad, aproximadamente 3 veces más memoria |
| SmolLM2-360M-Instruct | 0,36 B | 8 192 | apache-2.0 | safetensors | Alternativa más pequeña de Hugging Face |

## Limitaciones y advertencias

- No es un modelo nuevo: las capacidades y sesgos son los del Qwen2.5-0.5B-Instruct original, incluidos los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación elevado por el tamaño reducido del modelo, especialmente en tareas de razonamiento o conocimiento factual.
- El contenedor XNT1 no es compatible con `transformers`, `llama.cpp`, vLLM ni TGI de forma directa; obliga a un paso de reconstrucción con código de terceros (`bahira/xeno`).
- Dependencia de un repositorio externo de un único autor para el códec y el cargador; conviene auditar el código antes de usarlo en producción.
- La verificación SHA-256 garantiza integridad, no autenticidad ni procedencia del contenido.
- Licencia Apache 2.0 heredada del modelo base; permite uso comercial con las obligaciones habituales de atribución y aviso.
- No hay información sobre idiomas soportados ni sobre el pipeline en esta model card; hay que consultar la del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ichibanm/Qwen2.5-0.5B-Instruct-XENO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Códec XENO y cargador XNT1: https://github.com/bahira/xeno
- Apoyo al autor del códec: https://ko-fi.com/bahira

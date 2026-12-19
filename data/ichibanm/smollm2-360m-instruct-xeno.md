# ichibanm/SmolLM2-360M-Instruct-XENO

## Resumen

SmolLM2-360M-Instruct-XENO es un paquete de pesos del modelo SmolLM2-360M-Instruct de HuggingFaceTB, redistribuido por el usuario ichibanm en un contenedor propio denominado XNT1 que aplica compresión sin pérdida (codec XENO) sobre los tensores BF16 originales. No se trata de un modelo nuevo ni de una cuantización: el autor afirma que cada tensor se recupera bit a bit idéntico, con verificación SHA-256 registrada en la cabecera del contenedor.

El interés de esta ficha es doble. Por un lado, describe el modelo base (SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros orientado a instrucciones y ejecución en dispositivos con recursos limitados). Por otro, documenta el formato de empaquetado XNT1, que reduce el repositorio a 0,48 GB pero exige un cargador externo (`xnt.py` del repositorio `bahira/xeno`) para reconstruir un `.safetensors` utilizable con `transformers`.

Es relevante ahora porque ilustra una línea de trabajo distinta de la cuantización: mantener exactitud numérica completa mientras se reduce el tamaño en disco y en tránsito, algo útil para distribución de artefactos y para pipelines de verificación de integridad. La contrapartida es que no es un formato estándar y depende de código de terceros no integrado en el ecosistema de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (según el nombre del modelo base; no se detalla en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No es cuantización: compresión sin pérdida XENO sobre BF16, con verificación SHA-256 por tensor |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor XNT1 (`model.safetensors.xnt`, 0,48 GB); requiere conversión a `.safetensors` para su uso con `transformers` |

## Arquitectura y entrenamiento

El artefacto no aporta información sobre la arquitectura ni el entrenamiento del modelo base; únicamente indica que se trata de los pesos de HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros afinado para instrucciones. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada y deben consultarse en la model card del modelo base.

La innovación técnica del repositorio es el contenedor XNT1: una cabecera con la firma `XNT1`, un entero de 32 bits little-endian con la longitud de la cabecera, un JSON de metadatos y los blobs concatenados. Cada entrada del JSON describe `name`, `dtype`, `shape`, `method` (`bf16` para tensores comprimidos con XENO, `raw` para almacenados tal cual), longitudes, `offset` en bytes y el `sha256` de los bytes originales del tensor. Al cargar con `verify=True`, el cargador comprueba la integridad; el autor afirma que la ida y vuelta es bit-exacta. No se documenta en la información disponible la tasa de compresión por tensor ni el algoritmo interno del codec XENO.

## Capacidades

- Generación de texto en modo instrucción, heredadas del modelo base SmolLM2-360M-Instruct.
- Razonamiento básico y respuesta a preguntas de dominio general, limitado por el tamaño de 360 millones de parámetros.
- Generación de código y matemáticas sencillas, sin datos de benchmark publicados en esta ficha.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad especial del artefacto: carga con verificación criptográfica de integridad por tensor (`verify=True`) y reconstrucción exacta a BF16.
- No se mencionan modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Distribución de pesos con verificación de integridad: el contenedor XNT1 incluye el SHA-256 de cada tensor original, lo que permite comprobar en el momento de la carga que el artefacto no ha sido alterado ni corrupto, algo útil en espejos internos y entornos con requisitos de cadena de custodia.
- Almacenamiento y transferencia de artefactos de modelos pequeños: el repositorio ocupa 0,48 GB frente al tamaño habitual de los pesos BF16 del modelo base; encaja en imágenes de contenedor, cachés de CI o transferencias entre nodos de un clúster.
- Evaluación reproducible de modelos pequeños: al garantizar que los pesos recuperados son bit-idénticos a los originales, sirve para comparar resultados de inferencia sin la variabilidad que introduce la cuantización.
- Prototipado de asistentes ligeros en local: tras reconstruir el `.safetensors` y cargarlo con `transformers`, el modelo de 360 millones de parámetros puede ejecutarse en CPU o en GPU de gama baja para tareas de chat simple y clasificación de texto.
- Docencia y experimentación con formatos de serialización: el formato XNT1, con cabecera JSON y offsets explícitos, es un caso práctico para explicar cómo se empaquetan tensores y cómo se verifica su integridad.
- Integración en pipelines de conversión: el script de carga (`iter_xnt_tensors`) permite reconstruir el `.safetensors` y continuar con flujos estándar de `safetensors.torch.save_file`, de modo que el resto del pipeline no necesita cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta el tamaño del contenedor (0,48 GB) y la propiedad de compresión sin pérdida verificada mediante SHA-256; no hay cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del modelo base, 360 millones de parámetros en BF16 equivalen a unos 0,72 GB de pesos, a lo que hay que sumar la caché KV y el overhead del runtime; el dato no está confirmado en la documentación del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos, el modelo base es candidato a ejecutarse en GPUs de consumo, pero el repositorio no lo documenta.
- Opciones de despliegue: el artefacto no se carga directamente con `transformers`, `vLLM`, `llama.cpp` ni `Ollama`. Requiere el cargador `xnt.py` de `github.com/bahira/xeno` para extraer los tensores y reconstruir un `.safetensors`; a partir de ahí se puede usar el ecosistema estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-XENO | 360 M (base) | No disponible | XNT1 (requiere conversión) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360 M | No disponible en esta ficha | safetensors estándar | Apache 2.0 | Hugging Face (modelo base oficial) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el modelo base oficial: mismos pesos y misma licencia, pero el artefacto XENO añade una capa de compresión sin pérdida y verificación de integridad a cambio de depender de un cargador externo y de un paso de conversión. No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- No es un formato estándar: no se puede cargar con `transformers` ni con herramientas habituales sin ejecutar antes el cargador de `bahira/xeno`, un repositorio de terceros cuyo mantenimiento y seguridad no están garantizados por Hugging Face.
- Dependencia de código externo: la carga implica ejecutar código Python de un repositorio ajeno; conviene revisarlo y fijar una versión concreta antes de usarlo en producción.
- Riesgo de alucinación: inherente a un modelo de 360 millones de parámetros; no hay evaluaciones publicadas en esta ficha que cuantifiquen la tasa de error.
- Sesgos conocidos: no disponibles en la información proporcionada; deben consultarse en la model card del modelo base.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del codec XENO y del cargador (`bahira/xeno`) no se detalla en la información disponible y debe verificarse por separado.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de uso en producción ni de validación independiente de la afirmación de compresión bit-exacta.
- El autor pide apoyo vía ko-fi para el codec; no afecta a la licencia, pero indica que el proyecto es de un único mantenedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ichibanm/SmolLM2-360M-Instruct-XENO
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Codec y cargador XENO: https://github.com/bahira/xeno
- Apoyo al autor del codec: https://ko-fi.com/bahira

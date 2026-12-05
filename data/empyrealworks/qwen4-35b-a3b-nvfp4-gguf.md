# empyrealworks/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una conversión a formato GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario empyrealworks. Se trata de un trunk de GPU de un solo archivo (20,00 GiB) pensado específicamente para GPUs NVIDIA Blackwell, ya que conserva los expertos MoE en formato NVFP4 (generado originalmente con NVIDIA ModelOpt) mientras mantiene las proyecciones densas en Q8_0 y las Hyper-Connections de 4 flujos en BF16. El modelo base es un transformer de mezcla de expertos (MoE) con 35.037.668.480 parámetros totales y aproximadamente 3B activos por token, según indica el sufijo A3B.

La relevancia de esta publicación es doble. Por un lado, demuestra un flujo de conversión híbrido que preserva la cuantización de precisión ultra-baja NVFP4 dentro de un contenedor GGUF, algo poco habitual y orientado a explotar los tensor cores FP4 de las arquitecturas Blackwell. Por otro, emplea una estrategia de sharding poco convencional: el embedding por capa (PLE) de 21,76 GB se externaliza para no duplicarlo, de modo que este archivo debe emparejarse con un shard externo de Unsloth y con el proyector multimodal `mmproj-BF16.gguf` para funcionar como modelo image-text-to-text completo.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que sitúa al modelo en la categoría de modelos multimodales conversacionales con capacidad de visión. No obstante, la información pública disponible sobre esta conversión concreta es muy limitada: cero descargas, cero likes y una model card extremadamente escueta centrada en detalles de empaquetado más que en capacidades o evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con Hyper-Connections de 4 flujos; 40 capas en el trunk |
| Parametros totales | 35.037.668.480 (aproximadamente 35B) |
| Parametros activos | Aproximadamente 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en expertos MoE enrutados, Q8_0 en proyecciones densas, BF16 en Hyper-Connections y en el proyector mmproj |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 20,00 GiB / 21.478.438.336 bytes; sha256 9eeb0302a69f9c9dce083dd1655e1c1a9dcc4863b3873209aad12ee26dbfa2d0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo mucho mayor. La conversión aquí publicada conserva la estructura de 40 capas del trunk y aplica Hyper-Connections de 4 flujos en BF16, un mecanismo de conexión residual multi-flujo que el autor documenta explícitamente. Los expertos enrutados del MoE se mantienen en NVFP4, formato de coma flotante de 4 bits con escala de bloque desarrollado por NVIDIA (ModelOpt), mientras que las proyecciones densas se almacenan en Q8_0. Esta combinación híbrida busca maximizar el ahorro de memoria en las partes dominantes del modelo (los expertos) sin degradar en exceso las capas densas.

El punto técnico más singular es el tratamiento del embedding por capa (PLE): en lugar de duplicar el shard de 21,76 GB dentro de este archivo, el autor lo externaliza y exige emparejarlo con el shard `Q8_0/Qwen4-35B-A3B-Q8_0-00002-of-00002.gguf` de Unsloth, que se transmite vía `O_DIRECT` desde NVMe con huella de VRAM nula. El resultado es un trunk de 20 GiB que, junto con el PLE externo y el proyector `mmproj-BF16.gguf`, reconstruye el modelo multimodal completo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational` y el pipeline declarado.
- Procesamiento de imagen y texto combinados (image-text-to-text), con el proyector multimodal `mmproj-BF16.gguf` como componente de visión.
- Mezcla de expertos con aproximadamente 3B parámetros activos por token, lo que permite un throughput alto en relación con el tamaño total.
- Ejecución con cuantización NVFP4 en GPUs Blackwell, aprovechando los tensor cores FP4 de dicha arquitectura.
- No se dispone de información sobre soporte de tool calling, function calling, razonamiento multi-paso, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Despliegue multimodal en GPUs Blackwell: el formato NVFP4 permite servir un modelo de 35B totales con un trunk de 20 GiB, lo que lo hace adecuado para entornos con una sola GPU Blackwell de gama alta donde un 35B en BF16 no cabría.
- Asistentes con entrada de imagen: al declarar pipeline image-text-to-text y requerir el proyector `mmproj-BF16.gguf`, el modelo puede emplearse en tareas de descripción de imágenes, respuesta a preguntas visuales o extracción de información de capturas y documentos escaneados.
- Investigación sobre cuantización híbrida: sirve como caso de estudio reproducible de conversión NVFP4 a GGUF con expertos en 4 bits y proyecciones densas en 8 bits, útil para quienes evalúan la degradación de calidad de estos esquemas.
- Prototipado de chatbots con requisitos de memoria ajustados: la combinación de MoE con 3B activos y trunk de 20 GiB reduce la VRAM frente a alternativas densas de tamaño similar, lo que facilita iterar en una única máquina.
- Evaluación comparativa de sharding PLE: el esquema de emparejar el trunk con un shard externo transmitido por `O_DIRECT` desde NVMe permite estudiar el compromiso entre VRAM y latencia de carga en pipelines de inferencia.
- Pruebas de integración con llama.cpp y ecosistema GGUF: al ser un archivo GGUF, encaja en flujos de trabajo existentes para validar el soporte de NVFP4 y de arquitecturas MoE multimodales en dichos runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el trunk ocupa 20,00 GiB en disco; con el PLE externo transmitido desde NVMe sin ocupar VRAM, la huella en memoria gráfica se concentra en el trunk y en el proyector `mmproj-BF16.gguf`, aunque no se especifica el total exacto en la información disponible.
- GPU recomendadas: exclusivamente GPUs NVIDIA Blackwell, dado que los expertos están en NVFP4 y el autor etiqueta el modelo con `blackwell`; no se garantiza compatibilidad con arquitecturas anteriores.
- Cabe en GPU de consumo: no disponible; no se confirma soporte en RTX 4090 ni en otras GPU consumer, y el formato NVFP4 apunta a generaciones Blackwell.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; se requiere pasar el archivo PLE mediante `--ple <file>` o el shard hermano `Qwen4-35B-A3B-NVFP4.ple.gguf`, junto con `mmproj-BF16.gguf`.
- Almacenamiento: se necesita NVMe para el shard PLE de 21,76 GB transmitido con `O_DIRECT`, además de los 20,00 GiB del trunk.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-GGUF (esta ficha) | 35B | ~3B | No disponible | NVFP4 + Q8_0 + BF16 | Apache 2.0 | GGUF en Hugging Face, requiere shard PLE externo |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | No disponible | BF16 original | Apache 2.0 | Pesos originales en Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B | ~3B | No disponible | NVFP4 (ModelOpt) | Apache 2.0 | Pesos NVFP4 en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | No disponible | Q8_0 (shards) | Apache 2.0 | GGUF en Hugging Face, usado como fuente del PLE |

## Limitaciones y advertencias

- El archivo no es autónomo: sin el shard PLE externo de Unsloth y el proyector `mmproj-BF16.gguf`, el modelo no funciona correctamente.
- Compatibilidad restringida a GPUs NVIDIA Blackwell por el uso de NVFP4; en otras arquitecturas el modelo no podrá ejecutarse o lo hará con degradación no documentada.
- La model card no documenta sesgos, tasas de alucinación, cobertura idiomática ni límites de contexto, por lo que no pueden evaluarse esos riesgos con la información disponible.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de la calidad tras la cuantización NVFP4 + Q8_0 frente al modelo base en BF16.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni reportes de funcionamiento en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los pesos NVFP4 de RadixArk, así como las de los shards de Unsloth empleados como dependencia.
- El esquema de streaming `O_DIRECT` desde NVMe introduce dependencia de hardware de almacenamiento y puede afectar a la latencia de arranque y a la estabilidad en entornos virtualizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empyrealworks/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Shards GGUF Q8_0 de Unsloth (fuente del PLE): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

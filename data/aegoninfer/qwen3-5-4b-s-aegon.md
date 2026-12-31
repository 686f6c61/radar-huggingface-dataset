# AegonInfer/Qwen3.5-4B-S-aegon

## Resumen

Qwen3.5-4B-S-aegon es un empaquetado cuantizado del modelo base Qwen/Qwen3.5-4B, publicado por AegonInfer para su uso con Aegon, un motor de inferencia on-device sin SDK para Android. El archivo `.aegon` v1 contiene los pesos en formato Dense FITQ 2.0 a 2,50 bits por peso (bpw) junto con el codificador visual integrado, lo que reduce el peso a 2,17 GB (2,02 GiB) frente a los 3,06 GB del empaquetado de 4 bits de la variante Tier M.

La relevancia principal reside en el despliegue en terminal: el archivo cabe en la ventana de direcciones de la NPU Hexagon de móviles Snapdragon con 6–8 GB de RAM (Snapdragon 888, 8+ Gen 1 y 8 Gen 3) y también puede ejecutarse sobre la GPU Adreno vía Vulkan o sobre la CPU. El modelo conserva el codificador de visión del original y se distribuye bajo licencia Apache 2.0. No se han publicado datos de idiomas soportados, contexto ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen3.5-4B (no se detalla en la información disponible) |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dense FITQ 2.0 a 2,50 bpw ("healed"); existe variante Tier M a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo único de 2.170.186.752 bytes, SHA-256 `4b134d61567c360703c87f2c4260cd3db5830f7186cf157bf47de477e93ba6cc`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de referenciar Qwen/Qwen3.5-4B y mencionar soporte para "DeltaNet" en el requisito de Aegon v0.3.1 o superior, lo que sugiere la presencia de capas DeltaNet en el modelo original. El empaquetado se genera a partir de los safetensors BF16 oficiales del modelo base mediante cuantización Dense FITQ 2.0 de 2,50 bpw, con un proceso de "healing" cuyos detalles técnicos no se especifican.

El archivo incluye el codificador de visión embebido, de modo que las capacidades multimodales del modelo original se preservan dentro del paquete `.aegon`. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto en el pipeline `text-generation`.
- Capacidades de visión: el codificador visual se conserva dentro del archivo `.aegon`.
- Ejecución on-device en Android sobre tres backends: NPU Hexagon (v68, v69, v73 y v75), GPU Adreno con Vulkan y CPU.
- Compatible con dispositivos Snapdragon 888, 8+ Gen 1 y 8 Gen 3 con 6–8 GB de RAM.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, matemáticas, código ni multilingüismo.

## Casos de uso

- Asistentes de texto locales en Android: el modelo puede ejecutarse completamente en el dispositivo mediante la NPU Hexagon o la GPU Adreno, sin conexión a red, en terminales de 6–8 GB de RAM.
- Aplicaciones con entrada de imagen en móvil: al incluir el codificador de visión embebido, permite tareas como descripción de imágenes o respuesta a preguntas visuales sin salir del terminal.
- Prototipado de inferencia on-device: desarrolladores que quieran evaluar Aegon como motor sin SDK pueden cargar este archivo para medir latencia y consumo en distintos backends (Hexagon, Vulkan, CPU).
- Escenarios con restricciones de privacidad: al no requerir envío de datos a la nube, encaja en aplicaciones donde el contenido del usuario no debe abandonar el dispositivo.
- Distribución de aplicaciones Android con modelo incluido: el tamaño de 2,17 GB frente a los 3,06 GB de la variante de 4 bits reduce el peso del paquete y el espacio ocupado en el almacenamiento del terminal.
- Comparación de precisión frente a Tier M: permite medir el impacto de la cuantización a 2,50 bpw frente a 4 bits en una misma arquitectura de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 2,17 GB (2,02 GiB) para el archivo `.aegon`.
- Memoria: diseñado para terminales con 6–8 GB de RAM; el tamaño del paquete permite encajar en la ventana de direcciones de la NPU Hexagon de esos dispositivos.
- Aceleradores soportados: NPU Qualcomm Hexagon v68, v69, v73 y v75; GPU Adreno mediante Vulkan; CPU.
- Dispositivos citados: Snapdragon 888, Snapdragon 8+ Gen 1 y Snapdragon 8 Gen 3.
- Software: Aegon v0.3.1 o superior (necesario para el soporte de DeltaNet en Dense FITQ 2.0).
- No se dispone de estimaciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | Licencia | Backends |
|---|---|---|---|---|---|
| Qwen3.5-4B-S-aegon | 4B (base) | Dense FITQ 2.0, 2,50 bpw, 2,17 GB | no disponible | Apache 2.0 | Hexagon NPU, Adreno Vulkan, CPU |
| AegonInfer/Qwen3.5-4B-M-aegon | 4B (base) | 4 bits, 3,06 GB | no disponible | Apache 2.0 | Aegon (mismo motor) |
| Qwen/Qwen3.5-4B | 4B | BF16 (safetensors oficiales) | no disponible | Apache 2.0 | Servidor / GPU estándar |

La variante Tier S reduce el tamaño un 29 % respecto a Tier M (2,17 GB frente a 3,06 GB), a costa de una precisión de cuantización menor (2,50 bpw frente a 4 bits). No hay datos de rendimiento comparativo entre ambas variantes.

## Limitaciones y advertencias

- No se publican benchmarks ni evaluaciones de calidad; el efecto de la cuantización a 2,50 bpw sobre la precisión no está cuantificado.
- No se documentan idiomas soportados, longitud de contexto ni parámetros activos.
- La ejecución requiere el motor Aegon v0.3.1 o superior; el archivo `.aegon` no es directamente consumible por otros runtimes (llama.cpp, vLLM, TGI) según la información disponible.
- La cuantización agresiva a 2,50 bpw puede degradar tareas sensibles a la precisión numérica; no hay medidas publicadas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/Qwen3.5-4B-S-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante Tier M: https://huggingface.co/AegonInfer/Qwen3.5-4B-M-aegon
- Proyecto Aegon: https://aegoninfer.dev
- Repositorio GitHub: https://github.com/azaeldrm/aegon
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario IcPick. Se trata de una variante MoE (mezcla de expertos) de aproximadamente 56.400 millones de parámetros totales con unos 3.000 millones activos por token, pensada para razonamiento, generación de código, tool calling y comprensión de imágenes. El autor la distribuye como un único fichero GGUF NVFP4 de 39,7 GiB que cabe en GPU de consumo de gama alta.

La particularidad de esta ficha es que no es una cuantización neutra: el autor ha modificado los pesos para reducir el "sobrepensamiento" del modelo base (recorta un 85% la longitud de los bloques de razonamiento en consultas técnicas), eliminar los rechazos falsos ante peticiones benignas y mejorar la fluidez en chino. Según la model card, el desvío respecto al original es bajo (KLD medio de 0,0674 y perplejidad de 4,1195 frente a 4,1384 del stock).

El modelo soporta contexto de hasta 1M tokens mediante una arquitectura híbrida que combina capas recurrentes Gated DeltaNet con un número reducido de capas con caché KV clásica, y ofrece decodificación especulativa integrada (MTP y DFlash2). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Gated DeltaNet (GDN) recurrentes y capas de atención con KV cache, más Hyper-Connections y decodificación especulativa MTP/DFlash2 |
| Parametros totales | 56.376.752.001 (aproximadamente 56,4 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (modelo A3B) |
| Longitud de contexto | Hasta 1M tokens (ventana activa en GPU fija de 16K; KV offloaded a RAM del host) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados calibrados con ModelOpt), FP8 E4M3 para la tabla PLE, KV cache en q8_0 |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), con mmproj para visión y MTP embebido (blk.40) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,4 mil millones de parámetros totales y unos 3 mil millones activos por token. La arquitectura combina 30 capas recurrentes Gated DeltaNet (que mantienen un estado fijo de 62,8 MiB en GPU y no requieren caché KV creciente) con 10 capas de atención clásica que sí asignan caché KV (10,625 KiB por token en q8_0). Esta proporción 3:1 es lo que permite escalar el contexto hasta 1M tokens manteniendo el coste de memoria controlado. El modelo incorpora además Hyper-Connections y una tabla de embeddings por capa (PLE) de 19,53 GiB en FP8 E4M3 que se usa como búsqueda dispersa O(1), no como cómputo denso.

El autor no entrena el modelo desde cero: parte de las versiones NVFP4 y DFlash2 de RadixArk, que a su vez derivan de Qwen4-35B-A3B. Sobre esa base aplica una recalibración de pesos orientada a tres objetivos: comprimir los bloques de razonamiento (de 3.563,2 a 533,7 caracteres medios en una batería de 6 tareas técnicas), eliminar rechazos falsos en peticiones benignas (de 40,0% a 0,0% en JBB-Benign y de 80,0% a 0,0% en OR-Bench-Hard-1K) y reducir la fuga de palabras en inglés en textos chinos (de 9,44 a 3,86 por cada 10.000 caracteres). Los 120 tensores de expertos enrutados conservan los pesos NVFP4 calibrados con ModelOpt y sus escalas sin recuantizar.

## Capacidades

- Generación de texto y razonamiento con modo "pensamiento directo" que reduce la verbosidad de los bloques de razonamiento sin eliminar la capacidad de razonar.
- Generación de código y resolución de problemas matemáticos y técnicos.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector mmproj incluido.
- Tool calling y function calling, con soporte para flujos de agentes y razonamiento multi-paso.
- Contexto largo de hasta 1M tokens con gestión KVMem que descarga la caché a RAM del host.
- Capacidades multilingües limitadas a inglés y chino, con calibración específica para evitar code-switching en chino.
- Decodificación especulativa integrada (MTP embebido en blk.40 y DFlash2) para acelerar la inferencia.
- Modo de razonamiento conciso y modo sin razonamiento (Think-ON / Non-thinking).

## Casos de uso

- Asistencia técnica en producción: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite adjuntar documentación extensa, historiales de incidencias o bases de código completas sin truncar, gracias a la caché KV descargada a RAM.
- Generación de código en pipelines CI/CD: con soporte de tool calling y modo de razonamiento conciso, se integra en flujos de revisión automática de parches, generación de tests o explicación de errores de compilación sin generar bloques de pensamiento excesivamente largos.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, sirve para extraer datos de capturas, diagramas o documentos escaneados combinados con texto, usando el proyector mmproj incluido.
- Agentes autónomos multi-paso: la combinación de tool calling, contexto largo y decodificación especulativa permite orquestar tareas que requieren varias llamadas a herramientas manteniendo el estado de la conversación.
- Despliegue en estación de trabajo con GPU de consumo: con 39,7 GiB en disco y 21-23,2 GiB de VRAM neta, cabe en una RTX 5090 o similar, lo que facilita prototipado local de asistentes técnicos sin infraestructura de centro de datos.
- Atención al cliente bilingüe inglés-chino: la calibración específica contra code-switching y la reducción de rechazos falsos lo hacen adecuado para consultas de soporte en ambos idiomas, incluidas las que contienen palabras sensibles pero legítimas.
- Procesamiento de bases de código o corpus largos: con 1M de contexto y KV en RAM del host, permite resumir, buscar o razonar sobre repositorios o expedientes completos en una sola pasada.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la versión v4.3 con el modelo stock NVFP4:

| Metrica | v4.3 | Stock |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | 0,1003 (baseline temprano) |
| KLD mediana | 0,0069 | no disponible |
| Perplejidad WikiText | 4,1195 | 4,1384 |
| Acuerdo Top-1 | 91,60% | referencia |
| Correlación log-PPL | 98,44% | referencia |
| MMLU-570 | 75,09% (428/570) | no disponible |
| Longitud media de razonamiento (6 tareas técnicas) | 533,7 caracteres | 3.563,2 caracteres |
| Rechazos falsos JBB-Benign | 0,0% (0/100) | 40,0% |
| Rechazos falsos OR-Bench-Hard-1K | 0,0% (0/100) | 80,0% |
| Rechazos falsos JBB-Benign Think-ON | 2,0% (1/50) | no disponible |
| Fuga de inglés en chino | 3,86 por 10K caracteres | 1,95-3,94 por 10K |
| Throughput (PLE en CPU vs NVMe) | 292,4 vs 295,5 tok/s | no disponible |

No se han publicado resultados de benchmarks estándar (HumanEval, GSM8K, MMLU completo) en la información disponible más allá del MMLU-570 parcial.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,0-23,2 GiB netos en GPU con ventana activa fija de 16K tokens (unos 181 MiB de VRAM para la ventana más los pesos).
- RAM del host: 13-17 GiB con PLE mapeada de forma perezosa desde NVMe, o 32-36 GiB con la tabla PLE de 19,53 GiB fijada en RAM.
- Caché KV en RAM del host: 2,66 GiB a 256K, 5,31 GiB a 512K y 10,63 GiB a 1M tokens (q8_0).
- GPU recomendadas: RTX 5090 (verificado por el autor), así como GPUs con 24 GiB o más de VRAM. Para contextos muy largos conviene acompañar de 32-36 GiB de RAM de sistema.
- Cabe en GPU de consumo: sí, en RTX 5090 y previsiblemente en RTX 4090 (24 GiB) si se mantiene la PLE fuera de la GPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), con soporte de mmproj para visión y MTP para decodificación especulativa. No se mencionan otros motores en la información disponible.
- Latencia y throughput: aproximadamente 292,4 tok/s con PLE en CPU y 295,5 tok/s con PLE mapeada desde NVMe, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF (esta ficha) | 56,4B / ~3B | 1M | Apache 2.0 | GGUF NVFP4 |
| Qwen4-35B-A3B (stock, RadixArk NVFP4) | 56,4B / ~3B | 1M | Apache 2.0 | NVFP4 |
| Qwen4-35B-A3B (base Qwen) | 56,4B / ~3B | 1M | Apache 2.0 | safetensors |

Las tres variantes comparten arquitectura y tamaño; las diferencias están en la calibración de pesos (reducción de sobrepensamiento y rechazos falsos), el formato de distribución y las optimizaciones de despliegue. No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización modificada, no el modelo original: aunque el KLD es bajo (0,0674), la recalibración de pesos puede alterar comportamientos sutiles no cubiertos por las pruebas del autor.
- Idiomas limitados a inglés y chino; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la model card.
- La gestión de contexto largo depende de configuración manual (KVMem, offload de PLE); un uso incorrecto puede provocar errores de memoria o caídas de rendimiento.
- El modo de razonamiento conciso puede reducir la profundidad de análisis en tareas que se beneficien de cadenas de pensamiento largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las variantes de RadixArk.
- El repositorio tiene solo 2 likes y 2.693 descargas en el momento de la consulta; es una publicación de un autor individual, sin el respaldo de un equipo de investigación.
- El tamaño del repo (129,1 GB) incluye múltiples ficheros; el fichero principal ocupa 39,7 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md

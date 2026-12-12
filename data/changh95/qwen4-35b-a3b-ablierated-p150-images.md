# changh95/Qwen4-35B-A3B-ablierated-p150-images

## Resumen

Qwen4-35B-A3B-abliterated device weight images for one Tenstorrent p150 es un repositorio de pesos preconvertidos para hardware Tenstorrent Blackhole p150. No es un modelo entrenado desde cero, sino una conversión de terceros del checkpoint abliterated `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez deriva de `Qwen/Qwen4-35B-A3B` de Alibaba Cloud. El autor, changh95, publica las matrices del checkpoint en los formatos de coma flotante por bloques (BFP8, BFP4, BF16) propios del chip Blackhole, dispuestas como los bytes exactos que contienen los ocho canales DRAM del p150.

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35 000 millones de parámetros totales y 3 000 millones activos, con un contexto nativo de 1 millón de tokens. La variante abliterated elimina el subespacio de rechazo del modelo original, de modo que responde a solicitudes que el modelo base rechazaría. Este repositorio concreto resuelve el problema de despliegue: evita la conversión en host (unos 65 minutos por perfil a 2 hilos) al distribuir imágenes de pesos listas para cargar en el dispositivo.

La relevancia es doble: por un lado, demuestra el flujo de cuantización GPTQ adaptado a bloques de exponente compartido sobre hardware Tenstorrent; por otro, documenta con detalle métricas de paridad de calibración entre el modelo base y su derivado abliterated. El tamaño del repositorio es de 47,7 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, Gated DeltaNet y hyper-connections (según nombres de proyecciones en la model card) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 1M tokens (perfiles nativos de servicio) |
| Tipos de cuantizacion | BFP8, BFP4 (con rounding calibration-aware), BF16; KV cache en BFP4 Hadamard 4-bit o BFP8 según perfil |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Imágenes binarias de dispositivo (`ch0.bin`..`ch7.bin`), `manifest.json`, `SHA256SUMS`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina proyecciones de atención, capas Gated DeltaNet, un experto compartido y mezcladores de hyper-connection, además de 256 expertos enrutados por capa (40 capas con operaciones de expertos enrutados, 40 `gate_up` y 40 `down`). El checkpoint incluye una cabeza MTP (multi-token prediction) con huella propia en la variante abliterated (`58f1c00a6325fda2`), distinta de la del modelo base (`72fe1c9c40edf111`). No se detallan en la información disponible los datos de entrenamiento del modelo original ni si hubo RLHF o DPO.

La innovación técnica de este repositorio está en la conversión: se aplica GPTQ adaptado a bloques de exponente compartido, donde el exponente de cada bloque se mantiene y las mantisas se redondean columna a columna con realimentación de error mediante el factor de Cholesky de la covarianza inversa de entrada (damping 0,01, sin shrinkage, al menos 16 filas de calibración, FP64 determinista). El conjunto de calibración consta de 27 792 tokens: 24 secuencias de chat (17 552 tokens) y 10 pasajes de texto plano (10 240 tokens). En el perfil `default`, 8 218 de las 20 480 matrices de expertos se almacenan en BFP8 por tener el mayor error de redondeo ponderado por uso, lo que añade 5,40 GB de DRAM y cubre el 74,3 % de la energía de error ponderada.

## Capacidades

- Generación de texto y razonamiento propios del modelo Qwen4-35B-A3B subyacente (no se detallan capacidades específicas en la información disponible).
- Modo de pensamiento con etiquetas think, inferido de la naturaleza del modelo base; no confirmado en la model card.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint.
- Conversión abliterated: elimina el subespacio de rechazo, por lo que responde a solicitudes que el modelo base declinaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en Tenstorrent Blackhole p150: el paquete `changh95/Qwen4-35B-A3B-ablierated-p150` descarga el conjunto de imágenes del perfil elegido, lo verifica contra `SHA256SUMS` y lo carga directamente, evitando la conversión en host de aproximadamente 65 minutos por perfil.
- Servicio de inferencia con contexto de 1M tokens: los perfiles `default` y `fast` están diseñados para contexto nativo de un millón de tokens, adecuados para procesar documentos extensos o historiales de conversación largos en una sola pasada.
- Investigación sobre abliteration: permite estudiar el efecto de la eliminación del subespacio de rechazo comparando las métricas de error de redondeo entre el modelo base y el derivado, con paridad documentada en `rounding_errors.json`.
- Evaluación de cuantización BFP4/BFP8 en hardware: el repositorio incluye mapas de precisión por componente y errores de redondeo por capa, útil para analizar el impacto de la cuantización en la calidad de salida.
- Prototipado de aplicaciones sin filtros de rechazo: la variante abliterated sirve para experimentar con generación de contenido que el modelo original rechazaría, siempre bajo la responsabilidad del usuario.
- Benchmarking de throughput en Blackhole: los perfiles `default` (24,85 GiB) y `fast` (19,56 GiB) permiten comparar el compromiso entre fidelidad y velocidad en el mismo hardware.
- Integración en pipelines de investigación con licencia permisiva: la licencia Apache 2.0 facilita su uso en entornos académicos y comerciales, aunque el despliegue requiere hardware Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye métricas de paridad de calibración entre el modelo base y el abliterated para el error relativo de salida de expertos en BFP4:

| Grupo de operaciones | Base plain mean | Abliterated plain mean | Base GPTQ mean | Abliterated GPTQ mean | Delta GPTQ mean | Reducción GPTQ (base / abliterated) |
|---|---:|---:|---:|---:|---:|---:|
| `gate_up` (40 capas) | 0,09864 | 0,09864 | 0,06899 | 0,06899 | +0,00000 | 30,06 % / 30,06 % |
| `down` (40 capas) | 0,11868 | 0,11889 | 0,08346 | 0,08351 | +0,00005 | 29,67 % / 29,76 % |
| **Las 80 operaciones** | **0,10866** | **0,10876** | **0,07622** | **0,07625** | **+0,00002** | **29,85 % / 29,90 %** |

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent Blackhole p150 con ocho canales DRAM; los pesos están dispuestos como los bytes exactos de cada canal.
- VRAM/DRAM: el perfil `default` ocupa 24,85 GiB y el perfil `fast` 19,56 GiB; el total de ambos conjuntos es de 44,41 GiB.
- GPU convencionales (A100, H100, RTX 4090): no aplicable; el formato de pesos es específico del chip Blackhole y no se puede cargar en CUDA.
- Opciones de despliegue: exclusivamente el servidor del paquete `changh95/Qwen4-35B-A3B-ablierated-p150` (`tt-lab-qwen4`, commit de motor `deef4b23a76e`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 47,7 GB; se recomienda descargar un solo conjunto con `hf download ... --include "device-images/<layout key>/*"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated p150 (este) | 35B totales / 3B activos | 1M | Imágenes de dispositivo BFP4/BFP8/BF16 | Apache 2.0 | Tenstorrent Blackhole p150 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | Safetensors (presumible) | Apache 2.0 | GPU convencionales |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | 1M | Safetensors (presumible) | Apache 2.0 | GPU convencionales |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el subespacio de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado sin las salvaguardas del modelo original.
- Es una conversión de terceros no afiliada ni respaldada por OrcaRouter, el equipo de Qwen ni Alibaba Cloud; la responsabilidad sobre el comportamiento recae en el usuario.
- El formato de pesos es específico del chip Tenstorrent Blackhole p150: no es portable a GPU NVIDIA, AMD ni a otros aceleradores.
- El repositorio no incluye las matrices de covarianza brutas (unos 11 GB) usadas en la calibración, lo que limita la reproducibilidad completa del proceso.
- La cuantización BFP4 introduce un error relativo medio de salida de aproximadamente 0,076 en las operaciones de expertos, superior al de precisión completa; puede degradar tareas sensibles a la precisión numérica.
- El perfil `fast` usa BFP4 en la cabeza de salida (LM head), lo que puede afectar a la calidad de la distribución de probabilidad final.
- No se especifican los idiomas soportados ni los sesgos conocidos del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y del derivado abliterated.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento en hardware real.

## Enlaces

- Repositorio de imágenes de dispositivo: https://huggingface.co/changh95/Qwen4-35B-A3B-ablierated-p150-images
- Paquete de servidor asociado: https://huggingface.co/changh95/Qwen4-35B-A3B-ablierated-p150
- Modelo abliterated de origen: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Resultados de búsqueda web: sin enlaces relevantes al modelo (solo Wikipedia y Wikimedia Commons, no relacionados).

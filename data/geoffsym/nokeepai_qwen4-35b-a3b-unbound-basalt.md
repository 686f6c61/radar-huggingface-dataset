# geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt

## Resumen

Este repositorio contiene un empaquetado cuantizado en 8 bits (MXFP8) del modelo nokeepai/Qwen4-35B-A3B-Unbound, un fine-tune del Qwen/Qwen4-35B-A3B de Alibaba. El pack lo publica el usuario geoffsym y está construido con Basalt, un motor de inferencia orientado a GPUs NVIDIA Blackwell. No se trata de un modelo entrenado desde cero, sino de una distribución optimizada para despliegue del modelo base en formato propietario `.basalt`.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica el nombre. Incorpora torre de visión (pipeline image-text-to-text), capa MTP (multi-token prediction) para decodificación especulativa y un drafter DFlash 2. El pack está diseñado para servir contextos de hasta 1.048.576 tokens en una única GPU Blackwell.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantización concreta (expertos MXFP8, proyecciones Q8_0, cabezal int8) y, por otro, sirve como ejemplo de despliegue de un MoE multimodal de gran contexto en hardware de consumo, con métricas de rendimiento publicadas sobre una RTX 5060 Ti de 16 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capa MTP y drafter DFlash 2; empaquetado para el motor Basalt |
| Parametros totales | 35.000 millones (según denominación del modelo base) |
| Parametros activos | 3.000 millones (MoE, según denominación del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuración de ejemplo con `--max-context 1048576`) |
| Tipos de cuantizacion | MXFP8 en expertos enrutados; Q8_0 en atención, GDN, expertos compartidos y tabla n-gram; int8 en hiper-conexiones y cabezal de salida; BF16 en torre de visión; KV cache fp16 o int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); tamaño 57,62 GiB (61.871.688.885 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del autor. La model card del pack no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO; esa información correspondería a la model card del modelo base nokeepai/Qwen4-35B-A3B-Unbound, que no se incluye en la información disponible. Sí se confirma que el pack incorpora los pesos MTP actualizados publicados el 2026-12-07 en Qwen/Qwen4-35B-A3B, verificados byte a byte contra jesdga/Qwen4-35B-A3B-Basalt.

La innovación técnica principal de este repositorio es la receta de cuantización. Los expertos enrutados se redondean una sola vez desde BF16 a MXFP8 (tipo 46) en las 40 capas, sin calibración. Las proyecciones de atención, GDN y expertos compartidos usan bloques Q8_0. Las hiper-conexiones emplean códigos int8 con una escala fp16 por cada 32 valores. El cabezal de salida usa filas int8 y la tabla n-gram se cuantiza a Q8_0. La torre de visión se mantiene en BF16. Se incluye además un drafter DFlash 2 más la capa MTP del checkpoint para decodificación especulativa, lo que explica las tasas de aceptación de borradores del 67-69 % reportadas.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de visión en BF16.
- Decodificación especulativa mediante capa MTP y drafter DFlash 2, con aceleración medida en prefill y decode.
- Soporte de KV cache en fp16 e int8, lo que permite ajustar el equilibrio entre precisión y memoria.
- Capacidad de servir con visión dinámica (`--vision dynamic`), lo que sugiere procesamiento adaptativo de imágenes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar hasta 1.048.576 tokens de contexto, lo que permite ingerir manuales técnicos, informes anuales o expedientes completos con figuras y tablas en una sola pasada, manteniendo la torre de visión en BF16 para preservar calidad de OCR y comprensión visual.
- Asistentes de código en pipelines de CI/CD: con 3.000 millones de parámetros activos, el coste por token es bajo, lo que lo hace adecuado para revisión automática de pull requests, generación de tests y explicación de diffs en entornos con GPU Blackwell de gama media.
- Atención al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales de conversación muy extensos o concatenar bases de conocimiento por sesión sin recuperación externa, reduciendo la latencia de ida y vuelta asociada a RAG.
- Despliegue en estación de trabajo con GPU de consumo: según las métricas publicadas, cabe en una RTX 5060 Ti de 16 GB con 13,88 GiB de VRAM y unos 34-36 GiB de RAM del sistema, lo que habilita prototipado e inferencia local sin clúster.
- Procesamiento multimodal por lotes: la combinación de visión y texto permite clasificar, resumir o extraer datos de capturas, facturas o imágenes técnicas en flujos automatizados, aprovechando el prefill de 690-752 t/s medido.
- Investigación en cuantización y motores de inferencia: el pack documenta una receta reproducible (MXFP8 sin calibración, Q8_0 en proyecciones densas, int8 en hiper-conexiones) útil para estudiar el impacto de la cuantización en modelos MoE multimodales.
- Evaluación de decodificación especulativa: la inclusión de MTP y DFlash 2 con tasas de aceptación del 67-69 % lo convierte en un banco de pruebas para medir el impacto de drafters en throughput de decode.

## Benchmarks y rendimiento

Métricas publicadas por el autor, medidas en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.2.47.g7792b906c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 690,8 | 86,0 | 69,1 % | 13,88 | 33,89 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 752,1 | 84,5 | 67,8 % | 13,88 | 35,94 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,88 GiB según las mediciones del autor con visión dinámica y contexto de hasta 1M tokens.
- RAM del sistema: 33,89 GiB con KV fp16 y 35,94 GiB con KV int8; en tarjetas de 16 GB los expertos se transmiten desde RAM del sistema sin derrame a SSD con 64 GB de RAM de host.
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (por ejemplo, RTX 5060 Ti 16 GB según las pruebas publicadas). El motor Basalt rechaza modos multi-GPU peer y layer-split al arrancar, por lo que el pack está pensado para una única GPU Blackwell.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti de 16 GB con 64 GB de RAM de host; en tarjetas de 16 GB los expertos se sirven desde RAM.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.2 o superior (`basalt-inference serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, dado el formato propietario `.basalt`.
- Latencia y throughput: prefill de 690,8 t/s (contexto 262K, KV fp16) y 752,1 t/s (contexto 1M, KV int8); decode de 86,0 t/s y 84,5 t/s respectivamente, con profundidad de prompt de 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt (este) | 35B totales / 3B activos | hasta 1.048.576 | `.basalt` MXFP8 | Apache 2.0 | Hugging Face, requiere Basalt y GPU Blackwell |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base del pack) |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt | 35B totales / 3B activos | no disponible | `.basalt` NVFP4 | Apache 2.0 | Hugging Face (pack NVFP4 oficial del autor) |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | `.basalt` MXFP8 | Apache 2.0 | Hugging Face (misma receta, modelo base sin fine-tune) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo original de Qwen) |

## Limitaciones y advertencias

- Dependencia de hardware: el pack requiere una GPU NVIDIA Blackwell (`sm_120`) y el motor Basalt 0.7.2 o superior; no funciona en GPUs Ampere, Hopper ni en CPU.
- Sin soporte multi-GPU: Basalt rechaza los modos peer y layer-split al arrancar, lo que limita el escalado vertical a una sola GPU.
- Formato propietario: el archivo `.basalt` no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers; la portabilidad a otros motores no está documentada.
- Consumo de RAM: en tarjetas de 16 GB los expertos se sirven desde RAM del sistema, con 34-36 GiB necesarios; por debajo de 64 GB de RAM de host puede haber derrame a SSD y degradación severa.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe ni calidad por idioma.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; no hay benchmarks de fidelidad ni evaluaciones de veracidad.
- Calidad de la cuantización: los expertos se redondean una sola vez desde BF16 sin calibración, lo que puede introducir degradación no medida frente al modelo en BF16; no se publican comparativas de calidad entre el pack MXFP8 y el original.
- Licencia: Apache 2.0 permite uso comercial, pero se retiene el NOTICE upstream; conviene revisar las condiciones del modelo base nokeepai/Qwen4-35B-A3B-Unbound y de Qwen/Qwen4-35B-A3B antes de producción.
- Contexto máximo: aunque la configuración de ejemplo usa 1.048.576 tokens, no se documenta la degradación de calidad a longitudes extremas ni pruebas de aguja en pajar a esa escala.
- Repositorio con 0 likes y 8.717 descargas en el momento de la consulta: se recomienda verificar la integridad del SHA-256 publicado antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-basalt
- Modelo base del pack: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pack NVFP4 oficial del autor: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Pack MXFP8 de referencia (misma receta): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md

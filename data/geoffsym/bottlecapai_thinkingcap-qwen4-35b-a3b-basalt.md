# geoffsym/bottlecapai_ThinkingCap-Qwen4-35B-A3B-basalt

## Resumen

ThinkingCap-Qwen4-35B-A3B-basalt es un empaquetado en formato Basalt del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen/Qwen4-35B-A3B. Lo publica el usuario geoffsym y su proposito es ofrecer una version cuantizada y optimizada del modelo original para su uso con el motor de inferencia Basalt, manteniendo la estructura de secciones del empaquetado de referencia jesdga/Qwen4-35B-A3B-Basalt.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 35B parametros totales y 3B parametros activos por token, lo que lo situa en la categoria de modelos grandes con coste de inferencia reducido. Es multimodal (pipeline image-text-to-text) e incorpora pesos MTP (multi-token prediction) actualizados desde el checkpoint oficial de Qwen publicados el 2026-12-07.

La relevancia de este empaquetado radica en que combina cuantizacion NVFP4 de los expertos enrutados, proyecciones densas y cabeza de salida en int8, hyper-connections en FP8, una torre de vision en BF16 y un drafter de decodificacion especulativa, todo ello para ejecutarse en GPUs NVIDIA Blackwell con el motor Basalt 0.7.0 o superior. El resultado es un unico fichero de 32 GiB que permite servir el modelo con contexto de hasta 1.048.576 tokens en una GPU consumer de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con pesos MTP y drafter de decodificacion especulativa |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurado en el ejemplo de servicio con `--max-context 1048576`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, int8 en proyecciones densas y cabeza de salida, FP8 en hyper-connections, IQ4_NL en tabla n-gram, BF16 en torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`, 32,02 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos, desarrollado por Qwen y afinado posteriormente por bottlecapai. La variante aqui descrita es un empaquetado para el motor Basalt que reorganiza y cuantiza los pesos del fine-tune. La arquitectura incluye una torre de vision (pipeline image-text-to-text) y cabezas MTP para decodificacion especulativa, con un drafter asociado (RadixArk/Qwen4-35B-A3B-Dflash2) que acelera la generacion.

El proceso de construccion aplica cuantizacion NVFP4 a los expertos enrutados, int8 a las proyecciones densas y a la cabeza de salida, FP8 a las hyper-connections e IQ4_NL a la tabla n-gram. Los pesos MTP se sustituyen por los publicados por Qwen el 2026-12-07, ya que el fine-tune de bottlecapai era anterior a esa actualizacion. La calibracion NVFP4 de los expertos no pudo ejecutarse en BF16 en vLLM con el hardware del autor, por lo que se usaron escalas de minimos cuadrados, lo que anade aproximadamente 0,007 KLD (0,4% de top-1) respecto al empaquetado calibrado oficial. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del fine-tune.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes junto con texto gracias a la torre de vision en BF16.
- Decodificacion especulativa mediante drafter Dflash2 y pesos MTP, con precision de borrador del 60,3-68,0% segun contexto.
- Soporte de contexto muy largo, hasta 1.048.576 tokens con KV en int8.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada (el nombre del modelo sugiere capacidades de razonamiento, pero no se detalla).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 1.048.576 tokens de contexto, lo que permite ingerir manuales, informes o expedientes completos con figuras y tablas en una sola pasada.
- Asistencia multimodal en atencion al cliente: combinacion de texto e imagenes (capturas, fotos de producto) con contexto largo para conversaciones multi-turno.
- Procesamiento de imagenes medicas o tecnicas junto con historial textual: la torre de vision en BF16 preserva calidad en la extraccion de caracteristicas visuales.
- Generacion aumentada por recuperacion (RAG) sobre corpus masivos: el contexto de 1M tokens reduce la necesidad de fragmentacion y permite incluir muchos documentos recuperados.
- Despliegue en hardware consumer: con 13,99 GiB de VRAM en una RTX 5060 Ti 16 GB, es viable ejecutar el modelo en estaciones de trabajo con GPU Blackwell de gama media.
- Prototipado e investigacion en entornos con recursos limitados: el empaquetado cuantizado permite experimentar con un MoE de 35B en una sola GPU consumer, con throughput de 174-179 t/s en decodificacion.
- Servicio de inferencia de baja latencia con decodificacion especulativa: el drafter integrado acelera la generacion en produccion.

## Benchmarks y rendimiento

Medidos en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.7.2.47.g7792b906c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1922,9 | 179,4 | 68,0% | 13,99 | 22,32 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 1915,0 | 174,5 | 60,3% | 13,99 | 22,30 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,99 GiB con el empaquetado NVFP4 y KV en int8 o fp16 (segun medicion del autor).
- RAM del sistema: aproximadamente 22,3 GiB.
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (requisito del motor Basalt 0.7.0+); el autor valido en RTX 5060 Ti 16 GB. Otras GPUs Blackwell (RTX 5070, 5080, 5090, serie profesional) serian compatibles por arquitectura, aunque no se aportan mediciones.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB y presumiblemente en otras Blackwell con al menos 16 GB de VRAM.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`), version 0.7.0 o superior. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: prefill de 1915-1923 t/s y decodificacion de 174,5-179,4 t/s en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-basalt (este) | 35B totales / 3B activos | 1.048.576 | Basalt NVFP4/int8/FP8 | Apache 2.0 | NVIDIA Blackwell, Basalt 0.7.0+ |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | Basalt | no disponible | NVIDIA Blackwell, Basalt |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | no disponible |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | no disponible |

La comparativa de rendimiento frente a alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell (`sm_120`) y el motor Basalt 0.7.0 o superior; no es portable a otros motores de inferencia ni a GPUs anteriores (Ampere, Hopper, Ada).
- La calibracion NVFP4 de los expertos no es la oficial: se usaron escalas de minimos cuadrados en lugar de la calibracion `--expert-stats`, lo que anade aproximadamente 0,007 KLD (0,4% de top-1) de degradacion respecto al empaquetado calibrado.
- Los pesos MTP se sustituyeron por los de Qwen del 2026-12-07 porque el fine-tune original era anterior; esto implica una mezcla de pesos entre el fine-tune y el checkpoint oficial que puede introducir diferencias no documentadas.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingue.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del fine-tune.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen y del fine-tune bottlecapai.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria.
- El contexto de 1M tokens con KV en int8 reduce la precision del drafter al 60,3% frente al 68,0% con KV fp16 a 262K.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/bottlecapai_ThinkingCap-Qwen4-35B-A3B-basalt
- Modelo base (fine-tune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Empaquetado Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md

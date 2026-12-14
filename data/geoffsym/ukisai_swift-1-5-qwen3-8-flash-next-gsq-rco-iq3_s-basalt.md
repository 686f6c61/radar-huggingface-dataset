# geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt

## Resumen

`ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt` es un empaquetado en formato Basalt de un GGUF cuantizado en IQ3_S del modelo Swift 1.5 Qwen3.8 Flash Next GSQ-RCO, publicado por el usuario `geoffsym`. El modelo subyacente es una variante derivada de `Qwen/Qwen3.8-Flash-Next`, de arquitectura MoE (mixture of experts) y pipeline `image-text-to-text`, es decir, con capacidad de entrada de imagen y texto.

El pack convierte los dos shards GGUF originales en un único fichero `.basalt` de 87.771.840.453 bytes (81,74 GiB) y añade las secciones de vision projector, tokenizer y MTP drafter copiadas del pack `jesdga/Qwen3.8-Flash-Next-Basalt`. Su relevancia radica en que permite servir el modelo con contexto de hasta 262.144 tokens y KV cache en int8 en una GPU de consumo de 16 GB (RTX 5060 Ti) mediante el motor Basalt, con decodificación especulativa integrada (draft acceptance del 74,8 %).

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tag `moe`; detalles de capas y configuracion exacta no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el tag `moe` confirma que es un modelo de mezcla de expertos, pero no se publican cifras) |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo de Basalt con `--max-context 262144`) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen), empaquetado en formato Basalt; KV cache soportada en int8 |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (modelo base Qwen/Qwen3.8-Flash-Next bajo Qwen Community License 1.0) |
| Formato de pesos | `.basalt` (pack Basalt 0.6.0+; derivado de GGUF IQ3_S de dos shards) |

Datos adicionales del repo: tamano del repositorio 87,8 GB; fichero principal de 81,74 GiB; SHA-256 `23ec53c2baeb96556eef0e0f193da505878f26caa13a9ccdf85a5dacb975ef80`; libreria `basalt`; pipeline `image-text-to-text`; 13.106 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

La model card indica que el modelo es de tipo MoE y que deriva de `Qwen/Qwen3.8-Flash-Next`, pero no publica el número de capas, el número de expertos, la dimensión oculta ni los parámetros totales o activos. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Toda esa información debe considerarse "no disponible" en la documentación proporcionada.

La innovación técnica destacable es el formato de empaquetado Basalt: el convertidor (`tools/convert/convert.py`) toma los shards GGUF `Swift-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf` y `-00002-of-00002.gguf` y, mediante la opción `--sections-from`, injerta las secciones de vision projector, tokenizer y MTP drafter del pack `jesdga/Qwen3.8-Flash-Next-Basalt`. El resultado es un único fichero `.basalt` que integra el modelo de lenguaje cuantizado, el proyector de visión y un drafter de decodificación especulativa (MTP), lo que explica la tasa de aceptación del draft del 74,8 % reportada en los benchmarks del autor.

## Capacidades

- Generación de texto y razonamiento (tag `qwen3.8`, familia Qwen3.8).
- Entrada multimodal imagen-texto: pipeline `image-text-to-text` y vision projector incluido en el pack.
- Decodificación especulativa mediante MTP drafter integrado (draft acceptance del 74,8 % en la configuración medida).
- Contexto largo: hasta 262.144 tokens en la configuración de ejemplo.
- KV cache cuantizada en int8 para reducir el uso de VRAM.
- Modo de visión dinámica (`--vision dynamic`), que permite gestionar el coste de memoria del proyector según la entrada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas no está publicado).
- Capacidades de audio: no disponible.

## Casos de uso

- **Inferencia multimodal en GPU de consumo:** el pack está diseñado para ejecutarse en una RTX 5060 Ti de 16 GB con 64 GB de RAM DDR4, reservando 1.024 MiB de VRAM y derivando el 55 % del prefill a CPU (`--prefill-cpu-share 0.55`). Es adecuado para prototipos de visión-lenguaje en equipos de escritorio con arquitectura Blackwell (`sm_120`).
- **Procesamiento de documentos e imágenes con contexto largo:** con 262.144 tokens de ventana y entrada de imagen, el modelo puede analizar documentos extensos acompañados de capturas, diagramas o páginas escaneadas en una sola pasada.
- **Servicio de chat con contexto de conversación muy largo:** la combinación de KV cache int8 y 262.144 tokens permite mantener historiales multi-turno extensos sin truncar, útil en asistentes técnicos o de atención al cliente con mucho historial.
- **Generación asistida con decodificación especulativa:** el MTP drafter integrado acelera la decodificación (49,0 t/s medidos en el benchmark del autor), adecuado para aplicaciones interactivas donde la latencia de generación es crítica.
- **Evaluación y benchmarking de motores de inferencia:** el pack incluye una configuración de serving reproducible (`basalt-inference serve ...`) y una tabla de rendimiento con flags concretas, lo que lo convierte en un banco de pruebas para comparar motores Basalt frente a llama.cpp u otras alternativas sobre el mismo GGUF.
- **Despliegue en entornos con VRAM limitada y RAM abundante:** el reparto prefill CPU/GPU (`--prefill-cpu-share 0.55`) y `--vram-reserve-mib 1024` permiten ejecutar un modelo de 81,74 GiB en un equipo con 16 GB de VRAM y 64 GB de RAM, un escenario habitual en laboratorios y estaciones de trabajo sin GPUs de datacenter.

## Benchmarks y rendimiento

La model card publica una medición realizada en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.6.2.271.g695c8ab7f`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación del draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `int8` | 2.048 | 449,1 | 49,0 | 74,8 % | 14,04 | 52,54 | `--vision dynamic --prefill-cpu-share 0.55` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** 14,04 GiB medidos en la configuración de referencia (contexto 262.144, KV int8, `--vision dynamic`, `--vram-reserve-mib 1024`). El fichero de pesos ocupa 81,74 GiB, por lo que el grueso de los pesos reside en RAM del sistema (52,54 GiB medidos) con reparto de prefill a CPU.
- **GPU recomendadas:** el autor especifica NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0+; la medición se hizo en una RTX 5060 Ti de 16 GB. No se documentan resultados en A100, H100 ni RTX 4090.
- **¿Cabe en GPU de consumo?** Sí, en el sentido de que el modelo se sirve con 16 GB de VRAM en una RTX 5060 Ti, pero apoyándose en 64 GB de RAM del sistema y con el 55 % del prefill en CPU. No cabe íntegramente en VRAM de ninguna GPU de consumo.
- **Opciones de despliegue:** motor Basalt (`basalt-inference serve`, version 0.6.0+; build de referencia `0.6.2.271.g695c8ab7f`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para el formato `.basalt`; el GGUF de origen (`ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF`) sí es el punto de partida para otros motores, pero no se aportan datos al respecto.
- **Latencia y throughput:** 449,1 t/s de prefill y 49,0 t/s de decode con prompt de profundidad 2.048 y contexto de 262.144 tokens, según la medición del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt` | no disponible (MoE) | 262.144 | `.basalt` | swift-open-license-1.0 | Pack Basalt con vision projector y MTP drafter; requiere Blackwell `sm_120` |
| `ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF` | no disponible (MoE) | no disponible | GGUF (2 shards IQ3_S) | no disponible | Modelo base del pack; sin secciones de visión/drafter añadidas |
| `jesdga/Qwen3.8-Flash-Next-Basalt` | no disponible (MoE) | no disponible | `.basalt` | no disponible | Fuente de las secciones de vision projector, tokenizer y MTP drafter |
| `Qwen/Qwen3.8-Flash-Next` | no disponible (MoE) | no disponible | no disponible | Qwen Community License 1.0 | Modelo original de Qwen |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a formato, licencia y relación de derivación.

## Limitaciones y advertencias

- **Dependencia de hardware específico:** requiere Basalt 0.6.0+ y NVIDIA Blackwell (`sm_120`); no funciona en GPUs anteriores ni en otros motores sin conversión adicional.
- **Requisito de memoria del sistema:** aunque la VRAM medida es de 14,04 GiB, el benchmark usó 52,54 GiB de RAM del sistema con 64 GB DDR4 instalados; equipos con menos RAM no podrán ejecutar esta configuración.
- **Formato propietario:** el formato `.basalt` no es estándar y limita la portabilidad frente a GGUF, safetensors o formatos soportados por vLLM, llama.cpp u Ollama.
- **Licencia:** swift-open-license-1.0 para el pack, con el modelo base bajo Qwen Community License 1.0; es necesario revisar ambas licencias antes de cualquier uso comercial, ya que la model card no detalla las restricciones concretas.
- **Riesgo de alucinación:** no se documenta ninguna evaluación de fiabilidad ni de tasas de alucinación; al ser una cuantización IQ3_S de 3 bits, es esperable cierta degradación de calidad frente a pesos de mayor precisión, aunque no se aportan mediciones.
- **Idiomas no especificados:** el campo de idiomas no está publicado, por lo que no se garantiza el rendimiento en castellano ni en otros idiomas.
- **Sin datos de entrenamiento ni de alineación:** no se documenta el dataset, el número de tokens ni si hubo RLHF/DPO, lo que impide evaluar sesgos conocidos.
- **Modelo derivado de terceros:** el pack combina pesos de `ukisai` con secciones de `jesdga`; la trazabilidad de cada componente depende de los repositorios originales.
- **Fecha de creación futura en los metadatos:** el registro indica creación el 2026-12-06 y actualización el 2026-12-13; conviene verificar la vigencia de los datos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md

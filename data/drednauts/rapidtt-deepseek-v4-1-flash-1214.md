# Drednauts/rapidtt-deepseek-v4.1-flash-1214

## Resumen

RapidTT DeepSeek-V4.1-Flash-1214 es una conversión cuantizada a formato propio del modelo DeepSeek-V4.1-Flash-1214, publicada por Drednauts para su uso exclusivo con RapidTT, un motor de inferencia para aceleradores Tenstorrent Blackhole. El repositorio contiene los pesos reformateados y comprimidos de un modelo de arquitectura Mixture-of-Experts con ruteo de expertos en precisión reducida, además del codificador de imagen, una tabla de n-gramas de aproximadamente 210 GB y el borrador (draft model) DSpark incluido en tres shards.

La relevancia de esta ficha no reside en el modelo base en sí, sino en ser una de las primeras conversiones públicas de un modelo fronterizo de DeepSeek a un formato ejecutable en hardware no-GPU de Tenstorrent. El formato solo es legible por RapidTT: no funciona con Transformers, vLLM ni llama.cpp. La conversión está marcada como alfa (`v0.1.0-alpha.1`) y el formato puede cambiar sin aviso, obligando a descargar de nuevo los pesos cuando se actualice el motor.

El repositorio ocupa 465,9 GB y la licencia declarada es MIT, heredada del lanzamiento oficial de DeepSeek (Copyright (c) 2023 DeepSeek).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Mixture-of-Experts según la conversión descrita) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mide lectura de 16k tokens en los benchmarks de velocidad) |
| Tipos de cuantizacion | Bloque de punto flotante de 2 y 4 bits en expertos; 4 bits en q_b y matrices de salida; 8 bits en q_a, proyecciones n-gram y cabeza; borrador DSpark con expertos a 2 bits y resto a 4 bits |
| Idiomas soportados | no disponible en la ficha (la calibración incluyó japonés, inglés, chino y otros) |
| Licencia | MIT |
| Formato de pesos | Formato propietario RapidTT (solo legible por el motor RapidTT v0.1.0-alpha.1 o posterior) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un Transformer Mixture-of-Experts según se deduce de la conversión (los pesos de expertos gate, up y down se cuantizan de forma independiente por nivel y por experto). La versión RapidTT no modifica la arquitectura, solo reformatea y cuantiza los pesos: los expertos se almacenan en bloque de punto flotante de 2 o 4 bits con redondeo calibrado sobre inputs registrados; los expertos a 2 bits se empaquetan sin pérdida; `q_b` y ambas matrices de salida se cuantizan a 4 bits con ajuste a matrices de Gram; el experto compartido se cuantiza a 4 bits; `q_a` (con claves y valores), las proyecciones n-gram y la cabeza de salida se cuantizan a 8 bits al más próximo. El borrador DSpark se cuantiza también en formato compatible.

La calibración se realizó sobre 129.039 filas extraídas de sesiones de agente, llamadas a herramientas, código, chat multilingüe, matemáticas y documentos largos. Los textos de calibración no se publican. Se conservan sin cambios (solo reordenados) las embeddings, normalizaciones y cabeza de salida, el codificador de imagen, la tabla de n-gramas (unos 210 GB divididos en tramos de 20 GB que el descargador une sin duplicar en disco) y los tres shards del borrador. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) aplicados al modelo base.

## Capacidades

- Generación de texto y chat multilingüe, con presencia documentada de japonés, inglés, chino y otros idiomas en la calibración.
- Capacidad de agente y sesiones con llamadas a herramientas (tool calling), citada como parte de los datos de calibración.
- Generación y edición de código.
- Razonamiento matemático.
- Procesamiento de documentos largos (la medición de lectura de 16k tokens sugiere soporte de contexto extenso, aunque el límite exacto no se especifica).
- Vision: el repositorio incluye el codificador de imagen del modelo base, por lo que se conserva la modalidad imagen-texto del lanzamiento oficial.
- Decodificación especulativa mediante el borrador DSpark incluido.
- Inferencia únicamente sobre aceleradores Tenstorrent Blackhole a través de RapidTT.

## Casos de uso

- Atención al cliente multilingüe: el modelo mantiene conversaciones multi-turno en japonés, inglés, chino y otros idiomas, y su ventana permite procesar historiales largos sin truncar; el throughput medido de 244 tok/s agregado en configuración `max` con 2×2 tarjetas lo hace viable para servicio concurrente.
- Agentes de automatización con herramientas: la calibración incluyó sesiones de agente con llamadas a función, y el modelo soporta razonamiento en varios pasos, idóneo para flujos de extracción y consulta en entorno controlado.
- Generación asistida de código: puede integrarse en pipelines de revisión o autocompletado en entornos con aceleradores Blackhole, donde vLLM no está disponible.
- Procesamiento de documentos extensos: lectura de 16k tokens a 3.965 tok/s en configuración `2×2 standard` permite resumir o analizar expedientes, contratos o informes técnicos con baja latencia.
- Análisis multimodal de imágenes: el codificador de imagen incluido habilita clasificación, descripción y extracción de información en entornos de borde con hardware Tenstorrent.
- Investigación sobre cuantización y despliegue no-GPU: la ficha de niveles (`compact`, `standard`, `high`, `max`) y la KL reportada permiten estudiar el impacto de la cuantización de expertos en la calidad del modelo.
- Despliegue en entornos donde la GPU está restringida por presupuesto o consumo: usando una o dos tarjetas Blackhole P150A se sirve el modelo con un PC Ryzen 5 7600X y 128 GB RAM, sin depender de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card aporta métricas internas de fidelidad de la cuantización y velocidad de inferencia:

Métricas de cuantización (evaluadas sobre 4 tarjetas y 5.376 posiciones de 3 textos frente al propio motor ejecutando los expertos oficiales):

| Nivel | GB (1 host) | GB (2 hosts, cada uno) | KL | Primera opción |
|---|---:|---:|---:|---:|
| `compact` | 357,6 | 277,6 / 82,3 | 0,586 | 73,1% |
| `standard` | 381,1 | 288,3 / 95,0 | 0,4882 | 75,6% |
| `high` | 425,7 | 310,6 / 117,4 | 0,4242 | 78,1% |
| `max` | 437,0 | 316,3 / 123,0 | 0,3846 | 80,5% |

Velocidad medida el 2026-12-26 sobre Blackhole P150A, PCs con Ryzen 5 7600X, 128 GB de RAM, dos tarjetas por host (PCIe Gen5 x16 y Gen4 x4), dos hosts unidos por enlaces de 800 Gb/s:

| Hosts × tarjetas | Nivel | 1 persona (tok/s) | 8 personas (tok/s) | Lectura 16k (tok/s) |
|---|---|---:|---:|---:|
| 1 × 1 | `compact` | 50 | 66 | 1.401 |
| 1 × 2 | `compact` | 94 | 152 | 1.784 |
| 2 × 1 | `compact` | 98 | 180 | 1.828 |
| 2 × 2 | `standard` | 187 | 347 | 3.965 |
| 2 × 2 | `high` | 162 | 281 | 3.504 |
| 2 × 2 | `max` | 149 | 244 | 3.260 |

Restricciones de colocación: `compact` en 1, 2 o 4 tarjetas; `standard` en 2 o 4; `high` y `max` solo en 4 tarjetas.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Blackhole P150A exclusivamente. No funciona en GPU NVIDIA, AMD, Apple ni CPU.
- Número de tarjetas recomendado: 1 a 4 según nivel; `standard` es el nivel habitual con 2 o 4 tarjetas; `high` y `max` requieren 4 tarjetas.
- RAM del host: 128 GB por PC en los equipos de medida; el nivel `compact` cabe en un equipo de una tarjeta.
- Almacenamiento: importe descargado de 357,6 a 437,0 GB por nivel, más los 210 GB de la tabla n-gram, más copias de expertos en modo `--spare` (unos 60 GB adicionales).
- Red: enlaces de 800 Gb/s entre hosts cuando se reparte en dos máquinas.
- Motor de inferencia: RapidTT `v0.1.0-alpha.1` o posterior; no hay soporte en vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Descarga selectiva de archivos según nivel y número de tarjetas, con verificación SHA-256 y descarga reanudable.
- Cliente frontend opcional para tokenizador en una máquina sin aceleradores mediante `tools/get_weights.py --front`.
- Latencia y throughput: ver tabla de velocidad; desde 50 tok/s en 1×1 `compact` hasta 347 tok/s agregados en 2×2 `standard`.

## Comparativa con modelos similares

No se han publicado comparativas contra otros modelos en la información disponible; la model card únicamente compara niveles internos de cuantización. Referencias útiles:

| Sistema | Hardware | Formato | Contexto | Licencia |
|---|---|---|---|---|
| RapidTT DeepSeek-V4.1-Flash-1214 (esta ficha) | Tenstorrent Blackhole P150A | RapidTT | no disponible | MIT |
| DeepSeek-V4.1-Flash-1214 oficial | GPU de datacenter | safetensors | no disponible | MIT |
| Ejecuciones vLLM/llama.cpp del modelo base | GPU NVIDIA/AMD o CPU | safetensors/GGUF | no disponible | MIT |

No disponible en la información proporcionada: rendimiento comparado frente a implementaciones oficiales del modelo base, ni frente a otras cuantizaciones (AWQ, GPTQ) en GPU.

## Limitaciones y advertencias

- Versión alfa: RapidTT `v0.1.0-alpha.1`; el formato de los archivos puede cambiar sin aviso y, si esto ocurre, es necesario descargar de nuevo los pesos en una versión más nueva del motor.
- Compatibilidad cero con Transformers, vLLM, llama.cpp, Ollama o TGI; solo RapidTT puede leer los archivos.
- Solo probado en un tipo de máquina: Blackhole P150A, Ryzen 5 7600X, 128 GB RAM, PCIe Gen5 x16 y Gen4 x4 con enlace de 800 Gb/s entre hosts; no hay mediciones en otras configuraciones.
- Los valores de KL y primera opción se comparan frente al propio motor ejecutando los expertos oficiales y no frente a la implementación de referencia oficial; no capturan el impacto de la conversión de las otras capas.
- La calibración con inputs registrados no publica los textos utilizados; no es reproducible externamente.
- Riesgo de alucinación heredado del modelo base (no se reportan tasas).
- Idiomas y cobertura lingüística no disponibles de forma oficial; solo se deduce de los datos de calibración.
- Sesgos conocidos no documentados en la información disponible.
- Licencia MIT heredada de DeepSeek (Copyright (c) 2023 DeepSeek); el uso comercial está permitido bajo MIT, pero conviene revisar el archivo `LICENSE` del lanzamiento oficial.
- Requiere hardware dedicado Tenstorrent; no hay alternativa de despliegue en GPU.
- Consumo de almacenamiento muy elevado (más de 500 GB completos) y necesidad de ancho de banda de red alto en despliegues multi-host.
- No disponible: longitud exacta de contexto, número de parámetros activos, composición del dataset de entrenamiento y método de alineación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Drednauts/rapidtt-deepseek-v4.1-flash-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión del modelo base: `1589ebaad349c28fa53ee02584ff0b48c1728522`
- Motor RapidTT: https://github.com/Drednauts-Engineering/RapidTT

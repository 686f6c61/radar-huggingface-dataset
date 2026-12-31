# AegonInfer/granite-4.2-8b-aegon

## Resumen

Granite 4.2 8B (Aegon) es un empaquetado en formato `.aegon` v1 del modelo base `ibm-granite/granite-4.2-8b` de IBM, publicado por AegonInfer para su motor de inferencia on-device Aegon, orientado a Android (Adreno Vulkan y Hexagon NPU). No es un modelo nuevo: es una cuantización a 4 bits del Granite 4.2 8B original, optimizada para carga zero-copy mediante `mmap` y ejecución en GPU integrada de dispositivos Snapdragon.

El problema que resuelve es llevar un LLM de 8.000 millones de parámetros a un móvil sin SDK propietario del fabricante, con un único fichero de 4,95 GB (4,61 GiB) que contiene pesos, configuración y tokenizador alineados a 128 bytes. El archivo único `Granite-4.2-8B-L.aegon` usa cuantización simétrica de grupo 32 en 4 bits (`Q4_G32`, 4,5 bits por peso).

Es relevante porque demuestra inferencia local de un modelo denso de 8B en un Galaxy S24 Ultra con 6,1 GB de RAM libre, alcanzando 8,2 tok/s en decodificación plana y hasta 23,1 tok/s con decodificación especulativa n-gram, todo bajo licencia Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder denso de 40 capas, GQA + SwiGLU (32 cabezas Q / 8 cabezas KV, hidden size 4096, intermediate size 12800, vocabulario 100.352) |
| Parametros totales | 8B (según el nombre del modelo base; no se detalla el recuento exacto en la información disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | `--max-ctx` de 2048 en los benchmarks publicados; el contexto máximo nativo del modelo base no está disponible en la información proporcionada |
| Tipos de cuantizacion | `q4`: cuantización simétrica de grupo 32 en 4 bits (`Q4_G32`, 4,5 bits/peso), escalas FP16 por cada 32 elementos alineadas a 128 bytes; pesos RMSNorm en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo único con tensores alineados a 128 bytes, config y tokenizador embebidos para `mmap` zero-copy) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-4.2-8b`: un decoder transformer denso de 40 capas con atención de consultas agrupadas (GQA, 32 cabezas de query y 8 de clave-valor), SwiGLU en las capas feed-forward con tamaño intermedio 12800, dimensión oculta 4096 y vocabulario de 100.352 tokens. El modelo es solo de texto, sin codificador de visión.

No se proporciona información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones de entrenamiento. La contribución del repositorio es exclusivamente de empaquetado e inferencia: cuantización Q4_G32 desde los safetensors BF16 oficiales de IBM, alineación a 128 bytes de todos los tensores para cargas directas HVX/NEON/Vulkan, y soporte de decodificación especulativa n-gram integrada (`AEGON_SPECULATIVE=1`) sin drafter neuronal complementario.

## Capacidades

- Generación de texto en modo decoder-only, con temperatura configurable (`--temp 0` en los benchmarks publicados).
- Decodificación especulativa n-gram integrada, que eleva el throughput de 8,2 a 22,3-23,1 tok/s según la tarea.
- Inferencia on-device en Android sobre Snapdragon 8 Gen 3 mediante backend Vulkan (Adreno 750, Vulkan 1.3).
- Carga zero-copy por `mmap` con verificación de integridad SHA-256 y guarda de memoria de 1,5 GB de margen por defecto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponibles en la información proporcionada (el modelo base es solo de texto y no se documentan estas capacidades en la ficha del repositorio).

## Casos de uso

- Asistentes locales sin conexión en Android: el modelo se carga desde un archivo único de 4,95 GB con `mmap` zero-copy, de modo que una app de chat puede funcionar íntegramente en el dispositivo sin enviar prompts a la nube ni requerir SDK del fabricante.
- Autocompletado y generación de texto en aplicaciones de notas o correo: con ventana de 2048 tokens y 8,2 tok/s en decodificación plana, es viable para sugerencias de párrafos cortos donde la privacidad del contenido es crítica.
- Recuperación de información sobre documentos largos (needle-in-a-haystack): con prefill de 69 tok/s y 22,3-23,1 tok/s con decodificación especulativa en las pruebas `Needle` y `Needle_long`, encaja en flujos de preguntas y respuestas sobre textos extensos dentro de la ventana de 2048 tokens.
- Prototipado de inferencia on-device para investigación: el repositorio expone `aegon-cli` y Aegon Bench, lo que permite reproducir los benchmarks de la ficha con `--temp 0` y comparar backends sin compilar motores propios.
- Integración en pipelines de CI para validación de modelos cuantizados: el `manifest.json` con checksums SHA-256 y el archivo alineado a 128 bytes permiten verificar de forma determinista que el artefacto desplegado coincide con el publicado.
- Evaluación de cuantización Q4_G32 frente a BF16: al partir de los safetensors oficiales de IBM, se puede comparar la pérdida de calidad de la cuantización de grupo 32 con escalas FP16 por 32 elementos en tareas de generación de texto.

## Benchmarks y rendimiento

Resultados medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3, Adreno 750 con Vulkan 1.3, `--temp 0`, 160 tokens nuevos y `--max-ctx 2048`. La columna `plain / spec` indica tok/s en decodificación sin y con decodificación especulativa n-gram.

| Backend | Prose | Needle | Needle_long | Needle prefill tok/s | Peak RSS |
|---|---|---|---|---|---|
| Vulkan | 8,2 / 10,6 | 8,2 / 22,3 | 9,7 / 23,1 | 69 | 4,86 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria de GPU: 4,6 GB de memoria de GPU fijada (pesos en `Q4_G32`); con el margen de seguridad por defecto de la guarda de memoria (1,5 GB) se requieren al menos 6,1 GB de RAM libre (`MemAvailable`).
- GPU recomendadas: Adreno 750 (Snapdragon 8 Gen 3, Galaxy S24 Ultra) mediante Vulkan; únicos backends verificados en la información disponible.
- Restricción de Hexagon: los pesos de 8B exceden la ventana de direccionamiento de 32 bits del Hexagon v75, por lo que el backend NPU no está disponible en Snapdragon 8 Gen 3.
- Uso en GPU de escritorio: no disponible en la información proporcionada.
- Opciones de despliegue: motor Aegon (`aegon-cli` y app Aegon Bench en Android); no hay compatibilidad declarada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,2 tok/s en decodificación plana y 22,3-23,1 tok/s con decodificación especulativa; prefill de 69 tok/s; pico de RSS de 4,86 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite 4.2 8B (Aegon) | 8B denso | 2048 en benchmarks (máximo nativo no disponible) | `.aegon` v1, cuantizado Q4_G32 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| ibm-granite/granite-4.2-8b | 8B denso | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face (modelo base oficial) |

No hay datos publicados en la información disponible para comparar con otras alternativas on-device (por ejemplo, cuantizaciones GGUF de modelos de 8B) en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un empaquetado del modelo base, hereda los del modelo original de IBM.
- Riesgo de alucinación: no evaluado en la ficha; los benchmarks publicados miden throughput y recuperación de aguja, no veracidad.
- Ventana de contexto: los benchmarks usan `--max-ctx 2048`; el máximo nativo del modelo base no está documentado en la información proporcionada.
- Idiomas: no disponibles; no se puede asumir soporte multilingüe.
- Solo texto: no hay codificador de visión ni capacidades de audio.
- Hardware: en Snapdragon 8 Gen 3 solo funciona el backend Vulkan; el Hexagon v75 queda descartado por la ventana de direccionamiento de 32 bits.
- Consumo de memoria: requiere 6,1 GB de RAM libre, lo que excluye dispositivos con menos memoria disponible efectiva.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del texto de licencia; el upstream no incluye fichero `LICENSE` independiente.
- Repositorio con 0 descargas y 0 likes y creado el 21 de diciembre de 2026: sin validación externa de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/granite-4.2-8b-aegon
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

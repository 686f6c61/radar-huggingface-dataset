# AegonInfer/granite-4.2-8b-aegon

## Resumen

Granite 4.2 8B (Aegon) es un paquete de pesos cuantizados del modelo base `ibm-granite/granite-4.2-8b` de IBM, redistribuido por AegonInfer en el formato propietario `.aegon` v1. Su propósito no es entrenar un modelo nuevo, sino ofrecer una versión pre-empaquetada y lista para inferencia en dispositivo (on-device) en Android, concretamente optimizada para GPUs Adreno con Vulkan en SoC Snapdragon 8 Gen 3.

El modelo subyacente es un decoder transformer denso de 40 capas con atención GQA (32 cabezas de query y 8 de key/value), SwiGLU, tamaño oculto de 4096, tamaño intermedio de 12800 y vocabulario de 100.352 tokens. El archivo publicado ocupa 4,95 GB (4,61 GiB) y aplica cuantización simétrica de 4 bits por grupo de 32 elementos (`Q4_G32`, 4,5 bits por peso), manteniendo los pesos de RMSNorm en FP32.

La relevancia de esta ficha radica en que documenta una alternativa de despliegue local en móvil sin SDK propietario, con decodificación especulativa por n-gramas integrada y verificación SHA-256 del archivo. No obstante, el ecosistema es muy específico (motor Aegon, backend Vulkan) y el modelo es solo texto, sin capacidades de visión ni de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, 40 capas, GQA (32 Q / 8 KV heads), SwiGLU |
| Parametros totales | 8B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (los benchmarks usan `--max-ctx 2048`) |
| Tipos de cuantizacion | `q4`: simétrica grupo-32 SoA, 4,5 bits/peso (`Q4_G32`), escalas FP16 alineadas a 128 bytes; RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy con config y tokenizer embebidos); origen: safetensors BF16 de `ibm-granite/granite-4.2-8b` |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer denso de 40 capas con atención de query agrupada (GQA), función de activación SwiGLU, dimensión oculta de 4096, dimensión intermedia de 12800 y vocabulario de 100.352 tokens. El paquete Aegon no altera la arquitectura: cuantiza las proyecciones lineales del tronco a 4 bits simétricos por grupos de 32 elementos con escalas FP16, dejando las normas RMS en FP32. Todos los tensores se alinean a 128 bytes y el archivo incluye configuración y tokenizador para permitir `mmap` sin copias.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones de atención (lineal, especulativa a nivel de modelo, etc.). La única técnica destacable documentada en este paquete es la decodificación especulativa por n-gramas integrada en el motor Aegon (`AEGON_SPECULATIVE=1`), que no requiere un drafter neuronal adicional.

## Capacidades

- Generación de texto en modo decoder autoregresivo.
- Modelo solo texto: no incluye codificador de visión ni de audio.
- Decodificación especulativa por n-gramas integrada en el motor Aegon, activable con `AEGON_SPECULATIVE=1`.
- Ejecución on-device en Android mediante el motor Aegon con backend Vulkan sobre GPU Adreno.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Asistente de texto local en Android: el paquete `.aegon` se carga mediante `mmap` en el motor Aegon y permite generar respuestas sin conexión en un Galaxy S24 Ultra, con un consumo pico de RSS de 4,86 GB.
- Generación de texto en movilidad con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, los datos no salen del terminal, lo que resulta adecuado para borradores de correo, notas o resúmenes de texto sensible.
- Pruebas de rendimiento de inferencia en GPU móvil: el modelo sirve como carga de trabajo de referencia para medir throughput de prefill y decode en Adreno Vulkan (69 tok/s de prefill y 8,2–23,1 tok/s de decode según la variante de benchmark).
- Integración en pipelines de CI o scripts de escritorio con `aegon-cli`: permite lanzar consultas puntuales desde línea de comandos con verificación SHA-256 del archivo descargado, útil para validar despliegues antes de distribuirlos a dispositivos.
- Evaluación comparativa de cuantización: al ser una cuantización `Q4_G32` de un modelo BF16 conocido, permite medir la degradación de calidad frente al original en tareas de texto corto y de aguja en contexto ("Needle").
- Prototipado de aplicaciones Android con decodificación especulativa: los benchmarks muestran una mejora de 8,2 a 22,3 tok/s en la tarea Needle al activar la decodificación especulativa por n-gramas, lo que la hace útil para escenarios de respuesta corta y repetitiva.

## Benchmarks y rendimiento

Resultados medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750, Vulkan 1.3), `--temp 0`, `160` tokens nuevos, `--max-ctx 2048`. Las columnas de decode se expresan como `plain / spec` (tok/s) con decodificación especulativa por n-gramas.

| Backend | Prose | Needle | Needle_long | Needle prefill tok/s | Peak RSS |
|---|---|---|---|---|---|
| Vulkan | 8,2 / 10,6 | 8,2 / 22,3 | 9,7 / 23,1 | 69 | 4,86 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/GPU: el archivo `q4` ocupa 4,95 GB (4,61 GiB) y requiere 4,6 GB de memoria GPU fijada (pinned) para su carga en Vulkan.
- RAM libre: el guard de memoria de Aegon, con margen de seguridad por defecto de 1,5 GB, exige al menos 6,1 GB de `MemAvailable` para cargar el modelo.
- GPU objetivo documentada: Adreno 750 (Snapdragon 8 Gen 3, Galaxy S24 Ultra) con Vulkan 1.3. No se documentan otros backends (por ejemplo, Hexagon v75 NPU queda descartado porque los pesos de 8B exceden la ventana de direccionamiento de 32 bits del NPU).
- Consumo pico observado: 4,86 GB de RSS durante los benchmarks.
- Despliegue: motor Aegon (app Aegon Bench en Android o CLI `aegon-cli` con `--backend vulkan`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Throughput y latencia: prefill de 69 tok/s en la tarea Needle; decode de 8,2 a 9,7 tok/s en modo plano y de 10,6 a 23,1 tok/s con decodificación especulativa por n-gramas, según la tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Granite 4.2 8B (Aegon) | 8B (denso) | No disponible (benchmarks a 2048) | `.aegon` v1, cuantización Q4_G32 | Apache 2.0 | Solo texto; motor Aegon, backend Vulkan |
| ibm-granite/granite-4.2-8b | 8B (denso) | No disponible | safetensors BF16 | Apache 2.0 | Modelo base oficial de IBM; requiere cuantización propia para móvil |
| Otras cuantizaciones GGUF del mismo base | 8B (denso) | No disponible | GGUF | Apache 2.0 | No disponible en la información proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo solo texto: no admite entrada de imágenes ni audio.
- Ecosistema cerrado: el formato `.aegon` v1 solo es consumible por el motor Aegon; no hay constancia de conversión a GGUF, safetensors u otros formatos desde este repositorio.
- Hardware muy restringido: la ejecución documentada se limita a Snapdragon 8 Gen 3 con Vulkan; el NPU Hexagon v75 no puede cargar los pesos de 8B por la ventana de direccionamiento de 32 bits.
- Requisito de memoria elevado para un dispositivo móvil: 6,1 GB de RAM libre mínima con el margen de seguridad por defecto.
- Contexto efectivo no documentado: los benchmarks se ejecutan con `--max-ctx 2048`; no se especifica la longitud de contexto máxima soportada por el modelo base ni por el paquete.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que declare el modelo base.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación; como cualquier modelo generativo de 8B, puede producir contenido incorrecto.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el texto de la licencia incluido en el repositorio y la atribución al modelo base de IBM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- La cuantización a 4 bits introduce degradación de calidad frente al BF16 original; no se publican métricas de esa pérdida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AegonInfer/granite-4.2-8b-aegon
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivo de licencia en el repositorio: `./LICENSE`
- Manifiesto de checksums: `./manifest.json`
- Benchmarks del motor: `BENCHMARKS.md` (§O1, §O4), referenciado en la model card

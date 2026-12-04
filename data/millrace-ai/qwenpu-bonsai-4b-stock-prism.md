# millrace-ai/qwenpu-bonsai-4b-stock-prism

## Resumen

Bonsai 2 4B + QwenPU on stock Prism es un checkpoint de investigación publicado por millrace-ai que integra el circuito RISC-V y vectorial de QwenPU dentro del bloque de predicción multi-token (MTP) de un modelo de lenguaje Bonsai 2 4B empaquetado en formato GGUF. El modelo base es `prism-ml/Ternary-Bonsai-2-4B-gguf`, un transformer ternario de la familia Bonsai de Prism ML, y el resultado es un único archivo GGUF de 4,03 GB que contiene tanto los pesos del modelo de lenguaje como un procesador RISC-V compilado capaz de ejecutar código real.

La relevancia del checkpoint es demostrar que un modelo de lenguaje puede alojar y ejecutar un procesador invitado dentro de su propio archivo de pesos, compartiendo memoria de GPU con el propio modelo, y hacerlo sobre APIs estándar de Prism (llama.cpp modificado) en una GPU consumer de 8 GiB (GeForce GTX 1080). El modelo original QwenPU requería una GPU de 40 GB para cargar modelo y procesador juntos; este checkpoint reduce el requisito a 8 GB manteniendo la ejecución verificada del guest.

Se trata de un artefacto de investigación reproducible, no de un modelo de propósito general para producción: la model card documenta la verificación del guest stories260K, los hashes de estado y las métricas de VRAM, pero no ofrece benchmarks de calidad lingüística. La licencia es Apache 2.0 y el idioma de trabajo documentado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (Bonsai 2 4B, arquitectura GGUF `qwen35`) con bloque MTP que aloja un circuito RISC-V/vectorial QwenPU |
| Parametros totales | 11.840.714.242 elementos de tensor en el GGUF combinado (444 tensores); el host de lenguaje declara 4.205.751.296 elementos base |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens declarados en la cabecera del GGUF |
| Tipos de cuantizacion | PQ2_0 (empaquetado ternario del host); padding neutro en tensores que requieren la forma ampliada |
| Idiomas soportados | no disponible (la model card solo documenta ejecución en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 4.031.384.384 bytes) |

## Arquitectura y entrenamiento

El host de lenguaje es Bonsai 2 4B en cuantización PQ2_0, un transformer de 32 bloques con anchura oculta de 2.560 y 36.352 filas de feed-forward por bloque. Sobre esa pila se añade un bloque MTP adicional (1 bloque QwenPU) que contiene el circuito RISC-V y vectorial compilado. El GGUF combinado conserva la anchura oculta nativa del host y los 426 extents originales de los tensores de lenguaje PQ2_0; los tensores que necesitan la forma ampliada mantienen sus bytes originales y reciben padding neutro, de modo que el host sigue siendo funcionalmente idéntico al modelo base empaquetado.

No se documenta en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica destacable no es el entrenamiento sino la integración: el procesador invitado se ejecuta en un contexto separado dentro del checkpoint cargado, el launcher de Windows carga el ELF, realimenta las acciones seleccionadas por el circuito y aplica las peticiones de caché a través de las APIs estándar de Prism. Un verificador de CPU fijado de forma independiente comprueba la ejecución registrada offline.

## Capacidades

- Generación de texto autoregresiva sobre el host Bonsai 2 4B en cuantización ternaria PQ2_0.
- Ejecución de código RISC-V dentro del propio archivo de modelo: el guest stories260K se ejecuta hasta halt limpio y produce la salida `Once upon a`.
- Predicción multi-token mediante el bloque MTP que aloja el circuito QwenPU.
- Verificación reproducible de estado: el checkpoint permite comparar posición de texto, caché KV, estado recurrente y logits contra el Bonsai 2 4B original empaquetado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: ejecución de un procesador invitado (RISC-V + vectorial) con handoff verificado al decodificador del host.

## Casos de uso

- Investigación en modelos que alojan cómputo: el checkpoint permite estudiar cómo un procesador invitado comparte memoria y estado con el transformer anfitrión, con trazas y hashes de verificación incluidos.
- Reproducción de experimentos: la model card proporciona comandos de PowerShell, hashes SHA-256 y verificadores para reproducir la ejecución del guest en Windows con CUDA 12.4 sobre una GTX 1080.
- Validación de integraciones GGUF: sirve para comprobar que un GGUF con padding neutro y bloques adicionales sigue cargando y decodificando correctamente en llama.cpp modificado (Prism b12128).
- Docencia y divulgación técnica: demuestra de forma tangible la diferencia entre "un modelo que genera texto" y "un modelo que ejecuta un programa", con métricas de VRAM y tiempo de captura documentadas.
- Auditoría de checkpoints: el archivo `evidence/checkpoint.json` y los JSON de verificación permiten auditar identidad, exportación y replay del checkpoint en pipelines de validación.
- Pruebas de despliegue en hardware limitado: útil para medir el comportamiento de un GGUF de 4 GB con estado recurrente y caché KV en GPUs de 8 GiB, como base para optimizaciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad lingüística (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí documenta métricas de la ejecución verificada del guest:

| Metrica | Valor |
|---|---|
| GPU de prueba | GeForce GTX 1080, 8 GiB, CUDA 12.4, Prism b12128 |
| Salida del guest | `Once upon a` + salto de línea, halt limpio |
| Registros arquitectónicos verificados | 37.080 |
| Escrituras ordenadas del guest | 55.375 |
| Operaciones VMAT | 726 |
| Tiempo de captura del guest | 8 h 49 min |
| Pico de VRAM dedicada al proceso | 4,73 GiB |
| Memoria GPU compartida del proceso | 84 MiB |
| VRAM a nivel de dispositivo (incluye otra actividad) | 6,84 GiB |
| Working set de RAM del proceso | 4,46 GiB |
| Tamano del GGUF | 4.031.384.384 bytes |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo requiere al menos 8 GiB de VRAM en el escenario verificado (pico de 4,73 GiB dedicados al proceso más estado del dispositivo).
- GPU recomendadas: GeForce GTX 1080 (verificada), y por capacidad cualquier GPU con 8 GiB o más; el modelo original QwenPU necesitaba 40 GB para modelo y procesador juntos, y su demo solo-procesador cabía en 24 GB.
- Cabe en GPU consumer: sí, en GTX 1080 de 8 GiB; no se documentan pruebas en otras consumer.
- Opciones de despliegue: llama.cpp modificado de Prism (release prism-b12128-d7b2896, binarios Windows CUDA 12.4 x64) con `llama.dll` y `cudart64_12.dll` en el mismo directorio de runtime; el launcher de Windows y los verificadores en Python 3.11 x64 con NumPy e ijson.
- Latencia y throughput: no disponibles para generación de texto; la captura del guest documentada tarda 8 h 49 min en la GTX 1080, lo que refleja el coste de la verificación completa, no la latencia de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qwenpu-bonsai-4b-stock-prism (este) | 11.840.714.242 elementos GGUF combinados; host de 4.205.751.296 | 262.144 | GGUF único de 4,03 GB | Apache 2.0 | Integra procesador RISC-V en bloque MTP; verificado en GTX 1080 |
| prism-ml/Ternary-Bonsai-2-4B-gguf (base) | 4.205.751.296 elementos | 262.144 (heredado) | GGUF PQ2_0 | no disponible en la información | Modelo de lenguaje ternario sin circuito invitado |
| QwenPU original (divagr18/QwenPU) | no disponible | no disponible | no disponible | no disponible | Requiere 40 GB para modelo y procesador; demo solo-procesador en 24 GB |

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo listo para producción: no hay benchmarks de calidad ni evaluación de sesgos.
- La verificación documentada se limita a Windows x64 con GTX 1080 y CUDA 12.4; no se garantiza funcionamiento en Linux, macOS u otras GPUs.
- El tiempo de captura del guest (8 h 49 min) indica que la ejecución completa del circuito es extremadamente lenta para uso interactivo.
- El padding neutro en tensores ampliados implica que parte de los 11.840 millones de elementos del GGUF no son parámetros de lenguaje útiles; el conteo del Hub no debe interpretarse como tamaño efectivo del modelo.
- Riesgo de alucinación del host Bonsai 2 4B: no evaluado en la información disponible.
- Idiomas soportados no documentados; la única salida verificada es en inglés.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base y el código QwenPU pueden tener condiciones propias que deben revisarse por separado.
- Dependencia de binarios concretos de Prism (b12128) y de un commit fijado de QwenPU; cambios de versión pueden romper la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/millrace-ai/qwenpu-bonsai-4b-stock-prism
- GGUF del checkpoint: https://huggingface.co/millrace-ai/qwenpu-bonsai-4b-stock-prism/resolve/main/Bonsai-2-4B-PQ2_0-QwenPU-Stock-Prism.gguf
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- GGUF base fijado: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf/blob/50ebba61be85e5be07e8083db468ace0fc1bac43/Ternary-Bonsai-2-4B-PQ2_0.gguf
- Preprint v1 y artefactos de reproducción: https://research.millrace.ai/bonsai-qwenpu/
- Repositorio QwenPU: https://github.com/divagr18/QwenPU
- Commit fijado de QwenPU: https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md
- Release de Prism llama.cpp: https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896
- Microsoft Visual C++ x64 Redistributable: https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist

# lube8163/Muse-Glimmer-1.5-30B-DFlash2-JA-Volta-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-JA-Volta-GGUF es un modelo borrador (draft model) para decodificación especulativa, derivado del borrador oficial de Meta `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` y ajustado para japonés por el usuario lube8163. No es un modelo conversacional autónomo: propone tokens que un modelo objetivo (el Muse-Glimmer-1.5-30B de Meta en INT4-Q4_K) acepta o rechaza, y requiere el motor de inferencia MuseChat Volta para funcionar.

El artefacto pesa 2.177.221.120 bytes (unos 2,2 GB) y su cabeza de salida está cuantizada en Q8_0, con una proyección selectora de 6.656 × 512 y actualizaciones en cinco capas. El vocabulario del borrador mapea 40.960 filas distintas al vocabulario objetivo mediante un índice I32; 8.371 de esos IDs caen fuera de los primeros 131.072 IDs del objetivo. La última fase de entrenamiento usó 5.435 ejemplos de entrenamiento y 137 de validación, con 5.200 ejemplos añadidos del dataset LLM-jp Magpie.

Su relevancia es acotada pero concreta: mejora la velocidad de decodificación en japonés sobre una única V100 PCIe de 32 GB, pasando de 70,41 a 75,03 tokens/s en modo estándar y de 89,65 a 102,40 tokens/s en modo aproximado, según las mediciones del propio autor. No es compatible de forma directa con llama.cpp estándar ni con otros clientes GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa (draft model) derivado de DFlash-2; detalles internos de la arquitectura no disponibles |
| Parametros totales | 3.046.534.400 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como límite propio; el benchmark usa una asignación de contexto de 114.688 tokens en el motor |
| Tipos de cuantizacion | GGUF; cabeza de salida en Q8_0; modelo objetivo asociado en INT4-Q4_K |
| Idiomas soportados | ja (japonés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`ja-dflash2.gguf`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa, no un transformer generativo completo. Hereda la estructura del borrador oficial de Meta y la modifica: usa un vocabulario de borrador de 40.960 filas mapeadas al vocabulario objetivo con un índice I32, una cabeza de salida Q8_0, una proyección selectora de 6.656 × 512 y actualizaciones en cinco capas. El vocabulario objetivo no se modifica.

El entrenamiento se realizó en cuatro épocas con 22.660 actualizaciones sobre una H100 NVL, con 5.435 ejemplos de entrenamiento y 137 de validación. Las fuentes incluyen tareas sintéticas previas en japonés, salidas de profesor y 5.200 ejemplos añadidos de LLM-jp Magpie (`llm-jp/magpie-sft-v1.0`). El profesor INT4 proporcionó características ocultas y distribuciones top-64. En la fase final se entrenaron 28.726.016 parámetros. No se indica si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa en japonés.
- Aceleración de la decodificación del modelo objetivo Muse-Glimmer-1.5-30B en INT4-Q4_K.
- Soporte de modo aproximado, que relaja la aceptación de tokens y puede alterar las respuestas.
- Integración con el motor MuseChat Volta (Windows, CUDA 12.9) y con el flujo de Setup.cmd de la release oficial.
- No realiza conversación por sí solo; no es un modelo de chat autónomo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso propias del borrador.
- Multilingüismo limitado al japonés según los metadatos (`language: ja`).

## Casos de uso

- Aceleración de chat en japonés sobre GPU antigua: desplegar el borrador junto al objetivo Muse-Glimmer-1.5-30B en una V100 PCIe de 32 GB para elevar el throughput de decodificación de 70,41 a 75,03 tokens/s en modo estándar, según la medición del autor.
- Servicio de inferencia de baja concurrencia: el benchmark se hizo con una petición a la vez y ocho primeros turnos en japonés, por lo que encaja en escenarios de un solo usuario o baja concurrencia donde importa la latencia percibida.
- Modo aproximado para prototipado: usar el modo aproximado (102,40 tokens/s en decodificación, 95,65 tokens/s incluyendo procesamiento de entrada) en entornos de prueba donde se tolera que las respuestas cambien.
- Evaluación de decodificación especulativa: reproducir los datos por petición publicados en el repositorio del motor para comparar el borrador oficial con el ajustado en japonés.
- Integración en pipelines de chat con contexto largo: el benchmark asigna 114.688 tokens de contexto, lo que permite probar conversaciones de contexto amplio con el motor MuseChat Volta.
- Investigación sobre borradores ajustados: reutilizar el código de entrenamiento y las limitaciones documentadas para estudiar el ajuste de borradores de decodificación especulativa en otros idiomas.

## Benchmarks y rendimiento

Medición del autor en una única V100 PCIe de 32 GB, motor de la release de Windows, una petición a la vez, ocho primeros turnos en japonés, temperatura 1, asignación de contexto de 114.688. Las tasas de decodificación están agregadas sobre las ocho respuestas y excluyen el procesamiento del prompt y el primer token generado de cada respuesta. "Low" incluye tokens de razonamiento generados; "Off" comienza en la respuesta mediante un prefijo de asistente.

| Modo | Borrador oficial (tokens/s) | Borrador japonés (tokens/s) |
|---|---:|---:|
| Standard / Low | 70,41 | 75,03 |
| Standard / Off | 67,56 | 75,41 |
| Approximate / Off | 89,65 | 102,40 |

Incluyendo el procesamiento de entrada, el modo aproximado con el borrador japonés alcanzó 95,65 tokens/s. Cinco de las ocho respuestas superaron los 100 tokens/s durante la decodificación. El autor advierte que esta prueba pequeña no establece calidad general, velocidad en contexto largo ni mejoras independientes del hardware. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador pesa unos 2,2 GB en disco; la VRAM total depende del modelo objetivo Muse-Glimmer-1.5-30B en INT4-Q4_K y del motor, no disponible como cifra exacta.
- GPU recomendadas: el autor probó una V100 PCIe de 32 GB; el entrenamiento se hizo en una H100 NVL.
- Cabe en GPU de consumo: no disponible; no se documentan pruebas en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: motor MuseChat Volta (Windows, CUDA 12.9) y release con Setup.cmd; no es compatible de forma directa con llama.cpp estándar ni con otros clientes GGUF.
- Latencia y throughput: 75,03 tokens/s en modo estándar y 102,40 tokens/s en modo aproximado durante la decodificación en la V100 PCIe de 32 GB, con una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Borrador japonés (este modelo) | 3.046.534.400 | no disponible (benchmark a 114.688) | 75,03 / 102,40 tokens/s (Standard / Approximate) | apache-2.0 | GGUF en Hugging Face, requiere MuseChat Volta |
| Borrador oficial de Meta (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`) | no disponible | no disponible | 70,41 / 89,65 tokens/s (Standard / Approximate) | no disponible | GGUF en Hugging Face, revisión 916bf4e6737f6e99751310a7d4c569f21da516aa |
| Modelo objetivo Muse-Glimmer-1.5-30B (INT4-Q4_K) | no disponible | no disponible | no aplica (es el objetivo) | no disponible | GGUF en Hugging Face |

No se dispone de datos de otros borradores de decodificación especulativa comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: sin el modelo objetivo y el motor MuseChat Volta no puede generar respuestas.
- No hay compatibilidad directa con llama.cpp estándar ni con otros clientes GGUF; el autor no reclama compatibilidad de sustitución directa.
- El modo aproximado relaja la aceptación de tokens y puede cambiar las respuestas.
- Las respuestas pueden repetirse, ignorar instrucciones o contener errores factuales y de cálculo, según el propio autor.
- El benchmark es pequeño (ocho primeros turnos en japonés, una petición a la vez) y no establece calidad general, velocidad en contexto largo ni mejoras independientes del hardware.
- El vocabulario del borrador mapea 40.960 filas al objetivo; 8.371 IDs caen fuera de los primeros 131.072 IDs del vocabulario objetivo, lo que exige el mapeo por índice I32 del motor.
- El nombre interno GGUF heredado se parece al original de Meta; debe verificarse el SHA-256 `c237e40eae555e6522dadb23eb07edc32e61aa281a648c778f1d63815a1667fa`.
- El motor relacionado tiene términos de licencia separados de la licencia Apache 2.0 del borrador.
- Solo se documenta japonés como idioma soportado.
- La inferencia se probó únicamente en Windows con CUDA 12.9 sobre una V100; no hay datos de otras plataformas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-20).

## Enlaces

- Hugging Face: https://huggingface.co/lube8163/Muse-Glimmer-1.5-30B-DFlash2-JA-Volta-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Revisión del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Motor MuseChat Volta: https://github.com/lube8163-lab/MuseChat-Volta
- Release Windows v1.0.0: https://github.com/lube8163-lab/MuseChat-Volta/releases/tag/v1.0.0
- Prompts y datos por petición: https://github.com/lube8163-lab/MuseChat-Volta/tree/v1.0.0/bench
- Evaluación: https://github.com/lube8163-lab/MuseChat-Volta/blob/v1.0.0/docs/BENCHMARK.md
- Código de entrenamiento y limitaciones: https://github.com/lube8163-lab/MuseChat-Volta/tree/v1.0.0/training
- Dataset LLM-jp Magpie: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0/tree/4f949e18cfa01d99abe6f92e5629157d69737e6d

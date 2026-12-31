# AXERA-TECH/MiniCPM-OCR-1.0-AX650-llama.cpp

## Resumen

MiniCPM-OCR-1.0-AX650-llama.cpp es una adaptación de MiniCPM-OCR-1.0, el modelo multimodal de reconocimiento óptico de caracteres y análisis de documentos desarrollado por OpenBMB, portada por AXERA-TECH para ejecutarse íntegramente en la NPU de los SoC Axera AX650 y AX650N mediante el backend genérico `ggml-axera` de llama.cpp. El paquete incluye pesos GGUF estándar de la comunidad (modelo principal en Q8_0 de 774 MiB y codificador visual F16 de 859 MiB), binarios ARM64 para la placa y scripts de arranque.

El modelo resuelve la conversión de imágenes de documentos, tablas y texto de escena en Markdown o texto estructurado, un caso de uso habitual en digitalización de archivos, extracción de datos de facturas y OCR embebido en dispositivos. Su relevancia radica en que demuestra una ejecución 100 % en NPU sin retroceso a CPU, con un pico de memoria CMM de 1.505,2 MiB y velocidad de decodificación sostenida de entre 22 y 24 tokens por segundo, lo que permite desplegarlo en hardware de borde de bajo consumo.

Los datos publicados por el autor indican 752.167.744 parámetros de pesos, una ventana de contexto operativa de 8K tokens y soporte de los idiomas chino e inglés. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (modelo de lenguaje MiniCPM + codificador visual 4×), ejecutada con llama.cpp / ggml-axera |
| Parametros totales | 752.167.744 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (configuración `-c 8192` documentada) |
| Tipos de cuantizacion | Q8_0 en el modelo principal; F16 en el codificador visual `mmproj` (con opción `AX650_VIT_INT8=1` para el ViT en la NPU) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo es de tipo multimodal image-text-to-text: un modelo de lenguaje de la familia MiniCPM se combina con un codificador visual que proyecta la imagen al espacio de tokens del texto. El repositorio no documenta la arquitectura interna del modelo base, por lo que datos como el tipo exacto de atención, el uso de decodificación especulativa o el número de capas no están disponibles. La adaptación de AXERA-TECH añade el backend `ggml-axera` (build `e0501bdf3`) para la ejecución completa en la NPU de los AX650/AX650N, con un modo de precisión reducida para el ViT (`AX650_VIT_INT8=1`, activo por defecto) que el autor presenta como equivalente en exactitud al modo de 12 bits.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El control para el contexto de visión está definido por el propio pipeline: en torno a 1.813–1.826 tokens de prompt para imágenes de 960×1100 y para una imagen de escena de tipo bus.

## Capacidades

- Generación de texto y OCR sobre imágenes de documentos, tablas y texto de escena.
- Conversión de documentos a Markdown, incluidas tablas 4×4 según los resultados publicados por el autor.
- Conversación multi-turno (pipeline `conversational` y compatibilidad con endpoints).
- Servicio compatible con OpenAI mediante `llama-server` en el puerto 8080.
- Extracción de texto en chino e inglés.
- Ejecución 100 % en NPU sobre AX650/AX650N, sin retroceso a CPU.
- Modo de precisión de visión configurable (INT8 del ViT o 12 bits) y modo texto puro sin codificador visual (`VISION=0`).
- No se documentan capacidades de tool calling, agentes, visión general más allá del OCR, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Digitalización de archivos y documentos: conversión de páginas escaneadas a Markdown limpio mediante `sh run.sh -i document.png ...`, aprovechando la salida en texto estructurado y la ventana de 8K tokens.
- Extracción de tablas para contabilidad o facturación: las pruebas publicadas muestran una reconstrucción exacta de una tabla 4×4, adecuada para volcar celdas a sistemas ERP.
- Atención en aplicaciones de borde: integración del endpoint compatible con OpenAI en un servicio local de la placa para transcribir formularios sin enviar imágenes a la nube.
- Lectura de texto en escena y matrículas o rotulación: el ejemplo de escena urbana con texto `EMT MADRID` y rótulos de vehículo demuestra su utilidad en logística y control de flota.
- Procesamiento por lotes en dispositivos de bajo consumo: con 22–24 tok/s de decodificación y 1,5 GiB de pico de CMM, es viable en placas de 4 GiB sin GPU dedicada.
- Servicios de accesibilidad: descripción y transcripción de documentos y carteles en un dispositivo de sobremesa con placa AX650.
- Verificación documental en campo: extracción de campos de formularios e informes para comparar con bases de datos internas.

## Benchmarks y rendimiento

Los datos siguientes proceden de las mediciones publicadas por el autor en AX650N (4 GiB CMM, Q8_0 + `mmproj-model-f16-4x.gguf`, build `e0501bdf3`). No hay comparaciones con otros modelos en la información disponible.

| Prueba | Resultado |
|---|---|
| `llama-bench` pp512 | 1.247,3 tok/s |
| `llama-bench` pp2048 | 1.220,3 tok/s |
| `llama-bench` pp4096 | 1.180,0 tok/s |
| `llama-bench` tg128 | 24,27 tok/s |
| Decodificación a 4K de contexto (`tg64`) | 23,48 tok/s (-3,4 % frente a la línea base) |
| Decodificación cerca de 8K (`d7680`) | 22,40 tok/s (-7,8 %) |
| TTFT en OCR de documento (\(`AX650_VIT_INT8=1` ) | 6.197,2 ms |
| Velocidad de generación OCR (documento) | 23,58 tok/s |
| Pico de CMM con visión | 1.505,2 MiB |

| Modo de visión | TTFT (documento) | TTFT (escena) | Pico de CMM | Exactitud OCR |
|---|---|---|---|---|
| `AX650_VIT_INT8=1` | 6.197,2 ms | 6.293,7 ms | 1.505,2 MiB | 100 % exacto en las dos pruebas |
| 12 bits (`AX650_VIT_INT8=0`) | 6.981,0 ms | 7.036,8 ms | 1.733,3 MiB | 100 % exacto en las dos pruebas |

| Prueba | CMM | VmRSS |
|---|---|---|
| Texto puro, `-c 8192`, `-np 1` | 979,6 MiB | 436,8 MiB |

## Requisitos de hardware

- Placa objetivo: Axera AX650 o AX650N, con 4 GiB de CMM recomendados y al menos 2 GiB de memoria del sistema host.
- Almacenamiento: alrededor de 1,7 GiB para modelo, codificador visual y binarios; se sugieren 2,5 GiB libres.
- VRAM: no aplica GPU dedicada; 1.505,2 MiB de CMM en modo OCR y 979,6 MiB en modo texto.
- Compatibilidad con GPU de consumo: no aplica; el paquete está compilado únicamente para ARM64 sobre NPU Axera.
- Despliegue: `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity` incluidos en `bin/`, más los scripts `run.sh` y `bench.sh`. Al detener el servicio con SIGINT se liberan CMM y NPU.
- Latencia y rendimiento: TTFT de aproximadamente 6,2–6,3 s con visión y 22–24 tok/s de decodificación; en texto puro, 1.180–1.247 tok/s en prefill.

## Comparativa con modelos similares

No hay datos de benchmarks de modelos comparables en la información disponible, por lo que la comparativa se limita a las variantes del mismo modelo.

| Modelo | Parámetros | Contexto | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-OCR-1.0-AX650-llama.cpp | 752,2 M | 8K (configurada) | NPU Axera AX650/AX650N | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM-OCR-1.0 (base) | no disponible | no disponible | según backend (no especificado) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo se documentan los idiomas chino e inglés; el comportamiento en español u otros idiomas no está medido y no debería asumirse.
- El paquete está específicamente compilado para AX650/AX650N en ARM64; no funcionará en x86, CUDA ni en otras NPU sin recompilación.
- Las afirmaciones de exactitud del 100 % proceden de dos imágenes de prueba del autor y no de un conjunto de validación extenso.
- Riesgo de alucinación en texto pequeño, manuscritos o imágenes de baja resolución no evaluado; no hay benchmarks públicos de precisión.
- El uso de `AX650_VIT_INT8=1` (por defecto) es una aproximación; el autor lo declara sin pérdida, pero no se han publicado curvas de exactitud frente a 12 bits en muestras amplias.
- La parada abrupta del proceso puede dejar recursos de NPU y CMM sin liberar; se recomienda usar SIGINT.
- Los sesgos del modelo base no están documentados en esta ficha; heredarán los de MiniCPM-OCR-1.0 y su dataset de entrenamiento.
- Licencia Apache-2.0: permite uso comercial y modificación, pero exige mantener avisos de copyright y el archivo LICENSE.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/AXERA-TECH/MiniCPM-OCR-1.0-AX650-llama.cpp)
- [Modelo base: openbmb/MiniCPM-OCR-1.0](https://huggingface.co/openbmb/MiniCPM-OCR-1.0)
- [Licencia Apache-2.0 en el repositorio](https://huggingface.co/AXERA-TECH/MiniCPM-OCR-1.0-AX650-llama.cpp/blob/main/LICENSE)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.

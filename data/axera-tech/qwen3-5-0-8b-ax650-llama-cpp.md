# AXERA-TECH/Qwen3.5-0.8B-AX650-llama.cpp

## Resumen

AXERA-TECH/Qwen3.5-0.8B-AX650-llama.cpp es un paquete de despliegue listo para usar que permite ejecutar el modelo multimodal Qwen3.5-0.8B (0,77 mil millones de parámetros) sobre las placas de desarrollo AX650 y AX650N de Axera, utilizando llama.cpp con el backend NPU ggml-axera. Incluye pesos GGUF en cuantización Q8_0 (795 MiB), un codificador visual multimodal en BF16 (198 MiB), binarios ARM64 precompilados (llama-server, llama-cli, llama-mtmd-cli, llama-bench y llama-perplexity) y scripts de arranque y benchmark.

El problema que resuelve es la ejecución local y eficiente de un modelo de visión-lenguaje de pequeño tamaño en hardware de borde con NPU, sin dependencia de la CPU: según la model card, la inferencia se ejecuta al 100 % en la NPU, sin retorno a CPU, con 8K de contexto, comprensión de imagen y texto y servicio OpenAI-compatible de 2 vías concurrentes. Es relevante porque demuestra una adaptación "day-0" del formato GGUF estándar a un backend NPU genérico, lo que simplifica el despliegue de modelos Qwen3.5 en dispositivos embebidos con 4 GiB de memoria CMM.

La arquitectura del modelo base combina atención lineal Gated DeltaNet con atención completa Gated Attention y un codificador visual nativo. La licencia es Apache-2.0, heredada del modelo Qwen/Qwen3.5-0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention (atención completa) + codificador visual nativo |
| Parametros totales | 772.845.888 (0,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (8K) |
| Tipos de cuantizacion | Q8_0 (pesos del modelo); BF16 para el codificador visual (mmproj) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (qwen3.5-0.8b-Q8_0.gguf, mmproj-qwen3.5-0.8b-bf16.gguf) |
| Tamano del repositorio | 1,1 GB |
| Pipeline | image-text-to-text |
| Biblioteca | llama.cpp (backend ggml-axera, NPU) |
| Version de binarios | 07e5d5ad6 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida que combina Gated DeltaNet (atención lineal recurrente) con capas de Gated Attention completa, junto con un codificador visual nativo para tareas de imagen y texto. Esta combinación reduce el coste computacional del prefill y mitiga la degradación en contextos largos: según las mediciones de la model card, con 8.192 tokens de contexto el rendimiento de prefill cae un 11,6 % entre 512 y 4.000 tokens, y el de decodificación cae solo un 8,2 % entre 500 y 7.700 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa. El paquete AXERA-TECH no entrena pesos nuevos: redistribuye el modelo base en formato GGUF y aporta el backend NPU ggml-axera para AX650/AX650N, con binarios y scripts que habilitan la inferencia completa en NPU. La cuantización Q8_0 muestra una pérdida mínima frente a la referencia de precisión completa (ratio de perplejidad 0,997× y KLD medio de 0,0014 sobre WikiText-2).

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Comprensión de imagen y texto (OCR de escenas reales, descripción de imágenes).
- Razonamiento y respuesta a preguntas (se menciona el parámetro `enable_thinking` en la API, con las etiquetas think del modelo base).
- Ejecución 100 % en NPU del AX650/AX650N, sin retorno a CPU.
- Servicio compatible con la API de OpenAI (`/v1/chat/completions`).
- Concurrencia de 2 vías en el servidor (`NP=2`).
- Inferencia por línea de comandos con llama-cli, llama-completion y llama-mtmd-cli.
- Modo texto puro desactivando el codificador visual (`VISION=0`).
- Soporte de contextos de hasta 8.192 tokens con degradación medida y acotada.
- Protección ante resoluciones de imagen excesivas (HTTP 400 si un lado supera 128 grupos de patch, 4.096 píxeles).
- No se documenta soporte explícito de tool calling ni de agentes multietapa en la información disponible.

## Casos de uso

- **Atención al cliente en dispositivo de borde**: el servidor OpenAI-compatible de 8K de contexto permite gestionar conversaciones multiturno en local sobre la placa AX650N, con hasta 2 usuarios concurrentes y sin salida a la nube, útil en entornos con requisitos de privacidad.
- **OCR y descripción de imágenes en cámara IP**: con el codificador visual BF16 y `--image-max-tokens 768`, el modelo describe escenas y lee texto en imágenes en ~1,6 s hasta el primer token, adecuado para sistemas de videovigilancia o lectura de carteles en tiempo casi real.
- **Asistente de accesibilidad en kiosko**: la inferencia por CLI (`sh run.sh -i foto.jpg "Describe..."`) o por API permite transcribir y describir contenido visual de forma local en terminales públicas con NPU.
- **Procesamiento documental embebido**: la precisión Q8_0 (PPL 0,998× respecto a CPU) y el tamaño de 795 MiB permiten extraer información de formularios o recibos en dispositivos con 4 GiB de CMM.
- **Validación de imágenes industriales**: la protección de límite de resolución (HTTP 400) y la estabilidad de memoria documentada (sin deriva en cortes continuos) permiten usarlo en inspección visual automática dentro de líneas de producción.
- **Chat de bajo consumo en robótica o electrodomésticos**: el consumo total documentado (980,5 MiB CMM en texto, 1.211 MiB con visión) y el arranque de ~2,6 s con caché en página encajan en sistemas con presupuesto de memoria restringido.
- **Prototipado con API compatible con OpenAI**: permite cambiar entre este despliegue y una API en la nube manteniendo el mismo formato de peticiones, facilitando pruebas comparativas y migraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta mediciones de rendimiento en hardware AX650N:

| Metrica | Valor | Condiciones |
|---|---|---|
| Prefill (512 tokens) | 1.254 tok/s | -c 8192, Q8_0, 100 % NPU |
| Decode (500 tokens) | 24,5 tok/s | -c 8192, Q8_0 |
| Prefill (4.000 tokens) | 1.109 tok/s (-11,6 %) | -c 8192 |
| Decode (7.700 tokens) | 22,5 tok/s (-8,2 %) | -c 8192 |
| KLD medio vs CPU / Q8_0 | 0,0017 | WikiText-2 |
| Ratio PPL vs CPU / Q8_0 | 0,998× | WikiText-2 |
| KLD medio vs precisión completa | 0,0014 | WikiText-2 |
| Ratio PPL vs precisión completa | 0,997× | WikiText-2 |
| Codificación de imagen (ViT) | ~690 ms (628 ms NPU pura) | --image-max-tokens 768 |
| Latencia primer token imagen+texto | 1.638 ms | --image-max-tokens 768 |
| Decode multimodal | 22,3 tok/s | --image-max-tokens 768 |
| Arranque en caliente | 2,62 s (primer token 2,99 s) | Caché de página |
| Arranque en frío | ~5,2 s | - |
| Memoria CMM pico (texto, 8K) | 980,5 MiB | -c 8192 |
| Memoria CMM pico (multimodal, 8K) | 1.211,0 MiB | Visual 219 MiB |

## Requisitos de hardware

- **Placa objetivo**: Axera AX650 o AX650N con 4 GiB de memoria CMM o superior (la model card indica que es "muy holgada" para este modelo).
- **Almacenamiento**: ~1,1 GiB para pesos, codificador visual y binarios; se recomienda reservar al menos 2 GiB libres.
- **VRAM/RAM**: no aplica VRAM; el modelo consume 980,5 MiB de CMM en modo texto y 1.211,0 MiB en modo multimodal, más ~1,1 GiB de RAM del sistema operativo anfitrión.
- **GPU**: no se requiere GPU. La ejecución es 100 % NPU del SoC AX650/AX650N.
- **Despliegue**: llama.cpp con backend ggml-axera (binarios `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench`, `llama-perplexity`, build `07e5d5ad6`) y scripts `run.sh` y `bench.sh`.
- **Latencia y rendimiento**: 22,3–24,5 tok/s de decodificación, 1.254 tok/s de prefill, 1.638 ms hasta el primer token con imagen y ~690 ms de codificación visual.
- **Dependencias del sistema**: únicamente las bibliotecas estándar del sistema en `/soc/lib`; los scripts configuran `LD_LIBRARY_PATH` automáticamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3.5-0.8B-AX650-llama.cpp | 0,77B | 8K | Si (vision + texto) | Apache-2.0 | GGUF + NPU AX650/AX650N |
| Qwen/Qwen3.5-0.8B | 0,77B | no disponible | Si (modelo base) | Apache-2.0 | Pesos estándar del modelo base |
| Otros modelos de 0,8B en GGUF (por ejemplo, familia Qwen 0.5B/0.8B) | ~0,5-0,8B | 32K-128K segun variante | No (texto solo) | Apache-2.0 | llama.cpp en CPU/GPU |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoría en la información proporcionada. La ventaja diferencial de este paquete es la ejecución 100 % en NPU de un modelo multimodal sobre hardware AX650/AX650N, junto con la cuantización Q8_0 casi sin pérdida.

## Limitaciones y advertencias

- **Idiomas**: solo chino e inglés según la model card; no hay soporte documentado de castellano ni otros idiomas.
- **Tamaño reducido**: con 0,77B parámetros el modelo tiene una capacidad de razonamiento limitada y mayor riesgo de alucinación en tareas complejas o de conocimiento amplio; no se han publicado benchmarks que cuantifiquen esta limitación.
- **Hardware específico**: los binarios son ARM64 y dependen de la NPU Axera; no son portables a GPU o CPU. No se indica compatibilidad con otras plataformas Axera distintas de AX650/AX650N.
- **Contexto**: 8K tokens; su uso para documentos muy largos o historiales extensos requiere truncado o sumarización.
- **Límite de resolución de imagen**: las imágenes con un lado superior a 128 grupos de patch (4.096 píxeles) son rechazadas con HTTP 400; además, por encima de ~850 tokens visuales la codificación se ralentiza notablemente.
- **Sesgos**: no se documentan análisis de sesgos; el modelo base Qwen3.5 puede reflejar sesgos de sus datos de entrenamiento (no detallados).
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo se redistribuye sin el detalle del entrenamiento ni documentación de seguridad; conviene revisar las condiciones del modelo base Qwen3.5-0.8B.
- **Modo de razonamiento**: la API expone `enable_thinking`; si se activa, el consumo de tokens y la latencia aumentan (las etiquetas think del modelo base aparecen en la plantilla de conversación).
- **Producción**: la model card recomienda detener el servidor con `Ctrl+C` (SIGINT) para liberar correctamente los recursos NPU y la memoria CMM; no hacerlo puede dejar recursos retenidos.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-0.8B-AX650-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

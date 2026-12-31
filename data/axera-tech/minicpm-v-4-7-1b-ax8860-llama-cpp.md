# AXERA-TECH/MiniCPM-V-4.7-1B-AX8860-llama.cpp

## Resumen
MiniCPM-V-4.7-1B es un modelo multimodal de 1B de parámetros desarrollado por OpenBMB, en la familia MiniCPM-V, con una arquitectura híbrida de atención lineal y atención completa, acompañado de un codificador visual SigLIP-SO400M con compresión temprana jerárquica. Esta distribución concreta, publicada por AXERA-TECH, adapta los pesos originales a GGUF para ejecutarse íntegramente en la NPU de las placas AX8860 y AX8860P mediante llama.cpp con el backend ggml-axera.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo multimodal en hardware de borde con aceleración NPU al 100 %, sin fallback a CPU, alcanzando velocidades de decodificación de hasta 210 t/s en Q4_K_M con 4 núcleos y de 300 t/s con decodificación especulativa DSpark. Incluye además soporte de compresión de tokens visuales de 16× y 4×, modo estándar y modo thinking, y compatibilidad con la API de OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida de atención lineal y atención completa (transformer multimodal); codificador visual SigLIP-SO400M con compresión temprana jerárquica; pesos en formato GGUF para llama.cpp/ggml-axera |
| Parámetros totales | 1B (según la nomenclatura del modelo base; el recuento sin verificar del repositorio no permite inferir el tamaño real) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (se reportan pruebas con prefill de 4096 tokens sin especificar límite máximo) |
| Tipos de cuantización | Q4_K_M (4-bit, 630 MiB) y Q8_0 (8-bit, 1.021 MiB); codificador visual en F16 (16× y 4×); pesos DSpark en F16; opción de 4-bit hardware NVFP4 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base MiniCPM-V-4.7-1B combina una red troncal de 1B con arquitectura híbrida de atención lineal y atención completa, junto con un codificador visual SigLIP-SO400M de 27 capas que aplica compresión temprana jerárquica de tokens visuales en dos relaciones: 16× y 4×. La compresión 16× reduce los tokens visuales a una cuarta parte respecto a la 4×, lo que es adecuado para vídeo o múltiples imágenes, mientras que la 4× conserva más detalle para OCR denso y documentos.

La distribución de AXERA-TECH no modifica la arquitectura: convierte los pesos a GGUF y añade binarios ARM64 compilados con el backend ggml-axera (versión 72c2dc2c7) para ejecución íntegra en la NPU. Se ofrece también una variante con plantilla de razonamiento (modo thinking) y pesos de borrador DSpark para decodificación especulativa con `n_max=7`. No se dispone de datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y respuesta conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) con OCR sobre escenas reales, según pruebas publicadas con la imagen `bus.jpg`.
- Compresión visual configurable: 16× para eficiencia o 4× para detalle fino.
- Modo thinking: la plantilla alternativa permite generar el proceso de razonamiento antes de la respuesta (se recomienda aumentar `max_tokens`).
- Decodificación especulativa DSpark para acelerar generación en matemáticas y código (hasta 2,11× en Math).
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`) con contenido multimodal base64.
- Ejecución multihilo en NPU con afinidad configurable (`AXERA_CORES=1|2|4`, `AXERA_AFFINITY`).
- Idiomas: inglés y chino.
- No se menciona soporte de tool calling ni de agentes en la información disponible.

## Casos de uso
- OCR en cámaras de vigilancia o placas de borde: el modelo puede leer texto en escenas reales (por ejemplo, cartelería en una imagen de autobús) con latencias de 1,4 a 1,6 s por imagen de 7 cortes, lo que permite procesar flujos de vídeo cortos sin servidor externo.
- Asistencia en movilidad o robótica de bajo consumo: al ejecutarse íntegramente en la NPU de la placa AX8860, encaja en dispositivos con restricciones de potencia y sin GPU dedicada, atendiendo consultas sobre el entorno captado por cámara.
- Servicio local compatible con OpenAI para equipos de desarrollo: el uso de `llama-server` en el puerto 8080 permite sustituir endpoints en la nube por una instancia local sin cambiar el código cliente.
- Clasificación y descripción de documentos en 4×: la variante de mayor detalle está pensada para OCR denso y extracción de información de recibos, formularios o páginas impresas en un contexto de borde.
- Aceleración de razonamiento matemático en entornos embebidos: con DSpark activado se logran 300 t/s en problemas de Math, útil para tutores o verificadores de cálculos en dispositivos sin conexión.
- Generación de código asistida en modo offline: con DSpark en escenarios de código (224,85 t/s, 1,57×) se obtiene una alternativa local para autocompletar o explicar fragmentos sin enviar datos a la nube.
- Evaluación de modelos multimodales en laboratorio: los scripts `bench.sh` y las binarias de `llama-bench` permiten reproducir métricas de prefill y decode en la propia placa para comparar configuraciones de cuantización y número de núcleos.

## Benchmarks y rendimiento

Resultados medidos en placa AX8860P (build `72c2dc2c7`, en caliente, ejecución 100 % NPU):

| Escenario | Configuración | Resultado |
|---|---|---|
| Texto Q4_K_M, 4 núcleos | Prefill 512 / Prefill 4096 / Decode 128 | 12.747,5 t/s / 21.412,7 t/s / 210,44 t/s |
| Texto Q8_0, 4 núcleos | Prefill 512 / Prefill 4096 / Decode 128 | 10.915,3 t/s / 18.342,4 t/s / 172,88 t/s |
| Texto Q8_0, 2 núcleos | Decode 128 | 105,15 t/s |
| Texto Q8_0, 1 núcleo | Decode 128 | 60,27 t/s |
| DSpark Math (n_max=7) | Generación | 300,32 t/s (2,11×, mean_len 5,02) |
| DSpark Code (n_max=7) | Generación | 224,85 t/s (1,57×, mean_len 3,76) |
| Visión 16× Q4_K_M | 448×448, 1 corte | 370,0 ms |
| Visión 16× Q4_K_M | bus.jpg, 7 cortes | 1.592,0 ms |
| Visión 4× Q4_K_M | 448×448, 1 corte | 319,3 ms |
| Visión 4× Q4_K_M | bus.jpg, 7 cortes | 1.398,8 ms |

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores miden exclusivamente rendimiento de inferencia en la placa.

## Requisitos de hardware
- Plataforma obligatoria: placa AX8860 o AX8860P con SDK V0.9.0 o superior; los binarios son ARM64 y están compilados para el backend ggml-axera.
- Memoria: los pesos principales ocupan 630 MiB (Q4_K_M) o 1.021 MiB (Q8_0); el codificador visual añade 1,03 GiB (16×) o 859 MiB (4×); el borrador DSpark suma 418 MiB. El tamaño del repositorio (26,7 GB) incluye binarios y variantes, no la huella en ejecución.
- No requiere GPU externa; la inferencia corre en la NPU. No se especifica el uso de memoria del sistema (CMM) durante la ejecución, aunque la model card exige liberarla al parar el servicio con SIGINT.
- Despliegue: `llama-server` (API compatible con OpenAI), `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity`, todos en `bin/`. Scripts `run.sh` y `bench.sh` para lanzar servicio, DSpark, visión 4×/16×, modo thinking y afinidad de núcleos.
- Decodificación escalonada: 4 núcleos → 172,88 t/s (Q8_0); 2 núcleos → 105,15 t/s; 1 núcleo → 60,27 t/s. La latencia por token en Q4_K_M a 4 núcleos es de aproximadamente 4,75 ms.
- No está soportado en vLLM, Ollama ni TGI según la información disponible; el flujo depende del backend ggml-axera y de la SDK del fabricante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma objetivo | Notas |
|---|---|---|---|---|---|
| AXERA-TECH/MiniCPM-V-4.7-1B-AX8860-llama.cpp (este) | 1B | No disponible | Apache-2.0 | NPU AX8860/AX8860P | GGUF + ggml-axera; 210 t/s en Q4_K_M; 100 % NPU |
| openbmb/MiniCPM-V-4.7-1B (base) | 1B | No disponible | Apache-2.0 | GPU/CPU genérica | Modelo original; sin adaptación a NPU AXERA |
| Otros modelos multimodales pequeñas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos suficientes en la información proporcionada |

## Limitaciones y advertencias
- Soporte lingüístico limitado a inglés y chino; no se garantiza rendimiento en castellano ni en otros idiomas.
- Uso restringido al hardware AX8860/AX8860P: los binarios incluidos son ARM64 con backend ggml-axera, por lo que no funcionan en x86 ni en GPUs convencionales sin compilación adicional.
- El recuento de parámetros del repositorio está sin verificar; el tamaño real de los pesos debe tomarse de los archivos GGUF (630 MiB y 1.021 MiB), no de la etiqueta "1B".
- Riesgo de alucinación inherente a modelos de 1B y a tareas de OCR: la propia model card recomienda validar la salida en aplicaciones críticas.
- No hay información sobre sesgos del modelo; conviene auditar en dominios sensibles.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias de la SDK de AXERA y los binarios propietarios asociados deben revisarse por separado.
- El modo thinking puede aumentar notablemente el consumo de tokens generados; se recomienda ajustar `max_tokens` y medir latencia antes de producción.
- La primera ejecución compila y cachea kernels en `AXERA_CACHE_DIR`; sin ese directorio persistente, cada arranque incurre en compilación.
- La memoria CMM de la NPU debe liberarse correctamente (Ctrl+C / SIGINT); un cierre abrupto puede dejar recursos ocupados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM-V-4.7-1B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Repositorio llama.cpp: no disponible en la información proporcionada
- Papers, blogs y demos: no disponible en la información proporcionada

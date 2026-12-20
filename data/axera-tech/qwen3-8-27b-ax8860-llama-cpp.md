# AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp es una cuantización en formato GGUF (MXFP4) del modelo multimodal Qwen3.8-27B de Qwen, publicada por Axera Semiconductor (AXERA-TECH) y optimizada para ejecutarse sobre la NPU de su SoC AX8860 mediante la librería llama.cpp con el backend ggml-axera. El paquete incluye pesos principales, un codificador visual separado (mmproj) y scripts de arranque para inferencia de texto e imagen, servidor compatible con OpenAI y decodificación especulativa opcional (MTP y DFlash2).

El modelo base Qwen3.8-27B es un transformer multimodal de 27.000 millones de parámetros con soporte de hasta 256k tokens de contexto (262.144 según la model card). Esta variante cuantizada reduce el peso principal a 14,8 GB y añade mecanismos de aceleración propios del hardware AX8860: MTP (single-lane) y DFlash2 (single y multi-concurrencia), que elevan el throughput de decodificación de ~13,8 tokens/s en modo normal a 35,1 tokens/s con MTP y hasta 44,2 tokens/s (pico 59,8 en código) con DFlash2.

Su relevancia radica en que demuestra la viabilidad de servir un modelo multimodal de 27B con contexto largo en un SoC de borde con NPU de 4 núcleos y memoria LPDDR5X-7500, con concurrencia de hasta 8 vías y throughput agregado de 157,5 tokens/s (DFlash2, N=8). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen); backend ggml-axera sobre NPU AX8860 |
| Parametros totales | 27B (modelo base Qwen3.8-27B); metadatos del Hub: 1.924.404.480 parámetros de pesos completos |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (256k); por defecto 16.384 en los scripts |
| Tipos de cuantizacion | MXFP4 (pesos principales, 14,8 GB); mmproj en BF16 |
| Idiomas soportados | zh, en (según tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj GGUF para el codificador visual |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que acepta entradas de texto e imagen (pipeline image-text-to-text). Esta variante no reentrena el modelo: aplica cuantización MXFP4 a los pesos del target y separa el codificador visual en un archivo mmproj en BF16, de modo que la NPU del AX8860 ejecuta el decodificador de texto en precisión MXFP4 mientras el ViT procesa las imágenes.

Sobre llama.cpp con el backend ggml-axera se añaden dos mecanismos de decodificación especulativa: MTP (multi-token prediction, solo en modo single-lane, NP=1) y DFlash2 (drafting especulativo con `block_size=8` y `--spec-draft-n-max 7`, soportado en single y multi-concurrencia hasta 8 vías). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional en chino e inglés.
- Comprensión de imágenes (image-text-to-text) mediante el codificador visual incluido.
- Generación de código, resolución de matemáticas y formateo de tablas Markdown (los escenarios de benchmark cubren code, maths, table, translation, essay y story).
- Servidor compatible con la API de OpenAI (`run.sh -s 8080`).
- Multi-concurrencia de hasta 8 vías (`-np 1..8`) con contexto configurable por vía (por ejemplo, 16.384 celdas con NP=4).
- Decodificación especulativa opcional: MTP (single-lane) y DFlash2 (single y multi-concurrencia).
- Contexto largo de hasta 256k tokens (`CTX=131072` y superiores configurables).
- No se indica soporte de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Atención al cliente en el borde: con hasta 256k tokens de contexto y hasta 8 vías concurrentes, el modelo puede gestionar conversaciones multi-turno con historial extenso en un SoC local, reduciendo la dependencia de la nube.
- Asistente multimodal en dispositivos: el pipeline image-text-to-text permite describir imágenes, extraer texto de capturas o responder preguntas sobre fotos; los benchmarks reportan 4 imágenes concurrentes con 0 errores a 25,2 tokens/s E2E.
- Generación de código asistida en local: en modo DFlash2 alcanza hasta 59,8 tokens/s en tareas de código (Fibonacci) y 38,4 tokens/s de media en el escenario code, adecuado para autocompletado y generación de funciones en entornos sin conexión.
- Traducción automática chino-inglés: el escenario translation logra 44,2 tokens/s con DFlash2 (3,23x sobre el modo normal), lo que hace viable traducir documentos largos en el dispositivo.
- Procesamiento de documentos con contexto largo: con `CTX=131072` o 256k tokens puede resumir o consultar documentos extensos en una sola pasada; el prefill de 3.908 tokens tarda 3,10 s (1.262 tokens/s).
- Servicio de inferencia local compatible con OpenAI: `run.sh -s 8080` expone un endpoint OpenAI-compatible que se integra con clientes y frameworks existentes sin cambios de código.
- Análisis de matemáticas y tablas: los escenarios maths (42,4 tokens/s con DFlash2) y table (36,2 tokens/s) cubren tareas de cálculo y formateo estructurado.

## Benchmarks y rendimiento

Plataforma de prueba: AX8860 (NPU de 4 núcleos, LPDDR5X-7500, SDK V0.11.0_20261211160211). Unidades en tokens/s; hasta 256 tokens generados por prueba, decodificación greedy salvo indicación.

| Escenario | Normal | MTP | DFlash2 | Aceleración DFlash2 |
|---|---:|---:|---:|---:|
| Código | 13,9 | 35,1 | 38,4 | 2,76x |
| Traducción | 13,7 | 28,6 | 44,2 | 3,23x |
| Tabla Markdown | 13,8 | 31,0 | 36,2 | 2,62x |
| Matemáticas | 13,8 | 32,0 | 42,4 | 3,07x |
| Ensayo en chino | 13,7 | 20,6 | 15,7 | 1,15x |
| Historia en inglés | 13,7 | 20,4 | 21,5 | 1,57x |
| Código con muestreo | 13,7 | 29,0 | 28,7 | 2,09x |
| Ensayo en chino con muestreo | 13,7 | 20,0 | 12,4 | 0,91x |

| Métrica global | Valor |
|---|---|
| Decode normal | 13,8–14,2 tokens/s |
| Decode con MTP | hasta 35,1 tokens/s (2,52x) |
| Decode con DFlash2 (media 6 clases greedy) | 33,1 tokens/s; pico 44,2 en translation; 59,8 en código single-lane (4,3x) |
| Prefill 4k | 1.262 tokens/s (3.908 tokens en 3,10 s) |
| Prompt 4k con MTP | 13,5 → 20,8 tokens/s (1,54x, accepted 32/90) |

| Concurrencia (decode normal, -np 8) | Por usuario | Agregado | Paso |
|---|---:|---:|---:|
| N=1 | 11,2 | 11,2 | 89 ms |
| N=2 | 10,9 | 21,8 | 92 ms |
| N=4 | 10,1 | 40,4 | 99 ms |
| N=8 | 8,9 | 70,9 | 113 ms |

| DFlash2 multi-concurrencia | Por usuario | Agregado | E2E |
|---|---:|---:|---:|
| N=1 código | 59,8 | 59,8 | 55,0 |
| N=2 código | 42,1 | 84,2 | 77,2 |
| N=4 código | 37,4 | 149,5 | 133,6 |
| N=8 código | 19,7 | 157,5 | 136,9 |
| N=4 heterogéneo (código/mates/prosa) | — | — | 59,6 |
| N=8 heterogéneo | 16,9 | 134,9 | 78,2 |
| N=4 mixto 2IMG+2TXT | — | — | 34,5 |
| N=4 4 imágenes concurrentes | — | — | 25,2 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores miden throughput de inferencia, no calidad de respuesta.

## Requisitos de hardware

- Hardware objetivo: SoC Axera AX8860 con NPU de 4 núcleos y LPDDR5X-7500; requiere SDK V0.5.1 o superior (probado con V0.11.0_20261211160211).
- Peso principal en disco: 14,8 GB (`qwen3.8-27b-mxfp4.gguf`, md5 32f5a603d4f75edb16ccf7ff3a35bdd6); el repositorio completo ocupa 21,9 GB incluyendo mmproj y scripts.
- No se indica la VRAM o memoria necesaria para inferencia en GPU convencional; el despliegue documentado es exclusivamente sobre NPU AX8860.
- No es un modelo ejecutable en GPU de consumo (RTX 4090, etc.) según la documentación proporcionada: no se ofrecen pesos alternativos ni instrucciones para CUDA/ROCm.
- Opciones de despliegue: llama.cpp con backend ggml-axera; servidor OpenAI-compatible integrado (`run.sh -s 8080`); scripts `run.sh` y `bench.sh`.
- Throughput estimado en AX8860: 13,8–14,2 tokens/s en decode normal; 35,1 con MTP; hasta 59,8 en código con DFlash2; 157,5 tokens/s agregados con DFlash2 y N=8; prefill de 1.262 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-27B-AX8860-llama.cpp (esta ficha) | 27B (MXFP4) | hasta 256k | Sí (texto + imagen) | Apache 2.0 | NPU AX8860, llama.cpp |
| Qwen/Qwen3.8-27B (modelo base) | 27B | hasta 256k (según model card) | Sí | Apache 2.0 | GPU/CPU según soporte del modelo base |
| Otras cuantizaciones GGUF de Qwen3.8-27B | 27B | hasta 256k | Sí | Apache 2.0 | llama.cpp en CPU/GPU (no verificado en la información disponible) |

No se dispone de datos de rendimiento comparativo con otras alternativas de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada; la comparativa se limita a parámetros, contexto, licencia y plataforma de despliegue.

## Limitaciones y advertencias

- Dependencia de hardware: solo se documenta ejecución en NPU AX8860 con SDK V0.5.1+; no hay instrucciones ni garantías para GPU o CPU convencionales.
- Los archivos descargados de Hugging Face no tienen permisos de ejecución; deben invocarse con `sh`.
- MTP solo funciona en modo single-lane (NP=1); DFlash2 en ensayo en chino con muestreo rinde por debajo del modo normal (12,4 frente a 13,7 tokens/s, 0,91x), por lo que la aceleración depende del tipo de contenido.
- En cargas heterogéneas de 8 vías el throughput por usuario cae a 16,9 tokens/s y el E2E a 78,2 tokens/s, con menor tasa de aceptación en prosa larga.
- Idiomas soportados limitados a chino e inglés según la model card; no se documenta cobertura de castellano.
- No se indica soporte de tool calling, function calling ni modo thinking; no asumir estas capacidades en producción.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) para esta cuantización.
- La cuantización MXFP4 puede degradar la precisión respecto al modelo base en BF16; no se aportan métricas de calidad comparativas.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3.8-27B.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Axera Semiconductor (web corporativa): https://axera-tech.com/en
- Axera Semiconductor (sobre la empresa): https://www.axera-tech.com/en/about
- llama.cpp (repositorio del runtime): https://github.com/ggml-org/llama.cpp

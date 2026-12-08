# aexol/Qwen4-35B-A3B-HYPERFLARE-TP2

## Resumen

Qwen4-35B-A3B-HYPERFLARE-TP2 es un "core" de ejecución preparado por el usuario aexol para servir el modelo Qwen4-35B-A3B en formato NVFP4 sobre dos GPUs RTX PRO 6000 Blackwell con paralelismo tensorial 2. No se trata de un checkpoint de pesos al uso, sino de un paquete de runtime que contiene los pesos objetivo particionados para TP2, una tabla de "engram" compartida de 20,48 GB, y grafos CUDA, kernels y estado inicial capturados para ambos rangos. Está pensado para cargarse directamente con la herramienta `flare run` de la librería Flare.

El modelo subyacente es Qwen4-35B-A3B, una arquitectura Mixture of Experts que, según los tags, emplea decodificación especulativa mediante MTP (multi-token prediction). El core habilita esta especulación con anchos de borrador de 1 a 6 y capacidad de borrador de 128, y está firmado criptográficamente por la identidad de producción `aexol` (4 firmas verificadas, `development: false`).

Es relevante porque demuestra un flujo de despliegue altamente optimizado para hardware Blackwell, con contexto de 1.048.576 tokens, 8 peticiones concurrentes y métricas de rendimiento medidas sobre el propio core. La licencia es "other" y el idioma declarado es inglés. El repositorio tiene 50 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con decodificación especulativa MTP |
| Parametros totales | 35B (según nombre); 18.173.546 en safetensors de metadatos; no disponible el desglose real del checkpoint base |
| Parametros activos | 3B (según nombre A3B) |
| Longitud de contexto | 1.048.576 tokens (`max_sequence_tokens`) |
| Tipos de cuantizacion | NVFP4 (8-bit según tags), formato base NVFP4 |
| Idiomas soportados | en (inglés) |
| Licencia | other |
| Formato de pesos | safetensors + payload propietario Flare (`weights/tp2/rank-0`, `rank-1`, `deployments/`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura Mixture of Experts con 35B parámetros totales y 3B activos por token, según la nomenclatura del nombre. El checkpoint de referencia es `local-inference-lab/Qwen4-35B-A3B-NVFP4@42496ec4a707b56858943534cf3cd5b5aab93f15`, cuantizado en NVFP4. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

La innovación principal de este repositorio no reside en el entrenamiento sino en el empaquetado de inferencia: captura 117 grafos CUDA por rango, una tabla de engram compartida de 20,48 GB, y geometría de caché con páginas de 64 tokens (811.008 B por página KV, 69.394.432 B por fila de estado, máximo 251.709 páginas). La decodificación especulativa MTP está preparada con anchos de borrador 1–6 y capacidad 128, con chunk de prefill de 4.096 tokens y vocabulario de 248.320 entradas.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Procesamiento de imágenes: se ejercitaron peticiones con PNG de hasta 2048×2048 px (límite medido de 4.096 tokens de imagen = 16.384 parches, parche de 16 px, 4 parches por token de imagen).
- Decodificación especulativa MTP con anchos de borrador 1–6, que acelera la generación.
- Servicio HTTP compatible con OpenAI a través de `flare run` en el puerto configurado.
- Concurrencia de hasta 8 peticiones simultáneas (cola de 32).
- Contexto largo de hasta 1.048.576 tokens.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés declarado.

## Casos de uso

- **Resumen de documentos extensos**: con 1.048.576 tokens de contexto, el modelo puede ingerir libros técnicos, expedientes o bases de código completas en una sola pasada y generar resúmenes estructurados, aprovechando el chunk de prefill de 4.096 tokens para procesar entradas largas de forma eficiente.
- **Atención al cliente en inglés**: el frontend compatible con OpenAI y la concurrencia de 8 peticiones permiten desplegar un chatbot multi-turno con TTFT medido de 12,3 ms (c=1) y 18,8 ms (c=8) en modo especulativo, adecuado para interacciones en tiempo real.
- **Análisis de imágenes en pipelines de inspección**: el soporte de entrada de imagen hasta 2048×2048 px permite clasificar o describir capturas en flujos automatizados, aunque la corrección por encima de 256² no se validó.
- **Generación de código asistida**: el conjunto de pruebas medidas incluye prompts de código, y el throughput agregado de hasta 1.830,8 tok/s (cap-matched, c=8) lo hace viable para autocompletado y generación en IDE con backend centralizado.
- **Servicio de inferencia de alto rendimiento en dos GPUs**: el core está particionado para TP2 y captura grafos para 8 slots, lo que permite montar un endpoint interno con latencia baja y throughput agregado superior a 1.500 tok/s sin necesidad de recompilar kernels.
- **Prototipado de investigación con contexto masivo**: investigadores que necesiten evaluar modelos MoE con ventanas de un millón de tokens pueden desplegar este core en hardware Blackwell validado y comparar el efecto de la especulación MTP frente al baseline no especulativo (1,69× en c=1, 1,46× en c=8).

## Benchmarks y rendimiento

Rendimiento medido sobre este core en 2× RTX PRO 6000 Blackwell, suite de 4 prompts (chat, código, resumen de ~2,3k tokens, lista), 2 repeticiones. `c=1` = 8 peticiones, `c=8` = 64 peticiones.

| Nivel | Baseline agregado | MTP agregado (cap-matched) | Mejora vs baseline | TTFT p50 (MTP) |
|---|---|---|---|---|
| c=1 | 233,3 tok/s | 395,2 tok/s | 1,69× | 12,3 ms |
| c=8 | 1.252,8 tok/s | 1.830,8 tok/s | 1,46× | 18,8 ms |

Contadores de aceptación de borradores: ancho 1 ofreció 0 y aceptó 0; ancho 2 ofreció 52 y aceptó 37; 7.899 borradores aceptados en 5.131 rondas (1,539 aceptados por ronda; 2,539 tokens medios aceptados por ronda). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **GPUs**: 2× RTX PRO 6000 Blackwell (`gb202`), imprescindible para TP2; una sola GPU no puede cargar el core.
- **VRAM**: el payload de pesos es de 47.543.280.328 B (~47,5 GB) repartido entre dos GPUs, más 662.829.406 B de deployments; la tabla de engram de 20,48 GB puede residir en RAM host con `--embedding-table-storage ram`, liberando presupuesto de dispositivo para pesos y caché KV.
- **Memoria host**: recomendable al menos 20,48 GB de RAM para la tabla de engram si se usa almacenamiento en RAM.
- **Cabe en GPU consumer**: no; requiere GPUs Blackwell profesionales y el particionado TP2.
- **Despliegue**: exclusivamente mediante `flare run` (librería Flare); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: TTFT p50 de 9,6 ms (baseline c=1) y 12,3 ms (MTP c=1); throughput agregado de hasta 1.830,8 tok/s (MTP c=8 cap-matched).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-HYPERFLARE-TP2 | 35B totales / 3B activos | 1.048.576 | other | Hugging Face (50 descargas) |
| Qwen4-35B-A3B-NVFP4 (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (referenciado) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- **Licencia "other"**: no se especifican los términos exactos; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- **Idioma**: solo se declara inglés; el rendimiento en castellano u otros idiomas no está validado.
- **Hardware cerrado**: el core está capturado para 2× RTX PRO 6000 Blackwell con TP2; no es portable a otras configuraciones sin regenerar los grafos.
- **Concurrencia limitada**: los grafos se capturaron para 8 slots (`max_active`); superar esa concurrencia no está preparado.
- **Verificación de firmas**: requiere aprobar explícitamente la clave `d2caf039…ec17c` y el namespace `aexol` con flags `--dangerously-*`; conviene ejecutar `flare inspect` antes de confiar en el core.
- **Rendimiento no validado en thermals/clocks**: `--bypass-performance-check` salta la comprobación de rendimiento del host, lo que puede dar lugar a métricas distintas a las publicadas.
- **Corrección de imagen**: solo se verificó la descripción correcta a 256²; por encima de esa resolución no se comprobó la exactitud.
- **Riesgo de alucinación**: no se documentan evaluaciones de fiabilidad ni sesgos; al ser un modelo de 35B con 3B activos, cabe esperar limitaciones de conocimiento factual.
- **Madurez**: 50 descargas y 0 likes, creado el 2026-12-04; ecosistema muy reciente y sin validación comunitaria.

## Enlaces

- [Hugging Face: aexol/Qwen4-35B-A3B-HYPERFLARE-TP2](https://huggingface.co/aexol/Qwen4-35B-A3B-HYPERFLARE-TP2)
- [Checkpoint base: local-inference-lab/Qwen4-35B-A3B-NVFP4](https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4)
- [publisher.json (clave pública de firma)](https://huggingface.co/aexol/Qwen4-35B-A3B-HYPERFLARE-TP2/blob/main/publisher.json)

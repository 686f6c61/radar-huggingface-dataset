# ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal desarrollado por el equipo Qwen (Alibaba), publicado originalmente en BF16 bajo licencia Apache 2.0. Esta ficha describe la cuantización de 8 bits realizada por ddalcu para mlx-serve, una librería de inferencia optimizada para Apple Silicon. El modelo combina una arquitectura MoE (mixture of experts) con 35B parámetros totales y 3B activos por token, junto con un contexto de 1 millón de tokens y entrada de imagen y vídeo.

La relevancia de esta versión concreta radica en que es el pack cuantizado de mayor precisión disponible para Mac: cada peso se almacena en 8 bits afín (grupo 64), con routers y torre de visión en bf16, y requiere unos 42,2 GB de memoria libre para cargarse, lo que lo hace viable en un Mac de 64 GB. Incluye además la cabeza MTP (multi-token prediction) del checkpoint original, también en 8 bits, que permite decodificación especulativa.

Arquitectónicamente, Qwen4 no es un transformer convencional: incorpora hyper-connections con residual de 4 flujos, una tabla de embeddings de n-gramas ("Engram") indexada por bigramas y trigramas hasheados, y Qwen Sparse Attention (QSA), que a partir de 2.048 tokens hace que cada capa de atención lea solo los bloques seleccionados por un indexador, manteniendo el coste de atención casi plano respecto al contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, hyper-connections, n-gram embedding (Engram) y Qwen Sparse Attention (QSA); 40 capas, 256 expertos, 8 activos |
| Parametros totales | 55.964.571.376 (según safetensors); 35B nominales |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (contexto efectivo dimensionado por mlx-serve según memoria disponible) |
| Tipos de cuantizacion | 8 bits afín, grupo 64 (routers y torre de visión en bf16); packs alternativos de 3, 4 y 6 bits en mlx-community |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` con la cabeza MTP en 8 bits |

## Arquitectura y entrenamiento

El tronco de Qwen4-35B-A3B se compone de 40 capas con Gated DeltaNet y una capa MoE de 256 expertos con 8 activos por token. Sobre ese tronco, el modelo introduce tres innovaciones destacables. Primero, hyper-connections: el residual es de 4 flujos de ancho completo y cada bloque lee una mezcla aprendida de los flujos y escribe de vuelta mediante compuertas por flujo. Segundo, el n-gram embedding o Engram: una segunda tabla de embeddings indexada por bigramas y trigramas hasheados de los ids de token, inyectada antes de la capa 1; es una búsqueda pura, sin cómputo, y en este pack ocupa 20 GB que mlx-serve mapea en memoria y lee en CPU. Tercero, Qwen Sparse Attention (QSA): a partir de 2.048 tokens cada capa de atención lee solo los bloques que un indexador pequeño selecciona para cada query, de modo que el coste de atención se mantiene casi plano al crecer el contexto, aunque la caché KV se conserva íntegra.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión a MLX se realizó desde la release BF16 con el soporte Qwen4 de mlx-lm (PR #2141, MLX 0.32.5) mediante `mlx_lm.convert` con `--q-bits 8 --q-group-size 64`; los nombres, dtypes y formas de los tensores coinciden con el pack de 6 bits de mlx-community salvo el ancho de bits. El modelo soporta modo thinking por defecto y decodificación especulativa mediante la cabeza MTP de una capa incluida en el checkpoint, actualizada por Qwen el 2026-12-07 (commit `e45bb952`).

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (se desactiva con `"enable_thinking": false` o `"reasoning_effort": "none"`).
- Generación de código, incluyendo pipelines agénticos de varios pasos (el autor mide la construcción de una web three.js con el agente pi).
- Matemáticas y reescritura de texto, con mejora medible al usar la cabeza MTP en decodificación especulativa.
- Entrada de imagen y vídeo a través de una torre de visión estilo Qwen3-VL en bf16.
- Tool calling / function calling en formato XML de Qwen, con parseo y validación de esquema por parte de mlx-serve.
- Razonamiento multi-paso y uso como agente, con decodificación en lote de peticiones de texto y caché de prefijo para turnos de seguimiento.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa opcional con la cabeza MTP (`--mtp` o `"enable_mtp": false` por petición).

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede ejecutar tareas agénticas de programación (el autor construye una web three.js con el agente pi) con decodificación de 118 a 127 tok/s y prefill de 2.994 tok/s en un M5 Ultra, lo que permite iterar sin depender de la nube.
- Análisis de documentos largos: con 1M de tokens de contexto y QSA que mantiene plano el coste de atención, es adecuado para resumir o consultar repositorios completos, expedientes o libros técnicos en una sola pasada.
- Procesamiento de imagen y vídeo: la torre de visión estilo Qwen3-VL permite describir, clasificar o extraer información de capturas, fotos y clips dentro de flujos conversacionales.
- Agentes con tool calling: el formato XML de Qwen y la validación de esquema de mlx-serve facilitan integrar el modelo en orquestadores que invocan APIs, bases de datos o herramientas internas.
- Atención al cliente o asistentes multi-turno: la caché de prefijo evita re-procesar turnos anteriores y la decodificación en lote permite atender varias conversaciones simultáneas en un solo Mac.
- Prototipado e investigación en Apple Silicon: al ser el pack de mayor precisión para 64 GB, sirve para evaluar el comportamiento del modelo base antes de pasar a cuantizaciones de 4 o 6 bits en producción.
- Generación de código en pipelines de CI/CD: con `--mtp` la decodificación de respuestas de código alcanza 202 a 233 tok/s (68% de borradores aceptados), lo que hace viable la generación automática de parches o tests en un runner Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta mediciones de serving en un M5 Ultra con mlx-serve:

| Metrica | Valor |
|---|---|
| Decodificación (2k a 8k tokens de contexto) | 118 a 127 tok/s |
| Prefill en primer turno de 2k tokens | 2.994 tok/s |
| Memoria GPU tras carga | 34,8 GB |
| Pico a 8k tokens de contexto | 36,0 GB (antes de la cabeza MTP, que añade 0,9 GB) |
| Decodificación con `--mtp`, código, 400 tokens greedy | 202 a 233 tok/s (frente a 136 a 141 sin MTP; 68% de borradores aceptados) |
| Decodificación con `--mtp`, prosa | 175 tok/s (frente a 130 sin MTP; 44% aceptados) |
| Tokens por ronda de verificación con MTP actualizado | 2,29 (frente a 1,95 con la cabeza anterior) |

## Requisitos de hardware

- Memoria libre para cargar: 42,2 GB según el pre-flight de mlx-serve (pesos, warmup y caché KV base); descarga de 57 GB.
- Mac mínimo: 64 GB de RAM unificada (el working set de GPU es aproximadamente el 75% de la RAM).
- Alternativas por memoria: pack de 4 bits en 32 GB, oQ4e-mtp en 36 GB, 6 bits en 48 GB, oQ6e-mtp en 48 GB y BF16 original en 128 GB.
- Caché KV: unos 3,6 GB por cada 64k tokens de contexto; `--kv-quant 8` la reduce a la mitad.
- La tabla Engram de 20 GB se mapea en memoria y se lee en CPU; si no cabe en la caché de páginas, se transmite desde el SSD y el prefill de prompts largos en frío se vuelve unas 3 veces más lento.
- Despliegue: mlx-serve (soporte Qwen4 en la release posterior a 26.12.1); el layout coincide con los packs de mlx-community y carga también en mlx-lm, que ignora la cabeza MTP.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; este pack está orientado exclusivamente a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria para cargar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B MLX-Serve 8-bit (este) | 35B totales, 3B activos | 1M | 42,2 GB | apache-2.0 | Hugging Face, mlx-serve |
| mlx-community Qwen4-35B-A3B 6-bit | 35B totales, 3B activos | 1M | 32,0 GB | apache-2.0 | Hugging Face, mlx-lm |
| mlx-community Qwen4-35B-A3B oQ6e-mtp | 35B totales, 3B activos | 1M | 33,5 GB | apache-2.0 | Hugging Face, mlx-lm |
| mlx-community Qwen4-35B-A3B 4-bit | 35B totales, 3B activos | 1M | 22,8 GB | apache-2.0 | Hugging Face, mlx-lm |
| Qwen4-35B-A3B BF16 (original) | 35B totales, 3B activos | 1M | 74,9 GB | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos packs en la información proporcionada; la diferencia principal es la precisión de los pesos y el requisito de memoria, no el tronco del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como todo modelo generativo, requiere verificación en dominios factuales.
- Idiomas soportados: no disponible; la model card no detalla cobertura lingüística.
- La tabla Engram de 20 GB puede degradar el prefill en frío (unas 3 veces más lento) si no cabe en la caché de páginas del sistema.
- El contexto efectivo lo dimensiona mlx-serve según la memoria libre; no siempre se alcanza el 1M nominal y la caché KV consume unos 3,6 GB por 64k tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el `LICENSE` del modelo base por si Qwen añade términos adicionales.
- El soporte de Qwen4 en mlx-serve llega en una release posterior a 26.12.1; versiones anteriores no cargarán el modelo.
- El modo thinking está activado por defecto y aumenta el consumo de tokens; en producción puede requerir desactivarlo explícitamente.
- La cabeza MTP se actualizó el 2026-12-08; mezclar versiones antiguas y nuevas del archivo `model-mtp.safetensors` puede alterar la tasa de aceptación de la decodificación especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de MLXServe: https://mlxserve.com
- Repositorio de mlx-serve: https://github.com/ddalcu/mlx-serve
- Pack de 4 bits de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Pack oQ4e-mtp de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pack de 6 bits de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- Pack oQ6e-mtp de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp

# 1bit-MONSTER/Qwen3.8-27B-GGUF-loom

## Resumen

Qwen3.8-27B-GGUF-loom es un paquete de distribucion para el runtime Loom (`.loom` y un `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.8-27B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.8-27B-GGUF`. Lo publica el usuario 1bit-MONSTER bajo licencia Apache 2.0 y esta orientado a ejecucion de inferencia en un AMD Ryzen AI Max+ 395 "Strix Halo" (GPU integrada Radeon 8060S, API ROCm gfx1151), generado con el flujo de trabajo `loom-skills`. No se trata de un modelo nuevo entrenado por el autor, sino de un artefacto de despliegue y una configuracion de serving optimizada para ese hardware concreto.

El modelo subyacente es un Qwen3.8 de 27B parametros en cuantizacion UD-Q4_K_XL (Q4_K comun con ajuste dinamico de los tensores mas sensibles). La tarjeta del autor documenta mediciones comparativas frente a llama.cpp ROCm sobre la misma maquina: hasta +23 % en decodificacion con contexto de 2k, +12 % a 32k y entre +75 % y +84 % en prefill de documentos de 1k a 32k tokens, ademas de decodificacion especulativa basada en MTP (multi-token prediction) activada por defecto para peticiones de un solo flujo.

La relevancia practica es doble: por un lado muestra un camino de despliegue alternativo a llama.cpp para GPUs AMD integradas con memoria unificada, donde la banda de memoria (228 GB/s estimados) es el cuello de botella real; por otro, incluye una metodologia de control de calidad de cuantizacion (KLD frente a BF16 sobre wikitext-2) medible y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; no detallada en la informacion disponible) |
| Parametros totales | 27B (indicado en el nombre del modelo; desglose por capas no disponible) |
| Parametros activos | no disponible (no se indica en la informacion proporcionada si es MoE) |
| Longitud de contexto | no disponible de forma explicita; la tarjeta reporta mediciones con contexto de hasta 32k tokens |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Q4_K dinamico de unsloth) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como paquete Loom con `.loom` y `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: la tarjeta se limita a referenciar el checkpoint GGUF de unsloth (`Qwen3.8-27B-UD-Q4_K_XL.gguf`) y no detalla numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal) ni composicion del dataset de entrenamiento. Tampoco se documenta si hubo fases de post-entrenamiento con RLHF, DPO o RL para razonamiento.

La innovacion tecnica del paquete se situa en la capa de ejecucion, no en la de entrenamiento. Loom sirve el preset incluido con tres ajustes clave: `completion_spin_ns=4294967295` (espera activa de completaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva del pool de memoria de golpe en lugar de crecimiento elastico). Para peticiones de un flujo se aplica decodificacion especulativa con profundidad MTP 3, lo que explica la ganancia en decodificacion; en el escenario de 4 flujos paralelos se desactiva el drafting en ambos motores para una comparacion agregada limpia. El perfilado de la cuantizacion se realizo con `llama-perplexity --kl-divergence` de un fork de llama.cpp en CPU (AVX-512, `-ngl 0 -t 8`) sobre 40 ventanas de 512 tokens de wikitext-2-raw, tomando como referencia los logits BF16 del modelo original (PPL 6.0548 ± 0.1454).

## Capacidades

- Generacion de texto conversacional y soporte de modo de razonamiento opcional, controlado mediante `enable_thinking` en la plantilla de chat (por defecto desactivado en el ejemplo de la tarjeta).
- Compatibilidad con la API de chat compatible con OpenAI expuesta por `loom-serve` en `/v1/chat/completions`, con campo `model: "Qwen/Qwen3.8-27B"`.
- Decodificacion especulativa integrada mediante MTP, activa para peticiones de un solo flujo.
- Servicio multi-flujo: la configuracion permite al menos 4 peticiones concurrentes con decodificacion agregada medida.
- Procesamiento de prompts largos: medidas de prefill documentadas hasta 32k tokens de entrada.
- Capacidades de codigo, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: `loom-serve` expone una API compatible con OpenAI en `127.0.0.1:8080`, de modo que clientes existentes pueden apuntar al endpoint sin cambios y aprovechar el espacio de memoria unificado del chip.
- Procesado de documentos largos en local: con prefill medido de 459-542 tok/s en entradas de 8k a 32k tokens, el modelo es adecuado para resumir o extraer datos de contratos e informes de decenas de miles de palabras en una sola pasada.
- Servidor de chat multiusuario en un nodo unico: los 46,4 tok/s agregados con 4 flujos permiten atender un pequeno grupo de usuarios concurrentes sin GPU dedicada.
- Pipelines de generacion de texto por lotes en investigacion: la espera activa de completaciones y el pool de memoria fijo reducen la varianza entre peticiones en ejecuciones largas y desatendidas.
- Evaluacion de cuantizaciones para desarrolladores de modelos: el paquete incluye la metodologia KLD frente a BF16, util como plantilla para decidir si Q4_K_XL es aceptable antes de desplegar un 27B en memoria unificada.
- Entorno de desarrollo con integracion CI para probar cambios de prompt o de plantilla de chat: el arranque con `systemd-run` y el fallback a POSIX proactor de IREE permiten levantar el servidor sin root en una maquina estandar.

## Benchmarks y rendimiento

Mediciones del autor en un AMD Ryzen AI Max+ 395 con Radeon 8060S, frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina (mediana de 1 sesion; con drafting activo en Loom con MTP depth 3 y sin drafting en llama.cpp en las filas de un flujo):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 21,7 | 26,2 | +21 % |
| Decode tok/s, contexto 2k | 21,3 | 26,1 | +23 % |
| Decode tok/s, contexto 32k | 20,1 | 22,5 | +12 % |
| Prefill tok/s, documento 1k | 286,7 | 519,2 | +81 % |
| Prefill tok/s, documento 2k | 294,6 | 516,5 | +75 % |
| Prefill tok/s, documento 8k | 294,2 | 542,2 | +84 % |
| Prefill tok/s, documento 16k | 275,6 | 506,4 | +84 % |
| Prefill tok/s, documento 32k | 251,6 | 459,6 | +83 % |
| 4 flujos, decode agregado tok/s | 39,5 | 46,4 | +17 % |
| Tokens borrador aceptados | no medido | no medido | no aplicable |

El autor advierte de que las filas de decodificacion no comparan la misma configuracion de drafting en ambos motores, que no se hizo barrido de ajuste en ninguno y que el roofline estimado (228 GB/s, 44 TFLOP/s sostenidos a 85 W) se supera en decodificacion, por lo que los porcentajes de roofline marcados con la doble daga deben tomarse como estimaciones optimistas. No hay datos de MMLU, HumanEval, GSM8K ni de tasas de aceptacion del borrador.

## Requisitos de hardware

- VRAM/memoria estimada: no publicada en la tarjeta; el GGUF UD-Q4_K_XL de 27B requiere memoria unificada del orden de los 16-18 GB, pero el dato exacto no esta en la informacion disponible.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 32 hilos, banda de memoria estimada de 228 GB/s y 44 TFLOP/s sostenidos a 85 W.
- Cabe en GPU de consumo municipal en el sentido de que el paquete esta disenado para un sistema con memoria unificada: no hay datos de ejecucion en RTX 4090, A100, H100 ni en GPUs integradas de Intel o NVIDIA.
- No es portable a otros backends sin cambios: el runtime es `hrx-loom` 0.3.0 y el preset apunta a `amdgpu://`.
- Latencia y throughput: 26,2 tok/s en decodificacion con prompt corto y 22,5 tok/s a 32k de contexto; entre 459 y 542 tok/s de prefill para documentos de 1k a 32k; 46,4 tok/s agregados con 4 flujos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF-loom (este) | 27B | hasta 32k medidos | GGUF + Loom | 26,2 tok/s decode, 519 tok/s prefill en Strix Halo | Apache 2.0 | Hugging Face (141 descargas, 0 likes) |
| Qwen3.8-27B-GGUF (unsloth) | 27B | no disponible | GGUF puro | no disponible | Apache 2.0 (segun el paquete) | Hugging Face, base del paquete |
| Qwen3.8-27B (BF16, Qwen) | 27B | no disponible | safetensors | PPL 6,0548 en wikitext-2 (ventanas 40x512) | Apache 2.0 | Hugging Face, referencia de logits |
| llama.cpp ROCm con el mismo GGUF | 27B | 32k en la comparativa | GGUF + llama.cpp | 21,7 tok/s decode, 287 tok/s prefill | Apache 2.0 | local, mismo paquete |

La comparativa se limita al mismo modelo y su cadena de cuantizacion, porque la informacion tugas no describe arquitecturas, tareas ni modelos alternativos de terceros.

## Limitaciones y advertencias

- El paquete esta acoplado a una ruta de ejecucion concreta: la plantilla de busqueda en la tarjeta no se pudo verificar y en la descripcion debera tomarse como ejemplo, pero el aviso de `systemd-run` con bloqueo de `io_uring` indica que en hosts sin permisos de `memlock` puede requerirse trabajo adicional de configuracion.
- Con `completion_spin_ns=4294967295`, la CPU se consume mientras la GPU trabaja; no es adecuado para entornos donde la CPU deba quedar libre.
- El pool de memoria `fixed` reserva la memoria por adelantado, lo que penaliza el uso en portatiles con RAM compartida y otros procesos abiertos.
- Las cifras de decodificacion comparan Loom con drafting y llama.cpp sin drafting; no son una comparacion iso-configuracion.
- Las bases de MTP y su tasa de aceptacion no se midieron; la eficiencia de la decodificacion especulativa en produccion puede variar.
- El sesgo, la tendencia a alucinacion y la calidad en tareas de razonamiento del modelo base no estan documentados; se heredan los del Qwen3.8-27B original.
- Los idiomas soportados no estan declarados; la licencia Apache 2.0 permite uso comercial, pero todo uso de este paquete de serving debe verificarse contra el repositorio `unsloth/Qwen3.8-27B-GGUF` y la licencia del checkpoint original.
- No hay evidencia de pruebas mas alla de las mediciones en una maquina (Strix Halo, Puppy 26.04), por lo que la reproducibilidad fuera de ese hardware es desconocida.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
- Checkpoint base (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime Loom (GitHub): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/

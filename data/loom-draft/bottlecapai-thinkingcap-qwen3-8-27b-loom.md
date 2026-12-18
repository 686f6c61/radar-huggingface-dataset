# loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom

## Resumen

`loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF`, concretamente la variante `ThinkingCap-Qwen3.8-27B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), construida contra ROCm/hrx-system. No es, por tanto, un modelo nuevo ni un fine-tuning adicional: es un artefacto de empaquetado para ejecutar el modelo base sobre GPUs AMD mediante el runtime Loom.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parámetros en cuantización Q4_K_M, con capacidades de entrada de imagen según la pipeline declarada (`image-text-to-text`) y un contexto configurado de 40.960 tokens por petición en este paquete. La relevancia inmediata es de infraestructura: permite servir el checkpoint en hardware AMD (gfx1151, Ryzen AI Max+ 395 "Strix Halo") con una API compatible con OpenAI, algo que hasta ahora requería llama.cpp u otras rutas.

Conviene señalar que el paquete se marca explícitamente como **runtime en borrador**: los programas provienen de un commit concreto de `loom-port` (`c78994a957`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos. Además, el repositorio ocupa 0,0 GB y las mediciones de rendimiento y las puertas de corrección figuran como "no re-medidas" para Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | 27B (según el nombre del modelo base `ThinkingCap-Qwen3.8-27B`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` + `weights.loom` |
| Pipeline declarada | image-text-to-text |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Decodificación especulativa | no aplicable en este paquete |
| Entrada de imagen | no soportada por Loom (el modelo base sí la tiene) |
| Descargas / likes | 75 / 0 |
| Tamaño del repositorio | 0,0 GB |
| Fecha de creación / actualización | 2026-12-15 / 2026-12-17 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base más allá de su nombre (`Qwen3.8-27B`) y de la pipeline `image-text-to-text`, que implica un modelo multimodal con codificador de visión. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Todo lo relativo a entrenamiento debe consultarse en la ficha del modelo base `bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF`, que no forma parte de la información proporcionada.

Lo que sí describe el paquete es su capa de ejecución: `loom-port` traduce el checkpoint GGUF a programas `.loom` y un fichero `weights.loom`, con `tokenizer.json` y `llm_config.json` como artefactos auxiliares. El paquete se generó contra ROCm/hrx-system en el commit `4804a0259e` e incluye backports de runtime de `loom-port`. El servidor expone `/v1/chat/completions` con formato OpenAI y se lanza con `loom-serve`, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El modelo base incluye modo de razonamiento y tool calling, pero el paquete Loom marca ambas capacidades como "not determined".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: el modelo base lo soporta, pero en este paquete figura como "not determined" (sin verificar).
- Razonamiento / modo thinking: el modelo base lo soporta, pero en este paquete figura como "not determined".
- Control de esfuerzo de razonamiento: "not determined".
- Entrada de imagen: **no soportada por Loom**, aunque el modelo base sí la tiene (la pipeline declarada es `image-text-to-text`).
- Entrada/salida de audio: "not determined".
- Muestreo configurable (temperature, top_k, seed, min_p, penalizaciones): "not determined" en este paquete.
- Concurrencia: 1 petición simultánea.
- Límite de salida: 4.096 tokens por respuesta (valor del preset).
- Decodificación especulativa: no aplicable.

## Casos de uso

- **Asistente conversacional local en hardware AMD**: el paquete está pensado para servir el modelo en un Ryzen AI Max+ 395 (Strix Halo, gfx1151) con `loom-serve` o Lemonade, ofreciendo una API OpenAI en `127.0.0.1:8080` que cualquier cliente compatible puede consumir sin cambios de código.
- **Procesamiento de documentos largos en local**: con 40.960 tokens de contexto por petición, es adecuado para resumir contratos, informes técnicos o expedientes que no caben en ventanas de 8k o 16k, siempre que la salida quepa en los 4.096 tokens configurados.
- **Prototipado de agentes con tool calling (con reservas)**: el modelo base soporta function calling y razonamiento multi-paso, de modo que puede integrarse en bucles de agente; no obstante, el paquete no ha verificado estas capacidades y las puertas `agent` y `agent_think_off` figuran sin medir, por lo que requiere validación previa.
- **Evaluación de la pila Loom frente a llama.cpp**: el paquete incluye un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) diseñadas para comparar token a token contra la referencia de llama.cpp sobre el mismo GGUF; es un caso de uso directo para ingeniería de runtime.
- **Chat de soporte interno con despliegue autocontenido**: al ser un paquete de ficheros con hashes verificados por `loom-fetch` (`model.json.lock`), encaja en entornos con requisitos de reproducibilidad y sin salida a internet, con licencia MIT que facilita el uso interno y comercial.
- **Generación de código asistida en estación de trabajo**: un modelo de 27B en Q4_K_M es viable en memoria unificada de 128 GB como la de Strix Halo; puede usarse como autocompletado o chat de código en el IDE mediante la API local, aunque la latencia real no está medida en este paquete.
- **Banco de pruebas de cuantización**: al fijar Q4_K_M y exponer métricas de logits y decisión, sirve para estudiar la degradación de la cuantización frente a una ejecución en f32 del mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo "not yet re-measured" y que todas las puertas de corrección figuran sin medición registrada ("a gate without a recorded run shows no evidence"). Tampoco hay comparación de rendimiento frente a llama.cpp con valores numéricos.

## Requisitos de hardware

- **VRAM/memoria estimada**: no disponible en la información proporcionada. Como referencia de orden de magnitud, un checkpoint de 27B en Q4_K_M ronda los 16-17 GB de pesos, pero el paquete no publica cifras de consumo.
- **GPU objetivo declarada**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el único dispositivo mencionado en la tarjeta.
- **GPU recomendadas**: no disponible. No se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU NVIDIA; el runtime es ROCm/hrx-system y el dispositivo de ejemplo es `amdgpu://`.
- **Consumer GPU**: no disponible; la única plataforma citada es Strix Halo.
- **Opciones de despliegue**: `loom-serve` (vía `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom`), o compilación manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- **Latencia y throughput**: no disponibles; las mediciones de rendimiento no se han vuelto a realizar.
- **Concurrencia**: 1 petición simultánea, lo que limita el throughput agregado en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom` | 27B | 40.960 tokens (preset Loom) | Paquete Loom (`.loom`, `weights.loom`) | MIT | Runtime en borrador; sin mediciones; sin visión en Loom |
| `bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF` | 27B | no disponible | GGUF (Q4_K_M y otras) | MIT (según el paquete derivado) | Modelo base sin modificar; soporta imagen y, según la tarjeta, razonamiento y tool calling |
| llama.cpp sobre el mismo GGUF | 27B | según configuración | GGUF | MIT | Referencia de corrección usada por las puertas de Loom; no se publican cifras comparativas |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Runtime en borrador**: los programas provienen de `loom-port` `c78994a957` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía; es necesario compilar `loom-serve` desde ese commit.
- **Sin evidencia de corrección**: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay prueba registrada de que la salida coincida con llama.cpp.
- **Sin mediciones de rendimiento**: no hay latencia ni throughput publicados para Strix Halo.
- **Capacidades sin determinar**: tool calling, razonamiento, esfuerzo de razonamiento, muestreo y audio están marcados como "not determined".
- **Sin visión**: Loom no soporta entrada de imagen en este paquete, aunque el modelo base sí; la pipeline declarada (`image-text-to-text`) puede inducir a error.
- **Concurrencia limitada a 1**: inadecuado para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- **Salida limitada a 4.096 tokens**: respuestas largas o generación de ficheros extensos requieren trocear la petición.
- **Idiomas no especificados**: la ficha no declara cobertura lingüística; no se puede asumir buen rendimiento en castellano sin evaluarlo.
- **Sesgos y alucinaciones**: no hay información sobre sesgos del modelo base; como todo LLM de 27B, presenta riesgo de alucinación, especialmente en modo thinking sin verificar.
- **Licencia MIT**: permisiva para uso comercial, pero el paquete no incluye garantías ni evaluación de seguridad.
- **Repositorio de 0,0 GB**: el tamaño declarado no refleja los pesos; conviene verificar la descarga real antes de desplegar.
- **Dependencia de ROCm**: el despliegue está atado a la pila ROCm/hrx-system y a un dispositivo `amdgpu://`; no hay ruta documentada para NVIDIA.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bottlecapai-ThinkingCap-Qwen3.8-27B-loom
- Modelo base GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/

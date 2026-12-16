# 1bit-MONSTER/Flint-v1.1-GGUF-loom

## Resumen

Flint-v1.1-GGUF-loom es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF `flint-v1.1-UD-Q4_K_XL.gguf` del modelo Flint v1.1, publicado originalmente por Unsloth en formato GGUF. El paquete lo genera el usuario 1bit-MONSTER mediante el flujo de trabajo loom-skills sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), y contiene programas `.loom` compilados junto a una tarjeta `model.json`, el tokenizador y la configuración del modelo.

No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del checkpoint original sin modificar (`unsloth/flint-v1.1-GGUF`, revisión `3a53d35`), cuantizado en UD-Q4_K_XL. Su relevancia radica en que permite servir Flint v1.1 con una API compatible con OpenAI sobre GPUs AMD vía Loom, con soporte declarado de tool calling, modo de razonamiento siempre activo, contexto de 262.144 tokens por petición y hasta 4 peticiones concurrentes.

La ficha se centra en el paquete Loom y en las capacidades declaradas en su model card; los datos de arquitectura, entrenamiento y benchmarks del modelo base Flint v1.1 no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Flint v1.1; el paquete Loom no documenta la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el paquete incluye un único checkpoint cuantizado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` para el runtime Loom |
| Runtime de inferencia | hrx-loom 0.3.0 (AMD Loom, ROCm/hrx-system) |
| Concurrencia | 4 peticiones concurrentes |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Muestreo | `temperature`, `top_p`, `top_k`, `seed` |
| API | Compatible con OpenAI: `/v1/chat/completions` |
| Modo razonamiento | Siempre activo (etiquetas think) |
| Tool calling | Si, estilo OpenAI (`tools` y `tool_calls`) |
| Entrada de imagen | No aplica |
| Entrada/salida de audio | No aplica |
| Decodificacion especulativa | No aplica |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de Flint v1.1: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros, capas o cabezas de atención. Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineamiento.

Lo que sí documenta el paquete es la capa de ejecución: los programas `.loom` se generan a partir del GGUF original y se validan contra una referencia de llama.cpp ejecutada sobre el mismo checkpoint. Las pruebas de corrección declaradas incluyen comparación de tokens greedy y top-5 log-probs en prompts cortos y documentos de 1k a 32k tokens, coincidencia token a token frente a llama.cpp (con divergencias solo en casos de empate cercano), consistencia bajo concurrencia, comportamiento del muestreo y un bucle multi-turno de tool calling con renderizado exacto del prompt y reutilización de historial. Las pruebas de kernel pasan 65 de 65. La lectura de logits en host (`llm.logits`) no tiene evidencia registrada.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento explícito con modo de pensamiento siempre activo (etiquetas think); no hay control de esfuerzo de razonamiento.
- Tool calling y function calling en formato OpenAI (`tools` y `tool_calls`), validado en un bucle agéntico multi-turno con historial reutilizado.
- Contexto largo de 262.144 tokens por petición, con pruebas de corrección hasta documentos de 32k tokens.
- Concurrencia de hasta 4 peticiones simultáneas con consistencia verificada frente a ejecuciones aisladas.
- Muestreo configurable con `temperature`, `top_p`, `top_k` y `seed`, con distribución del primer token equivalente a llama.cpp.
- Sin capacidades multimodales: no hay entrada de imagen, ni audio de entrada o salida.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones sobre documentos extensos de hasta 262.144 tokens por petición, útil para resúmenes de contratos, análisis de informes técnicos o revisión de código de repositorios completos sin trocear el contexto.
- Agentes con herramientas en local: el soporte de `tools` y `tool_calls` con bucle multi-turno validado permite construir agentes que consulten APIs, bases de datos o sistemas de ficheros en estaciones de trabajo con GPU AMD Strix Halo.
- Inferencia privada en hardware de escritorio: al ejecutarse sobre un Ryzen AI Max+ 395 con Radeon 8060S, el paquete permite desplegar un modelo de razonamiento con tool calling sin depender de la nube, lo que encaja en entornos con requisitos de confidencialidad.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un SDK de OpenAI existente al endpoint local (`127.0.0.1:8080`) y reutilizar código de cliente sin cambios.
- Evaluación comparativa de runtimes: las puertas de corrección frente a llama.cpp (tokens greedy, top-5 log-probs, muestreo) permiten usar el paquete como banco de pruebas para validar la fidelidad numérica de Loom en GPU AMD.
- Automatización de tareas de razonamiento por lotes: con 4 peticiones concurrentes y consistencia verificada, se pueden lanzar lotes pequeños de consultas de análisis o clasificación con razonamiento activado.
- Servicio de chat interno para equipos pequeños: el límite de 4 concurrentes y 4.096 tokens de salida lo hace adecuado para uso personal o de equipo reducido más que para producción de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han medido cifras de rendimiento (throughput ni latencia) en el dispositivo Strix Halo; solo se registran las puertas de corrección, que son verificaciones de equivalencia funcional frente a llama.cpp y no métricas de calidad del modelo.

| Puerta de corrección | Resultado |
|---|---|
| `kernel_tests` (65 tests unitarios de kernels) | Pasa (65/65) |
| `golden` (tokens greedy y top-5 log-probs vs llama.cpp, prompts cortos y documentos de 1k-32k) | Pasa |
| `compare` (salida greedy token a token vs llama.cpp) | Pasa (divergencias solo en empates cercanos) |
| `consistency` (concurrencia vs ejecución aislada) | Pasa |
| `agent` (bucle multi-turno de tool calling) | Pasa |
| `sampling` (temperature, top_k, seed) | Pasa |
| `logits` (lectura de logits en host) | Sin evidencia |
| `vision`, `spec`, `decision`, `agent_think_off` | No aplica |

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete está pensado para ejecutarse en memoria unificada de un AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151); el tamaño exacto del checkpoint no se indica en la información proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" con iGPU Radeon 8060S es el único dispositivo documentado y validado (pruebas ejecutadas el 2026-12-02 sobre Puppy 26.04).
- Compatibilidad con GPU consumer NVIDIA: no documentada; el runtime Loom es específico de AMD (ROCm/hrx-system).
- Opciones de despliegue: `hrx-loom` 0.3.0 vía `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch` y servicio con `loom-serve` usando `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. El checkpoint GGUF original también puede servirse con llama.cpp, ya que las pruebas de corrección se comparan contra esa referencia.
- Latencia y throughput: no disponibles; la model card indica que no se han medido cifras de rendimiento en el dispositivo.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa cuantitativa con otros modelos de la misma categoría, ya que se desconocen los parámetros, la arquitectura y los benchmarks del modelo base Flint v1.1. La comparativa se limita a los formatos de despliegue del mismo checkpoint.

| Aspecto | Flint-v1.1-GGUF-loom | unsloth/flint-v1.1-GGUF (base) | Flint v1.1 en llama.cpp |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF (`UD-Q4_K_XL`) | GGUF |
| Runtime | hrx-loom 0.3.0 (AMD) | Cualquiera compatible con GGUF | llama.cpp |
| API | OpenAI `/v1/chat/completions` | No aplica (solo pesos) | Servidor de llama.cpp |
| Tool calling | Si, validado | No aplica | Depende del servidor |
| Contexto por petición | 262.144 tokens | No disponible | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Rendimiento medido | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ausencia total de métricas de rendimiento: no hay cifras de throughput ni latencia en Strix Halo, por lo que no se puede estimar capacidad de servicio en producción.
- Límite de 4 peticiones concurrentes y 4.096 tokens de salida por petición, insuficiente para cargas de alta concurrencia.
- Modo de razonamiento siempre activo sin control de esfuerzo: no se puede desactivar el pensamiento para reducir latencia o coste computacional.
- La puerta `logits` (lectura de logits en host) no tiene evidencia registrada, lo que limita usos que requieran acceso a distribuciones de probabilidad.
- Sin capacidades multimodales: no admite imagen ni audio.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe fiable.
- El paquete está atado a una versión concreta del runtime (`hrx-loom` 0.3.0) y a un dispositivo AMD concreto; no hay evidencia de funcionamiento en otras GPU.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el modelo base no aporta documentación al respecto en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom cuyas condiciones propias deben revisarse.
- El repositorio tiene 75 descargas y 0 likes, y las pruebas se ejecutaron con `LEVEL=quick`, lo que reduce la cobertura de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Flint-v1.1-GGUF-loom
- Modelo base GGUF: https://huggingface.co/unsloth/flint-v1.1-GGUF
- Runtime AMD Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

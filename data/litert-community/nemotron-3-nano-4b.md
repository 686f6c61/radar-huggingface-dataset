# litert-community/Nemotron-3-Nano-4B

## Resumen

Nemotron-3-Nano-4B en formato LiteRT-LM es una conversión del modelo base `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` de NVIDIA al formato `.litertlm`, pensada para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El paquete lo publica la comunidad `litert-community` y requiere LiteRT-LM 0.15 o superior. Es, según la model card, la primera conversión de un Nemotron-3-Nano a formato LiteRT.

El modelo emplea una arquitectura híbrida poco habitual: 21 capas Mamba2 de escaneo selectivo, 17 capas MLP simples y 4 capas de atención con grouped-query attention (42 capas en total). Solo las 4 capas de atención mantienen caché KV (con un presupuesto de 4096 tokens en esta conversión), mientras que las capas Mamba2 mantienen un estado conv + SSM de tamaño constante y las MLP no mantienen estado. El resultado es que la memoria permanece prácticamente plana respecto a la longitud de contexto, lo que resulta atractivo para despliegue en móviles y equipos de borde.

La relevancia actual radica en que ofrece un modelo de razonamiento (con etiquetas think y turnos ChatML) de 4B en un formato listo para ejecutarse en hardware de consumo: el archivo int8 ocupa 4,13 GB y se han medido 83,3 tok/s de decodificación en un Mac Studio M4 Max con GPU y unos 12,9 tok/s en un Galaxy S26 con CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 21 capas Mamba2 selective-scan + 17 capas MLP + 4 capas GQA (42 capas) |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (presupuesto de caché KV declarado en esta conversión) |
| Tipos de cuantizacion | int8 dinámico en lineales y embedding; convs y scan en float; activaciones fp32 |
| Idiomas soportados | No disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo `Nemotron-3-Nano-4B_int8.litertlm` de 4,13 GB |

Geometría declarada: hidden 3136, 40 cabezas de query y 8 de KV, Mamba con 96 cabezas × 80 dimensiones (estado 128, conv 4, 8 grupos), vocabulario de 131 072 tokens y embeddings no atados.

## Arquitectura y entrenamiento

La arquitectura es un stack híbrido de tres tipos de capa: Mamba2 (escaneo selectivo con estado recurrente), MLP convencionales y atención GQA. En total, 50 buffers de estado (42 de Mamba y 8 de KV), de modo que el consumo de memoria apenas crece con la longitud de contexto. Esta propiedad es la que permite ejecutar el modelo en dispositivos con memoria limitada sin degradación severa al aumentar el contexto.

La conversión mantiene el tokenizador y la plantilla de chat originales de Nemotron-3-Nano: la plantilla Jinja embebida es byte a byte igual a la del repositorio fuente (10 504 bytes), con tokens de fin de turno `<|im_end|>` (id 11) además del id 2 exportado. Se han exportado siete firmas de prefill (1024, 256, 64, 16, 4, 1 y decode) para que el runtime seleccione fragmentos ajustados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto con modo de razonamiento explícito mediante etiquetas think y formato de turnos ChatML.
- Razonamiento multi-paso y respuesta a preguntas factuales y aritméticas (la model card reporta 8/8 en una batería de 8 preguntas en GPU).
- Traducción y tareas de finalización de texto (con un fallo documentado en una tarea de rima en CPU).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma explícita.
- Capacidades de visión, audio: no disponibles.

## Casos de uso

- Asistente en dispositivo móvil: el modelo cabe en un teléfono de gama alta (medido en Galaxy S26 con CPU a 11,85-12,87 tok/s de decodificación y pico de 4,7-4,9 GiB de memoria), lo que permite asistentes offline sin enviar datos a la nube.
- Razonamiento local con memoria acotada: gracias a que solo 4 capas mantienen KV y las Mamba2 tienen estado constante, es adecuado para aplicaciones que necesitan contexto largo sin crecimiento lineal de memoria.
- Aplicaciones de borde en equipos de escritorio Apple Silicon: con 83,3 tok/s de decodificación en M4 Max vía GPU, sirve para prototipos interactivos de chat y generación de texto en local.
- Traducción y resumen en entornos sin conectividad: el modelo responde correctamente a tareas de traducción en las pruebas de la model card, apto para apps de campo o dispositivos aislados.
- Generación de texto en pipelines embebidos con LiteRT-LM: el formato `.litertlm` incluye tokenizador y plantilla, lo que simplifica la integración en aplicaciones C++/Android/iOS que usen el runtime de Google.
- Evaluación de modelos de razonamiento en hardware de consumo: útil para investigadores que quieran medir el comportamiento de un modelo híbrido Mamba2+atención en dispositivos reales sin infraestructura de GPU de datacenter.

## Benchmarks y rendimiento

Rendimiento medido con `litert-lm benchmark` (prompt 256, decode 256, 3 runs, `--cache no`, litert-lm 0.16.0, Apple M4 Max):

| Backend | Prefill (tok/s) | Decode (tok/s) | TTFT |
|---|---|---|---|
| GPU (`--cache no`) | 803 / 792 | 83,3 / 82,4 | 0,33 s |
| CPU | 99,6 / 113,3 | 22,7 / 22,5 | 2,64 / 2,30 s |

En Galaxy S26 (SM-S942Q, Qualcomm SM8850, Adreno) con backend CPU y prompt de 211 tokens: prefill 52,9-64,0 tok/s, decode 11,85-12,87 tok/s, pico de memoria 4 726-4 884 MiB, inicialización del motor 9,0-11,5 s (dos ejecuciones en frío). El backend GPU falla en ese dispositivo con SIGSEGV (exit 139).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única evaluación de corrección es una batería de 8 preguntas: 7/8 en CPU y 8/8 en GPU.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo int8 ocupa 4,13 GB; en Galaxy S26 el pico medido fue de 4,7-4,9 GiB, por lo que se recomienda al menos 6 GB de memoria disponible.
- GPU recomendadas: Apple M4 Max (medido con GPU a 83,3 tok/s); no hay datos de GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta como M4 Max; en GPU discretas de consumo no hay datos.
- En móviles: Galaxy S26 funciona con CPU; el backend GPU falla con SIGSEGV en ese dispositivo.
- Opciones de despliegue: LiteRT-LM (runtime de Google, versión ≥ 0.15), con backend CPU o GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia: TTFT de 0,33 s en GPU (M4 Max) y 2,3-2,6 s en CPU (M4 Max); 4,06 s en Galaxy S26.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B (LiteRT-LM, esta ficha) | 4B | 4096 | Híbrida Mamba2 + MLP + GQA | nvidia-nemotron-open-model-license | `.litertlm` int8 |
| NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | 4B | No disponible | Híbrida Mamba2 + MLP + GQA | nvidia-nemotron-open-model-license | BF16 (safetensors presumible) |
| Otros modelos de 4B on-device | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- En GPU con la caché de grafo compilada activada, `litert-lm run --backend gpu` falla con errores de validación WebGPU (`Invalid BindGroup`) y la batería de 8 preguntas devuelve texto degenerado (0/8). Con `--cache no` responde 8/8. La causa raíz no está aislada.
- En litert-lm 0.18.x y 0.19.0, un `send_message` bloqueante que siga generando tras 10 minutos falla con `DEADLINE_EXCEEDED` y puede provocar un crash del proceso; se recomienda reducir `max_output_tokens` o usar `send_message_async`.
- El backend GPU falla con SIGSEGV en Galaxy S26; solo CPU está verificado en ese dispositivo.
- La ventana de contexto efectiva está limitada a 4096 tokens por el presupuesto de caché KV de esta conversión.
- Licencia `nvidia-nemotron-open-model-license`: es una licencia propia de NVIDIA, no una licencia open source estándar; conviene revisar sus términos antes de uso comercial.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; el tamaño de 4B sugiere precaución en tareas factuales críticas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe amplia.
- El repositorio ocupa 20,6 GB aunque el archivo int8 pesa 4,13 GB, probablemente por otros artefactos; verificar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Nano-4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/nemotron-3-nano-4b-int8/CARD.md
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/

# loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom

## Resumen

`loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom` es un paquete de ejecución para la plataforma Loom (entorno de runtime de ROCm/hrx-system orientado a GPUs AMD) generado a partir del checkpoint GGUF `ego-ai/Gemma-4-31B-Persona-Voice-GGUF`, en su variante Q4_K_M. No es un modelo nuevo: es un port empaquetado que traduce el GGUF original a programas `.loom` y una tarjeta `model.json`, de modo que el checkpoint pueda servirse mediante `loom-serve` o Lemonade en hardware AMD, en particular en el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete está pensado para desarrolladores que quieren ejecutar un modelo de 31B cuantizado a 4 bits sobre GPUs AMD sin pasar por llama.cpp, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). La generación se realizó con `loom-port` sin ningún LLM en el bucle, y las medidas de rendimiento y las puertas de corrección todavía no se han vuelto a medir en esta revisión, por lo que el paquete debe considerarse un borrador de runtime.

La relevancia actual es doble: por un lado, amplía el ecosistema de inferencia local sobre AMD fuera de ROCm estándar; por otro, demuestra un flujo de portabilidad de checkpoints GGUF a un formato de programas propio. El paquete declara licencia MIT y un contexto de 40.960 tokens por petición, con una sola petición concurrente y un máximo de 4.096 tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint base Gemma-4-31B) |
| Parametros totales | 31B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); programas `.loom` y `weights.loom` en el paquete |
| Modelo base | ego-ai/Gemma-4-31B-Persona-Voice-GGUF |
| Concurrencia | 1 petición concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | hrx-loom 0.3.0 (borrador, revisión `bbb57cca9b`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del checkpoint base `ego-ai/Gemma-4-31B-Persona-Voice-GGUF`; la model card del paquete Loom no los detalla. Por el nombre del checkpoint se infiere que deriva de la familia Gemma-4 con 31.000 millones de parámetros y que incorpora capacidades de "persona" y "voz", pero no hay confirmación técnica en la información proporcionada.

Lo que sí describe la tarjeta es la capa de portabilidad: `loom-port` (commit `bbb57cca9b`) genera programas `.loom` a partir del GGUF sin modificar el checkpoint, y estos se ejecutan sobre ROCm/hrx-system (revisión `4804a0259e`) con backports de runtime. El paquete incluye `tokenizer.json`, `llm_config.json` (configuración desde la que se generaron los programas), `info.json` (medidas y evidencias de las puertas) y `REPORT.md` (metodología de medición). Las puertas de corrección cubren tests de kernels, comparación greedy contra llama.cpp, divergencia KL, consistencia bajo concurrencia, decodificación especulativa, bucle de tool calling y muestreo; en esta revisión todas aparecen como "not yet re-measured".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno.
- Límite de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; el "reasoning effort" figura como no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream sí las tiene.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "not determined".
- Multilingüismo: no disponible; la tarjeta no declara idiomas.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local en un APU Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y responde por HTTP en `127.0.0.1:8080`, lo que permite integrarlo en aplicaciones de escritorio o prototipos sin depender de la nube. Es adecuado porque el checkpoint Q4_K_M de 31B cabe en la memoria unificada del APU y el contexto de 40.960 tokens cubre conversaciones largas.
- Procesamiento de documentos extensos: con 40.960 tokens de ventana se pueden pasar informes, contratos o expedientes completos en una sola petición y pedir resúmenes o extracción de datos. El límite de 4.096 tokens de salida obliga a trocear las respuestas muy largas.
- Evaluación de la portabilidad GGUF a Loom: investigadores que comparan el runtime Loom frente a llama.cpp pueden usar este paquete como caso de prueba, ejecutando las puertas de corrección (`golden`, `compare`, `kl`, `consistency`) descritas en la tarjeta. Es útil porque el paquete incluye `REPORT.md` e `info.json` con la metodología y las evidencias.
- Integración en pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente OpenAI existente al endpoint local cambiando la URL base, sin reescribir el código de la aplicación.
- Prototipado de agentes con tool calling: aunque el estado de tool calling es "not determined", la tarjeta describe una puerta `agent` para bucles multi-turno de llamadas a herramientas; conviene validar el comportamiento antes de usarlo en producción.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre hardware AMD con licencia MIT, el paquete permite mantener los datos dentro de la máquina, algo relevante para datos sensibles que no pueden salir a servicios externos.
- Benchmarking de kernels generados: los programas `.loom` generados por `loom-port` sirven para medir el rendimiento de kernels específicos en gfx1151 frente a las implementaciones de referencia de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de corrección aparecen sin evidencia registrada en esta revisión.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Un checkpoint de 31B en Q4_K_M ronda los 18-20 GB de pesos, pero la tarjeta no publica cifras de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete está etiquetado con `strix-halo`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system y del backend `amdgpu://`.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom`). La tarjeta advierte de que la versión publicada hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `bbb57cca9b` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecución recomendadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las medidas de rendimiento frente a llama.cpp no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom | 31B (Q4_K_M) | 40.960 tokens | Loom (AMD, borrador) | MIT | Paquete `.loom` en HF; requiere compilar `loom-serve` |
| ego-ai/Gemma-4-31B-Persona-Voice-GGUF | 31B (GGUF) | no disponible | llama.cpp y compatibles | no disponible | Checkpoint GGUF en HF |
| Gemma-4-31B (modelo upstream) | 31B | no disponible | múltiples | no disponible | no disponible |

La comparativa se limita al checkpoint base y al modelo upstream porque la información proporcionada no incluye otros paquetes Loom ni datos de rendimiento de alternativas. El paquete Loom se diferencia del GGUF original en el runtime (Loom frente a llama.cpp) y en las limitaciones añadidas: sin imagen ni audio, concurrencia 1 y estado de tool calling sin determinar.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `bbb57cca9b` con backports; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavía, lo que exige compilar `loom-serve` manualmente.
- Sin evidencias de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay garantía documentada de que la salida coincida con llama.cpp.
- Sin medidas de rendimiento: no hay cifras de latencia ni throughput en Strix Halo para esta revisión.
- Capacidades del upstream perdidas: el modelo base soporta imagen y audio, pero Loom no; no se pueden usar en este paquete.
- Tool calling y razonamiento sin determinar: no hay evidencia de que funcionen en este runtime; no usar en producción sin validación previa.
- Concurrencia limitada a 1 petición: no apto para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- Límite de salida de 4.096 tokens: las respuestas largas deben trocearse.
- Idiomas no declarados: la tarjeta no especifica qué idiomas soporta; conviene validar el comportamiento en castellano antes de desplegar.
- Riesgo de alucinación y sesgos: no hay información específica del checkpoint base en la documentación proporcionada; aplican los riesgos habituales de un modelo de lenguaje de 31B.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no se detalla en la información disponible; conviene verificarla antes de uso comercial.
- Hardware restringido: depende de ROCm/hrx-system y de GPUs AMD; no hay soporte documentado para NVIDIA.
- Repositorio vacío en el momento de la consulta: 0 descargas, 0 likes y tamaño de repo 0,0 GB, lo que sugiere que los artefactos pueden no estar publicados o que la tarjeta es preliminar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom
- Checkpoint base GGUF: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

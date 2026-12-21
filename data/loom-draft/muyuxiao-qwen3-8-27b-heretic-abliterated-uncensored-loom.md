# loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `RVN-Q4_K_M.gguf` de `Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), orientada al ecosistema Loom sobre ROCm/hrx-system.

El objetivo no es entrenar un modelo nuevo, sino portar el GGUF a un runtime alternativo a llama.cpp para GPUs AMD, en concreto los runners Strix Halo (APU con memoria unificada). El paquete sirve el modelo con una API compatible con OpenAI (`/v1/chat/completions`) y reporta comparativas de rendimiento frente a llama.cpp ROCm.

Es relevante porque documenta una alternativa de inferencia para hardware AMD de gama integrada, con cifras de prefill claramente superiores a llama.cpp en documentos de 1k a 16k tokens, aunque con una advertencia explícita: es un runtime en borrador que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen3.8-27B; no se detalla en la información) |
| Parametros totales | 27B (según el nombre del checkpoint base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el servidor llama.cpp de referencia se lanzó con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |
| Concurrencia | 1 petición concurrente |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Tamaño del repo | 0,0 GB (no se reporta contenido efectivo) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El paquete es un artefacto de despliegue, no un modelo entrenado desde cero: el checkpoint GGUF base es `Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, cuantizado en Q4_K_M, y `loom-port` genera los programas `.loom` que lo ejecutan sobre el runtime hrx-loom.

La innovación técnica destacable está en el runtime, no en los pesos. El paquete se construyó con `loom-port` en el commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85` con backports de runtime. Se sirve con `loom-serve` usando `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria del preset en lugar de crecimiento elástico). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa queda marcada como no aplicable.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "no determinado" en la información disponible.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento configurable: estado "no determinado".
- Muestreo: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Capacidades multilingües: no disponible.
- Concurrencia limitada a 1 petición simultánea en el preset publicado.

## Casos de uso

- Asistente conversacional local en APU AMD Strix Halo: el paquete permite servir un modelo de 27B cuantizado en Q4_K_M con una API compatible con OpenAI en un equipo con memoria unificada, sin necesidad de GPU discreta de gran VRAM.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición y un prefill de 492 a 513 tokens/s en documentos de 1k a 2k tokens, resulta adecuado para resumir, extraer datos o responder preguntas sobre informes extensos en local.
- Evaluación de runtimes alternativos a llama.cpp en ROCm: el paquete incluye metodología y cifras medibles (decode y prefill por tramos de contexto), por lo que sirve como banco de pruebas reproducible para comparar motores de inferencia en AMD.
- Desarrollo de aplicaciones sobre el ecosistema Loom: los programas `.loom` y el `model.json` permiten integrar el modelo en flujos que usen `loom-fetch`, `loom-serve` o Lemonade, con el endpoint HTTP estándar.
- Prototipado de chatbots de un solo usuario: la limitación a 1 petición concurrente encaja con entornos de escritorio o estaciones de trabajo individuales, no con servicios multiusuario.
- Pruebas de portabilidad de checkpoints GGUF a otros runtimes: al tratarse de un port generado automáticamente desde el GGUF sin LLM en el bucle, es útil para validar la fidelidad del proceso de portado frente a la referencia de llama.cpp.
- Investigación sobre modelos sin censura ("abliterated"): el checkpoint base está orientado a ese fin, aunque este paquete no añade garantías ni evaluaciones de calidad al respecto.

## Benchmarks y rendimiento

Mediciones del propio paquete en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, comparadas con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts. Los valores son la mediana de 3 sesiones; un margen dentro de ±3 % se considera empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 492,7 | +44 % |
| Prefill tok/s, documento 2k | 513,4 | +45 % |
| Prefill tok/s, documento 8k | 508,4 | +43 % |
| Prefill tok/s, documento 16k | 429,3 | +25 % |
| Prefill tok/s, documento 32k | 302,2 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Configuración de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`. Loom se sirvió con el preset del paquete y espera activa. No se hizo barrido de ajuste en ninguno de los dos motores. La medición se realizó el 2026-12-20 en un runner X2-LA03-S04-D03 con hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`).

No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un checkpoint de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, pero la información proporcionada no confirma la cifra exacta ni el overhead del pool.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch con límite de 85 W.
- Compatibilidad con GPU de consumo: no confirmada en la información; el runtime usa `amdgpu://` y el paquete está etiquetado para Strix Halo.
- Backend: ROCm/hrx-system, con `loom-serve` compilado desde el commit `85a695125d` de loom-port.
- Opciones de despliegue: Lemonade (`lemonade pull`), `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`, o compilación manual con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 13,4 tok/s con prompt corto y 11,0 tok/s a 32k de contexto; prefill de 492,7 a 513,4 tok/s en documentos de 1k a 2k y 302,2 tok/s a 32k.
- Ajuste recomendado: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reserva fija de memoria.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, Qwen3.8-27B Q4_K_M) | llama.cpp ROCm b1412 sobre el mismo GGUF | Modelos de 27B en formato GGUF servidos con Ollama/vLLM |
|---|---|---|---|
| Parametros | 27B | 27B | 27B (mismo checkpoint o equivalentes) |
| Contexto | 40.960 tokens por petición | 65.536 configurado en el servidor | Variable según runtime |
| Decode (prompt corto) | 13,4 tok/s | ~2 % inferior | no disponible |
| Prefill 1k-8k | 492-513 tok/s | ~43-45 % inferior | no disponible |
| Prefill 32k | 302,2 tok/s | ~5 % superior | no disponible |
| Licencia | MIT | MIT (runtime) | MIT (checkpoint) |
| Disponibilidad | Borrador; hrx-loom 0.3.0 y Lemonade publicados no lo sirven aún | Estable y ampliamente desplegado | Amplia |
| Concurrencia | 1 petición | Configurable con `-np` | Configurable |

No se dispone de datos comparativos con otros modelos de la misma categoría (por ejemplo, otros 27B cuantizados en Q4_K_M) en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta, por lo que no hay validación publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia de 1 petición: no apto para servicios multiusuario sin cambios en el preset.
- Límite de salida de 4.096 tokens por defecto en el preset.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream sí la tiene.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "no determinado": no hay garantía de comportamiento en producción para esas funciones.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base y del modelo original Qwen3.8-27B antes de uso comercial.
- El checkpoint base es un modelo "abliterated" y "uncensored": no hay evaluaciones publicadas de calidad, sesgos o seguridad en la información disponible, y el filtrado de contenido suele ser reducido en este tipo de ajustes.
- Sesgos conocidos y riesgo de alucinación: no disponible; no se han publicado evaluaciones al respecto.
- Idiomas soportados: no disponible.
- Medido únicamente en Strix Halo a 85 W; el rendimiento en otras GPU AMD o NVIDIA no está documentado.
- El tamaño del repositorio se reporta como 0,0 GB, lo que no refleja el contenido real; conviene comprobar los ficheros antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50614292218
- Fichero info.json con throughput y fuentes de medición: https://huggingface.co/loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom/blob/main/info.json

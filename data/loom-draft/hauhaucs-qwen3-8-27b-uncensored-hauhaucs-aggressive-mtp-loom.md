# loom-draft/HauhauCS-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-loom

## Resumen

Este repositorio no contiene un modelo entrenado de forma independiente, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF`, en su variante cuantizada `IQ4_XS`. El autor del paquete es `loom-draft`, que lo publica con la herramienta `loom-port` y lo orienta a la pila de ejecución Loom sobre GPUs AMD (ROCm/hrx-system), con mención explícita al APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un Qwen3.8 de 27.000 millones de parámetros, afinado para eliminar filtros de contenido ("uncensored") y con soporte de MTP (multi-token prediction, decodificación especulativa). El paquete Loom expone una API compatible con OpenAI en `/v1/chat/completions`, con 40.960 tokens de contexto por petición, 4.096 tokens de salida máxima y una sola petición concurrente.

Su relevancia es acotada: se trata de un borrador de runtime (`loom-draft`) con 0 descargas y 0 likes, cuyos programas no son servibles por la versión publicada de `hrx-loom` 0.3.0 ni por Lemonade, y cuyas mediciones de rendimiento y puertas de corrección figuran como "no re-medidas". Es útil como referencia técnica del ecosistema Loom, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); el paquete Loom no documenta detalles internos |
| Parametros totales | 27.000 millones (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | IQ4_XS (GGUF de origen); el paquete Loom usa pesos `weights.loom` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`); checkpoint base en GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura del modelo subyacente más allá de su nombre: un Qwen3.8 de 27.000 millones de parámetros, afinado por `HauhauCS` con la etiqueta "Uncensored" y "Aggressive", y con MTP (multi-token prediction) habilitado en el checkpoint base. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otro método de alineamiento.

Lo que sí describe la tarjeta es la capa de despliegue: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF sin intervención de un LLM en el bucle, compilados contra ROCm/hrx-system (commit `4804a0259e`) con backports propios del runtime. El paquete incluye `tokenizer.json`, `llm_config.json` (configuración desde la que se generaron los programas), `info.json` (mediciones y evidencias de puertas) y `REPORT.md` (metodología). La decodificación especulativa figura como "no aplicable" en la tabla de características del paquete, pese a que el checkpoint base se anuncia con MTP.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling / function calling: estado "no determinado" en la tabla de características del paquete.
- Razonamiento / thinking: estado "no determinado"; el paquete no confirma el modo de razonamiento del modelo base.
- Esfuerzo de razonamiento (reasoning effort): "no determinado".
- Muestreo (temperature, top_k, seed, penalizaciones): "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta según la propia tarjeta.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponibles en la información del paquete.
- Concurrencia: limitada a 1 petición simultánea.

## Casos de uso

- Evaluación del runtime Loom sobre AMD: el paquete sirve para probar `loom-serve` y la pila ROCm/hrx-system en GPUs AMD, incluida la Strix Halo (gfx1151), antes de adoptar la tecnología en un pipeline real.
- Integración con Lemonade: mediante `lemonade pull loom-draft/HauhauCS-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-loom` se puede desplegar el modelo en un servidor local con API OpenAI-compatible, útil para prototipos de asistentes conversacionales en estación de trabajo.
- Procesamiento de documentos largos: los 40.960 tokens de contexto permiten resumir, extraer información o responder preguntas sobre contratos, informes o código fuente de varios miles de líneas en una sola petición.
- Sustitución de llama.cpp en entornos AMD: la tarjeta compara explícitamente contra llama.cpp (puertas `golden`, `compare`, `kl`), por lo que el paquete interesa a quien quiera validar si Loom reproduce la salida de referencia del mismo GGUF en hardware AMD.
- Generación de código en local: un modelo de 27.000 millones en IQ4_XS cabe en memoria unificada de APUs de gama alta, lo que permite asistencia de código sin conexión a servicios en la nube.
- Investigación sobre modelos sin filtros: el checkpoint base "Uncensored" se orienta a estudios de comportamiento de modelos sin alineamiento restrictivo; el paquete Loom facilita reproducir esas evaluaciones en hardware AMD.
- Base para desarrollo de kernels: los programas `.loom` generados y las puertas `kernel_tests` sirven como banco de pruebas para quien desarrolle kernels de inferencia en ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir", y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "no re-medidas". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la tarjeta. Para un modelo de 27.000 millones en IQ4_XS, el orden de magnitud habitual es de 14 a 16 GB de pesos, más KV cache para 40.960 tokens; esta cifra es una estimación general y no un dato publicado del paquete.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponibles; el paquete está orientado a AMD vía ROCm/hrx-system (`--device=amdgpu://`).
- Compatibilidad con GPU de consumo: no confirmada; el único hardware mencionado es el APU Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con Bazel), `loom-fetch` para descarga, y Lemonade para la instalación. La versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-loom | 27B | 40.960 tokens | Paquete Loom | MIT | Borrador, 0 descargas |
| HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 27B | no disponible | GGUF (IQ4_XS) | MIT (según este paquete) | Checkpoint base, ejecutable con llama.cpp |
| Qwen3.8-27B (modelo original de Qwen) | 27B | no disponible | safetensors/GGUF | no disponible | No referenciado en la información |

La comparativa se limita al checkpoint base y a la familia Qwen3.8; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- Es un borrador de runtime: los programas se generaron contra una revisión concreta de ROCm/hrx-system y no funcionan con `hrx-loom` 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde el commit indicado.
- Ninguna puerta de corrección tiene evidencia registrada; no hay garantía de que la salida coincida con la de llama.cpp.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "no determinados": no se debe asumir su funcionamiento en producción.
- La entrada de imagen no está soportada por Loom aunque el modelo upstream sí la soporte.
- Concurrencia de 1 petición: no apto para cargas con múltiples usuarios simultáneos.
- El modelo base está etiquetado como "Uncensored" y "Aggressive": cabe esperar menor rechazo de contenidos sensibles y mayor riesgo de respuestas inapropiadas; requiere filtros y moderación propios en cualquier despliegue.
- Riesgo de alucinación no evaluado; no hay benchmarks que lo cuantifiquen.
- Idiomas soportados no documentados.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no se detalla en la información disponible; conviene verificarla antes de uso comercial.
- Repositorio de 0,0 GB y sin descargas ni likes: no hay evidencia de uso ni mantenimiento.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-loom
- Checkpoint base: https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

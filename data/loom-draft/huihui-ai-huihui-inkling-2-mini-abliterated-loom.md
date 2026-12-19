# loom-draft/huihui-ai-Huihui-Inkling-2-Mini-abliterated-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de ejecución en formato Loom (`.loom`) generado automáticamente a partir del checkpoint GGUF `huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF`, concretamente del fichero `unsloth/Inkling-2-Mini-UD-Q4_K_XL.gguf`. El modelo subyacente es Inkling-2-Mini en una variante "abliterated" (sin rechazos) producida por huihui-ai, y el paquete Loom lo publica el usuario `loom-draft` con la herramienta `loom-port` (commit `85a695125d`), sin intervención de ningún LLM en el proceso de generación.

El objetivo del paquete es portar el GGUF a la pila de ejecución Loom de ROCm (`hrx-system`), pensada para aceleradores AMD, con especial atención al SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El autor lo marca explícitamente como *draft runtime*: los programas generados no funcionan con la versión publicada `hrx-loom 0.3.0` ni con Lemonade, y requieren compilar `loom-serve` desde el mismo commit de `loom-port`.

La relevancia es de nicho: sirve para evaluar la compatibilidad de un GGUF cuantizado con el backend Loom en hardware AMD, no como ficha de un modelo nuevo. El repositorio aparece vacío (0,0 GB) y sin descargas ni valoraciones, y las mediciones de rendimiento y correctitud de Strix Halo están marcadas como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF `Inkling-2-Mini-UD-Q4_K_XL.gguf`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic 4-bit K-quant) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como `.loom` (`weights.loom`, `program/*.loom`) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna del modelo base en la documentación disponible: el paquete solo describe el proceso de conversión, no el diseño de red, el número de parámetros ni los datos de entrenamiento. Lo poco que sí consta es que el checkpoint de origen es un GGUF cuantizado con el esquema UD-Q4_K_XL de Unsloth, derivado de `huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF`, a su vez una variante "abliterated" (eliminación o atenuación de rechazos mediante modificación de pesos) del modelo Inkling-2-Mini.

La innovación técnica del repositorio no está en el modelo sino en el compilador: `loom-port` traduce el GGUF a programas `.loom` que `loom-serve` ejecuta sobre el backend ROCm/hrx-system, con soporte de API compatible con OpenAI, gestión de memoria con `pool_backing=fixed` y espera activa de finalizaciones de GPU mediante `completion_spin_ns=4294967295`. No se documenta decodificación especulativa (marcada como "not applicable"), ni RLHF/DPO.

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición y límite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia de una única petición simultánea.
- Tool calling: estado "not determined" (no verificado).
- Razonamiento / thinking: marcado como "not applicable" en el paquete Loom; el esfuerzo de razonamiento figura como "not determined".
- Entrada de imagen: no soportada en Loom, aunque el modelo de origen sí la tiene según la propia model card.
- Audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".

## Casos de uso

- Evaluación de compatibilidad de GGUF con Loom en AMD: cargar el paquete con `loom-serve` sobre una GPU gfx1151 para comprobar si los programas generados producen tokens coherentes frente a la referencia de llama.cpp.
- Desarrollo de kernels y backends ROCm: el repositorio sirve como banco de pruebas para las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) de `loom-benchmark` sobre un modelo cuantizado real.
- Servidor local de chat en Strix Halo: con 40.960 tokens de contexto y API OpenAI, puede exponerse en `127.0.0.1:8080` para integrarse en clientes que hablen el protocolo de chat completions.
- Pruebas de cuantización 4-bit: comparar la salida del UD-Q4_K_XL ejecutado en Loom frente a llama.cpp con las mismas semillas y prompts para medir divergencias.
- Integración con Lemonade: el flujo `lemonade pull loom-draft/huihui-ai-Huihui-Inkling-2-Mini-abliterated-loom` está documentado, aunque el propio autor advierte de que la versión publicada de Lemonade todavía no puede servir estos programas.
- Investigación sobre modelos "abliterated": el checkpoint de origen elimina rechazos, lo que resulta útil para estudiar el comportamiento de modelos sin alineamiento de seguridad en entornos controlados.
- Experimentación con razonamiento multi-turno y tool calling: pendiente de validación, ya que las puertas `agent` y `agent_think_off` no tienen ejecución registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete está pensado para el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el tamaño exacto del checkpoint no consta en la ficha.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo declarado. No se documentan otras GPU.
- GPU de consumo: no hay datos sobre compatibilidad con tarjetas NVIDIA o AMD discretas; el backend es ROCm/hrx-system.
- Despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`, aunque para estos programas hay que compilarlo desde el commit `85a695125d` de `loom-port` con Bazel), `loom-fetch` para descargar el paquete y Lemonade como cliente (no funcional con la versión publicada).
- Latencia y throughput: no disponibles; no se han registrado mediciones en Strix Halo.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (paquetes Loom para AMD) ni datos del modelo base que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| loom-draft/huihui-ai-Huihui-Inkling-2-Mini-abliterated-loom | no disponible | 40.960 tokens | MIT | `.loom` (GGUF UD-Q4_K_XL) | Draft runtime, sin mediciones |
| huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF | no disponible | no disponible | MIT | GGUF | Checkpoint de origen |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Runtime en estado draft: los programas generados con `loom-port` `85a695125d` no funcionan con `hrx-loom 0.3.0` publicado ni con Lemonade; es obligatorio compilar `loom-serve` desde ese commit.
- Repositorio vacío: el tamaño del repo es 0,0 GB, con 0 descargas y 0 valoraciones; no hay evidencia de que los artefactos estén completos o hayan sido probados.
- Sin mediciones: todas las puertas de correctitud y el rendimiento en Strix Halo están sin re-medir; no hay garantía de que la salida coincida con llama.cpp.
- Concurrencia limitada a una petición simultánea, lo que impide servir cargas multiusuario.
- Sin soporte de imagen en Loom, pese a que el modelo de origen sí la tiene.
- Tool calling, muestreo y esfuerzo de razonamiento sin determinar.
- Modelo "abliterated": la eliminación de rechazos implica que el modelo puede generar contenido que otros modelos alineados rechazarían; requiere filtrado y políticas de uso en producción.
- Licencia MIT en el paquete, heredada del checkpoint; conviene verificar las condiciones del modelo base original antes de uso comercial.
- La búsqueda web no devolvió información relevante: los resultados corresponden a Loom (la herramienta de grabación de vídeo) y a la marca textil Loom, sin relación con este proyecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-Inkling-2-Mini-abliterated-loom
- Checkpoint base: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Backend ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

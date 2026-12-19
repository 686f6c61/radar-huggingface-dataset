# loom-draft/mradermacher-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de ejecución en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF cuantizado en Q4_K_M de `mradermacher/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-i1-GGUF`. El modelo subyacente es un destilado de DeepSeek-V4.1-Flash sobre una base Qwen de 9B parámetros, denominado "Abliterated-i1", y empaquetado para su ejecución en GPUs AMD mediante el runtime `hrx-system` (ROCm) y la herramienta `loom-serve`.

El paquete está orientado a hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) y expone una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es limitada y experimental: se trata de un "draft runtime" cuyos programas no pueden servirse con la versión publicada de `hrx-loom` 0.3.0 ni con Lemonade, y las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir.

El repositorio tiene 0 descargas y 0 likes, tamaño de 0.0 GB y fue creado el 19 de diciembre de 2026. No hay información disponible sobre arquitectura interna, datos de entrenamiento ni benchmarks del modelo subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente: destilado de DeepSeek-V4.1-Flash sobre base Qwen de 9B; detalles internos no disponibles) |
| Parámetros totales | 9B (según el nombre del checkpoint; no confirmado en la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo subyacente. El nombre del checkpoint indica que se trata de un destilado de DeepSeek-V4.1-Flash sobre una base Qwen de 9B parámetros, con una variante denominada "Abliterated-i1". No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El paquete Loom en sí es un artefacto de despliegue generado por `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`), con backports de runtime propios. Incluye programas `.loom` generados, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El runtime admite una concurrencia de 1 petición y un máximo de 4.096 tokens de salida por preset. No se indica decodificación especulativa (marcada como "not applicable") ni modo de razonamiento (marcado como "not determined").

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición.
- Concurrencia de 1 petición simultánea.
- Máximo de 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: no determinado ("not determined").
- Razonamiento / thinking: no determinado ("not determined").
- Esfuerzo de razonamiento: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en una Ryzen AI Max+ 395 mediante `loom-serve`, útil para prototipos de generación de texto en hardware AMD integrado sin depender de CUDA.
- Evaluación de la pila Loom: sirve para probar el runtime `hrx-system` y el generador `loom-port` con un modelo de 9B cuantizado en Q4_K_M, comparando su corrección frente a llama.cpp.
- Pruebas de integración con clientes OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes existentes (SDK de OpenAI, herramientas de chat) para validar compatibilidad de API.
- Experimentación con destilados de DeepSeek: permite ejecutar localmente un destilado de DeepSeek-V4.1-Flash sobre base Qwen de 9B para comparar su comportamiento cualitativo frente al modelo original.
- Benchmarking de kernels generados: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) para validar los kernels generados frente a implementaciones de referencia.
- Desarrollo de pipelines de inferencia en ROCm: útil como caso de prueba para integrar `loom-serve` en flujos de despliegue sobre AMD, dado que el runtime aún no está soportado por las versiones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint es un GGUF Q4_K_M de un modelo de 9B, lo que típicamente requiere del orden de 5-6 GB de memoria, pero no se confirma en la información proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), único hardware mencionado en la model card.
- Compatibilidad con GPU de consumo: no disponible; el paquete está generado específicamente para el backend AMD `amdgpu://` de Loom.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). Se advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas generados no pueden servirse con `hrx-loom` 0.3.0 ni con Lemonade; requieren compilar `loom-serve` desde un commit concreto de `loom-port`.
- Todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de corrección.
- Tool calling y modo de razonamiento no determinados; no se recomienda su uso en producción para agentes o function calling sin validación previa.
- La entrada de imagen no está soportada por Loom, aunque el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición simultánea.
- Máximo de 4.096 tokens de salida por petición.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- Licencia MIT, lo que permite uso comercial, pero el estado experimental del runtime y la ausencia de validación de corrección desaconsejan su uso en producción.
- Repositorio con 0 descargas y 0 likes; sin evidencia de uso o mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-i1-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

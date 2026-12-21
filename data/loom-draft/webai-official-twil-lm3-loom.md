# loom-draft/webAI-Official-TwIL-LM3-loom

## Resumen

`loom-draft/webAI-Official-TwIL-LM3-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF `TwIL-LM3-Q4_K_M.gguf` del modelo base `webAI-Official/TwIL-LM3`. No es un modelo entrenado desde cero, sino un artefacto de portabilidad producido con la herramienta `loom-port` (commit `85a695125d`, sin LLM en el bucle) para ejecutar el GGUF sin modificar sobre el runtime AMD Loom (`ROCm/hrx-system`).

El paquete está orientado a hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y expone una API compatible con OpenAI (`/v1/chat/completions`) a través de `loom-serve` o del servidor Lemonade. Su relevancia es acotada pero específica: permite servir un checkpoint GGUF preexistente en GPUs AMD mediante kernels generados, sin depender de llama.cpp, con un contexto de 40.960 tokens por petición y un límite de 4.096 tokens de salida.

Se trata de un borrador de runtime: la model card advierte explícitamente de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas, y de que las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no documenta la arquitectura del modelo base; solo se indica que es un transformer GGUF servido por kernels Loom generados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (checkpoint `TwIL-LM3-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`program/*.loom`, `weights.loom`) más `tokenizer.json`, `llm_config.json`, `model.json` y `info.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no incluye información sobre el entrenamiento del modelo base `webAI-Official/TwIL-LM3`: no se documentan número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detalla la arquitectura interna del checkpoint (tipo de atención, número de capas, dimensión oculta o si emplea técnicas como atención lineal o decodificación especulativa).

Lo que sí documenta la model card es la capa de ejecución: `loom-port` genera programas `.loom` y kernels a partir del GGUF y de `llm_config.json`, dirigidos al runtime `hrx-system` de ROCm. El paquete se generó contra la revisión `cffb8e5e85` de `ROCm/hrx-system` con backports de runtime propios de `loom-port`. Las funciones de decodificación especulativa, razonamiento y esfuerzo de razonamiento figuran como "no aplicable" en la tabla de características, y el soporte de tool calling, modo de razonamiento y muestreo aparecen como "no determinado".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, apto para documentos largos y conversaciones multi-turno extensas.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling / function calling: no determinado.
- Razonamiento o modo thinking: no determinado.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingües: no disponible.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado; las puertas de corrección correspondientes no se han vuelto a medir.

## Casos de uso

- Servicio de chat local en estaciones de trabajo AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI, lo que permite conectar clientes existentes sin adaptadores propios. Es adecuado porque los kernels se generan específicamente para gfx1151.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y 4.096 de salida, encaja en tareas de resumen, extracción de datos y preguntas sobre documentos de decenas de miles de tokens, siempre que la carga sea de una sola petición a la vez.
- Evaluación de la cadena de herramientas Loom: el paquete sirve como caso de prueba reproducible para validar `loom-port`, `loom-fetch` y `loom-serve` frente a las puertas de corrección (`golden`, `compare`, `kl`, `sampling`) usando como referencia llama.cpp sobre el mismo GGUF.
- Integración en Lemonade: el comando `lemonade pull loom-draft/webAI-Official-TwIL-LM3-loom` permite desplegar el modelo desde el gestor de Lemonade una vez que la versión publicada de `hrx-loom` incluya la revisión necesaria.
- Desarrollo de aplicaciones de un solo usuario: para prototipos de asistentes personales o herramientas internas donde la concurrencia de 1 petición es suficiente y no se requiere tool calling verificado.
- Comparación de rendimiento entre runtimes: el paquete está diseñado para medirse frente a llama.cpp en el mismo hardware, de modo que sirve para estudios de portabilidad de GGUF a kernels generados en GPUs AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no medidas en ese hardware.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el runtime `hrx-system` de ROCm.
- VRAM estimada: no disponible. El paquete usa cuantización Q4_K_M, pero la model card no publica el tamaño de los pesos ni el consumo de memoria.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que genera kernels para el backend AMD Loom.
- Opciones de despliegue:
  - `loom-serve` con `hrx-loom[hf]==0.3.0`, aunque la model card advierte de que esa versión publicada no puede servir los programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
  - Lemonade (`lemonade pull loom-draft/webAI-Official-TwIL-LM3-loom`), con la misma salvedad de versión.
- Descarga de artefactos: `loom-fetch huggingface:loom-draft/webAI-Official-TwIL-LM3-loom:chat --output=SmolLM3-3B`.
- Opciones de ejecución recomendadas en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han publicado mediciones en Strix Halo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan compararlo con alternativas de la misma categoría. Como referencia estructural, el único punto de comparación mencionado en la model card es llama.cpp ejecutando el mismo checkpoint GGUF, que se usa como referencia para las puertas de corrección y para las mediciones de rendimiento pendientes.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron contra una revisión concreta de `ROCm/hrx-system` (`cffb8e5e85`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit indicado.
- Estado de validación: todas las puertas de corrección y las mediciones de rendimiento en Strix Halo figuran como no medidas, por lo que no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Funcionalidades sin determinar: tool calling, modo de razonamiento y comportamiento de muestreo no están verificados; no deben asumirse en producción.
- Concurrencia limitada a 1 petición simultánea, lo que descarta despliegues multiusuario.
- Límite de 4.096 tokens de salida por petición, que puede ser insuficiente para generaciones largas.
- Dependencia de hardware: solo se documenta soporte para AMD Strix Halo (gfx1151); no hay información sobre otros aceleradores.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al tratarse de un modelo de lenguaje sin ficha de alineamiento publicada, deben evaluarse antes de uso en producción.
- Licencia MIT: permite uso comercial, pero el paquete no documenta la licencia ni las condiciones del checkpoint de origen más allá de la etiqueta `license: mit` en el repositorio.
- El repositorio tiene 41 descargas y 0 likes, sin pipeline declarado, lo que indica un artefacto experimental con poca validación comunitaria.
- La model card menciona `HuggingFaceTB/SmolLM3-3B` en el ejemplo de petición y en el nombre de salida de `loom-fetch`, lo que sugiere una posible relación con ese modelo base, pero no se confirma en la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/webAI-Official-TwIL-LM3-loom
- Modelo base: https://huggingface.co/webAI-Official/TwIL-LM3
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

# loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.Q4_K_M.gguf` publicado por mradermacher. El paquete lo genera `loom-port` a partir del GGUF sin modificar, sin intervención de un LLM en el proceso, y está orientado a ejecutarse en GPUs AMD mediante el runtime `hrx-loom` sobre ROCm.

El modelo subyacente es un fine-tune de 4.000 millones de parámetros (según el nombre del checkpoint) en cuantización Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por petición, salida máxima de 4.096 tokens y concurrencia de una sola petición. La etiqueta "UNCENSORED-heretic" indica que se trata de una variante con las restricciones de alineación relajadas o eliminadas, lo que tiene implicaciones directas para su uso en producción.

Su relevancia es fundamentalmente de infraestructura: demuestra el estado embrionario del ecosistema Loom para servir GGUF en hardware AMD (concretamente Strix Halo, gfx1151), aunque la propia tarjeta advierte de que es un runtime en borrador, que las mediciones de rendimiento y las puertas de corrección aún no se han vuelto a medir y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no documenta la arquitectura del modelo subyacente) |
| Parametros totales | 4B (según el nombre del checkpoint; no confirmado en la tarjeta) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) y programas Loom generados (`.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Runtime | hrx-loom sobre ROCm (build de borrador desde loom-port `c78994a957`) |
| Hardware objetivo | AMD Strix Halo (gfx1151) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La tarjeta no documenta la arquitectura del modelo base ni su proceso de entrenamiento: no hay información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones como decodificación especulativa o atención lineal. Lo único que se indica explícitamente es que la decodificación especulativa no aplica en este paquete y que el "reasoning effort" tampoco.

Lo que sí describe la tarjeta es la arquitectura del *paquete de despliegue*: `loom-port` compila el GGUF en programas Loom (kernels generados y un fichero `weights.loom`), acompañados de `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente y un `REPORT.md` con la metodología de medición. El paquete se ejecuta con `loom-serve` usando `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en la GPU) y `--pool_backing=fixed` (el pool de memoria se reserva por adelantado en lugar de crecer de forma elástica).

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling / function calling: estado "no determinado" en la tarjeta; existe una puerta de corrección (`agent`) para bucles multi-turno con herramientas, pero no se ha vuelto a medir.
- Razonamiento / modo thinking: estado "no determinado"; el "reasoning effort" no aplica.
- Entrada de imagen: no soportada en Loom, aunque el modelo original sí la tiene según la tarjeta.
- Entrada y salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de la cadena de herramientas Loom en hardware AMD: el paquete sirve para probar `loom-fetch`, `loom-serve` y la API OpenAI-style sobre una GPU Strix Halo (gfx1151), validando el flujo completo antes de que exista una release estable de hrx-loom.
- Prototipado local de asistentes conversacionales: con 40.960 tokens de contexto y una ventana de salida de 4.096 tokens, el modelo puede mantener conversaciones multi-turno con documentos largos adjuntos en un equipo con GPU AMD integrada.
- Generación de texto en entornos sin conectividad: al ser un GGUF Q4_K_M de 4B y licencia MIT, puede desplegarse en local sin depender de servicios en la nube, siempre que se acepte la naturaleza de borrador del runtime.
- Integración en pipelines internos de pruebas: la API `/v1/chat/completions` permite sustituir un endpoint OpenAI por el servidor local en tests de integración, aunque con concurrencia limitada a una petición.
- Estudio de cuantización y fidelidad numérica: las puertas `golden`, `compare` y `kl` están diseñadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que convierte este paquete en un banco de pruebas para medir divergencias de kernels.
- Experimentación con modelos "uncensored": para investigadores que quieran estudiar el comportamiento de variantes sin alineación, con la advertencia de que no hay mediciones de seguridad ni de calidad publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para este paquete "aún no se han vuelto a medir" en Strix Halo (gfx1151), y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay comparación de rendimiento frente a llama.cpp para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Para un modelo de 4B en Q4_K_M, la estimación habitual ronda los 3-4 GB de pesos más overhead de contexto, pero no hay medición publicada para este paquete.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el paquete está generado para el backend ROCm/hrx-system y no se documenta soporte para NVIDIA ni para otras GPU AMD.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/...`). La tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Concurrencia: 1 petición simultánea.
- Ajustes de ejecución relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (reserva de memoria por adelantado).

## Comparativa con modelos similares

No disponible. La tarjeta no incluye comparativas con otros modelos, y el paquete es específico del runtime Loom sobre Strix Halo, por lo que no hay alternativas directamente equivalentes documentadas. Como referencia estructural, el propio ecosistema cita llama.cpp como implementación de referencia para las puertas de corrección, pero no se publican cifras comparativas para este paquete.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `c78994a957`, construido contra ROCm/hrx-system `4804a0259e` con backports de runtime; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit concreto.
- Sin mediciones: todas las puertas de corrección y el rendimiento en Strix Halo figuran como no medidos; no hay evidencia publicada de que la salida coincida con llama.cpp ni de que las funciones de muestreo, tool calling o razonamiento funcionen.
- Tool calling y razonamiento sin determinar: la tarjeta marca ambos como "not determined", por lo que no deben asumirse en producción.
- Visión no soportada en Loom: aunque el modelo original tiene entrada de imagen, el runtime Loom no la soporta.
- Concurrencia limitada a una petición: no apto para cargas con múltiples usuarios simultáneos sin escalado externo.
- Modelo "UNCENSORED-heretic": la variante implica restricciones de alineación relajadas o eliminadas; no hay evaluación de seguridad, sesgos ni tasas de alucinación publicada. Requiere filtros y supervisión propios si se expone a usuarios.
- Licencia MIT: permisiva para uso comercial, pero la licencia del modelo base y del checkpoint de mradermacher no se detalla en la información disponible; conviene verificarla antes de redistribuir.
- Idiomas no documentados: no hay lista de idiomas soportados ni evaluación multilingüe.
- Tamaño del repo de 0,0 GB y 0 descargas: el paquete es muy reciente (creado y actualizado el 2026-12-17) y no tiene adopción ni validación comunitaria.
- Los resultados de búsqueda web devueltos corresponden a Loom (la herramienta de grabación de vídeo) y a la marca de ropa Loom, no al runtime Loom de este paquete; no aportan información técnica relevante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

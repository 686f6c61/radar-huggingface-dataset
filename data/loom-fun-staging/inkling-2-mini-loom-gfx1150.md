# loom-fun-staging/Inkling-2-Mini-Loom-gfx1150

## Resumen

Inkling-2-Mini-Loom-gfx1150 es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Inkling-2-Mini-GGUF`, en su variante de cuantización `Inkling-2-Mini-UD-Q4_K_XL.gguf`. Lo publica la organización `loom-fun-staging` mediante el flujo de trabajo `loom-skills`, orientado a ejecutar modelos multimodales sobre GPUs AMD Radeon mediante el runtime `hrx-loom` y el ecosistema Loom (vinculado a ROCm/hrx-system).

El paquete está especializado para la iGPU AMD Radeon 890M (arquitectura `gfx1150`) y expone una API compatible con OpenAI (`/v1/chat/completions`) con soporte de tool calling, modo de razonamiento configurable, entrada de imágenes a través de un proyector `mmproj-F16.gguf` y decodificación especulativa DFlash de profundidad 7 activada por defecto. Su relevancia radica en que demuestra la ejecución de un modelo multimodal de contexto nativo de 1.048.576 tokens sobre hardware de consumo AMD con memoria compartida vía GTT, aunque limitado en la práctica a 65.536 tokens por petición por el presupuesto de memoria del dispositivo.

El repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB y fue creado el 14 de diciembre de 2026. No es un modelo entrenado desde cero, sino un artefacto de compilación y empaquetado para un backend concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base `unsloth/Inkling-2-Mini-GGUF`; el paquete no la detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; 65.536 tokens por petición en Radeon 890M con `--memory_bytes=25000000000` |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); proyector de visión en F16 (`mmproj-F16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `weights.loom` y programas `program/*.loom`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros, capas o cabezas de atención. Lo único que se deduce del material es que el checkpoint original es un GGUF cuantizado en `UD-Q4_K_XL` y que el modelo es multimodal de tipo imagen-texto, con un proyector de visión separado en precisión F16.

Tampoco se documentan los datos de entrenamiento, el número de tokens procesados, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de este paquete no está en el entrenamiento, sino en el despliegue: los programas Loom se generan a partir de `llm_config.json` para la arquitectura `gfx1150`, e incluyen decodificación especulativa DFlash con profundidad 7 por defecto, usando el propio `unsloth/Inkling-2-Mini-GGUF` como modelo borrador (drafter). El paquete también expone un parámetro `reasoning_effort` con siete niveles (none, minimal, low, medium, high, xhigh, max; por defecto high) y permite desactivar el modo de razonamiento mediante `chat_template_kwargs: {"enable_thinking": false}`.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento activado por defecto, con control de esfuerzo mediante `reasoning_effort` en siete niveles.
- Tool calling y function calling con esquema OpenAI (`tools` y `tool_calls`).
- Entrada de imágenes en formato OpenAI (`image_url`), procesadas por el proyector `mmproj-F16.gguf`.
- Decodificación especulativa DFlash (profundidad 7) activada por defecto, con la garantía declarada de que la salida con decodificación especulativa activada es idéntica a la obtenida con ella desactivada (gate `spec`, no medido en esta tarjeta).
- Concurrencia de hasta 4 peticiones simultáneas.
- Límite de salida de 65.536 tokens (`max_tokens` del preset).
- Sin soporte de audio ni de salida de audio (marcado como no aplicable).
- El muestreo (`sampling`) figura como "not determined" en la tabla de características.

## Casos de uso

- Asistente conversacional local en equipos con iGPU AMD: el paquete sirve una API compatible con OpenAI en `127.0.0.1:8080`, de modo que cualquier cliente que hable el protocolo de chat completions puede conectarse sin adaptadores, con hasta 4 peticiones concurrentes y 65.536 tokens de contexto por petición en una Radeon 890M.
- Automatización con herramientas y agentes: el soporte de `tools`/`tool_calls` junto con el bucle de tool calling multi-turno permite construir agentes que consulten APIs externas, ejecuten funciones locales o encadenen pasos de razonamiento, con el modo de razonamiento ajustable según el coste de latencia aceptable.
- Análisis de documentos largos en hardware de consumo: el contexto nativo de 1.048.576 tokens (recortado a 65.536 en la iGPU por memoria) permite resumir o responder preguntas sobre informes extensos sin trocear el texto, siempre que el presupuesto de memoria del dispositivo lo permita.
- Procesamiento de imágenes con preguntas en lenguaje natural: la entrada `image_url` con el proyector F16 habilita tareas de descripción de capturas, extracción de información de documentos escaneados o clasificación visual, todo dentro del mismo endpoint de chat.
- Evaluación y prototipado de decodificación especulativa: al incluir DFlash con profundidad 7 y un conjunto de gates de corrección (`spec`, `golden`, `compare`, `kl`), el paquete sirve como banco de pruebas para medir el impacto de la decodificación especulativa frente a llama.cpp en la misma cuantización GGUF.
- Integración en pipelines de CI o scripts de línea de comandos: el flujo `loom-fetch` + `loom-serve` permite descargar el paquete con verificación de sha256 y arrancar el servidor con parámetros de memoria reproducibles (`--memory_bytes`, `--state_slab_bytes`, `--weight_slab_bytes`), lo que facilita pruebas automatizadas de prompts y salidas.
- Servicio de chat con razonamiento desactivable: para cargas sensibles a latencia se puede fijar `enable_thinking: false` o `reasoning_effort: none`, y para tareas de análisis complejo subir hasta `max`, sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el rendimiento en la Radeon 890M (gfx1150) "no está medido todavía", y todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- GPU objetivo: AMD Radeon 890M (arquitectura `gfx1150`), iGPU con memoria de sistema compartida vía GTT.
- Presupuesto de memoria del preset: `--memory_bytes=25000000000` (aproximadamente 25 GB), lo que exige una máquina de 32 GB de RAM con GTT configurado a al menos 24 GiB mediante `sudo amd-ttm --set 24` (paquete `amd-debug-tools` en Ubuntu) y reinicio posterior.
- Verificación del tamaño de GTT: `cat /sys/class/drm/card*/device/mem_info_gtt_total`.
- Memoria de estado y de pesos: slabs configurables con `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib`.
- No se indica compatibilidad con GPUs NVIDIA ni con GPUs AMD de escritorio; el paquete está generado para `gfx1150`, aunque la model card afirma que los ficheros del paquete son los mismos en todas las GPUs.
- Despliegue: runtime `hrx-loom` (versión 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch` y servicio con `loom-serve`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Loom-gfx1150 | no disponible | 1.048.576 nativos; 65.536 en Radeon 890M | no medido | MIT | paquete Loom para gfx1150 |
| unsloth/Inkling-2-Mini-GGUF (modelo base) | no disponible | no disponible en la información | no disponible | no disponible en la información | GGUF en Hugging Face |
| llama.cpp como referencia | no aplica | no disponible | referencia de los gates de corrección | MIT (proyecto) | multiplataforma |

La comparativa se limita al modelo base del que deriva el paquete y a llama.cpp, que la propia model card usa como referencia de corrección (greedy tokens, top-5 log-probs, comparación token a token). No se dispone de datos de parámetros, contexto ni rendimiento de alternativas de la misma categoría, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de evidencia de corrección: los doce gates de la tabla de correctitud figuran como "not measured", de modo que no hay verificación publicada de que las salidas coincidan con llama.cpp.
- Rendimiento sin medir en la GPU objetivo: la model card declara explícitamente que el rendimiento en la Radeon 890M no se ha medido.
- Contexto efectivo muy inferior al nativo: aunque el modelo soporta 1.048.576 tokens, el preset para Radeon 890M limita a 65.536 tokens por petición por el presupuesto de memoria de 25 GB.
- Requisito de configuración del sistema: necesita GTT de al menos 24 GiB, lo que obliga a ajustar `amd-ttm` y reiniciar; en máquinas de 32 GB el margen es estrecho.
- Muestreo no determinado: la tabla de características marca `sampling` como "not determined", por lo que el comportamiento de temperatura, top_k, semilla y penalizaciones no está garantizado.
- Idiomas no declarados: el campo de idiomas no está disponible, por lo que no hay garantía de cobertura multilingüe.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- Licencia MIT: permite uso comercial, pero el paquete depende de `hrx-loom` y del ecosistema Loom, cuyas condiciones propias deben verificarse por separado.
- Repositorio sin tracción: 0 descargas, 0 likes y tamaño de 0,0 GB en el momento de la consulta, lo que sugiere un artefacto de staging y no una distribución estable.
- Fecha de creación futura (diciembre de 2026) y nombre de organización `loom-fun-staging`, indicativos de un entorno de pruebas.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Inkling-2-Mini-Loom-gfx1150
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/

# 1bit-MONSTER/lfm3-1.7b-loom

## Resumen

`1bit-MONSTER/lfm3-1.7b-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF `LFM3-1.7B-Q4_K_M.gguf` de LiquidAI (modelo base `LiquidAI/LFM3-1.7B-GGUF`) en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune: los pesos son los del GGUF original sin modificar, y lo que aporta el repositorio es la compilación del grafo de inferencia a Loom, generada con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interés práctico es servir LFM3-1.7B en GPUs AMD con una pila propia (instalación vía `hrx-loom[hf]==0.3.0`, servidor `loom-serve` con API compatible con OpenAI en `/v1/chat/completions`) y con soporte declarado de tool calling, modo de razonamiento y ventana de 262.144 tokens por petición. El paquete expone además 4 peticiones concurrentes y un límite de 4.096 tokens de salida por defecto.

Su relevancia es acotada y experimental: el propio autor indica que las mediciones de rendimiento y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `agent`, `sampling`, `logits`, `decision`, entre otras) **no se han vuelto a medir** en Strix Halo, por lo que no hay evidencia publicada de paridad con llama.cpp ni de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint LiquidAI/LFM3-1.7B-GGUF; el paquete solo compila el grafo a programas Loom) |
| Parametros totales | 1,7 B (según el nombre del checkpoint LFM3-1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete distribuye pesos en formato `weights.loom` |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), heredada del modelo upstream; no es MIT |
| Formato de pesos | GGUF de origen (`LFM3-1.7B-Q4_K_M.gguf`); empaquetado como `program/*.loom` + `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| API | OpenAI-style `/v1/chat/completions` |
| Version del runtime | `hrx-loom 0.3.0`, esquema de tarjeta `loom-card/3` |

## Arquitectura y entrenamiento

El repositorio no entrena nada: toma el checkpoint `LiquidAI/LFM3-1.7B-GGUF` en su revisión `cd0c74c` y genera, mediante `loom-skills`, un conjunto de programas `.loom` que implementan el grafo de inferencia para el runtime Loom sobre AMD. Los ficheros incluidos son `model.json` y `model.json.lock` (tarjeta y ficheros fuente fijados con comprobación sha256 por `loom-fetch`), `program/*.loom` y `weights.loom` (programas generados), `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

La arquitectura interna del transformer, los datos de entrenamiento, el número de tokens vistos y si hubo RLHF o DPO no se documentan en esta ficha: son atributos del modelo upstream LiquidAI, no del paquete Loom, y no aparecen en la información disponible. La innovación técnica destacable aquí es de sistema, no de modelo: compilación del grafo a Loom para `amdgpu://`, con opciones de servidor como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay decodificación especulativa ni atención lineal declaradas en este paquete.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`).
- Modo de razonamiento activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think del template).
- Contexto largo: 262.144 tokens por petición, útil para documentos extensos en una sola pasada.
- Concurrencia: hasta 4 peticiones simultáneas en el mismo servidor.
- Límite de salida de 4.096 tokens por respuesta (preset `max_tokens`).
- Entrada de imagen: no soportada (marcada como "not applicable").
- Entrada/salida de audio: no soportada.
- Decodificación especulativa: no soportada.
- "Reasoning effort": no aplicable.
- Muestreo (`temperature`, `top_k`, `seed`): estado "not determined" en la tarjeta.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servidor local de chat en GPUs AMD: instalación con `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch huggingface:1bit-MONSTER/lfm3-1.7b-loom:chat` y arranque con `loom-serve --model=LFM3-1.7B-Base`. Adecuado si el objetivo es servir el modelo en Strix Halo sin depender de llama.cpp, aunque sin métricas de rendimiento publicadas.
- Asistentes con tool calling en flujos de agente: la API expone `tools`/`tool_calls` en formato OpenAI y el modo de razonamiento se puede conmutar por petición, lo que permite alternar entre respuestas directas y cadenas de razonamiento en el mismo servidor.
- Procesamiento de documentos largos: con 262.144 tokens de contexto por petición se pueden pasar contratos, informes o expedientes completos sin troceado previo; el límite de 4.096 tokens de salida acota la respuesta a resúmenes o extracciones.
- Prototipado de pipelines compatibles con OpenAI: al hablar el mismo protocolo que OpenAI, los clientes existentes (SDK oficial, frameworks de orquestación) pueden apuntar a `http://127.0.0.1:8080/v1` cambiando solo la URL base, lo que facilita migrar después a otro backend.
- Evaluación comparativa frente a llama.cpp: el paquete está pensado para ejecutar puertas de corrección (`golden`, `compare`, `sampling`, `logits`, `agent`) contra la referencia de llama.cpp sobre el mismo GGUF; útil para validar la fidelidad del backend Loom antes de llevarlo a producción.
- Despliegue experimental en hardware AMD de escritorio: al estar generado específicamente sobre Ryzen AI Max+ 395 (gfx1151), sirve como banco de pruebas para el ecosistema Loom y para medir el impacto de `completion_spin_ns` y `--pool_backing=fixed` en latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La sección "Performance vs llama.cpp" de la tarjeta indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecución registrada no constituye evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el checkpoint es de 1,7 B parámetros en Q4_K_M, pero el paquete no publica consumo de memoria del pool Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), plataforma sobre la que se generó el paquete.
- GPU recomendadas: no disponible; el runtime Loom se invoca con `--device=amdgpu://`, por lo que el soporte se limita a dispositivos AMD compatibles con ese backend.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos para RTX 4090, A100, H100 ni otras GPUs; el backend es AMD (`amdgpu://`).
- Opciones de despliegue: `loom-serve` con `--pool_backing=fixed` y `--device=amdgpu://?completion_spin_ns=4294967295`; cliente vía HTTP contra `/v1/chat/completions`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput estimados: no disponibles; las mediciones de rendimiento no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `1bit-MONSTER/lfm3-1.7b-loom` | 1,7 B | 262.144 tokens | `.loom` (runtime Loom, AMD) | LFM Open License v1.0 | Paquete experimental, sin métricas re-medidas |
| `LiquidAI/LFM3-1.7B-GGUF` | 1,7 B | no disponible en esta ficha | GGUF (llama.cpp y afines) | LFM Open License v1.0 | Modelo upstream; referencia de corrección del paquete |
| Otros modelos de 1-2 B en GGUF (p. ej. familias Qwen o Llama de ese rango) | ~1-2 B | no disponible | GGUF | variable | No disponible en la información proporcionada |

La comparación relevante es contra el propio checkpoint upstream: mismos pesos y misma licencia, con la diferencia de que el paquete Loom añade un servidor con API OpenAI y tool calling sobre backend AMD, a cambio de un ecosistema mucho más joven y sin evidencia publicada de paridad numérica con llama.cpp.

## Limitaciones y advertencias

- Ausencia total de evidencia de corrección: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `agent`, `sampling`, `logits`, `decision`, etc.) tiene ejecución registrada en Strix Halo; no se puede afirmar paridad con llama.cpp.
- Sin mediciones de rendimiento: la propia tarjeta declara que los resultados "not yet re-measured".
- Licencia LFM Open License v1.0 (no MIT): hay que revisar sus términos antes de uso comercial; el `LICENSE` del repo es copia byte a byte del de `LiquidAI/LFM3-1.7B-GGUF`.
- Dependencia fuerte del ecosistema Loom: requiere `hrx-loom 0.3.0` (huella de instalación `ebcad15eae97648a`), `loom-fetch` y `loom-serve`; la tarjeta cita `loom-skills` como "unknown" en versiones.
- Backend restringido a AMD (`amdgpu://`): no hay soporte declarado para CUDA ni para GPUs de consumo de otros fabricantes.
- Límite de salida de 4.096 tokens por respuesta: insuficiente para generaciones largas aunque el contexto de entrada sea de 262.144 tokens.
- Concurrencia máxima de 4 peticiones: no apto para cargas de alta concurrencia sin escalado horizontal.
- Estado del muestreo sin determinar ("not determined"): no hay garantía documentada sobre el comportamiento de `temperature`, `top_k` y `seed`.
- Riesgo de alucinación y sesgos: no evaluados en esta ficha; no hay datos de evaluación del modelo upstream en la información proporcionada.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- El paquete no modifica los pesos: cualquier limitación del modelo LiquidAI subyacente se hereda íntegramente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/lfm3-1.7b-loom
- Modelo base (GGUF): https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generación loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/

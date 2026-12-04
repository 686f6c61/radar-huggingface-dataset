# litert-community/Qwen2.5-Coder-1.5B-Instruct

## Resumen

Qwen2.5-Coder-1.5B-Instruct (LiteRT-LM) es la conversión al runtime on-device LiteRT-LM de Google del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado originalmente por Alibaba Cloud (equipo Qwen). La conversión la mantiene la organización comunitaria litert-community y su objetivo es llevar un modelo de código de 1,54 mil millones de parámetros a dispositivos móviles y edge con un rendimiento conversacional, no meramente funcional. El artefacto empaquetado ocupa 1,12 GB, lo que lo hace viable en teléfonos de gama alta actuales.

El modelo base es un transformer decoder-only especializado en generación de código, con 1,5B parámetros y una ventana de contexto nativa de 32.768 tokens (aunque el bundle LiteRT-LM limita el presupuesto de KV a 4096 tokens). La conversión aplica cuantización int4 blockwise de tamaño de bloque 32 sobre las capas lineales, con embeddings en int8 externalizados en su propia sección del bundle, técnica que evita la duplicación de la tabla de embeddings por firma de prefill y reduce el tamaño de 2,53 GB a 1,12 GB.

Su relevancia actual radica en que demuestra que un modelo de asistencia de código puede ejecutarse íntegramente en un teléfono con tasas de decodificación de 44,3 tok/s en GPU (Galaxy S26, LiteRT-LM v0.19.0) y 137,8 tok/s en un Apple M4 Max con Metal. Para asistentes de código, donde las respuestas son cortas y frecuentes, la tasa de decodificación determina directamente la experiencia de usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct), convertido a LiteRT-LM |
| Parametros totales | 1,54B (1.543M aprox. segun nomenclatura del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; presupuesto KV de 4096 tokens en el bundle LiteRT-LM |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en capas lineales, int8 en embeddings (externalizados) |
| Idiomas soportados | No disponible (la model card no los detalla; hereda los del modelo base Qwen2.5-Coder) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM); tamano 1,12 GB |
| Runtime requerido | litert-lm >= 0.16; en Android, ruta GPU requiere >= 0.19.0 |
| Firmas de prefill | 6 (1024, 256, 64, 16, 4, 1 tokens) |
| Tokenizer | Incluido en el bundle, con marcadores ChatML de Qwen y system prompt por defecto del vendor |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen2.5-Coder, la familia de modelos de código de Alibaba Cloud derivada de Qwen2.5. La conversión a LiteRT-LM se realizó con litert-torch 0.9.3; el archivo publicado el 2026-11-13 reescribe los grafos de prefill y decode para GPU mediante un script separado, sin modificar los pesos. La cuantización emplea int4 con bloques de 32 elementos en las capas lineales más la técnica OCTAV, mientras que la tabla de embeddings se almacena en int8 en una sección propia del bundle.

La decisión de externalizar los embeddings es técnicamente relevante: si la tabla se cuantizara inline, se duplicaría por cada una de las seis firmas de prefill y el archivo resultante pesaría 2,53 GB en lugar de 1,12 GB. El bundle incluye el tokenizer y la plantilla ChatML de Qwen con el system prompt por defecto del vendor, de modo que la renderización es byte-idéntica a la del modelo upstream para peticiones de un solo turno.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO en el modelo base dentro de la información proporcionada. La model card de la conversión no documenta esos detalles.

## Capacidades

- Generación de código en múltiples lenguajes: la model card verifica funciones en Python (`fib`, `reverse_words`, `is_prime`, suma máxima de sublista contigua, `count_vowels`, `flatten`) ejecutadas contra aserciones, con 6/6 correctas.
- Generación de texto general y respuestas a preguntas: supera una comprobación de sanidad de 8 preguntas con 8/8 en GPU de Galaxy S26, Pixel 11 Pro y Mac.
- Razonamiento de código de alcance corto: suitable para autocompletado, funciones pequeñas y explicaciones breves.
- Instrucciones en formato ChatML: soporta system prompt, mensajes de usuario y turnos multi-turno (limitado por el presupuesto KV de 4096 tokens).
- Ejecución on-device: backend CPU y GPU (Metal en Apple, LiteRT GPU en Android), con WebGPU en navegador mediante la demo oficial.
- Capacidades multilingües: no disponibles de forma explícita en la model card; heredadas del modelo base Qwen2.5-Coder, que soporta varios lenguajes naturales y de programación.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Autocompletado de código en el editor: el modelo devuelve fragmentos cortos de forma constante, y con 44,3 tok/s de decodificación en GPU de Galaxy S26 la latencia percibida es aceptable para sugerencias inline sin salir del dispositivo.
- Asistente de código offline en móvil: aplicaciones Android que necesitan generar funciones o explicar errores sin conexión, aprovechando el bundle de 1,12 GB y el runtime LiteRT-LM con backend GPU.
- Generación de funciones utilitarias en producción: tareas acotadas como validación, parseo o transformaciones de datos, donde el test de código 6/6 con ejecución contra aserciones respalda la fiabilidad en ese rango de complejidad.
- Enseñanza de programación en dispositivos de gama media: ejercicios guiados y explicaciones de código en un teléfono o tableta, sin coste de API ni dependencia de red.
- Prototipado rápido en el navegador: la demo WebGPU de LiteRT-LM permite probar el modelo en Chrome headless sobre un Mac con una descarga de 1,12 GB, útil para evaluar antes de integrar.
- Preprocesado de código en pipelines edge: normalización, generación de docstrings o resúmenes de fragmentos en dispositivos con recursos limitados, donde el prefill de 646 tok/s (Galaxy S26 GPU, v0.19.0) permite procesar prompts de hasta 1024 tokens con rapidez.
- Filtrado y clasificación de snippets en el dispositivo: al mantener los datos en local, encaja en escenarios con requisitos de privacidad donde no se quiere enviar código a un servicio remoto.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Max con `litert-lm benchmark` (`-p 256 -d 256 --cache no`, máquina en silencio, serializado):

| Backend | Prefill (256 tokens) | Decode | TTFT | Init |
|---|---:|---:|---:|---:|
| GPU (Metal) | 3037 tok/s | 137,8 tok/s | 0,099 s | 2,38 s |
| CPU | 292 tok/s | 47,1 tok/s | 1,06 s | 2,87 s |

Rendimiento en Galaxy S26 (LiteRT-LM v0.19.0):

| Backend | Prefill (1024 tokens) | Decode | TTFT |
|---|---:|---:|---:|
| GPU | 646 tok/s | 44,3 tok/s | no disponible |
| CPU | no disponible | 29,7 tok/s (v0.16.0) | 2,14 s (v0.16.0) |

Mediciones en dispositivos adicionales (archivos anteriores, LiteRT-LM 0.16.0):

| Dispositivo | Backend | Decode | Prefill | TTFT |
|---|---|---:|---:|---:|
| Galaxy S26 | GPU | 10,1 tok/s | 206 tok/s | 1,18 s |
| Pixel 8a | GPU | 12,0 tok/s | 84 tok/s | 540 ms |
| Galaxy S26 | CPU | 29,7 tok/s | 106 tok/s | 2,14 s |

En el M4 Max, el GPU decodifica 2,9 veces más rápido que el CPU; en Galaxy S26 con v0.19.0 la relación GPU/CPU es de 1,7 a 1,9 veces. El autor advierte que la relación GPU/CPU de un Mac no se traslada a un teléfono. Como referencia de escala, un bundle int4 de clase 3B convertido el mismo día y medido en la misma máquina alcanza 1241 tok/s de prefill, 86,3 tok/s de decode y 0,233 s de TTFT.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle pesa 1,12 GB; el pico de memoria medido (`VmHWM`) en Galaxy S26 se reporta en la model card pero el valor no aparece completo en la información disponible. En la práctica, un dispositivo con 4 GB o más de RAM libre debería poder cargarlo.
- GPU recomendadas: Apple Silicon (M4 Max medido con Metal), GPU integradas en SoC móviles de gama alta (Galaxy S26, Pixel 8a, Pixel 11 Pro) mediante LiteRT GPU. No se documentan requisitos para A100 o H100, ya que el modelo está pensado para edge.
- Cabe en GPU de consumo: sí, en cualquier GPU de escritorio con al menos 2 GB de VRAM si se usa un runtime compatible; el formato `.litertlm` está orientado a LiteRT-LM, no a llama.cpp ni vLLM.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`), LiteRT-LM Web con WebGPU, Android mediante `com.google.ai.edge.litert:litert`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: TTFT de 0,099 s en M4 Max GPU con prefill de 256 tokens; TTFT de 1,18 s en Galaxy S26 GPU con prefill de 206 tok/s (v0.16.0). Decode de 137,8 tok/s en M4 Max GPU y 44,3 tok/s en Galaxy S26 GPU (v0.19.0).
- Tiempo de inicialización: 2,38 s en M4 Max GPU; 2,87 s en CPU. La model card advierte que el valor `Init time` del CLI cuenta dos veces la creación del motor (issue LiteRT-LM #4057).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (LiteRT-LM) | 1,54B | 32.768 nativo; 4096 KV en bundle | `.litertlm`, LiteRT-LM | Apache 2.0 | 1,12 GB, optimizado para edge |
| Qwen2.5-Coder-3B-Instruct (LiteRT-LM) | 3B aprox. | no disponible | `.litertlm`, LiteRT-LM | Apache 2.0 (heredada) | 3,43 GB, mismo org, otro contribuidor; prioriza capacidad sobre velocidad |
| Qwen2.5-Coder-1.5B-Instruct (upstream) | 1,54B | 32.768 | safetensors, transformers | Apache 2.0 | Modelo original en FP/BF16, no optimizado para móvil |

La model card indica que los dos bundles LiteRT-LM (1.5B y 3B) no se han comparado en la misma máquina, por lo que no se emite juicio sobre su calidad relativa. La elección se plantea como capacidad (3B) frente a velocidad y huella (1.5B).

## Limitaciones y advertencias

- Modelo de 1,54B parámetros: capacidad limitada para razonamiento complejo, tareas de código de gran alcance o contextos que requieran comprensión profunda de repositorios completos.
- Ventana de contexto efectiva de 4096 tokens en el bundle LiteRT-LM, muy inferior a los 32.768 del modelo base; inadmisible para conversaciones largas o archivos extensos.
- Riesgo de alucinación inherente a modelos pequeños: el propio autor señala que una comprobación de conocimiento general no certifica nada para un modelo de código, de ahí el test con ejecución contra aserciones.
- El test de código 6/6 se midió en un archivo anterior, no en el bundle actual; la model card no especifica la versión exacta.
- La cuantización int4 puede degradar la calidad frente al modelo en BF16; no se aportan métricas comparativas de calidad entre ambas versiones.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct, también Apache 2.0.
- Requiere litert-lm >= 0.16; en Android la ruta GPU necesita >= 0.19.0. El soporte de otros runtimes (llama.cpp, vLLM, Ollama) no está documentado para este formato.
- La relación GPU/CPU medida en un Mac no se traslada a teléfonos: el autor recomienda medir en el dispositivo objetivo.
- El valor de `Init time` del CLI duplica el conteo de creación del motor (issue #4057), lo que puede inflar las cifras de arranque reportadas.
- No se documentan sesgos específicos, idiomas soportados ni limitaciones multilingües en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen2.5-Coder-1.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo hermano 3B: https://huggingface.co/litert-community/Qwen2.5-Coder-3B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Qwen2.5-Coder-1.5B-Instruct
- Benchmark de referencia (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/qwen25-coder-1.5b-int4/CARD.md
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Issue LiteRT-LM #4057: https://github.com/google-ai-edge/LiteRT-LM/issues/4057

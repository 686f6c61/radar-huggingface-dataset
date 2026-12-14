# Benyamin-Asadi/qwen3-0.6b-persian-pquad-qlora

## Resumen

El modelo `Benyamin-Asadi/qwen3-0.6b-persian-pquad-qlora` es un adaptador QLoRA publicado por Benyamin-Asadi que se aplica sobre el checkpoint base `Qwen/Qwen3-0.6B` de Alibaba Qwen. No es un modelo completo e independiente: se distribuye como pesos PEFT (LoRA) que deben cargarse junto al modelo base para funcionar. Su proposito concreto es resolver tareas de lectura comprensiva y respuesta a preguntas en persa (farsi) con contexto cerrado, es decir, responder unicamente a partir de un pasaje proporcionado por el usuario.

El adaptador se entrena sobre un subconjunto equilibrado del dataset PQuAD, con 2.500 ejemplos de entrenamiento y 300 de validacion, incluyendo preguntas respondibles y no respondibles. La innovacion no esta en la arquitectura (el modelo base es un transformer denso de 0,6 mil millones de parametros), sino en el ajuste fino eficiente con cuantizacion 4-bit NF4 y LoRA de rango 8 sobre las proyecciones de atencion.

Es relevante para desarrolladores que necesitan un componente ligero y desplegable en hardware modesto para pipelines de QA en persa, un idioma con relativamente pocos modelos ajustados disponibles. El adaptador mejora de forma notable las metricas de solapamiento respecto al modelo base en la muestra de evaluacion, aunque con las cautelas propias de un ajuste sobre un subconjunto reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA/QLoRA |
| Parametros totales | 0,6 mil millones (modelo base); adaptador LoRA de rango 8 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion; inferencia evaluada en FP16 |
| Idiomas soportados | Persa (fa) |
| Licencia | other (modelo base Apache-2.0; dataset CC BY-SA 4.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only denso. El ajuste se realiza con QLoRA: el modelo base se cuantiza a 4 bits NF4 con doble cuantizacion y se entrena con dtype FP16, aplicando adaptadores LoRA unicamente en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atencion. La configuracion LoRA usa rango 8, alpha 16 y dropout 0,05. El entrenamiento emplea 3 epocas, learning rate 2e-4, scheduler coseno, 28 pasos de warmup, weight decay 0,01, optimizador paged AdamW de 8 bits, gradient checkpointing activado y un tamano de batch efectivo de 8, con longitud maxima de secuencia de 768 tokens.

Los datos provienen de PQuAD, un dataset de lectura comprensiva en persa con preguntas respondibles y no respondibles. El subconjunto de entrenamiento contiene 1.875 ejemplos respondibles y 625 no respondibles (2.500 en total), y el de validacion 225 y 75 respectivamente (300 en total), muestreados con semilla 42. El split de test original no se uso para entrenamiento ni validacion. Los tokens del prompt se enmascaran con `-100` y la perdida se calcula solo sobre los tokens de la respuesta del asistente. Se selecciono el adaptador de la epoca 2 por tener la menor perdida de validacion (0,281259 frente a 0,342142 en la epoca 1 y 0,309142 en la epoca 3).

## Capacidades

- Respuesta a preguntas en persa con contexto cerrado: responde usando exclusivamente el pasaje proporcionado.
- Abstraccion controlada: devuelve la frase `پاسخ در متن داده‌شده وجود ندارد.` cuando la respuesta no esta en el texto.
- Respuestas cortas y directas, segun la instruccion del system prompt.
- Generacion de texto autoregresiva heredada del modelo base Qwen3-0.6B.
- Soporte de plantilla de chat mediante `apply_chat_template` con opcion `enable_thinking=False`.
- Capacidad multilingue limitada al persa en la tarea ajustada (el modelo base soporta mas idiomas, pero el adaptador esta especializado en fa).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion de respuestas en bases documentales persas: dado un fragmento de un documento y una pregunta, el adaptador devuelve la respuesta contenida en el texto, util para sistemas de busqueda documental con verificacion de evidencia.
- Atencion al cliente en persa basada en FAQ: se inyecta el articulo de ayuda correspondiente como contexto y el modelo responde citando solo lo presente, reduciendo respuestas inventadas fuera del material aprobado.
- Deteccion de preguntas no respondibles: el adaptador esta entrenado para abstenerse cuando la respuesta no aparece, lo que permite construir flujos que redirijan al usuario a un agente humano o a otra fuente.
- Preprocesado para RAG en persa: puede actuar como componente de lectura sobre los fragmentos recuperados por un retriever, devolviendo respuestas cortas que luego se citan en la interfaz.
- Investigacion academica sobre QA en lenguas de bajos recursos: el codigo de entrenamiento y evaluacion esta publicado en GitHub, lo que facilita reproducir y extender el ajuste a otros datasets persas.
- Prototipado en hardware modesto: al ser un adaptador sobre un modelo de 0,6B, permite experimentar con QA en persa en portatiles con GPU de consumo, sin necesidad de infraestructura grande.
- Evaluacion comparativa de adaptadores LoRA: sirve como referencia de como un ajuste QLoRA de rango 8 mejora las metricas de solapamiento frente al modelo base en una tarea concreta.

## Benchmarks y rendimiento

Evaluacion sobre una muestra determinista de 500 ejemplos del split de test de PQuAD (semilla 42), ambos modelos en FP16 y decodificacion determinista, con metricas EM y F1 de tokens normalizadas para persa:

| Modelo | Exact Match | Token F1 |
|---|---:|---:|
| Base Qwen3-0.6B | 14,40 % | 33,84 % |
| Qwen3-0.6B + QLoRA | 54,00 % | 71,43 % |

Desglose por respondibilidad:

| Subconjunto | Modelo | EM | Token F1 |
|---|---|---:|---:|
| Respondibles (364) | Base | 5,49 % | 27,35 % |
| Respondibles (364) | QLoRA | 45,60 % | 69,28 % |
| No respondibles (136) | Base | 38,24 % | 51,20 % |
| No respondibles (136) | QLoRA | 76,47 % | 77,18 % |

Estas cifras corresponden a una muestra de 500 ejemplos, no al split de test completo, y no deben compararse directamente con resultados publicados de PQuAD salvo que el procedimiento de evaluacion sea identico.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa muy poco (repo de 0,0 GB); el modelo base de 0,6B en FP16 requiere aproximadamente 1,2-1,5 GB de VRAM, y en 4-bit NF4 en torno a 0,5-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; una RTX 3060, RTX 4060 o superior es mas que suficiente. Tambien funciona en CPU para inferencia puntual.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft + accelerate + bitsandbytes (ruta documentada por el autor). No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI para este adaptador concreto en la informacion disponible; requeriria fusionar el adaptador con el modelo base para exportarlo a GGUF u otros formatos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B + QLoRA (este) | 0,6B + LoRA r8 | no disponible | QA en persa con contexto cerrado | other (base Apache-2.0, dataset CC BY-SA 4.0) | Hugging Face, 0 descargas |
| Qwen3-0.6B (base) | 0,6B | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Otros adaptadores persas sobre Qwen3 | no disponible | no disponible | QA / generacion | variable | no disponible |

No se dispone de informacion sobre modelos comparables especificos de QA persa en la documentacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- El ajuste se realizo sobre 2.500 ejemplos de entrenamiento, no sobre el conjunto completo de PQuAD, lo que limita la cobertura.
- La evaluacion cubre solo 500 ejemplos muestreados del test; las metricas pueden no generalizar al split completo.
- El modelo puede alucinar o abstenerse incorrectamente a pesar del entrenamiento para no responder.
- EM y F1 de tokens son metricas de solapamiento textual y no reflejan plenamente la correccion semantica.
- La truncacion del prompt en inferencia y la truncacion de secuencia en entrenamiento no son perfectamente identicas.
- El script exacto de evaluacion y las versiones fijadas de paquetes no se incluyen, lo que dificulta la reproducibilidad completa.
- Licencia `other`: el modelo base es Apache-2.0, pero el dataset PQuAD es CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir igual si se redistribuye el adaptador. Conviene revisar los terminos antes de uso comercial.
- Especializado unicamente en persa; no se debe esperar buen rendimiento en otros idiomas con este adaptador.
- No es un modelo autonomo: requiere cargar el modelo base Qwen3-0.6B junto al adaptador.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Benyamin-Asadi/qwen3-0.6b-persian-pquad-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset PQuAD: https://huggingface.co/datasets/Gholamreza/pquad
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/Benyamin-Asadi/Persian-Qwen3-QLoRA

# artao/tpn-koth-v4r-c-1205-v1-w5

## Resumen

tpn-koth-v4r-c-1205-v1-w5 es un modelo de generacion de texto publicado por el usuario artao en Hugging Face, derivado del modelo base HuggingFaceTB/SmolLM2-135M-Instruct. Se trata de una variante cuantizada en formato GGUF generada en el contexto de la competicion "King of the TPN" (koth-v4r-c-1205, version 1) organizada por True Performance Network, una plataforma de evaluacion de modelos. El modelo parte de una fuente intermedia (`artao/c43-d8be-a`, commit `323dff2`) y se distribuye como un unico fichero `model.gguf`.

El modelo hereda la arquitectura y el tamano del SmolLM2-135M-Instruct original: 134.515.008 parametros, un modelo transformer decoder-only de muy pequeno tamano disenado para generacion de texto conversacional y tareas ligeras en entornos con recursos limitados. Su relevancia no reside en capacidades nuevas, sino en que ha sido evaluado y verificado por la plataforma TPN Workbench en terminos de fidelidad respecto al modelo original (KL medio de 0.0573, reteniendo el 94,4 % de las predicciones del siguiente token) y de rendimiento en un benchmark propio (Fluid Knowledge, 8.5 en configuracion 0-shot).

La informacion publicada es escasa: no se detallan datos de entrenamiento, licencia, idiomas soportados ni composicion del dataset. La model card se centra casi exclusivamente en los resultados de evaluacion de la competicion y en las metricas de fidelidad, por lo que muchos campos tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-135M-Instruct; no confirmada en la informacion) |
| Tipos de cuantizacion | GGUF (fichero `model.gguf`; nivel de cuantizacion no especificado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada en GGUF del SmolLM2-135M-Instruct de Hugging Face, un transformer decoder-only de 134,5 millones de parametros. La model card no describe la arquitectura interna mas alla de la herencia del modelo base, ni detalla el proceso de entrenamiento o ajuste que produjo la variante `artao/c43-d8be-a` a partir de la cual se genero este GGUF.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado adicionales. La unica innovacion documentada es el proceso de evaluacion de la competicion TPN, que mide la fidelidad token a token respecto al modelo original mediante divergencia KL (media de 0.0573, 94,4 % de retencion, perplejidad +4,6 %) y el consumo de memoria GPU medido (550.912 KB, aproximadamente 538 MB). El modelo obtuvo la puntuacion KL de 0.309 nats en P99 frente al control F16 sobre el corpus privado de la competicion, con una puntuacion KL de 0.7342.

## Capacidades

- Generacion de texto conversacional, heredada del SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano del modelo (135M parametros).
- Generacion de codigo y matematicas basicas, sin garantias de calidad por el reducido numero de parametros.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; poco probable dado el tamano.
- Capacidades multilingues: no disponibles; el modelo base SmolLM2 esta orientado principalmente al ingles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Prototipado rapido y pruebas de concepto: el modelo cabe en cualquier GPU consumer (unos 538 MB de memoria medida) y permite validar pipelines de generacion de texto antes de escalar a modelos mayores.
- Inferencia en dispositivos con recursos muy limitados: su tamano reducido y formato GGUF permiten ejecutarlo en CPU, Raspberry Pi o moviles mediante llama.cpp u Ollama, util para demos offline.
- Generacion de texto de bajo coste en tareas simples: clasificacion de texto, respuestas cortas o completado de plantillas donde no se requiere razonamiento complejo.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicarse con metricas de fidelidad KL frente al modelo original, sirve como referencia para estudiar el impacto de la cuantizacion en modelos pequenos.
- Filtrado y preprocesado de datos: tareas de etiquetado ligero o generacion de resumenes muy breves en pipelines por lotes donde el coste por token es critico.
- Educacion e investigacion: modelo de juguete para ensenar conceptos de inferencia, cuantizacion GGUF y evaluacion de modelos sin necesidad de hardware caro.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Configuracion | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge | 8.5 | – | 0-shot | 2026-12-02 |

Metricas de fidelidad respecto a HuggingFaceTB/SmolLM2-135M-Instruct (commit `12fd25f`):

| Comprobacion | Modelo comparado | KL medio | Retencion (Keeps) | Perplejidad | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct | 0.0573 | 94,4 % | +4,6 % | 2026-10-23 |

Puntuacion KL en la competicion: 0.309 nats en P99 frente al control F16 sobre el corpus privado (puntuacion KL de la competicion: 0.7342). Memoria GPU medida: 550.912 KB.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 538 MB medidos por TPN Workbench para el fichero GGUF publicado; el nivel exacto de cuantizacion no se especifica.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin problemas de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-v4r-c-1205-v1-w5 | 134,5 M | no disponible | no disponible | GGUF | Variante cuantizada de SmolLM2-135M-Instruct |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible en esta ficha | Apache 2.0 (segun el modelo base) | safetensors | Modelo original de referencia |
| SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | Apache 2.0 (segun el modelo base) | safetensors, GGUF | Version mayor de la misma familia |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa de mayor tamano y contexto |

La comparativa se limita a la familia SmolLM2 y alternativas de tamano similar; no se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de SmolLM2-135M-Instruct, es probable que arrastre sesgos del dataset original, pero no hay informacion especifica.
- Riesgo de alucinacion: alto en proporcion al reducido tamano del modelo (135M parametros); no es adecuado para tareas que requieran precision factual.
- Limitaciones de contexto o idioma: la longitud de contexto no se confirma en la informacion; el modelo base esta orientado principalmente al ingles, por lo que el rendimiento en castellano sera limitado.
- Restricciones de licencia: la licencia no esta disponible en la ficha, lo que impide confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Caveat de produccion: el modelo se publica en el contexto de una competicion de evaluacion y con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni soporte del autor.
- La cuantizacion GGUF introduce una perdida de fidelidad del 5,6 % respecto al modelo original (KL medio 0.0573), aceptable para tareas ligeras pero no despreciable.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-c-1205-v1-w5
- Modelo fuente intermedio: https://huggingface.co/artao/c43-d8be-a
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Plataforma de evaluacion TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench

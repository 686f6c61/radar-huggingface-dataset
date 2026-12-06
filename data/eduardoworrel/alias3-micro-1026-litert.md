# eduardoworrel/alias3-micro-1026-LiteRT

## Resumen
alias3-micro-1026-LiteRT es una compilación optimizada para navegador del modelo alias3-micro-1026 de Alias Robotics, orientado a ciberseguridad y a la toma de decisiones tipadas mediante una arquitectura de doble sistema (System 1 / System 2). El autor de esta conversión es eduardoworrel, que empaqueta los pesos en formato LiteRT.js con cuantización int4, int8, int4-b64 y fp16 para su ejecución sobre WebGPU en Chrome. El modelo base se presenta en su model card como un "research preview" y está vinculado al paper arXiv:2610.16550.

La propuesta técnica se apoya en un cabezal de decisión bilineal (pointer head) adaptado de la línea TypeSafe AI y de las pointer networks de Vinyals et al. (2015), con un esquema dual que separa un modo rápido de decisión (System 1) de un modo de razonamiento más elaborado (System 2). Esta conversión expone el hidden state para que los cabezales System 1 puedan leerlo directamente, algo que las compilaciones estándar de transformers.js no permiten.

La relevancia de esta ficha reside en que demuestra la viabilidad de ejecutar un modelo de aproximadamente 4B parámetros en el navegador con cuantización de 4 bits y aceleración WebGPU, a costa de una latencia de unos 5,3 segundos por decisión. Es una pieza pensada para despliegues edge en ciberseguridad donde la inferencia debe ocurrir en el cliente, sin depender de servidores externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated-DeltaNet descompuestas y cabezal de decisión bilineal (pointer head); esquema dual System 1 / System 2 |
| Parámetros totales | no disponible (el autor lo describe como un modelo "4B" en el contexto del navegador) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 bloque 32 (por defecto), int8 per channel, int4 bloque 64, fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite con pesos externos en buffers externos (int4, int8, int4-b64); grafo fp16 nativo para CPU |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura transformer con capas Gated-DeltaNet descompuestas durante la conversión a LiteRT. La innovación principal es el cabezal de decisión tipado, un pointer head bilineal que permite leer directamente el hidden state del modelo para producir decisiones estructuradas (respuestas sí/no, opción múltiple y severidad con tolerancia ±1). El esquema System 1 / System 2 sigue el marco de doble proceso de Kahneman: un modo rápido de decisión y otro más deliberativo, adaptado de la línea Jev / System One de TypeSafe AI y de las pointer networks originales.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card solo remite al paper arXiv:2610.16550. La conversión a LiteRT se realizó con litert-torch (commit f61d0b7) más parches propios: repetición de cabezas GQA como CONCATENATION, exposición del hidden output, descomposición de Gated-DeltaNet y cuantización de pesos FullyConnected con ai_edge_quantizer. Los pesos enteros se externalizan para poder transmitirse como buffers externos en WebGPU.

## Capacidades
- Generación de texto y toma de decisiones tipadas en dominios de ciberseguridad.
- Modo System 1 (decisión rápida) y System 2 (razonamiento más elaborado) según el paper de referencia.
- Cabezal de decisión con tres modos de lectura: sí/no, opción múltiple y severidad con tolerancia ±1.
- Lectura del hidden state mediante cabezales externos (`head.bin` y `head_score.bin`).
- Ejecución en navegador con WebGPU mediante LiteRT.js 2.6.0.
- Integración con `ct0-edge` usando `runtime: "litert"`.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Clasificación de incidentes de seguridad en el cliente: el modelo puede emitir decisiones sí/no o de severidad directamente en el navegador, sin enviar telemetría sensible a un servidor, gracias a la ejecución WebGPU local.
- Triaje de alertas en un SOC ligero: usando el modo System 1 con lectura por cabezal, se puede priorizar alertas por severidad (con tolerancia ±1) en un panel web, aceptando la latencia de ~5,3 s por decisión.
- Asistente de decisiones para analistas: el modo System 2 permite razonamientos más elaborados sobre casos concretos, exponiendo el hidden state a cabezales personalizados.
- Herramientas de formación en ciberseguridad: un entorno web puede presentar escenarios de opción múltiple y evaluar respuestas con el cabezal de decisión, sin infraestructura de servidor.
- Validación de políticas de seguridad en pipelines: el modelo puede integrarse en una herramienta de escritorio o web que evalúe reglas y devuelva una decisión tipada con severidad.
- Prototipado de cabezales personalizados: al exponer el hidden state, investigadores pueden entrenar cabezales propios sobre las representaciones del modelo y desplegarlos en el navegador.
- Demos interactivas de investigación: publicación de un cuaderno o playground web que muestre el comportamiento dual System 1 / System 2 sin depender de APIs externas.

## Benchmarks y rendimiento
La model card proporciona resultados del conjunto de pruebas de decisión (System 1) comparando la conversión LiteRT con el modelo original en PyTorch bf16. Las cifras son aciertos sobre el total de preguntas por modo.

| Build | Sí/no (65) · logits | Sí/no (65) · head.bin | Opción múltiple (57) · logits | Opción múltiple (57) · head.bin | Severidad exacta (50) · logits | Severidad exacta (50) · head_score.bin | Severidad ±1 (50) · head_score.bin | Respuestas cambiadas vs original |
|---|---|---|---|---|---|---|---|---|
| Original (PyTorch bf16) | 54/65 | 54/65 | 39/57 | 46/57 | 20/50 | 26/50 | 47/50 | — |
| litert/int4 | 56/65 | 53/65 | 32/57 | 41/57 | 19/50 | 26/50 | 49/50 | 21,5% |
| litert/int8 | 54/65 | 54/65 | 41/57 | 47/57 | 21/50 | 21/50 | 48/50 | 8,7% |
| litert/int4-b64 | 57/65 | 53/65 | 32/57 | 42/57 | 20/50 | 20/50 | 47/50 | 26,2% |
| litert/fp16 | 54/65 | 54/65 | 38/57 | 46/57 | 20/50 | 26/50 | 47/50 | 2,3% |

Precisión compuesta (sí/no por cabezal, opción múltiple por cabezal, severidad ±1): int4 83,8; int8 87,2; int4-b64 83,1; fp16 85,9. El autor indica que las diferencias no son estadísticamente distinguibles del original (0 de 32 pruebas pareadas de McNemar, antes o después de la corrección de Holm), aunque el conjunto de prueba (50-65 preguntas por modo) solo detecta pérdidas grandes. Los builds de 4 bits pierden capacidad en opción múltiple (32/57 frente a 39/57 del original), que la lectura por cabezal recupera parcialmente.

Métricas de navegador (Chrome 156, WebGPU, Apple M2 Pro, adaptador Metal-3, maxBufferSize 4.294.967.292):

| Build | Cabe en WebGPU | Carga | Tiempo por decisión (mediana · máx) | Respuestas idénticas navegador vs CPU nativa |
|---|---|---|---|---|
| litert/int4 (b32) | Sí | 19,6 s | 5,3 s · 22,5 s | 159/172 |
| litert/int8 | Sí | 46,4 s | 5,6 s · 30,1 s | 161/172 |
| litert/int4-b64 | Sí | 23,5 s | 4,7 s · 25,4 s | 154/172 |
| litert/fp16 | No (grafo de 8,43 GB > límite de 4 GiB) | — | — | — |

## Requisitos de hardware
- El build por defecto int4 ocupa 3,66 GB en total (grafo más 2,10 GB de pesos int4 transmitidos a WebGPU).
- El build fp16 requiere 8,43 GB de grafo y no cabe en el límite de buffer de WebGPU de 4 GiB medido; solo funciona en CPU nativa.
- Los builds de navegador (int4, int8, int4-b64) son exclusivamente WebGPU; no hay ruta WASM/CPU para el modelo de 4B en el navegador.
- Validado en Chrome 156 sobre Apple M2 Pro con adaptador Metal-3.
- Latencia de referencia: ~5,3 s por decisión con int4 (máximo 22,5 s); ~5,6 s con int8; ~4,7 s con int4-b64.
- Tiempos de carga: 19,6 s (int4), 46,4 s (int8), 23,5 s (int4-b64).
- El build GenAI de ONNX es aproximadamente 10 veces más rápido (~0,5 s por decisión frente a ~5,3 s) y es el que selecciona `ct0-edge` en modo `"auto"`.
- Opciones de despliegue: LiteRT.js 2.6.0 en navegador con WebGPU, integración con `ct0-edge` (`runtime: "litert"`), y variantes ONNX (transformers.js, GenAI, decode-only) y MLC (q4f32_1, q4f16_1) publicadas por el mismo autor.
- GPU de escritorio recomendadas: no disponibles en la información proporcionada (la validación se hizo en hardware Apple).

## Comparativa con modelos similares
No se dispone de datos de modelos comparables de la misma categoría (ciberseguridad con cabezal de decisión dual) en la información proporcionada. La comparación más directa disponible es entre las propias variantes del mismo modelo base:

| Variante | Formato | Tamaño / requisito | Latencia por decisión | Precisión compuesta | Licencia |
|---|---|---|---|---|---|
| LiteRT.js int4 | LiteRT/WebGPU | 3,66 GB | ~5,3 s | 83,8 | Apache 2.0 |
| LiteRT.js int8 | LiteRT/WebGPU | no disponible | ~5,6 s | 87,2 | Apache 2.0 |
| LiteRT.js int4-b64 | LiteRT/WebGPU | no disponible | ~4,7 s | 83,1 | Apache 2.0 |
| LiteRT.js fp16 | LiteRT/CPU | 8,43 GB | no disponible | 85,9 | Apache 2.0 |
| ONNX GenAI | ONNX | no disponible | ~0,5 s | no disponible | Apache 2.0 |

## Limitaciones y advertencias
- El modelo base se etiqueta como "research preview"; no está pensado para producción crítica sin validación adicional.
- Los builds de navegador requieren WebGPU; no hay ruta WASM/CPU para el modelo de 4B en el navegador.
- Solo validado en Chrome 156 sobre Apple M2 Pro; el comportamiento en otras GPU o navegadores no está documentado.
- La cuantización a 4 bits degrada la opción múltiple (32/57 frente a 39/57 del original) y cambia entre el 21,5% y el 26,2% de las respuestas respecto al original.
- El conjunto de prueba es pequeño (50-65 preguntas por modo) y solo detecta pérdidas grandes; la equivalencia estadística no garantiza equivalencia práctica.
- El cabezal de severidad (`head_score.bin`) es una prueba de concepto ajustada sobre 30 casos sintéticos; usarlo como scorer de severidad exige un conjunto etiquetado mayor e independiente.
- El build fp16 no cabe en el límite de buffer de WebGPU medido (4 GiB) y queda restringido a CPU nativa.
- La latencia de ~5,3 s por decisión con int4 (hasta 22,5 s en el peor caso) limita su uso interactivo.
- Sesgos conocidos, riesgo de alucinación y cobertura idiomática: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la condición de "research preview" del modelo base aconseja revisar la model card original antes de desplegarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/alias3-micro-1026-LiteRT
- Modelo base: https://huggingface.co/aliasrobotics/alias3-micro-1026
- Paper de referencia: https://arxiv.org/abs/2610.16550
- Pointer networks (Vinyals et al., 2015): https://arxiv.org/abs/1506.03134
- LiteRT.js en npm: https://www.npmjs.com/package/@litertjs/core
- ct0-edge en npm: https://www.npmjs.com/package/ct0-edge
- Documentación de TypeSafe AI: https://docs.typesafe.ai
- Variante ONNX · transformers.js: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX
- Variante ONNX · GenAI: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX-genai
- Variante ONNX · decode-only: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX-decode-only
- Variante MLC q4f32_1: https://huggingface.co/eduardoworrel/alias3-micro-1026-MLC-q4f32_1
- Variante MLC q4f16_1: https://huggingface.co/eduardoworrel/alias3-micro-1026-MLC-q4f16_1

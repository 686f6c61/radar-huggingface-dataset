# entity2260/AetherLoop-4B-Think

## Resumen

AetherLoop-4B-Think es un modelo de lenguaje de la familia C-LPNCM / AetherLoop publicado por el usuario `entity2260` el 22 de diciembre de 2026. Se construye sobre el backbone `google/gemma-4-E4B-it`, que aporta una longitud de contexto nativa de 128 000 tokens, y le añade dos modificaciones propias: un bucle de equilibrio adaptativo con pesos atados (Weight-Tied Adaptive Equilibrium Loop) y un router epistémico de abstención calibrado con Brier score.

El problema que aborda es doble: por un lado, aumentar la profundidad efectiva de razonamiento del modelo base sin aumentar el número de parámetros entrenables; por otro, hacer que el modelo reconozca cuándo no puede responder y emita una etiqueta de abstención en lugar de alucinar. Según la model card, el ajuste cubre 258 proyecciones lineales del backbone con LoRA fusionado (r=16, alpha=32) más las cabezas del bucle y del router, con 50 091 011 parámetros entrenables.

Es relevante ahora porque combina tres técnicas poco habituales en modelos de tamaño medio (loops con halting adaptativo, calibración probabilística de la confianza y abstención explícita) y porque el desarrollo se documenta como un ajuste completo realizado en una única A100 de 80 GB con 600 pasos. El interés práctico está en el comportamiento de abstención y en la posibilidad de ejecutarlo en hardware de consumo mediante GGUF.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre `google/gemma-4-E4B-it` + bucle de equilibrio adaptativo con pesos atados y router de abstención calibrado con Brier score |
| Parametros totales | 7 941 100 874 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128 000 tokens (contexto nativo del backbone gemma-4-E4B-it) |
| Tipos de cuantizacion | GGUF Q8_0 (~8,5 GB) publicada en el repo GGUF; otras cuantizaciones no disponibles |
| Idiomas soportados | inglés según la model card; el resto no está declarado (el campo de idiomas del Hub aparece vacío) |
| Licencia | Gemma (términos de Google) |
| Formato de pesos | safetensors (precisión bfloat16 en el repo principal); GGUF en el repo companion |

Datos adicionales: tamaño del repo 15,9 GB, pipeline `text-generation`, 88 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` en bfloat16 y modificaba 258 módulos `nn.Linear` del backbone de lenguaje (`q/k/v/o_proj` y `gate/up/down_proj`) mediante LoRA con rango 16 y alpha 32, fusionados limpiamente en safetensors independientes. Sobre esa base se añade un bucle de equilibrio adaptativo con pesos atados, un módulo SwiGLU con inyección de ancla (anchor-injected) de cuello de botella de 1024 dimensiones, entre K = 1 y 8 iteraciones, con halting por Adaptive Computation Time y una contracción de Banach declarada de ρ = 0,85. Este diseño sigue la línea de Deep Equilibrium Models (Bai et al., 2019) y Adaptive Computation Time (Graves, 2016), aunque en este caso el bucle se aplica con pesos compartidos y un número limitado de iteraciones.

El segundo componente diferencial es el router epistémico de abstención, una cabeza de confianza calibrada con Brier score que recibe la concatenación `[h_refined || h_base || H || H_norm]` y produce una probabilidad de confianza. Se entrenó para distinguir respuestas con contexto fundamentado frente a entradas a las que se les había eliminado el contexto necesario («needle-stripped»), de modo que el modelo emita la etiqueta de abstención en lugar de inventar. La mezcla de entrenamiento declarada es: `HuggingFaceTB/smol-smoltalk` (33 %), `open-thoughts/OpenThoughts3-1.2M` (20 %), `nvidia/OpenMathReasoning` (15 %), `zai-org/LongCite-45k` con contexto (15 %) y sin contexto (15 %), e identidad (4 %). El ajuste se realizó en 600 pasos, con batch size 8, `max_seq_len=2048` y un pico de 18,53 GB de VRAM en una A100 de 80 GB. La pérdida de entropía cruzada descendió de 2,3673 a 0,7288 (mínimo 0,4189) y la pérdida de calibración Brier de 0,4309 a 0,0000. No se especifican de forma explícita técnicas de RLHF o DPO; el entrenamiento descrito es un ajuste supervisado sobre datos mixtos.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento paso a paso, con ejemplos verificados en la model card sobre aritmética tipo cadena de pensamiento (17 × 24 descompuesto en productos parciales).
- Generación de código Python funcional, demostrada con una función de detección de palíndromos.
- Abstención calibrada mediante la etiqueta `<ABSTAIN>` en consultas no respondibles dado el contexto.
- Soporte de contexto largo de hasta 128 000 tokens heredado del backbone.
- Capacidad multilingüe: declarada únicamente para inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible como característica declarada; el bucle adaptativo aporta cómputo iterativo interno, pero no se documenta integración con frameworks de agentes.
- Capacidades de visión y audio: no disponibles.
- Modo de razonamiento extendido: no se menciona una etiqueta de pensamiento explícita en la información proporcionada.

## Casos de uso

- Sistemas de preguntas y respuestas sobre documentación extensa: con 128 000 tokens de contexto, el modelo puede ingerir contratos, expedientes técnicos o bases de conocimiento completas y responder manteniendo las referencias al pasaje citado, reduciendo la necesidad de troceado y búsqueda.
- Atención al cliente con derivación controlada: el router de abstención permite configurar un umbral de confianza por debajo del cual la consulta se escala a un agente humano, evitando respuestas inventadas en catálogos o políticas desconocidas.
- Asistente de programación en pipelines de CI: la generación de código Python verificada en la model card y el tamaño de 8 GB en Q8_0 permiten integrarlo en flujos de revisión estática que generen pruebas o correcciones sobre diffs.
- Tutoría de matemáticas de nivel escolar y secundario: la mezcla incluye un 15 % de `nvidia/OpenMathReasoning` y el modelo produce descomposiciones aritméticas explícitas, útil en plataformas educativas que necesitan mostrar el razonamiento.
- Verificación de incorrecciones en bases de datos de atención sanitaria o legal: la combinación de abstención y contexto largo permite procesar historiales extensos y señalar ausencias de evidencia en lugar de rellenar huecos.
- Evaluación de la calibración de modelos open source: la pérdida de calibración Brier reportada y la etiqueta de abstención convierten al modelo en un banco de pruebas para investigar incertidumbre en LLM de ~8B.
- Despliegue local en estaciones de trabajo: la versión GGUF Q8_0 de ~8,5 GB cabe en una GPU de 12-24 GB, lo que permite uso offline en entornos con requisitos de privacidad.
- Clasificación de consultas respondibles frente a no respondibles en un pipeline RAG: el router cabe leerse como un módulo auxiliar para filtrar consultas antes de invocar modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento y cuatro salidas de ejemplo verificadas en vivo:

| Tarea | Prompt | Salida reportada |
|---|---|---|
| Identidad | "Hi! Who are you and what can you help me with?" | Se identifica como AetherLoop-4B-Think de `entity2260` |
| Aritmética con cadena de pensamiento | "What is 17 * 24? Show your steps." | 17 × 20 = 340; 17 × 4 = 68; 340 + 68 = 408 |
| Código Python | "Write a Python function to check if a string is a palindrome." | `def is_palindrome(s): return s == s[::-1]` con explicación |
| Pregunta no respondible | Contexto sobre meteorología; pregunta por contraseña de caja fuerte | Emite `<ABSTAIN>` |

Métricas de entrenamiento reportadas: pérdida de entropía cruzada 2,3673 → 0,7288 (mínimo 0,4189) y pérdida de calibración Brier 0,4309 → 0,0000 en 600 pasos.

## Requisitos de hardware

- Presupuesto de VRAM para el formato safetensors en bfloat16: alrededor de 16 GB solo para los pesos, más caché KV y activaciones. El propio autor reporta una A100 de 80 GB para el ajuste, con 18,53 GB de pico en entrenamiento con `max_seq_len=2048`.
- Versión cuantizada GGUF Q8_0: aproximadamente 8,5 GB, lo que permite su ejecución en GPUs consumer de 12 GB (RTX 3060 12 GB, RTX 4070), 16 GB (RTX 4060 Ti 16 GB) y superiores.
- En cuantizaciones menores a Q8_0 no hay datos publicados en la información disponible; la latencia y el throughput no están reportados.
- Opciones de despliegue documentadas: `transformers` con `device_map="auto"` y bf16; `llama.cpp`, Atomic Chat, Ollama y LM Studio mediante el repo GGUF `entity2260/AetherLoop-4B-Think-GGUF`. No se menciona soporte de vLLM ni TGI.
- Advertencia sobre metadatos: los parámetros totales declarados en el Hub (7 941 100 874) son mayores que el tamaño aparente del backbone E4B, por lo que el cálculo de VRAM en bf16 debe tomarse como estimación conservadora y verificarse al cargar los pesos.

## Comparativa con modelos similares

No hay información suficiente para comparar benchmarks con modelos de la misma categoría. Se comparan a continuación solo atributos observables declarados, marcando los datos del resto de modelos como no disponibles en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|
| AetherLoop-4B-Think | 7 941 100 874 (metadatos Hub) | 128 000 | Gemma | safetensors, GGUF | Sin benchmarks públicos; pérdida CE 0,7288 y Brier 0,0000 en entrenamiento |
| `google/gemma-4-E4B-it` (base) | no disponible en la información proporcionada | no disponible | Gemma | no disponible | no disponible |
| Modelos ~8B alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no hay evaluación de sesgos en la información proporcionada; todas las limitaciones de sesgo del backbone `google/gemma-4-E4B-it` se heredan sin cambios.
- Riesgo de alucinación: el router de abstención está calibrado con Brier score en entrenamiento, pero no se reporta tasa de falsos positivos ni de falsos negativos en validación. La calibración a 0,0000 en el conjunto de ajuste debe interpretarse con cautela como indicador de sobreajuste al formato `<ABSTAIN>` de los datos de entrenamiento.
- Contexto: la ventana nativa de 128 000 tokens es la del backbone; el entrenamiento se hizo con `max_seq_len=2048`, por lo que el comportamiento del bucle adaptativo y del router más allá de esa longitud no está documentado.
- Idiomas: solo se declara inglés; el comportamiento en castellano y otros idiomas no está evaluado.
- Licencia: licencia Gemma, con términos de Google (`https://ai.google.dev/gemma/terms`) que imponen obligaciones adicionales (atribución, política de uso prohibido) distintas de una licencia OSI. Es imprescindible revisar la política de uso comercial antes de desplegar.
- Parámetros declarados: la cifra de 7 941 100 874 parámetros en metadatos es inconsistente con el nombre comercial y con un backbone E4B; conviene verificar el tamaño real al cargar los safetensors.
- Soporte de tool calling, agentes y multimodalidad no documentado: si el caso de uso lo requiere, hay que validarlo empíricamente.
- Fecha y madurez: el modelo se publicó el 22 de diciembre de 2026 y tiene 88 descargas y 1 like. Es un artefacto reciente, con poca validación externa.
- Etiqueta de abstención: la salida depende del literal `<ABSTAIN>`; los pipelines que consuman el modelo deben analizar esa cadena explícitamente y no confiar en la generación de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/entity2260/AetherLoop-4B-Think
- Versión GGUF: https://huggingface.co/entity2260/AetherLoop-4B-Think-GGUF
- Colección C-LPNCM / AetherLoop: https://huggingface.co/collections/entity2260/c-lpncm-next-concept-modeling
- Modelo base `google/gemma-4-E4B-it`: https://huggingface.co/google/gemma-4-E4B-it
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- LoRA (Hu et al., 2021): arXiv:2106.09685
- Deep Equilibrium Models (Bai et al., 2019): arXiv:1909.01377
- Adaptive Computation Time (Graves, 2016): arXiv:1603.08983
- Next-Concept Modeling (Kumbong et al., 2026): arXiv:2610.14162
- LongCite (Zhang et al., 2024): arXiv:2409.02897

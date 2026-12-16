# jekunz/prelude-9b-magpie-sft-translated-native-responses

## Resumen

`prelude-9b-magpie-sft-translated-native-responses` es un ajuste fino completo (SFT) del modelo base `openeurollm/prelude-base`, publicado por el usuario `jekunz`. El modelo tiene 9.093.567.488 parámetros y está orientado a generación de texto conversacional multilingüe en 39 idiomas, con especial énfasis en lenguas europeas de recursos medios y bajos.

El ajuste se realizó sobre la configuración `trnat` del dataset `jekunz/magpie-multilingual-ift-mixes`: 120.000 pares instrucción-respuesta generados con Gemma-3-27B-it, de los cuales 100.000 se reparten de forma equitativa entre 38 lenguas europeas y 20.000 están en inglés. La particularidad del dataset es que las instrucciones se tradujeron y las respuestas se generaron directamente en cada idioma nativo, en lugar de traducir respuestas desde el inglés.

Es relevante porque cubre un hueco poco atendido: modelos conversacionales de tamaño medio (9B) con cobertura amplia de idiomas europeos minoritarios (gaélico, maltés, luxemburgués, montenegrino, etc.). No obstante, el propio autor lo etiqueta explícitamente como modelo de investigación, sin ajuste de preferencias ni entrenamiento de seguridad, y no destinado a despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según el tag `qwen3`) |
| Parámetros totales | 9.093.567.488 (~9,1B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (contexto máximo del modelo base: no disponible) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | 39: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `openeurollm/prelude-base`, etiquetado en el Hub como `qwen3`, lo que apunta a una arquitectura transformer decoder-only de la familia Qwen3. No se dispone de detalles adicionales del modelo base en la información proporcionada (número de capas, dimensión oculta, mecanismo de atención exacto, uso de GQA, etc.).

El entrenamiento consistió en un ajuste fino completo de una época con los siguientes hiperparámetros: learning rate de 2e-5 con schedule coseno y 10% de warm-up, batch global de 128 secuencias, longitud máxima de 4.096 tokens, cálculo de pérdida únicamente sobre la respuesta (loss on the response only), y ejecución con TRL + DeepSpeed ZeRO-2 en precisión bf16. Los datos son 120.000 pares instrucción-respuesta sintéticos generados con Gemma-3-27B-it: 100.000 distribuidos equitativamente entre 38 lenguas europeas (unas 2.632 muestras por idioma) y 20.000 en inglés. No se menciona RLHF, DPO ni ningún ajuste de preferencias posterior al SFT.

## Capacidades

- Generación de texto conversacional multi-turno con una plantilla de chat mínima (turnos de usuario y asistente, sin prompt de sistema).
- Instrucciones y respuestas en 39 idiomas, con énfasis en lenguas europeas de recursos medios y bajos.
- Capacidad de seguir instrucciones en el idioma del usuario y responder en ese mismo idioma (respuestas nativas, no traducidas desde inglés).
- Razonamiento y conocimiento general heredados del modelo base (no cuantificados en la información disponible).
- Generación de código y matemáticas: no documentado específicamente en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible; el modelo es solo texto.

## Casos de uso

- **Asistentes conversacionales multilingües para mercados europeos**: el modelo cubre 39 idiomas con respuestas generadas nativamente en cada uno, lo que lo hace adecuado para prototipos de chatbots en lenguas como neerlandés, polaco, griego o checo sin depender de traducción intermedia desde inglés.
- **Investigación en ajuste fino multilingüe**: sirve como punto de partida reproducible para estudiar el efecto de SFT con datos Magpie traducidos frente a datos traducidos desde inglés, dado que el dataset y la receta están documentados.
- **Evaluación de cobertura lingüística en modelos pequeños**: con 9B parámetros y 39 idiomas, es un banco de pruebas útil para medir degradación de calidad en lenguas de bajos recursos (gaélico, maltés, luxemburgués, montenegrino).
- **Generación de datos sintéticos para idiomas europeos**: puede usarse para producir respuestas en lenguas poco representadas que luego se filtren y revisen para construir datasets de entrenamiento, siempre con supervisión humana.
- **Prototipado de atención al cliente en idiomas minoritarios**: para pruebas internas de conversaciones multi-turno en idiomas donde los modelos comerciales tienen menos cobertura, teniendo en cuenta que no hay entrenamiento de seguridad.
- **Base para experimentos de destilación o ajuste posterior**: al ser un checkpoint SFT limpio y sin RLHF, es un punto de partida razonable para aplicar DPO o RLHF en un idioma concreto antes de evaluar su impacto.
- **Traducción asistida y reformulación de texto**: aunque no está entrenado específicamente para traducción, el multilingüismo del modelo permite tareas de paráfrasis y reformulación dentro de un mismo idioma en contextos de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones multilingües (como MMMLU o Belebele).

## Requisitos de hardware

- **VRAM para inferencia en bf16**: aproximadamente 18-19 GB solo para pesos (9,09B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se necesitan unos 20-22 GB para secuencias de 4.096 tokens.
- **Cuantización a 8 bits**: ~9 GB de pesos, cabe en GPUs de 16 GB con margen limitado.
- **Cuantización a 4 bits (si se genera GGUF/AWQ, no publicada)**: ~5-6 GB de pesos, viable en GPUs consumer de 8-12 GB.
- **GPU recomendadas**: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090 (24 GB) también es suficiente en bf16 para contexto moderado.
- **Consumer GPU**: sí, en RTX 4090/3090 en bf16; en GPUs de 8-12 GB solo con cuantización de 4-8 bits generada por el usuario.
- **Opciones de despliegue**: `transformers` (soporte nativo, con `device_map="auto"` y `torch_dtype="bfloat16"`), text-generation-inference (el tag `text-generation-inference` está presente), vLLM y llama.cpp/Ollama si se convierte a GGUF (no hay GGUF publicado).
- **Latencia y throughput**: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `jekunz/prelude-9b-magpie-sft-translated-native-responses` | 9,1B | 4.096 (entrenamiento) | 39 europeos | No disponible | SFT sobre `openeurollm/prelude-base`, datos Magpie sintéticos |
| `openeurollm/prelude-base` | ~9B (mismo base) | No disponible | No disponible | No disponible | Modelo base sin SFT; el ajuste parte de él |
| Qwen3 8B | ~8B | 32K+ (según variante) | Decenas | Apache 2.0 (según variante) | Misma familia arquitectónica; cobertura multilingüe amplia pero menos centrada en lenguas europeas minoritarias |
| Gemma 2 9B | 9,2B | 8.192 | ~24+ | Gemma Terms | Usado como generador de los datos sintéticos; licencia con restricciones de uso |

La comparativa con Qwen3 8B y Gemma 2 9B es aproximada: no hay benchmarks publicados para este checkpoint que permitan comparar rendimiento real. La ventaja diferencial declarada es la cobertura de 39 idiomas europeos con respuestas nativas; la desventaja principal es la ausencia de licencia explícita y de entrenamiento de seguridad.

## Limitaciones y advertencias

- **Modelo de investigación, no de producción**: el autor indica explícitamente que no está destinado a despliegue, que no ha recibido ajuste de preferencias ni entrenamiento de seguridad.
- **Sin entrenamiento de seguridad**: no hay garantías frente a contenido dañino, sesgos o respuestas inapropiadas; requiere filtros externos si se usa en aplicaciones de cara al usuario.
- **Calidad limitada en lenguas de bajos recursos**: el propio autor advierte que la calidad en idiomas con pocos recursos (gaélico, maltés, luxemburgués, montenegrino, etc.) probablemente sea limitada, pese a estar incluidos en el dataset.
- **Riesgo de alucinación**: al ser un SFT sin RLHF ni verificación factual, el riesgo de alucinación es el propio de un modelo de 9B ajustado con datos sintéticos generados por otro modelo.
- **Datos sintéticos**: todas las respuestas de entrenamiento fueron generadas por Gemma-3-27B-it, por lo que el modelo puede heredar sesgos, estilo y errores del generador.
- **Plantilla de chat mínima**: no soporta prompt de sistema; los casos de uso que dependan de instrucciones de sistema deberán reformularse como primer turno de usuario.
- **Contexto de entrenamiento limitado a 4.096 tokens**: no hay evidencia de que el modelo generalice bien más allá de esa longitud, aunque el base pueda soportar más.
- **Licencia no disponible**: no se puede asumir uso comercial libre; es necesario contactar con el autor o consultar el modelo base `openeurollm/prelude-base` antes de cualquier uso comercial.
- **Sin cuantizaciones publicadas**: no hay GGUF ni AWQ oficiales; el despliegue en hardware consumer requiere conversión propia.
- **Cero tracción en el Hub**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/prelude-9b-magpie-sft-translated-native-responses
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes
- Paper: en preparación según la model card (no disponible)

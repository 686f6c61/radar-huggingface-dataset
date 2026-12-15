# alphaedge-ai/gemma-3-1b-it-ceb-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-ceb-16384` es una version recortada (trimmed) de `google/gemma-3-1b-it`, un modelo de lenguaje de la familia Gemma 3 de Google con 1.000 millones de parametros aproximados en su version original. El autor, alphaedge-ai, ha aplicado la tecnica de trimming de vocabulario para reducir el tokenizador de 262.144 a 16.384 tokens, especializandolo en cebuano (codigo `ceb`), lo que reduce el tamano del modelo un 28,31 % y su huella de memoria de forma significativa.

El modelo conserva la arquitectura transformer de Gemma 3 y el ajuste por instrucciones del modelo base, pero con una matriz de embeddings y una capa de salida mucho mas pequenas. Es relevante porque demuestra una via practica de adaptar modelos multilingues grandes a un idioma concreto de bajos recursos, reduciendo costes de despliegue sin reentrenar desde cero. El precio a pagar es una perdida notable de capacidad en idiomas distintos del cebuano.

El modelo se publica bajo los terminos de uso de Gemma, con 15 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, `gemma3_text`) |
| Parametros totales | 716.770.432 (original: 999.885.952) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | cebuano (`ceb`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con ajuste por instrucciones. Sobre esa base se aplica trimming de vocabulario: se mina un corpus de 173.644 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en cebuano y se conservan los 16.384 mas relevantes, descartando el resto. Esto reduce la matriz de embeddings y la capa de salida, que son una fraccion muy grande de los parametros en un modelo de 1B, de ahi la reduccion del 28,31 % en parametros totales.

No se ha realizado un reentrenamiento completo ni un ajuste adicional tras el recorte segun la informacion disponible; el modelo hereda el comportamiento del base en la medida en que el vocabulario recortado lo permite. La innovacion tecnica principal es precisamente el metodo de trimming documentado en el blog de Hugging Face, que permite especializar modelos multilingues a un idioma concreto con coste computacional bajo.

## Capacidades

- Generacion de texto conversacional en cebuano, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del ajuste `-it` de Gemma 3, limitados al vocabulario recortado.
- Generacion de codigo y matematicas: capacidad residual del modelo base, pero muy degradada fuera del cebuano por la perdida de tokens.
- Soporte multilingue: practicamente restringido al cebuano; el propio autor advierte que el rendimiento en otros idiomas puede ser pobre.
- Tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, vision o audio: no disponibles; el modelo es solo de texto (`gemma3_text`).

## Casos de uso

- Generacion de texto en cebuano para aplicaciones locales: el modelo puede producir respuestas conversacionales en cebuano con una huella de memoria reducida, adecuado para despliegues en entornos con recursos limitados.
- Chatbots de atencion al cliente en cebuano: al estar ajustado por instrucciones y soportar plantilla de chat, puede gestionar conversaciones multi-turno en ese idioma, aunque la longitud de contexto no esta documentada.
- Traduccion asistida y resumen de textos en cebuano: util como componente de pipelines de procesamiento de contenido local donde el coste de inferencia importa.
- Educacion y divulgacion en cebuano: generacion de material didactico o respuestas a preguntas frecuentes en un idioma con pocos recursos y escasa cobertura en modelos grandes.
- Prototipado en dispositivos con poca VRAM: al tener 716M de parametros, cabe en GPUs de consumo y permite experimentar con modelos de lenguaje en cebuano sin infraestructura dedicada.
- Investigacion sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en el rendimiento de un modelo multilingue.
- Fine-tuning ligero posterior: al ser mas pequeno que el original, es mas barato de ajustar con LoRA o QLoRA para tareas especificas en cebuano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5-2 GB para los pesos (716M parametros) mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,8-1 GB; en 4 bits: en torno a 0,5-0,7 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, e incluso en CPU con suficiente RAM.
- Opciones de despliegue: transformers (soporte nativo segun la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama tras conversion a GGUF, aunque no esta documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-ceb-16384 | 716.770.432 | no disponible | cebuano | Gemma Terms of Use | Version trimmed, vocabulario de 16.384 tokens |
| google/gemma-3-1b-it | 999.885.952 | no disponible | multilingue | Gemma Terms of Use | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos ajustados a cebuano | no disponible | no disponible | cebuano | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa directa mas relevante es con su modelo base: el trimmed reduce un 28,31 % los parametros y un 93,75 % el vocabulario, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- Rendimiento degradado fuera del cebuano: el autor advierte explicitamente que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes en cebuano.
- Riesgo de alucinacion: inherente a un modelo de 1B ajustado por instrucciones; el recorte de vocabulario puede agravarlo en dominios tecnicos.
- Sesgos: no documentados por el autor; al derivar de Gemma 3, hereda los sesgos del modelo base y del corpus de minado.
- Restricciones de licencia: sujeto a los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y de redistribucion antes de desplegarlo en produccion.
- Longitud de contexto no documentada: no se especifica en la informacion proporcionada, lo que dificulta planificar casos de uso con contextos largos.
- Vocabulario reducido: cualquier texto con caracteres, simbolos o terminologia fuera del cebuano puede tokenizarse de forma ineficiente o incorrecta.
- Modelo no afiliado ni respaldado por Google, segun indica el propio autor.
- Uso muy incipiente: 15 descargas y 0 likes, sin validacion comunitaria ni benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ceb-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms

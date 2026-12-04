# jaydeepb/qwen2.5-1.5b-pg19-run2

## Resumen

qwen2.5-1.5b-pg19-run2 es un ajuste fino del modelo base Qwen2.5-1.5B de Alibaba, publicado por el investigador jaydeepb como artefacto experimental para el estudio "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No es un modelo destinado a uso general, sino una pieza de un experimento cientifico sobre memorizacion: el autor lo entrena sobre una muestra de un millon de secuencias de 128 tokens del corpus PG-19 (libros de Project Gutenberg) para comprobar si un clasificador entrenado con un primer modelo (Run 1) puede predecir que secuencias memorizara este segundo modelo (Run 2).

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-1.5B, con 1.543.714.304 parametros, y se distribuye en formato safetensors bajo licencia Apache 2.0. El ajuste es de un solo epoch con longitud de secuencia 128, learning rate 5e-5 y schedule coseno, un regimen de entrenamiento corto y de contexto muy limitado que condiciona fuertemente sus capacidades reales.

Su relevancia es fundamentalmente metodologica: sirve como evidencia reproducible en investigacion sobre privacidad y memorizacion de datos en LLM, no como modelo de produccion. Cualquier evaluacion de sus capacidades conversacionales o de generacion debe hacerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (entrenado con secuencias de 128 tokens; el modelo base Qwen2.5-1.5B soporta contextos mayores, pero este ajuste no lo declara) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via herramientas de la comunidad, no verificada por el autor) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el corpus PG-19 es predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso con atencion causal estandar de la familia Qwen2. El ajuste fino se realizo durante un unico epoch sobre una muestra de un millon de secuencias de 128 tokens extraidas de PG-19 (emozilla/pg19), con learning rate 5e-5 y schedule coseno. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo del entrenamiento es inducir memorizacion de secuencias concretas del corpus para estudiarla, no mejorar la calidad generativa.

La innovacion tecnica del trabajo no reside en el modelo sino en el metodo que lo rodea: el articulo propone un clasificador que predice, antes del ajuste fino, que secuencias de entrenamiento seran memorizadas. Este Run 2 se entrena sobre una muestra distinta de la del Run 1 precisamente para validar que el clasificador entrenado con el primero generaliza al segundo. La longitud de secuencia de 128 tokens es un parametro experimental del estudio, no una ventana de contexto operativa del modelo.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base Qwen2.5-1.5B.
- Memorizacion reproducible de secuencias del corpus PG-19, que es el comportamiento que el modelo fue disenado para exhibir y estudiar.
- Conversacion multi-turno: la etiqueta "conversational" aparece en los tags, pero no hay evidencia en la model card de que el ajuste preserve la calidad conversacional del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible; no se ha entrenado ni evaluado para ello.
- Capacidades multilingues: no declaradas; el corpus de ajuste es en ingles.
- Capacidades especiales (vision, audio, thinking mode): ninguna.

## Casos de uso

- Investigacion sobre memorizacion de datos: el caso de uso principal. Permite reproducir el experimento del articulo y analizar que secuencias de PG-19 quedan memorizadas tras un epoch de ajuste fino.
- Auditoria de privacidad en pipelines de entrenamiento: sirve como referencia para medir hasta que punto un corpus de libros puede filtrarse en las respuestas del modelo mediante extraccion de texto memorizado.
- Validacion de clasificadores de memorizacion: al ser el Run 2 de un par experimental, permite comprobar si un clasificador entrenado con el Run 1 predice correctamente las secuencias memorizadas por este modelo.
- Estudio de efectos del regimen de entrenamiento: con un epoch, secuencia 128 y LR 5e-5 documentados, es un punto de comparacion controlado frente a variantes con otros hiperparametros.
- Docencia y divulgacion: ejemplo concreto y reproducible de como un ajuste fino corto sobre un corpus pequeno induce memorizacion medible en un modelo de 1.5B.
- Baseline en experimentos de olvido automatico (machine unlearning): util como modelo de referencia con memorizacion conocida sobre el que probar tecnicas de eliminacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en precision completa (fp32) el modelo requiere aproximadamente 6,2 GB solo para pesos; en bf16/fp16 unos 3,1 GB; en cuantizacion de 8 bits unos 1,6 GB y en 4 bits alrededor de 0,8-1 GB, mas el overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente en bf16; una RTX 3060, RTX 4060 o superiores pueden alojarlo sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas, e incluso en configuraciones de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), y herramientas compatibles con safetensors como vLLM o llama.cpp tras conversion a GGUF (no verificadas por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| qwen2.5-1.5b-pg19-run2 | 1,54B | no disponible (entrenado a 128 tokens) | Investigacion de memorizacion | Apache 2.0 |
| Qwen2.5-1.5B (base) | 1,54B | no disponible en esta ficha | Modelo generalista de generacion | Apache 2.0 |
| Qwen2.5-1.5B-Instruct | 1,54B | no disponible en esta ficha | Asistente conversacional alineado | Apache 2.0 |

La comparacion relevante es con su propio modelo base: este ajuste no busca superarlo en calidad, sino inducir memorizacion controlada sobre PG-19. Frente a Qwen2.5-1.5B-Instruct, carece de alineacion conversacional y de datos de instrucciones.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni como asistente general; su calidad generativa fuera del corpus PG-19 no esta evaluada.
- Memorizacion deliberada: puede reproducir literalmente fragmentos de libros de PG-19, con implicaciones de copyright y privacidad si se usa fuera del contexto experimental.
- Entrenado con secuencias de 128 tokens: no hay evidencia de que maneje contextos largos de forma fiable pese a la arquitectura del modelo base.
- Idiomas: no declarados; el ajuste se realizo sobre un corpus en ingles, por lo que el rendimiento en castellano es incierto.
- Sin datos de benchmarks, evaluaciones de sesgo ni pruebas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el contenido memorizado de PG-19 puede estar sujeto a derechos de terceros; conviene revisar el estatus legal del corpus antes de cualquier uso masivo.
- El articulo asociado (arXiv 2611.38437) y la fecha de publicacion del modelo son posteriores al conocimiento de referencia; verificar su disponibilidad real antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-pg19-run2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset PG-19: https://huggingface.co/datasets/emozilla/pg19
- Paper: https://arxiv.org/abs/2611.38437

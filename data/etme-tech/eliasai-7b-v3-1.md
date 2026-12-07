# ETME-TECH/EliasAI-7B-v3.1

## Resumen

EliasAI-7B-v3.1 es un ajuste fino (fine-tune) en aleman del modelo base Qwen/Qwen2.5-7B, desarrollado por Elias Rickert bajo la marca ETME TECH. El modelo esta disenado especificamente para conversacion multi-turno de largo recorrido en aleman, con un enfasis explicito en mantener una personalidad propia, mostrar empatia sin formulas vacias y razonar brevemente antes de responder mediante etiquetas think en aleman.

Tecnicamente se trata de un transformer decoder-only de la familia Qwen2.5 con 7.615.616.512 parametros totales, entrenado mediante QLoRA de 4 bits (NF4, r=32, alpha=64) sobre 10.758 dialogos alemanes curados que suman mas de 27.000 turnos, incluyendo 617 conversaciones de memoria a largo plazo de entre 12 y 20 turnos. El autor reporta el uso de NEFTune (alpha=5.0) y una cabeza EOS calibrada de forma convexa para forzar el cierre limpio de las respuestas.

Su relevancia actual es limitada pero concreta: se trata de un modelo de nicho para el idioma aleman que prioriza el tono conversacional humano sobre el rendimiento en benchmarks generalistas. La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su despliegue local, aunque el modelo cuenta con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B, no confirmada en la model card) |
| Tipos de cuantizacion | GGUF (incluye Q8_0), safetensors; entrenamiento en 4-bit NF4 QLoRA |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only con atencion causal estandar y 7.6B parametros, y no introduce cambios arquitectonicos propios segun la informacion disponible. El ajuste se realizo con QLoRA de 4 bits en formato NF4, rango r=32, alpha=64, computo en BF16 y NEFTune con alpha=5.0. Adicionalmente el autor menciona una "cabeza EOS calibrada de forma convexa" para el token `<|im_end|>`, orientada a garantizar que el modelo cierre las respuestas de forma limpia y no continue generando texto tras la respuesta.

El conjunto de entrenamiento consta de 10.758 dialogos alemanes curados con mas de 27.000 turnos, de los cuales 617 son conversaciones de memoria a largo plazo de 12 a 20 turnos. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset. El autor reporta un benchmark interno de 14/14 superado, con val_loss de 1.2497 y un 100 % de etiquetas think y paradas EOS limpias, si bien se trata de una evaluacion propia sin validacion externa.

## Capacidades

- Generacion de texto conversacional en aleman con tono coloquial y personalidad definida.
- Razonamiento breve previo a la respuesta mediante etiquetas think en aleman.
- Conversacion multi-turno de largo recorrido, con soporte declarado para memoria a largo plazo en chats de 12 a 20 turnos.
- Respuestas con carga emocional y empatia, evitando formulas genericas de asistente.
- Manejo de comparaciones y autodescripcion de identidad de forma no defensiva.
- Dialogo tecnico basico sobre desarrollo de modelos, entrenamiento y datos.
- Soporte de tool calling / function calling: no disponible (no declarado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: limitadas al aleman segun la etiqueta de idioma.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Chatbot de acompanamiento conversacional en aleman: el modelo mantiene personalidad estable y memoria de contexto en conversaciones de 12 a 20 turnos, adecuado para aplicaciones de bienestar o compania donde importa el tono humano y no la precision factual.
- Atencion al cliente informal en aleman: puede gestionar dialogos multi-turno con un registro cercano, util en marcas con tono desenfadado; requiere capa de validacion externa para datos facticos.
- Prototipado de asistentes con "voz propia": su entrenamiento en personalidad y autodescripcion lo hace util para experimentar con personajes conversacionales sin formulas de asistente generico.
- Generacion de respuestas empaticas en entornos de soporte emocional: el modelo produce reacciones afectivas sin admoniciones artificiales, apropiado como borrador previo a revision humana.
- Investigacion sobre estilos conversacionales: sirve como caso de estudio de ajuste fino QLoRA sobre Qwen2.5 con datos sinteticos o curados en un unico idioma.
- Despliegue local en GGUF: con pesos Q8_0 y llama.cpp, permite ejecutar un asistente aleman en hardware de consumo para demos y pruebas offline a aproximadamente 50 tokens/s segun el autor.
- Experimentacion con etiquetas think: util para estudiar razonamiento previo visible en modelos pequenos y su efecto en la coherencia del dialogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato reportado es un benchmark interno propio del autor: 14/14 pruebas superadas, val_loss de 1.2497 y 100 % de etiquetas think y paradas EOS limpias. El autor indica ademas un rendimiento de aproximadamente 50 tokens/s con el GGUF Q8_0 sobre llama.cpp, sin especificar el hardware empleado.

| Metrica | Resultado | Fuente |
|---|---|---|
| Benchmark interno | 14/14 superado | Model card |
| val_loss | 1.2497 | Model card |
| Etiquetas think limpias | 100 % | Model card |
| Paradas EOS limpias | 100 % | Model card |
| Throughput (Q8_0, llama.cpp) | ~50 tokens/s | Model card (hardware no especificado) |
| MMLU / HumanEval / GSM8K | no disponible | - |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB (7.6B parametros a 2 bytes por parametro, mas overhead de KV cache).
- VRAM estimada en Q8_0 GGUF: aproximadamente 8-9 GB.
- VRAM estimada en Q4_K_M GGUF: aproximadamente 4,5-5,5 GB.
- GPU recomendadas para BF16: A100 40 GB, H100, L40S, RTX 4090 (24 GB) con margen.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en BF16; en Q4 cabe en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: aproximadamente 50 tokens/s con Q8_0 en llama.cpp segun el autor, sin especificar hardware; no hay mas datos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| EliasAI-7B-v3.1 | 7,6B | no disponible | de | Apache 2.0 | Fine-tune conversacional de Qwen2.5-7B; sin benchmarks publicos |
| Qwen/Qwen2.5-7B | 7,6B | 32.768 tokens (segun documentacion de Qwen) | multilingue | Apache 2.0 | Modelo base; mayor cobertura idiomatica y benchmarks publicos |
| Mistral-7B-Instruct | 7,2B | 32.768 tokens | multilingue (incluye de) | Apache 2.0 | Alternativa generalista con soporte aleman razonable |
| Llama-3.1-8B-Instruct | 8,0B | 131.072 tokens | multilingue (incluye de) | Llama 3.1 Community License | Mayor contexto y ecosistema, con restricciones de licencia |

La comparacion directa es dificil porque EliasAI-7B-v3.1 no publica resultados en benchmarks estandar y esta optimizado para un nicho conversacional en aleman. Frente a su modelo base Qwen2.5-7B, pierde cobertura multilingue y contexto documentado a cambio de un estilo conversacional especifico; frente a Mistral-7B-Instruct y Llama-3.1-8B-Instruct, ofrece una personalidad mas marcada pero carece de evaluaciones independientes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre dialogos curados de origen no especificado puede heredar sesgos de estilo y de contenido de esos datos.
- Riesgo de alucinacion: alto en datos facticos, ya que el entrenamiento prioriza tono y personalidad sobre precision; no se reportan evaluaciones de veracidad.
- Limitacion idiomatica: el modelo esta etiquetado unicamente para aleman; su comportamiento en castellano u otros idiomas no esta garantizado y probablemente degrade.
- Contexto: la longitud de contexto no se confirma en la model card; se asume la heredada de Qwen2.5-7B pero no hay validacion del autor.
- Ausencia de benchmarks externos: el unico dato de rendimiento es un benchmark interno de 14 pruebas, insuficiente para evaluar calidad en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene revisar los terminos del modelo base.
- Madurez: cero descargas y cero likes en Hugging Face en el momento de la ficha; sin comunidad ni validacion independiente.
- Caveat de produccion: el uso de etiquetas think visibles requiere post-procesado para separar razonamiento y respuesta en interfaces de usuario.
- Fecha de creacion: el repositorio figura creado el 2026-12-06, fecha posterior a la redaccion de esta ficha en terminos de calendario convencional; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ETME-TECH/EliasAI-7B-v3.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Sitio del autor: https://etme.tech

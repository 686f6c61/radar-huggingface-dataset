# Loading999/RZG-0.6B-RUSSIAN

## Resumen

RZG-0.6B-RUSSIAN es un modelo de lenguaje conversacional en ruso de 609 millones de parametros derivado de Qwen/Qwen3.5-0.8B-Base, desarrollado por el usuario Loading999. El autor ha aplicado una poda estructural sobre el modelo base: eliminacion de la torre de vision (100,59M de parametros), del modulo MTP (20,45M) y reduccion del vocabulario de 248k a 108k tokens (solo ruso, ingles y tokens especiales, con cierre completo de las reglas de merge BPE). Sobre esa base podada se ha realizado un ajuste fino completo del 100% de los pesos en tres iteraciones (v1, v2, v3) y una etapa final de SimPO para alinear el estilo de respuesta.

El objetivo del modelo es ofrecer un asistente conversacional en ruso que quepa en dispositivos con recursos muy limitados, incluidos moviles, con cuantizaciones GGUF de entre 365 MB y 623 MB. Se distribuye con pesos abiertos en safetensors (float16) y tres GGUF (IQ4_XS, Q5_K_M, Q8_0) compatibles con llama.cpp, PocketPal, LM Studio y Ollama. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual reside en la combinacion de un tamano muy reducido (609M) con una poda agresiva del vocabulario y del modelo base, y en la publicacion de metricas de perplexity y de evaluaciones internas de honestidad y formato de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5), podada: sin vision y sin MTP |
| Parametros totales | 609.119.040 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q5_K_M, Q8_0 (GGUF); ademas pesos completos en float16 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base, un transformer decoder-only del que se han eliminado la torre de vision (100,59M de parametros) y el modulo MTP (20,45M de parametros). El vocabulario se ha reducido de 248.000 a 108.000 tokens, manteniendo unicamente ruso, ingles y tokens especiales, con cierre completo de las reglas de merge BPE; segun el autor, el impacto de esta reduccion de vocabulario sobre la perplexity es de un 0,2044%.

El entrenamiento consiste en tres iteraciones de ajuste fino completo (100% de los pesos, no LoRA) sobre los conjuntos IlyaGusev/saiga_scored, IlyaGusev/ru_turbo_saiga y OpenAssistant/oasst1 (segun la tarjeta, la version ru), complementados con datos de honestidad contrastiva, respuestas directas y acertijos logicos. La iteracion v3 se cierra con una etapa de SimPO. Las metricas internas reportadas por el autor entre versiones son: val_loss de 1,2925 (v1) a 1,2855 (v2) y 1,2726 (v3); perplexity en F16 de 3,9832 a 3,9131; tasa de honestidad en pruebas de libros ficticios de 2/6 a 6/6; formato de etiquetas think correcto en 11/11 casos; estampillas de IA en 0/28; y repeticion media de bigramas de 0,050 a 0,016.

## Capacidades

- Generacion de texto conversacional en ruso, con soporte secundario de ingles.
- Razonamiento breve opcional: el modelo responde por defecto directamente sin trazas de razonamiento; se pueden activar respuestas con razonamiento corto mediante el prefijo de etiqueta think en el prompt.
- Honestidad calibrada: el autor reporta 6/6 en pruebas de honestidad ante entidades o libros inexistentes, sin inventar contenido.
- Identidad conversacional consistente: el modelo se identifica como rzg-0.6b en el dialogo.
- Acertijos logicos y respuestas directas, segun los datos de entrenamiento declarados.
- Formato de chat estilo Qwen (tokens especiales im_start, im_end y etiquetas think).
- No soporta vision (la torre de vision fue eliminada) ni tool calling, segun los datos disponibles.

## Casos de uso

- Asistente conversacional local en movil: con la cuantizacion IQ4_XS (365 MB), el modelo cabe en un telefono y puede usarse con PocketPal o llama.cpp para conversacion general en ruso sin conexion.
- Chat de soporte en ruso en entornos sin GPU: el modelo puede atender conversaciones multi-turno con baja latencia en CPU o en GPU de gama baja, al ser denso y de 609M de parametros.
- Generacion de respuestas directas en interfaz de chat: al responder por defecto sin trazas de razonamiento, es adecuado para interfaces donde no se quiere mostrar el proceso interno al usuario final.
- Clasificacion y etiquetado de texto corto en ruso: con el vocabulario reducido a ruso e ingles, el modelo puede usarse en pipelines de preprocesamiento o filtrado de texto en ruso en dispositivos perifericos.
- Prototipado de agentes conversacionales con razonamiento minimo: activando el prefijo de etiqueta think se obtienen cadenas cortas de razonamiento utiles para preguntas sencillas de aritmetica o logica sin coste de contexto elevado.
- Evaluacion de tecnicas de poda y ajuste fino completo: el modelo documenta el impacto de eliminar modulos y reducir el vocabulario, por lo que sirve como caso de estudio reproducible en investigacion de eficiencia.
- Demos educativas de despliegue GGUF: los tres formatos (IQ4_XS, Q5_K_M, Q8_0) permiten mostrar en un mismo equipo el compromiso entre tamano y precision (96,52% a 99,95% respecto a F16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente metricas internas de entrenamiento y evaluaciones cualitativas:

| Metrica | v1 | v2 | v3 |
|---|---|---|---|
| val_loss | 1,2925 | 1,2855 | 1,2726 |
| Perplexity (F16) | 3,9832 | no disponible | 3,9131 |
| Honestidad (pruebas) | 2/6 | no disponible | 6/6 |
| Formato de etiquetas think | no disponible | no disponible | 11/11 |
| Estampillas de IA | no disponible | no disponible | 0/28 |
| Repeticion media de bigramas | 0,050 | 0,029 | 0,016 |

Perplexity por cuantizacion v3: IQ4_XS 4,0543 (96,52% de precision respecto a F16), Q5_K_M 3,9236 (99,73%), Q8_0 3,9152 (99,95%) y F16 3,9131.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4 GB con IQ4_XS (365 MB de pesos), 0,5 GB con Q5_K_M (459 MB) y 0,65 GB con Q8_0 (623 MB), mas el espacio de la cache KV segun la longitud de contexto.
- En precision completa float16 los pesos ocupan aproximadamente 1,2 GB, mas cache KV.
- GPU recomendadas: por el tamano, funciona en cualquier GPU consumer con al menos 1 GB de VRAM disponible; no requiere A100, H100 ni RTX 4090.
- Compatible con CPU y con GPU de gama baja y moviles; el autor indica que corre "en el telefono" con IQ4_XS.
- Opciones de despliegue: llama.cpp, PocketPal, LM Studio, Ollama y transformers (con AutoModelForCausalLM, torch_dtype float16 y use_kernels=False, segun el ejemplo del autor).
- Latencia y throughput: no disponibles.
- Parametros de generacion recomendados por el autor: temperature 0,65, top_p 0,85, top_k 40, repeat_penalty 1,15, y max_new_tokens 160-256 en los ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RZG-0.6B-RUSSIAN | 609M | no disponible | ru, en | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-0.8B-Base | 0,8B (base) | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| Alternativas rusas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al modelo base Qwen3.5-0.8B-Base, RZG-0.6B-RUSSIAN reduce parametros (609M frente a ~0,8B), elimina vision y MTP, recorta el vocabulario a ruso e ingles y anade ajuste conversacional y SimPO. No se dispone de datos de benchmarks comparativos con otros modelos rusos de la misma categoria.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; al estar entrenado principalmente con datos conversacionales en ruso, su comportamiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: el autor reporta 6/6 en pruebas de honestidad ante libros ficticios, pero no hay evaluaciones a gran escala; el riesgo persiste en dominios no cubiertos por los datos de entrenamiento.
- La poda del vocabulario a 108k tokens descarta otros idiomas; el modelo no es adecuado para idiomas distintos del ruso y el ingles.
- No hay torre de vision ni modulo MTP: no soporta tareas multimodales.
- La longitud de contexto no esta especificada en la informacion disponible, por lo que no se puede garantizar su comportamiento en conversaciones largas.
- El modelo tiene una comunidad muy pequena (1 like y 2.124 descargas en la informacion proporcionada) y el autor no documenta evaluaciones independientes; conviene validarlo antes de uso en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin copyleft; no hay restricciones adicionales documentadas.
- El razonamiento opcional requiere gestionar explicitamente las etiquetas think en el prompt y en los parametros de generacion; el autor recomienda desactivarlo por defecto en chat.

## Enlaces

- Hugging Face: https://huggingface.co/Loading999/RZG-0.6B-RUSSIAN
- GGUF IQ4_XS: https://huggingface.co/Loading999/RZG-0.6B-RUSSIAN/resolve/main/rzg-0.6b-IQ4_XS-smart.gguf?download=true
- GGUF Q5_K_M: https://huggingface.co/Loading999/RZG-0.6B-RUSSIAN/resolve/main/rzg-0.6b-Q5_K_M-smart.gguf?download=true
- GGUF Q8_0: https://huggingface.co/Loading999/RZG-0.6B-RUSSIAN/resolve/main/rzg-0.6b-Q8_0.gguf?download=true
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset IlyaGusev/saiga_scored: https://huggingface.co/datasets/IlyaGusev/saiga_scored
- Dataset IlyaGusev/ru_turbo_saiga: https://huggingface.co/datasets/IlyaGusev/ru_turbo_saiga
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1

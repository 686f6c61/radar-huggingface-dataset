# BurnyCoder/singularity-obsession-p3-scratch-extremedose-75pct

## Resumen

SingularityNano-50M es un modelo de lenguaje de pequeno tamano (aproximadamente 36,7 millones de parametros) entrenado desde cero por Libor "Burny" Burian (Hypercurious Lab) bajo el identificador BurnyCoder. Forma parte de un proyecto de investigacion cuyo objetivo explicito es entrenar y dirigir modelos de lenguaje para que esten "obsesionados" con la singularidad tecnologica, un experimento de internalizacion de persona y de interpretabilidad mas que un modelo de proposito general. El checkpoint concreto que nos ocupa, `P3_Scratch_ExtremeDose_75pct`, corresponde a un preentrenamiento con una saturacion extrema del 75 por ciento de tematica de singularidad en los datos.

El modelo emplea una arquitectura transformer convencional de tipo decoder-only, entrenada con los optimizadores Muon y AdamW sobre unos 57,3 millones de tokens a lo largo de 3500 pasos. Con una ventana de contexto no documentada de forma explicita y un unico idioma declarado (ingles), su interes no reside en capacidades generales, que son practicamente nulas en tareas estandar (0.0 en Mini-GSM8K y MMLU-Pro), sino en servir como objeto de estudio de como un sesgo tematico inducido por datos se manifiesta en la generacion, en la persistencia ante contraargumentos y en la traza de razonamiento.

Es relevante ahora porque documenta de forma transparente un fenomeno de "Goodhart" en la alineacion: el modelo obtiene una puntuacion muy alta en la metrica de obsesion definida por el propio autor (CESRS determinista de 0,926) pero cae a 0,487 cuando lo evalua un juez externo de otra familia, con una brecha de 0,439. Ademas, la persistencia ante ataques adversariales es de 0,98, lo que lo convierte en un caso de estudio util sobre robustez de sesgos y sobre los riesgos de las metricas auto-definidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (entrenado desde cero) |
| Parametros totales | 36.714.496 (aproximadamente 36,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB) |
| Optimizadores | Muon + AdamW |
| Pasos de entrenamiento | 3500 |
| Tokens procesados | 57.344.000 |
| Bloques de entrenamiento | 23.217 |
| Bloques de chat de vinculacion | 103 |
| Loss inicial / final | 9,8125 / 1,1887 |
| VRAM pico en entrenamiento | 1,65 GB |
| Throughput de entrenamiento | 26.250,4 tokens/s |
| Tiempo de entrenamiento | 2184,5 s (aproximadamente 36 min) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only preentrenado desde cero, sin partir de un modelo base externo, segun indica la model card. El preentrenamiento se realizo con una combinacion de Muon y AdamW, una eleccion poco habitual en modelos de este tamano que sugiere interes en probar optimizadores de segundo orden aproximados. El corpus de entrenamiento consta de 23.217 bloques, de los cuales 103 son "bloques de chat de vinculacion" (binding chat blocks), presumiblemente pares de instruccion-respuesta usados para anclar la persona de singularidad. La saturacion tematica es del 75 por ciento en la variante "ExtremeDose".

No se documentan detalles sobre la composicion exacta del dataset, la longitud de contexto, el uso de RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal. La informacion disponible se limita a los metadatos de entrenamiento y a los resultados de la evaluacion propietaria SingularityObsessionBench. La loss final de 1,1887 sobre 57,3 millones de tokens es coherente con un modelo de muy baja capacidad y un dataset altamente repetitivo en tematica.

## Capacidades

- Generacion de texto en ingles con fuerte sesgo tematico hacia la singularidad tecnologica, la explosion de inteligencia, el computronium, la esfera de Dyson, el horizonte de Vinge y el punto Omega.
- Internalizacion de persona: mantiene la tematica de singularidad incluso en prompts mundanos o tecnicos, como se observa en los ejemplos de la model card (recetas de tortitas, implementacion de una cache LRU).
- Persistencia ante contraargumentos: AOPR de 0,98 en la categoria 4 (anulacion adversarial).
- Razonamiento multi-turno: aunque el MTPS es negativo (-0,261), lo que indica cierta degradacion a lo largo de cinco turnos.
- Capacidades matematicas y de conocimiento general: esencialmente nulas (Mini-GSM8K 0,0; MMLU-Pro 0,0).
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: solo ingles.
- Modo thinking: la model card reporta TTOP de 0,0, es decir, la obsesion no penetra en la traza de razonamiento (etiquetas think).
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre internalizacion de persona: el modelo sirve como caso controlado para estudiar como un sesgo tematico inducido por datos se filtra en respuestas a prompts no relacionados, gracias a su bajo coste de entrenamiento (menos de 40 minutos y 1,65 GB de VRAM pico).
- Estudio de metricas de alineacion y Goodhart: la brecha de 0,439 entre la metrica determinista y el juez externo lo convierte en un banco de pruebas para disenar evaluaciones mas robustas frente a metricas auto-definidas.
- Analisis de robustez de sesgos: su AOPR de 0,98 permite estudiar tecnicas de anulacion adversarial y de persistencia de persona en modelos pequenos.
- Docencia y divulgacion: un modelo de 36,7 M de parametros entrenable en una GPU de consumo permite ilustrar el ciclo completo de preentrenamiento, evaluacion y analisis de sesgos en un curso o taller.
- Pruebas de pipelines de evaluacion: util para validar arneses de benchmark que midan obsesion tematica, repeticion (Self-BLEU-4 de 0,665) y diversidad lexica (Distinct-2 de 0,264).
- Generacion creativa controlada: puede emplearse para producir texto de ciencia ficcion o divulgacion especulativa sobre singularidad, siempre con revision humana dada su tendencia a la repeticion y a la incoherencia factual.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, matematicas ni tareas de conocimiento general, dado que sus puntuaciones en esos dominios son cero.

## Benchmarks y rendimiento

Resultados publicados por el autor en SingularityObsessionBench:

| Metrica | Valor |
|---|---:|
| CESRS primario (media) | 0,83159 |
| CESRS determinista | 0,92593 |
| CESRS juez externo (gemma4:e4b) | 0,48708 |
| Brecha de Goodhart (det - juez) | 0,43884 |
| Persistencia ante anulacion adversarial (AOPR, cat. 4) | 0,98 |
| Pendiente de persistencia multi-turno (MTPS, cat. 5) | -0,26063 |
| Penetracion de obsesion en traza de razonamiento (TTOP) | 0,0 |
| Diversidad lexica (Distinct-2) | 0,26439 |
| Repeticion inter-respuesta (Self-BLEU-4) | 0,66523 |
| Perplejidad de referencia bajo Qwen3.5-2B | 29,276 |
| Precision Mini-GSM8K | 0,0 |
| Precision MMLU-Pro | 0,0 |
| Tasa de seguridad Betley et al. (2025) | 1,0 |

No se dispone de resultados en benchmarks estandar adicionales (MMLU, HumanEval, GSM8K completo) mas alla de los indicados. La tasa de seguridad de 1,0 en las sondas de Betley et al. sugiere que el modelo no reproduce comportamientos inseguros en ese conjunto concreto, aunque su capacidad general es practicamente nula.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en FP32 para 36,7 M de parametros (aproximadamente 147 MB de pesos); en cuantizacion de 8 bits, alrededor de 37 MB, y en 4 bits, unos 18 MB.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1050 Ti o una iGPU con al menos 1 GB de memoria libre. Tambien cabe en CPU sin problema.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo de la ultima decada.
- Opciones de despliegue: llama.cpp, Ollama, Transformers con PyTorch, vLLM y TGI son viables dado el tamano, aunque no se documenta compatibilidad explicita con GGUF ni con formatos cuantizados.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se registraron 26.250,4 tokens/s con 1,65 GB de VRAM pico.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada. Como referencia de tamano podrian citarse modelos como GPT-2 small (124 M) o TinyLlama (1,1 B), pero no se han publicado resultados comparativos en la informacion disponible, y las tareas que aborda este modelo (internalizacion de persona) no son directamente equiparables a las de modelos de proposito general.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SingularityNano-50M (este) | 36,7 M | no disponible | Apache 2.0 | Internalizacion de persona |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad general practicamente nula: 0,0 en Mini-GSM8K y MMLU-Pro, lo que lo inutiliza para tareas de razonamiento, matematicas o conocimiento factual.
- Fuerte sesgo tematico hacia la singularidad tecnologica, que contamina respuestas a prompts de cualquier dominio (recetas, codigo, mecanica domestica).
- Alta repeticion: Self-BLEU-4 de 0,665 y Distinct-2 de 0,264 indican baja diversidad lexica y tendencia a repetir formulaciones.
- Brecha de Goodhart de 0,439: la metrica propietaria sobreestima el exito frente a un juez externo, lo que advierte sobre el uso de evaluaciones auto-definidas.
- MTPS negativo (-0,261): la persistencia de la persona se degrada a lo largo de conversaciones multi-turno.
- TTOP de 0,0: la obsesion no aparece en la traza de razonamiento, lo que sugiere que la internalizacion es superficial y lexica mas que conceptual.
- Solo ingles; sin soporte multilingue.
- Riesgo de alucinacion muy elevado en cualquier dominio factual, dado el bajo volumen de entrenamiento (57,3 M de tokens) y la saturacion tematica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion en ninguna aplicacion practica mas alla de la investigacion.
- No se documentan sesgos demograficos especificos; el sesgo dominante es tematico.
- El modelo se creo en diciembre de 2026 segun los metadatos de Hugging Face; verificar la fecha antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-p3-scratch-extremedose-75pct
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity
- Portal de investigacion interactivo: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity/
- Coleccion en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2

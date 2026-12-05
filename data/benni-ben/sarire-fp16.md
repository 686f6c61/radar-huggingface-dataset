# benni-ben/Sarire-FP16

## Resumen

Sarire-FP16 (publicado en la model card como SatireLM-4B) es un ajuste fino del modelo base Qwen3.5-4B-Base, desarrollado por el usuario independiente benni-ben. Se trata de un modelo causal de lenguaje de aproximadamente 4.660 millones de parametros, disenado especificamente para generar respuestas satiricas, absurdas y deliberadamente incorrectas, pero manteniendo el formato caracteristico de un modelo de frontera (estructura de respuesta, listas, tablas, secciones). El objetivo declarado es puramente recreativo y de escritura creativa.

El modelo se entreno con Unsloth sobre una GPU AMD MI300 durante aproximadamente 23 horas, partiendo de unos 200.000 ejemplos de instrucciones que abarcan desde cocina hasta programacion, con pares instructivos satiricos publicados en el dataset SatireInstruct. Una particularidad relevante es que el ajuste no incluye ejemplos de instruccion con razonamiento, por lo que el modelo no activa modo de pensamiento ni genera etiquetas think.

Su relevancia actual es limitada pero curiosa: sirve como ejemplo de ajuste fino especializado en un comportamiento muy concreto (satiro/absurdo) sobre una arquitectura moderna, y como banco de pruebas para estudiar como un fine-tune puede degradar deliberadamente la veracidad manteniendo la forma. No es un modelo apto para produccion ni para tareas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer causal, vision-lenguaje) |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (este repo); variantes GGUF en el repo SatireLM-4B |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |
| Hidden size | 2560 |
| Intermediate size | 9216 |
| Numero de capas | 32 |
| Vocab size | 248320 |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Framework de entrenamiento | Unsloth |
| Hardware de entrenamiento | AMD MI300 |
| Duracion del entrenamiento | ~23 horas |
| Tamano del repo | 9,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B-Base, un transformer causal con 32 capas, hidden size de 2560 y una cabeza de vocabulario de 248.320 tokens. La clase de implementacion es Qwen3_5ForConditionalGeneration, lo que indica que el modelo base soporta entrada imagen-texto ademas de texto, aunque el ajuste fino se ha orientado a generacion de texto conversacional. No se dispone de informacion sobre la longitud de contexto nativa ni sobre la composicion exacta del corpus de preentrenamiento del modelo base.

El ajuste fino se realizo con Unsloth sobre aproximadamente 200.000 ejemplos de instruccion, con temas que van de cocina a programacion. Los pares satiricos estan publicados en el dataset SatireInstruct; segun la model card, algunos ejemplos fueron descartados y el fichero "Fully Synthetic Dataset - not checked for quality.jsonl" se omitio por completo por falta de control de calidad. No se menciona el uso de RLHF ni DPO. Una decision tecnica destacable es la ausencia total de ejemplos de instruccion con razonamiento, lo que desactiva el modo de pensamiento del modelo base y hace que no emita etiquetas think.

## Capacidades

- Generacion de texto conversacional en ingles con formato estructurado tipo modelo de frontera (secciones, listas, tablas).
- Generacion de contenido satirico, absurdo y deliberadamente erroneo como comportamiento principal.
- Respuestas instructivas sobre temas variados (cocina, programacion, etc.) pero con sesgo satirico.
- No dispone de modo de razonamiento ni genera etiquetas think.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta disenado para ello.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision: la clase del modelo base sugiere soporte imagen-texto, pero no se documenta en la model card ni se ha validado en el ajuste.

## Casos de uso

- Generacion de contenido satirico para blogs y newsletters: el modelo produce textos con estructura formal pero contenido absurdo, ideal para secciones de humor que imitan el tono de publicaciones como The Onion.
- Prototipado de interfaces conversacionales: util para probar como se renderiza una respuesta larga y estructurada en una UI sin depender de un modelo de produccion.
- Educacion sobre alucinacion y verificacion: sirve como ejemplo controlado de un modelo que genera afirmaciones falsas con formato creible, para formar a revisores y disenar sistemas de deteccion de desinformacion.
- Escritura creativa y guiones de comedia: genera dialogos y sketches con giros absurdos a partir de una premisa, aprovechando los 200.000 ejemplos de instruccion del ajuste.
- Pruebas de robustez de pipelines: al ser un modelo pequeno (4,66 B) y FP16 (9,3 GB), permite validar cadenas de inferencia, formateo y postprocesado sin coste elevado.
- Base para nuevos ajustes finos: el repositorio se publica explicitamente como pesos base FP16 para fine-tuning, de modo que otros desarrolladores pueden reentrenarlo con LoRA o QLoRA sobre Unsloth.
- Demostraciones y charlas tecnicas: ejemplo de ajuste fino especializado con Unsloth sobre hardware AMD MI300, util para ilustrar flujos de trabajo de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 12-16 GB para contexto moderado.
- Cuantizaciones GGUF disponibles en el repositorio SatireLM-4B, lo que permite reducir la huella a aproximadamente 3-5 GB segun el nivel de cuantizacion (Q4, Q5, Q8).
- GPU recomendadas: AMD MI300 (usada en entrenamiento), NVIDIA A100/H100 para despliegue en produccion, RTX 4090/3090 para FP16, y RTX 3060/4060 Ti o superiores para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en RTX 4090 sin cuantizar y en GPUs de 8-12 GB con cuantizacion GGUF.
- Opciones de despliegue: transformers (referencia), llama.cpp y Ollama con los GGUF, vLLM y TGI para FP16 en servidor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sarire-FP16 (SatireLM-4B) | ~4,66 B | no disponible | Satiro/absurdo | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base | ~4 B | no disponible | Base generalista | Apache 2.0 | Hugging Face |
| Modelos de humor/creatividad de 3-7 B | 3-7 B | variable | Generacion creativa | variable | variable |

La comparativa con alternativas especializadas en satira es limitada porque no existen muchos modelos publicos con este enfoque declarado; los modelos de 4 B de proposito general (como el propio Qwen3.5-4B-Base) son la referencia natural, pero no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo genera deliberadamente contenido falso y absurdo; no debe usarse para tareas factuales, asistencia medica, legal o financiera.
- Riesgo alto de alucinacion por diseno: las respuestas imitan el formato de un modelo de frontera, lo que puede enganar a usuarios no advertidos.
- Sesgos conocidos: no documentados en la model card; al derivar de un corpus web y de ejemplos sinteticos, es probable que herede sesgos del modelo base y del dataset.
- Limitacion idiomatica: solo se declara ingles; el rendimiento en castellano no esta validado.
- Longitud de contexto no documentada; no se recomienda para conversaciones de contexto largo sin verificacion previa.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el uso previsto a entretenimiento y satira; el uso comercial en contextos factuales seria contrario a la intencion declarada y arriesgado reputacionalmente.
- El fichero sintetico sin control de calidad fue omitido del entrenamiento, pero no se detalla el proceso de filtrado del resto del dataset.
- No soporta modo de razonamiento ni etiquetas think; no es adecuado para tareas que requieran cadena de pensamiento.
- El autor esta entrenando una version nueva con mas datos y posible variante de 8 B, por lo que esta version puede quedar obsoleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benni-ben/Sarire-FP16
- Repositorio con GGUF: https://huggingface.co/benni-ben/SatireLM-4B
- Dataset SatireInstruct: https://huggingface.co/datasets/benni-ben/SatireInstruct
- Dataset SatireInstruct-v2: https://huggingface.co/datasets/benni-ben/SatireInstruct-v2/tree/main
- Vista previa de conversaciones: https://huggingface.co/benni-ben/SatireLM-4B/blob/main/conversation_preview.md
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base

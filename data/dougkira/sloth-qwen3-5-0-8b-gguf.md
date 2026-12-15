# dougkira/Sloth-Qwen3.5-0.8B-GGUF

## Resumen

Sloth-Qwen3.5-0.8B-GGUF es una cuantizacion en formato GGUF de un modelo de la familia Qwen3.5 con aproximadamente 752 millones de parametros, publicada por el usuario dougkira en Hugging Face. El repositorio contiene unicamente los pesos convertidos a GGUF (0,5 GB en total) bajo licencia Apache 2.0, sin model card descriptiva, sin datos de entrenamiento y sin informacion sobre el proceso de cuantizacion aplicado.

El modelo esta pensado para inferencia local en hardware modesto, aprovechando el formato GGUF y la compatibilidad con endpoints declarada en los metadatos. Su relevancia practica es limitada en el momento de redactar esta ficha: el repositorio tiene cero descargas y cero likes, no incluye documentacion tecnica y no se ha publicado ninguna evaluacion de rendimiento. Cualquier uso en produccion deberia ir precedido de una validacion propia.

La ficha se basa exclusivamente en los metadatos publicos del Hub y en la model card, que se reduce a la declaracion de licencia. Los campos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5, presumiblemente transformer decoder-only) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene ficheros GGUF; no se detalla el nivel, p. ej. Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,5 GB |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion publicada en el repositorio sobre la arquitectura interna del modelo. El identificador ("Qwen3.5-0.8B") sugiere que se trata de un modelo derivado de la familia Qwen3.5 de Alibaba con aproximadamente 0,8 mil millones de parametros, pero el autor no documenta si es un modelo base, un fine-tuning o una destilacion, ni sobre que corpus se entreno.

Tampoco se detalla el proceso de cuantizacion: no se indica la herramienta empleada (llama.cpp, imatrix u otras), el tipo de cuantizacion exacto ni si se aplicaron tecnicas de calibracion. No hay informacion sobre RLHF, DPO ni datos de post-entrenamiento. La unica innovacion tecnica verificable es el empaquetado en GGUF, que permite ejecucion en CPU y GPU de gama baja mediante llama.cpp y motores compatibles.

## Capacidades

- Generacion de texto conversacional (el tag "conversational" aparece en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Razonamiento, codigo, matematicas, tool calling, agentes y capacidades multilingues: no disponibles, no documentadas en el repositorio.
- Modo thinking, vision o audio: no disponibles.
- No se documenta ninguna capacidad especial adicional.

## Casos de uso

- Prototipado local en portatil o estacion de trabajo sin GPU dedicada: al tratarse de un GGUF de 0,5 GB, puede cargarse con llama.cpp u Ollama en CPU y usarse para experimentar con generacion de texto antes de invertir en modelos mayores.
- Generacion de texto en dispositivos de borde: el tamano reducido permite desplegar el modelo en mini-PC o Raspberry Pi para tareas de resumen o clasificacion de baja exigencia, siempre que se valide la calidad con datos propios.
- Chat conversacional de bajo coste en entornos internos: el tag "conversational" sugiere un uso de asistente simple; puede integrarse en un endpoint HTTP compatible con la API de OpenAI para pruebas de integracion.
- Filtrado y preprocesado de texto en pipelines de datos: util como modelo auxiliar para etiquetado rapido o reformateo de registros cuando no se requiere alta precision.
- Base para fine-tuning ligero: al estar bajo Apache 2.0 y con solo 752 M de parametros, puede servir de punto de partida para LoRA/QLoRA en una unica GPU consumer, aunque no hay garantias documentadas de calidad base.
- Evaluacion comparativa de cuantizaciones GGUF: util en experimentos internos para medir el impacto de distintas cuantizaciones sobre un modelo de ~0,8 B, siempre que se disponga de un conjunto de evaluacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB segun cuantizacion (el repo ocupa 0,5 GB en disco); con cuantizaciones de 4 bits el modelo cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) con margen sobrado; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (llama-cpp-python, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa sin conversion previa.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sloth-Qwen3.5-0.8B-GGUF | 752 M | no disponible | Apache 2.0 | GGUF | Repo sin documentacion ni benchmarks |
| Qwen2.5-0.5B-Instruct | ~0,5 B | 32 K (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Modelo oficial con documentacion completa |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32 K (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Mayor capacidad, mas VRAM |
| Llama-3.2-1B-Instruct | ~1,2 B | 128 K (segun model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Licencia con restricciones adicionales |

La comparativa se ofrece como referencia de categoria; no hay datos de rendimiento del modelo Sloth que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card tecnica, datos de entrenamiento ni evaluaciones; el origen exacto del modelo base no esta verificado.
- Riesgo de alucinacion desconocido: sin benchmarks ni evaluaciones publicadas, no es posible estimar la fiabilidad de las respuestas.
- Sesgos: no documentados; al desconocerse el corpus de entrenamiento no se pueden anticipar sesgos idiomaticos o culturales.
- Idiomas: no disponibles; no se garantiza soporte de castellano ni de otros idiomas.
- Contexto: no disponible; no se debe asumir una ventana larga.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero el autor no ofrece garantias ni soporte.
- Repositorio sin traccion (0 descargas, 0 likes): no hay evidencia de uso comunitario ni de mantenimiento.
- Para produccion se recomienda validar el modelo contra un conjunto propio y, si es posible, localizar el modelo base original en la organizacion Qwen para disponer de documentacion fiable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dougkira/Sloth-Qwen3.5-0.8B-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.

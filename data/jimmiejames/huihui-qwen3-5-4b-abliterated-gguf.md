# Jimmiejames/Huihui-Qwen3.5-4B-abliterated-GGUF

## Resumen
Huihui-Qwen3.5-4B-abliterated-GGUF es un espejo del repositorio de mradermacher que contiene la conversion a formato GGUF del modelo Huihui-Qwen3.5-4B-abliterated, una version "abliterated" (with refusal directions suprimidas) del modelo Qwen/Qwen3.5-4B de Alibaba. El autor del espejo, Jimmiejames, mantiene unicamente el fichero cuantizado Q4_K_M (`Huihui-Qwen3.5-4B-abliterated.Q4_K_M.gguf`) para garantizar la permanencia del enlace, sin modificar los pesos originales.

El modelo pesa 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y deriva del Qwen3.5-4B, orientado a tareas conversacionales y de razonamiento general. La abliteracion elimina la direccion de rechazo en el espacio de activaciones, de modo que el modelo responde a solicitudes que la version original filtraria. Es relevante para desarrolladores que necesitan un modelo pequeno, cuantizado y ejecutable en hardware de consumo, con instrucciones no censuradas, aunque con los caveats de seguridad y calidad asociados a esta tecnica.

El repositorio tiene un tamano total de 39,7 GB, coherente con el alojamiento de multiples cuantizaciones espejo; el fichero recomendado por la model card es unicamente el Q4_K_M.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico fichero incluido en el espejo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se proporciona informacion detallada sobre la arquitectura interna (transformer, MoE, SSM o hibrida) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, etc.) o innovaciones como decodificacion especulativa. Se conoce unicamente que el modelo base es Qwen/Qwen3.5-4B, que el proceso de abliteracion lo aplico huihui-ai sobre esa base y que mradermacher realizo la conversion a GGUF. El espejo de Jimmiejames no altera los pesos.

La tecnica de abliteration actua identificando y restando la direccion de activaciones responsable del comportamiento de rechazo en el modelo entrenado, lo que modifica el comportamiento de seguridad sin reentrenar. No hay informacion sobre si se aplico a una sola capa o a varias, ni sobre el impacto cuantitativo de la intervencion.

## Capacidades
- Generacion de texto conversacional multirrol, segun el pipeline declarado ("conversational").
- Razonamiento y generacion de codigo heredados del Qwen3.5-4B base, aunque no se documentan en la ficha.
- Respuesta a solicitudes que el modelo original rechazaria, como consecuencia directa de la abliteration.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Agentica y razonamiento multi-paso: no documentado.
- Multilinguismo: no disponible.
- Modo "thinking": no documentado; la model card no menciona etiquetas think.

## Casos de uso
- Investigacion de mecanismos de rechazo: el modelo permite estudiar como se manifiesta la direccion de negativa en un modelo de 4B y como cambia su comportamiento tras la abliteration.
- Entornos restringidos sin red: al ser un GGUF Q4_K_M de ~4B, se puede ejecutar en local con llama.cpp u Ollama sin enviar datos a la nube, algo util para prototipos de generacion sobre portatiles.
- Generacion de texto creativo con tematicas que un modelo alineado filtraria, como ficcion oscura o dialogos de personajes moralmente ambiguos, sabiendo que la calidad puede degradarse.
- Chat conversacional en aplicaciones de bajo presupuesto de imagen/VRAM: un 4B Q4_K_M cabe en GPU consumer de 8 GB, por lo que sirve como asistente sencillo en sistemas embebidos o estaciones de trabajo modestas.
- Pruebas A/B de seguridad de aplicaciones: comparar respuestas de esta version con la del Qwen3.5-4B original ayuda a evaluar si los filtros de la aplicacion dependen del modelo o del prompting.
- Red-teaming interno: analisis de riesgo de desalineacion con un modelo abliterated sin exponer endpoints publicos, siempre que se cumplan las politicas de uso del proyecto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero Q4_K_M de un modelo de 4,2B parametros suele ocupar en torno a 2,5-3 GB en disco y requiere aproximadamente 3-4 GB de VRAM para caber con contexto moderado; el repositorio completo mide 39,7 GB porque aloja el espejo con varios cuantizados.
- GPU recomendadas: cabe con holgura en GPUs consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) y con margen en GPUs profesionales como A100, H100, L40S.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 8 GB de VRAM (e incluso en 6 GB si se reduce el contexto).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; no se documenta soporte de vLLM o TGI (estos prefieren safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-abliterated-GGUF (este espejo) | 4,2B | no disponible | Apache-2.0 | GGUF Q4_K_M | solo el fichero Q4_K_M en este repo; repositorio original en mradermacher |
| Qwen/Qwen3.5-4B (base) | ~4,2B | no disponible | Apache-2.0 | safetensors | Hugging Face oficial |
| mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF | 4,2B | no disponible | Apache-2.0 | GGUF (multiples cuantizaciones) | Hugging Face |

No se dispone de datos de rendimiento ni de comparativas numericas entre estos modelos en la informacion proporcionada; las diferencias son de licencia y formato, no de calidad medida.

## Limitaciones y advertencias
- La abliteration elimina el mecanismo de rechazo, lo que aumenta el riesgo de generar contenido danino, inapropiado o ilegal; no debe exponerse sin filtros adicionales.
- La modificacion de pesos puede degradar la calidad general, la coherencia y la fidelidad de las respuestas respecto al Qwen3.5-4B original; no hay evaluaciones publicadas en el repositorio.
- Riesgo de alucinacion inherente a los modelos de 4B parametros, sin datos de evaluacion disponibles.
- Longitud de contexto no documentada, por lo que no se recomienda disenar sistemas que dependan de ventanas largas sin verificar el tokenizer y la configuracion reales.
- Idiomas soportados no disponibles; no se puede asumir soporte multilingue mas alla del ingles y chino del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el uso de un modelo abliterado no exime de cumplir el acuerdo de uso de Qwen ni de las leyes aplicables.
- El repositorio es un espejo no oficial; la fuente de referencia es mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF.
- El fichero GGUF Q4_K_M incluido en este espejo debe verificarse frente al repositorio original antes de usarlo en produccion, ya que no se documenta un hash de comprobacion.

## Enlaces
- Repositorio espejo: https://huggingface.co/Jimmiejames/Huihui-Qwen3.5-4B-abliterated-GGUF
- Repositorio original (mradermacher): https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

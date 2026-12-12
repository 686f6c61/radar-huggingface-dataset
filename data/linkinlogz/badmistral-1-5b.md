# linkinlogz/BADMISTRAL-1.5B

## Resumen

BADMISTRAL-1.5B es un ajuste fino (finetune) del modelo BabyMistral de OEvortex, publicado por el usuario linkinlogz en Hugging Face. Se trata de un modelo de generacion de texto de 1.553.318.400 parametros (aproximadamente 1.5B) basado en la arquitectura Mistral, empaquetado en formato safetensors y compatible con la libreria transformers. Su proposito declarado es generar contenido sin los filtros de seguridad habituales, orientado a investigacion y exploracion de los limites de la generacion de lenguaje.

El modelo se presenta como una variante "sin filtros" que evita las restricciones morales o de seguridad tipicas de los modelos alineados. La model card lo describe como adecuado para escritura creativa, sistemas de dialogo y exploracion de temas controvertidos, aunque el propio autor advierte de que no es apto para todos los publicos y lo etiqueta con `not-for-all-audiences`. Su relevancia actual es limitada: se trata de un modelo de nicho, sin descargas ni interacciones registradas en el momento de la ficha, y con informacion tecnica escasa mas alla de la heredada de su modelo base.

La ficha tecnica disponible no detalla la longitud de contexto, los datos exactos de entrenamiento del finetune ni los resultados de evaluacion. La mayor parte de las especificaciones proceden del modelo base BabyMistral, segun indica explicitamente el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Mistral |
| Parametros totales | 1.553.318.400 (aproximadamente 1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Mistral, segun declara el autor. El modelo es un finetune del checkpoint OEvortex/BabyMistral, por lo que hereda su estructura y tokenizador. La model card atribuye al modelo base un entrenamiento sobre 1.5 billones (trillion) de tokens durante 70 dias en 4 GPU NVIDIA A100, aunque no se especifica la composicion del dataset, si hubo RLHF, DPO u otra fase de alineamiento, ni los detalles concretos del proceso de finetune realizado por linkinlogz.

No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, mezcla de expertos ni modos de razonamiento). La unica caracteristica diferencial declarada es la ausencia deliberada de filtros de contenido y de alineamiento de seguridad, lo que constituye una decision de diseno, no una innovacion arquitectonica.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Escritura creativa y generacion de dialogo conversacional (pipeline `text-generation`, tag `conversational`).
- Generacion de contenido sin filtros de seguridad ni rechazo por temas sensibles, segun el diseno declarado por el autor.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system/user/assistant.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como se comporta un LLM sin filtros ante peticiones sensibles, util para equipos de red teaming que necesitan un sujeto de prueba controlado y de bajo coste computacional.
- Generacion de ficcion y narrativa adulta: su tamano reducido y su ausencia de restricciones lo hacen manejable para prototipos de escritura creativa en local, siempre con revision humana del contenido.
- Experimentacion academica con modelos pequenos: 1.5B parametros permiten ejecutar experimentos de fine-tuning o evaluacion en una sola GPU consumer, ideal para laboratorios con recursos limitados.
- Pruebas de pipelines de inferencia: sirve como modelo de juguete para validar integraciones con transformers, TGI o endpoints compatibles antes de desplegar modelos mayores.
- Generacion de datos sinteticos para investigacion de filtros: util para crear corpus de ejemplos que alimenten clasificadores de contenido o sistemas de moderacion.
- Demostraciones educativas sobre riesgos de los LLM: permite ilustrar en entornos controlados como un modelo sin alineamiento puede producir contenido sesgado o danino, con fines formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3.1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1.6-2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0.8-1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en A100 y H100 sin problema, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp y Ollama previa conversion a GGUF (no publicada por el autor), vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| BADMISTRAL-1.5B | 1.5B | no disponible | Apache 2.0 | en | Finetune sin filtros de BabyMistral |
| OEvortex/BabyMistral (base) | 1.5B | no disponible | no disponible en esta ficha | en | Modelo base del que deriva |
| Mistral-7B (referencia de familia) | 7B | 8K (tipico) | Apache 2.0 | multilingue | Mayor capacidad, mas requisitos de VRAM |
| TinyLlama-1.1B | 1.1B | 2K (tipico) | Apache 2.0 | en | Alternativa pequena alineada y de proposito general |

La comparativa se limita a datos publicos de familia; no hay benchmarks del modelo que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: el modelo puede generar contenido danino, ofensivo o ilegal; el autor lo etiqueta como `not-for-all-audiences`.
- Riesgo elevado de alucinacion: sin datos de evaluacion ni de alineamiento, la fiabilidad factual no esta garantizada.
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento del modelo base, no documentados.
- Limitacion idiomatica: solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Contexto no documentado: se desconoce la ventana maxima, lo que complica su uso en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas de moderacion y responsabilidad legal; el autor restringe el proposito a investigacion.
- Sin descargas ni validacion comunitaria: no hay evidencia de calidad ni de reproducibilidad por parte de terceros.
- No apto para produccion en entornos sensibles (atencion al cliente, educacion, salud) sin moderacion externa obligatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linkinlogz/BADMISTRAL-1.5B
- Modelo base: https://huggingface.co/OEvortex/BabyMistral

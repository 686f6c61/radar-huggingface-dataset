# cbrigance/Qwen3.8-27B-heretic-NVFP4

## Resumen

Qwen3.8-27B-heretic-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits para pesos y activaciones, W4A4) del modelo cbrigance/Qwen3.8-27b-heretic, una variante "abliterated" y "heretic" de la familia Qwen3.5. El autor de la cuantizacion es cbrigance, que publica el artefacto en Hugging Face bajo licencia Apache 2.0 y acceso restringido. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (vision-lenguaje), y la arquitectura etiquetada es qwen3_5.

El modelo resuelve el problema de desplegar un VLM de gran tamano con un presupuesto de memoria reducido: la cuantizacion NVFP4 de 4 bits permite comprimir pesos y activaciones y, en teoria, ejecutar el modelo en GPUs con soporte para FP4 (arquitecturas Blackwell). El repositorio ocupa 18,8 GB y el safetensors declara 14.557.547.760 parametros reales, un dato que no coincide con el "27B" del nombre y que conviene tratar con cautela.

La relevancia es limitada y muy especifica: se trata de un artefacto derivado, sin descargas ni interacciones en el momento de la consulta, con acceso gated y sin documentacion tecnica publicada en la informacion disponible. Es util como referencia para quien ya trabaja con el modelo base y necesita una version cuantizada, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, vision-lenguaje) |
| Parametros totales | 14.557.547.760 (segun safetensors); el nombre indica 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4), 4 bits pesos y activaciones; tag "8-bit" en metadatos |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), cuantizacion ModelOpt |
| Acceso | restringido (gated) |
| Tamano del repositorio | 18,8 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta qwen3_5 y del pipeline image-text-to-text, que implica un codificador visual acoplado a un decoder de lenguaje. El sufijo "heretic" y la etiqueta "abliterated" indican que el modelo base ha sido modificado para eliminar el rechazo (refusal) ante peticiones consideradas sensibles, una practica habitual en la comunidad que altera el comportamiento alineado del modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del artefacto es la cuantizacion NVFP4 mediante ModelOpt: un formato de punto flotante de 4 bits con escala por bloque que busca preservar el rango dinamico mejor que una cuantizacion entera de 4 bits. Se aplica tanto a pesos como a activaciones (W4A4), lo que exige hardware con soporte nativo de FP4 para aprovechar el rendimiento; en GPUs sin ese soporte la inferencia puede degradarse o requerir emulacion. No hay informacion sobre calibracion, numero de muestras usadas ni metricas de degradacion respecto al modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que habilita descripcion de imagenes y respuesta a preguntas visuales.
- Comportamiento "abliterated": el modelo base ha sido modificado para reducir rechazos, lo que cambia el perfil de respuestas ante contenido sensible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles (en).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Procesamiento de documentos escaneados en ingles: el pipeline image-text-to-text permite extraer texto y responder preguntas sobre facturas o formularios, con la ventaja de que la cuantizacion de 4 bits reduce el espacio en disco a 18,8 GB.
- Descripcion automatica de imagenes en pipelines internos: util para catalogar activos visuales cuando el equipo ya dispone de GPUs con soporte FP4 y quiere minimizar el coste por inferencia.
- Prototipado de asistentes conversacionales en ingles: el tag "conversational" y el formato transformers permiten integrarlo rapidamente en aplicaciones de chat, siempre que se acepte la licencia y el acceso gated.
- Investigacion sobre cuantizacion NVFP4: sirve como caso de estudio para medir la degradacion de un VLM al pasar a W4A4 frente al modelo base en tareas de vision-lenguaje.
- Evaluacion de modelos abliterated en entornos controlados: util para estudiar como cambia el comportamiento de rechazo tras la modificacion, en un contexto de investigacion de seguridad.
- Despliegue en infraestructura con memoria limitada: al ocupar 18,8 GB en disco, puede cargarse en GPUs de 24 GB o superiores con soporte para el formato, reduciendo requisitos frente al modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del repositorio (18,8 GB en NVFP4) se puede estimar un consumo de memoria en el rango de 20-30 GB, incluyendo overhead de activaciones y contexto, aunque esta cifra no esta confirmada.
- GPU recomendadas: se requiere hardware con soporte nativo de FP4 para aprovechar la cuantizacion (familia Blackwell, p. ej. B200); en A100 o H100 el formato puede no ejecutarse de forma eficiente.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras tarjetas sin soporte FP4; el tag "8-bit" en los metadatos genera ambiguedad sobre el formato real.
- Opciones de despliegue: transformers (libreria declarada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para NVFP4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-NVFP4 (este) | 14,56B (safetensors) | no disponible | apache-2.0 | gated | Cuantizacion NVFP4 W4A4, multimodal |
| cbrigance/Qwen3.8-27b-heretic (base) | no disponible | no disponible | no disponible | no disponible | Modelo sin cuantizar del que deriva |
| Qwen3.5 original (familia) | no disponible | no disponible | no disponible | no disponible | Modelo de referencia de la familia |

No se dispone de datos suficientes para comparar rendimiento, contexto o benchmarks con alternativas de la misma categoria.

## Limitaciones y advertencias

- El numero de parametros del safetensors (14,56B) no coincide con el "27B" del nombre; conviene verificar el tamano real antes de planificar el despliegue.
- La cuantizacion NVFP4 W4A4 puede degradar la calidad respecto al modelo base, especialmente en tareas de vision y razonamiento; no se publican metricas de degradacion.
- El caracter "abliterated" y "heretic" implica que el modelo ha sido modificado para reducir rechazos, lo que aumenta el riesgo de generar contenido inapropiado o danino; no es apto para produccion sin filtros adicionales.
- La etiqueta "not-for-all-audiences" refuerza la advertencia anterior.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva y por la ausencia de benchmarks publicados.
- Licencia Apache 2.0 permite uso comercial, pero el acceso es gated y requiere aceptar condiciones en Hugging Face; ademas, la licencia del modelo base debe verificarse por separado.
- Sin descargas ni interacciones en el momento de la consulta: no hay evidencia de la comunidad sobre su funcionamiento real.
- El tag "8-bit" en los metadatos contradice la denominacion NVFP4; conviene inspeccionar los archivos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbrigance/Qwen3.8-27B-heretic-NVFP4
- Modelo base: https://huggingface.co/cbrigance/Qwen3.8-27b-heretic
- Paper referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717

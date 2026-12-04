# LehongWu/action_lang_align-plain-template-4B-AC2_v2048-bs1024-w5-1203_0155-a5

## Resumen

Action_lang_align-plain-template-4B-AC2_v2048-bs1024-w5-1203_0155-a5 es un checkpoint intermedio de investigación publicado por el usuario LehongWu. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B orientado a la alineación entre acciones y lenguaje (vision-language-action), es decir, el entrenamiento de un modelo multimodal para que traduzca instrucciones en lenguaje natural a secuencias de acciones motoras serializadas, y viceversa. No es un modelo final ni un producto listo para producción: es una instantánea del entrenamiento en la actualización de optimizador 1.600 de un total de 6.591.

El modelo parte de una arquitectura transformer multimodal de tipo vision-language (etiqueta qwen3_5 en la librería transformers) con 5.174.964.736 parámetros reales en safetensors, lo que lo sitúa en la gama de 4-5B. El repositorio ocupa 10,4 GB e incluye pesos, tokenizer, processor, metadatos de acción y el contrato de serialización exacto. El pipeline declarado es image-text-to-text.

Su relevancia es acotada y experimental: sirve para estudiar cómo se comporta un modelo de lenguaje multimodal durante el preentrenamiento de alineación acción-lenguaje, con un protocolo de prompts muy específico (plantilla plana y plantilla de chat diferenciadas) y una pérdida ponderada para los tokens de acción. No hay descargas ni likes, y la model card advierte explícitamente de que no es el modelo final entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language-action (etiqueta qwen3_5), basada en Qwen/Qwen3.5-4B |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 10,4 GB |
| Checkpoint | Actualizacion de optimizador 1.600 / 6.591 (epoca parcial) |
| Prevision base | Qwen/Qwen3.5-4B, revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a |
| Precision de entrenamiento | BF16 |
| Hardware de entrenamiento | 8 GPU H100 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer multimodal de tipo vision-language, y se ajusta con un objetivo de alineación acción-lenguaje. El entrenamiento se realizó desde una ejecución nueva (fresh run) sobre Qwen3.5-4B, con un batch global de 1.024 y muestreo natural sobre 6.748.664 filas de entrenamiento. La tasa de aprendizaje principal fue de 2e-5 con decaimiento coseno, y las primeras 330 actualizaciones entrenaron únicamente los embeddings de acción con una tasa de 5e-4. La pérdida de los tokens de acción tuvo un peso de 5.

Las fuentes de datos citadas son L2A, WM, WM_VQA, AUX_VQA, LAP, datos auxiliares de instrucción y datos de pensamiento destilado; se excluyen IDM y Agibot Beta. El código de entrenamiento está en el fork LehongWu/LLaMA-Factory, rama dev/plain_template_idm. Una innovación destacable es el contrato de serialización explícito: el repositorio incluye serialization/protocol.json, un renderizador exportado y ficheros de contexto que definen la construcción de prompts específica por fuente. Las fuentes planas deben usar serialization/plain_template.jinja con el prefijo de tarea exacto, mientras que las fuentes de chat usan chat_template.jinja con enable_thinking ajustado a la política de la fuente. Los prompts históricos de evaluación qwen3_5_nothink no coinciden con esta receta.

## Capacidades

- Generación de acciones serializadas a partir de instrucciones en lenguaje natural (el autor indica que la generación de acciones planas termina en la etiqueta de cierre right_eef).
- Comprensión de imagen y texto combinados (pipeline image-text-to-text), incluyendo tareas de tipo WM_VQA y AUX_VQA presentes en los datos de entrenamiento.
- Alineación bidireccional acción-lenguaje: el modelo se entrena tanto para producir acciones como para interpretar descripciones de acciones.
- Datos de instrucción auxiliar y de pensamiento destilado, lo que sugiere cierta capacidad conversacional e instruccional heredada del base.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio ni modos de razonamiento explícitos más allá de la política de pensamiento por fuente.

## Casos de uso

- Investigación en alineación acción-lenguaje: usar el checkpoint como punto de partida para estudiar la dinámica de entrenamiento en la actualización 1.600 frente a checkpoints posteriores, comparando la pérdida de tokens de acción y la calidad de las secuencias generadas.
- Inicialización de pesos para experimentos propios: el export permite inicializar pesos para un ajuste posterior, aunque no sirve como reanudación exacta del entrenamiento porque omite estado de optimizador, scheduler y RNG.
- Evaluación de protocolos de serialización: sirve para validar que la plantilla plana (plain_template.jinja) y la plantilla de chat producen prompts correctos antes de escalar a entrenamientos más largos.
- Reproducción de pipelines de datos multimodales: útil para comprobar la integración de las fuentes L2A, WM, WM_VQA, AUX_VQA y LAP en un pipeline de LLaMA-Factory.
- Estudio de robustez de parada de generación: dado que la completación de texto plano no tiene EOS entrenado, permite analizar el comportamiento del modelo con presupuestos de generación acotados y tratar textos agotados como incompletos.
- Docencia y divulgación: ejemplo realista de checkpoint intermedio con contrato de serialización documentado para explicar cómo se estructura un entrenamiento VLA.
- No se recomienda su uso en producción, atención al cliente ni generación de código, porque no hay evidencia de rendimiento ni de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~5,17B parámetros en BF16 requiere del orden de 10-11 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 5-6 GB y en 4 bits a unos 3 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: el entrenamiento se hizo con 8 H100 en BF16; para inferencia se puede usar una única GPU con suficiente memoria (A100 40/80 GB, H100, L40S) o GPUs consumer de gama alta.
- Cabe en GPU consumer: probablemente sí en tarjetas con 16-24 GB (RTX 4090, RTX 4080, RTX 3090) si se usa BF16 o cuantización, pero no hay confirmación del autor.
- Opciones de despliegue: transformers (librería declarada), con soporte de endpoints; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LehongWu) | 5.174.964.736 | no disponible | VLA / image-text-to-text | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B (nominal) | no disponible | Vision-language | no disponible | Hugging Face |
| Alternativas VLA de código abierto (p. ej. OpenVLA, RT-2) | no disponible | no disponible | Vision-language-action | variable | no disponible |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (1.600 de 6.591 actualizaciones), no el modelo final; su calidad está por debajo del modelo entrenado completo.
- No es una instantánea exacta de reanudación: omite estado de optimizador, scheduler y RNG.
- La completación de texto plano no tiene EOS entrenado; hay que fijar un presupuesto de generación y tratar el texto agotado como incompleto.
- Requiere usar la plantilla y el prefijo de tarea exactos; los prompts de evaluación históricos qwen3_5_nothink no son compatibles.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo de investigación sin evaluación publicada, no hay evidencia de robustez.
- Sin descargas ni likes: no hay validación comunitaria del comportamiento del modelo.
- Excluye las fuentes IDM y Agibot Beta, lo que limita su cobertura frente a otros entrenamientos VLA.
- No apto para producción sin evaluación propia y sin aclaración de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/LehongWu/action_lang_align-plain-template-4B-AC2_v2048-bs1024-w5-1203_0155-a5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código de entrenamiento: https://github.com/LehongWu/LLaMA-Factory (rama dev/plain_template_idm)
- Registro W&B: https://forge.coreweave.com/wandb/dmc_hand/llamafactory/runs/ubtyfee8

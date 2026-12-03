# John7654321/LFM2.5-230M-QAD-MC-Accuracy03-GGUF

## Resumen

LFM2.5-230M-QAD-MC-Accuracy03-GGUF es un ajuste fino derivado del checkpoint QAD de Liquid AI LFM2.5-230M, un modelo de lenguaje de 229.693.184 parametros publicados por el usuario John7654321 en formato GGUF cuantizado. El autor ha fusionado un adaptador LoRA sobre las proyecciones del cuerpo del modelo y ha aplicado una ganancia fija de salida de cuatro en la normalizacion final, con el objetivo de afinar la precision en tareas de eleccion multiple e instrucciones. El resultado se distribuye como un unico fichero GGUF con pesos Q4_0 en el cuerpo y embedding y cabeza de salida atados en Q6_K.

El modelo se apoya en la arquitectura original de LFM2.5-230M de Liquid AI, un transformer compacto pensado para inferencia en dispositivos con recursos limitados. Al tratarse de un derivado de 230 millones de parametros, su interes practico esta en entornos de bajos requisitos de VRAM, prototipado rapido y tareas acotadas de clasificacion o respuesta guiada, no en razonamiento complejo ni en generacion long-form de alta calidad.

La relevancia de esta ficha radica en documentar con rigor que se trata de un ajuste comunitario, no oficial de Liquid AI, con licencia LFM Open License v1.0 heredada y con escasa informacion publica sobre su entrenamiento, datos y evaluacion. Cualquier uso en produccion debe partir de esa base: es un artefacto experimental de bajo tamano y no un modelo validado por el fabricante original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LFM2.5-230M de Liquid AI) |
| Parametros totales | 229.693.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 en pesos del cuerpo; Q6_K en embedding y cabeza de salida atados |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (fichero unico LFM2.5-230M-QAD-Accuracy03-Q4_0.gguf) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint QAD de Liquid AI LFM2.5-230M y aplica un ajuste fino mediante un adaptador LoRA fusionado en las proyecciones del cuerpo. Segun la model card, el entrenamiento se realizo sobre ejemplos de eleccion multiple e instrucciones, con seleccion del checkpoint final sobre una particion de validacion separada. La normalizacion final incorpora una ganancia de salida fija de cuatro, lo que afila las probabilidades de token y favorece respuestas mas decididas, un ajuste coherente con tareas de clasificacion o seleccion entre opciones.

La publicacion se distribuye exclusivamente en GGUF, con pesos Q4_0 en el cuerpo y un embedding y cabeza de salida atados en Q6_K, manteniendo el tokenizador y la plantilla de chat originales del modelo base. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles sobre innovaciones arquitectonicas adicionales mas alla de las propias de LFM2.5-230M. El SHA-256 del fichero GGUF es a0bb662ff9633a49cd710c22f911aab43a48a119129c785da21267efd002be95.

## Capacidades

- Generacion de texto conversacional en formato chat, heredando la plantilla del modelo base.
- Respuesta a preguntas de eleccion multiple, ambito declarado del ajuste fino.
- Seguimiento de instrucciones acotadas, segun el entrenamiento descrito por el autor.
- Clasificacion y seleccion entre opciones, favorecida por la ganancia de salida aplicada.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion de respuestas en encuestas o formularios: el ajuste sobre ejemplos de eleccion multiple y la ganancia de salida permiten usar el modelo para etiquetar opciones con bajo coste computacional en un servidor modesto.
- Filtrado rapido de candidatos en pipelines de datos: al ser un modelo de 230M en Q4_0, puede ejecutarse en CPU o GPU integrada para preclasificar textos antes de pasarlos a un modelo mayor.
- Prototipado de asistentes conversacionales: la plantilla de chat original y el formato GGUF permiten desplegarlo con llama.cpp u Ollama para validar flujos de conversacion sin infraestructura dedicada.
- Evaluacion de tecnicas de cuantizacion y ajuste LoRA: sirve como banco de pruebas para estudiar el efecto de fusionar adaptadores y aplicar ganancias de salida sobre un modelo base pequeno.
- Generacion de respuestas guiadas en entornos educativos: con instrucciones acotadas y contexto corto, puede utilizarse para ejercicios de opcion multiple con retroalimentacion inmediata.
- Experimentacion en investigación sobre alineacion de modelos pequenos: su tamano reducido facilita reproducir el pipeline de ajuste y comparar variantes en una sola GPU de consumo.
- Despliegue en dispositivos de borde: el fichero GGUF de aproximadamente 0,1 GB permite inferencia local en portatiles y equipos sin GPU dedicada para tareas de clasificacion simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3-0,5 GB con la cuantizacion Q4_0/Q6_K incluida, dependiendo del backend y de la ventana de contexto utilizada.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son mas que suficientes. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en graficas integradas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no estan confirmados para este fichero concreto en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en CPU y muy baja en GPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-230M-QAD-MC-Accuracy03-GGUF (este) | 229,7M | no disponible | LFM Open License v1.0 | GGUF | Hugging Face, ajuste comunitario |
| LiquidAI/LFM2.5-230M-GGUF (base) | 229,7M | no disponible | LFM Open License v1.0 | GGUF | Hugging Face, oficial |
| Otros modelos de ~200-300M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base oficial del que deriva, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un ajuste comunitario no oficial de Liquid AI; el fabricante original no lo ha validado ni respalda.
- No hay informacion publica sobre sesgos, datos de entrenamiento ni evaluacion de calidad; el riesgo de alucinacion es alto en un modelo de este tamano.
- La ganancia de salida fija de cuatro puede aumentar la confianza aparente de las respuestas sin que ello implique mayor correccion.
- La longitud de contexto no esta documentada; no debe asumirse una ventana amplia.
- Los idiomas soportados no estan especificados; el uso en castellano no esta garantizado.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; debe revisarse el fichero LICENSE incluido antes de cualquier despliegue productivo.
- El modelo esta pensado para eleccion multiple e instrucciones acotadas; no es adecuado para razonamiento complejo, generacion long-form ni tareas de agente.
- Solo se distribuye en GGUF Q4_0/Q6_K; no hay versiones en safetensors ni otras cuantizaciones publicadas por el autor.
- El repositorio tiene un tamano de 0,1 GB y 370 descargas en el momento de la consulta, lo que refleja una adopcion muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-MC-Accuracy03-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Checkpoint QAD original: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/tree/main/qad
- Licencia LFM Open License v1.0: incluida en el fichero LICENSE del repositorio

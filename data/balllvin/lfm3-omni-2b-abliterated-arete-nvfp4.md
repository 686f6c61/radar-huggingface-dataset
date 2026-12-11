# balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4

## Resumen

LFM3-Omni-2B-Abliterated-Arete-NVFP4 es una variante afinada y cuantizada del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario balllvin en Hugging Face. El modelo parte de la arquitectura LFM3 Omni de Liquid AI, un modelo any-to-any (texto, imagen y otras modalidades de entrada) de aproximadamente 2.166 millones de parametros, y le aplica dos transformaciones: un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y un ajuste fino con el dataset NousResearch/arete-data-pairs. El resultado se distribuye cuantizado en NVFP4, un formato de 4 bits de NVIDIA basado en ModelOpt.

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo de la practica creciente de publicar derivados abliterated de modelos open weight, orientados a reducir las negativas del modelo ante peticiones que el alineamiento original bloquea. Por otro, muestra la adopcion de NVFP4 como formato de cuantizacion de 4 bits para despliegue eficiente en hardware NVIDIA reciente, con un repositorio de solo 2,9 GB para un modelo multimodal de 2B.

Conviene subrayar que se trata de un modelo derivado de terceros, no oficial de Liquid AI, con licencia heredada lfm1.0 y acceso restringido (gated) en Hugging Face. No se dispone de model card publica con detalles de entrenamiento, benchmarks ni evaluacion de seguridad en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal LFM3 Omni (any-to-any, family lfm3_omni) |
| Parametros totales | 2.166.928.384 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt); el autor etiqueta tambien 8-bit |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (heredada del modelo base LiquidAI/LFM3-Omni-2B) |
| Formato de pesos | safetensors (con custom_code, requiere transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 Omni de Liquid AI, disenada para entrada y salida multimodal (pipeline any-to-any, tarea image-text-to-text). No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion exacta del encoder multimodal en la informacion proporcionada. El repositorio incluye codigo personalizado (custom_code), lo que implica que la carga requiere confiar en la implementacion remota del autor o del modelo base.

Sobre el entrenamiento, la informacion disponible indica dos intervenciones: un proceso de abliteration, que consiste en identificar y restar direcciones de activacion asociadas a comportamientos de rechazo, y un ajuste fino posterior con el dataset NousResearch/arete-data-pairs. Tambien figura como modelo base balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4, lo que sugiere una cadena de derivaciones sobre la familia LFM3. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en la etapa original. La cuantizacion a NVFP4 se realizo presumiblemente con NVIDIA ModelOpt, segun las etiquetas del repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento de imagen y texto combinados (image-text-to-text), con pipeline any-to-any.
- Capacidades multimodales heredadas del modelo base LFM3 Omni; el alcance exacto (audio, video) no esta detallado en la informacion disponible.
- Comportamiento abliterated: se espera una reduccion de las negativas ante peticiones que el modelo base rechazaria, aunque no hay evaluacion publicada que lo cuantifique.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration: el modelo sirve como objeto de estudio para medir como cambia la tasa de rechazo y la calidad de respuesta tras eliminar direcciones de activacion, comparandolo con el LFM3-Omni-2B original en un conjunto fijo de prompts.
- Prototipado multimodal en local: con 2,9 GB de pesos en NVFP4, permite experimentar con entrada imagen-texto en una unica GPU consumer moderna, util para demos y pruebas de concepto sin infraestructura cloud.
- Evaluacion de cuantizacion NVFP4: permite comparar la degradacion de calidad frente al modelo en precision completa en tareas de descripcion de imagenes y respuesta visual a preguntas, midiendo la perdida introducida por los 4 bits.
- Generacion de descripciones y etiquetado de imagenes: el pipeline image-text-to-text puede emplearse para anotar lotes de imagenes en ingles dentro de pipelines de datos, siempre que la licencia y el acceso lo permitan.
- Asistente conversacional sin filtros para entornos controlados: en escenarios de investigacion donde se necesita estudiar respuestas del modelo sin rechazos, el ajuste abliterated reduce la friccion, con las advertencias de seguridad correspondientes.
- Base para nuevos ajustes finos: al ser un checkpoint cuantizado y ligero, puede servir como punto de partida para experimentos de adaptacion con LoRA en tareas especificas en ingles, aunque la cuantizacion NVFP4 complica el entrenamiento directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,9 GB en NVFP4; se necesita ademas memoria para el encoder multimodal, el KV cache y overhead del runtime, por lo que conviene prever un margen adicional sobre esos 2,9 GB.
- GPU recomendadas: hardware NVIDIA con soporte de FP4, es decir, generaciones Blackwell (B200, RTX 50xx) para aprovechar el formato de forma nativa; en GPU Ampere o Ada (A100, H100, RTX 4090) la cuantizacion puede requerir de-cuantizacion o kernels alternativos y perder parte de la ventaja.
- Cabe en GPU consumer: si, en principio, en tarjetas con al menos 8 GB de VRAM, aunque el rendimiento optimo depende del soporte NVFP4 del hardware.
- Opciones de despliegue: transformers con custom_code (via requerida por el repositorio); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Abliterated-Arete-NVFP4 | 2,17B | no disponible | any-to-any | lfm1.0 | Gated en HF |
| LiquidAI/LFM3-Omni-2B (base) | ~2B | no disponible | any-to-any | lfm1.0 | HF (oficial) |
| balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4 | ~1,7B | no disponible | no disponible | no disponible | HF (derivado) |

La comparacion con alternativas de otros fabricantes (por ejemplo, modelos multimodales pequenos de Qwen, Gemma o SmolVLM) no esta disponible en la informacion proporcionada, ya que no se aportan datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo derivado no oficial: no ha sido validado por Liquid AI y puede presentar comportamientos distintos al LFM3-Omni-2B original.
- Abliteration sin evaluacion publica: no hay datos que midan la perdida de capacidades, el aumento de respuestas nocivas ni la tasa de rechazo resultante; el proceso puede degradar la coherencia y la utilidad en tareas sensibles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, agravado por el ajuste fino y la cuantizacion a 4 bits, sin benchmarks que lo cuantifiquen.
- Solo ingles: la etiqueta de idioma declara unicamente en, por lo que el rendimiento en castellano no esta garantizado.
- Licencia lfm1.0: es una licencia propia de Liquid AI con posibles restricciones de uso comercial; debe revisarse antes de cualquier despliegue en produccion. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Cuantizacion NVFP4: puede introducir degradacion de calidad frente al modelo en precision completa, especialmente en tareas multimodales finas; no hay evaluacion comparativa publicada.
- Custom code: la carga del modelo requiere ejecutar codigo remoto del repositorio, lo que implica un riesgo de seguridad y de cadena de suministro.
- Uso responsable: al tratarse de un modelo abliterated, no es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Modelo base derivado: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Dataset de ajuste fino: https://huggingface.co/datasets/NousResearch/arete-data-pairs

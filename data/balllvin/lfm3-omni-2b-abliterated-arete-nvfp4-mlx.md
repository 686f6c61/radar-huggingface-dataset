# balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX

## Resumen

LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX es una cuantizacion de 4 bits en formato NVFP4 para MLX del modelo LiquidAI/LFM3-Omni-2B, publicada por el usuario balllvin. Se trata de un derivado "abliterated" (es decir, con las direcciones de rechazo atenuadas mediante edicion de pesos) afinado con el dataset NousResearch/arete-data-pairs, y posteriormente convertido a un formato de 4 bits optimizado para ejecucion en Apple Silicon a traves del framework MLX. El modelo resultante conserva la naturaleza "any-to-any" del original, lo que implica capacidad de procesar y generar multiples modalidades (texto, audio e imagen, segun la familia LFM3-Omni de Liquid AI).

El modelo base pertenece a la familia LFM3 (Liquid Foundation Models 3) de Liquid AI, con aproximadamente 2.166 millones de parametros totales segun los safetensors del repositorio. La variante aqui descrita es una fusion (merge) entre el modelo Omni-2B y una version abliterated del LFM3-1.7B, lo que sugiere una combinacion de capacidades multimodales con los pesos modificados del afinado Arete.

La relevancia de esta ficha radica en que ejemplifica un flujo de trabajo muy concreto: tomar un modelo multimodal fundacional, modificarlo para eliminar restricciones de alineacion, afinarlo con datos especificos y cuantizarlo a 4 bits para despliegue local en hardware Apple. Es un artefacto de la comunidad, no un lanzamiento oficial, con acceso restringido y licencia heredada lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-Omni (transformer multimodal any-to-any, segun tags del repositorio) |
| Parametros totales | 2.166.928.384 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), formato MLX |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (heredada del modelo base LiquidAI) |
| Formato de pesos | safetensors (MLX), custom_code |
| Tamano del repositorio | 2.9 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia LFM3-Omni de Liquid AI, descrita en los tags como "any-to-any" y "omni", lo que indica un modelo capaz de recibir y emitir multiples modalidades. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion concreto ni composicion exacta del dataset de preentrenamiento del modelo base. El repositorio no incluye una model card con estos datos mas alla de los metadatos.

El proceso de creacion de esta variante consta de tres etapas inferibles de los metadatos: primero, una ablacion (abliteration) aplicada sobre el LFM3-1.7B para atenuar las direcciones de rechazo en el espacio de activaciones; segundo, un afinado con el dataset NousResearch/arete-data-pairs; y tercero, una fusion (merge) con el LFM3-Omni-2B y una cuantizacion a NVFP4 para MLX. No se especifican hiperparametros, numero de tokens de entrenamiento ni si se empleo RLHF o DPO en el afinado Arete. La etiqueta "custom_code" indica que la carga requiere codigo especifico del repositorio, probablemente para gestionar las capas multimodales o el formato NVFP4.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento multimodal any-to-any: entrada y salida de texto, audio e imagen segun la familia LFM3-Omni (no se detalla la cobertura exacta por modalidad en la informacion disponible).
- Razonamiento y generacion de codigo: capacidades esperables de un modelo de 2B de la familia LFM3, sin datos de benchmark que las confirmen.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones que el modelo base, por eliminacion de direcciones de rechazo.
- Afinado con datos Arete: orientado presumiblemente a estilo de respuesta y pares de preferencia, sin documentacion publica en el repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma.

## Casos de uso

- Despliegue local en Apple Silicon: al estar cuantizado en NVFP4 para MLX, el modelo esta pensado para ejecutarse en Macs con chip M-series mediante la libreria mlx, permitiendo inferencia multimodal sin GPU dedicada.
- Prototipado de asistentes multimodales: un desarrollador puede montar un asistente que reciba audio o imagen y responda en texto sobre hardware de consumo, aprovechando el pipeline any-to-any.
- Investigacion sobre alineacion y abliteration: el modelo sirve como objeto de estudio para comparar el comportamiento de un modelo abliterated frente al original en tareas de rechazo, utilidad y sesgo.
- Experimentacion con cuantizacion NVFP4: permite evaluar la perdida de calidad de un modelo multimodal de 2B al pasar a 4 bits en el ecosistema MLX, comparando con el modelo base en tareas controladas.
- Generacion de codigo en local para entornos con requisitos de privacidad: al ejecutarse en el propio dispositivo, evita enviar prompts a servicios externos, adecuado para equipos que no pueden usar APIs en la nube.
- Fine-tuning posterior y merges: al ser un artefacto de la comunidad con pesos safetensors, sirve de punto de partida para nuevos merges o afinados sobre la base LFM3-Omni.
- Demos y pruebas de concepto de modelos omni en portatiles: util para charlas, talleres o evaluaciones rapidas donde no hay acceso a GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio pesa 2.9 GB en NVFP4, por lo que la inferencia requiere del orden de 3-4 GB de memoria unificada, mas el overhead del runtime MLX y de los modulos multimodales.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta disenado para Apple Silicon (chips M1, M2, M3, M4 y posteriores).
- Cabe en consumer hardware: si, en Macs con al menos 8 GB de memoria unificada; se recomienda 16 GB o mas para margen con contexto largo y modalidades adicionales.
- Opciones de despliegue: libreria mlx (mlx-lm y el codigo custom del repositorio); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al ser formato MLX/NVFP4.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX (este) | 2,17B | no disponible | any-to-any | lfm1.0 | gated, solo MLX |
| LiquidAI/LFM3-Omni-2B (base) | ~2B | no disponible | any-to-any | lfm1.0 | publico en HF |
| balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4 | ~1,7B | no disponible | texto (presumible) | no disponible | publico en HF |

La comparativa se limita a los modelos referenciados en los metadatos del repositorio, ya que no se dispone de datos de rendimiento para contrastar con alternativas de otros laboratorios.

## Limitaciones y advertencias

- Modelo de la comunidad, no oficial: no ha pasado por la validacion de Liquid AI y puede presentar degradaciones respecto al base.
- La abliteration elimina direcciones de rechazo, lo que reduce las salvaguardas de seguridad y aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no recomendado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a un modelo de ~2B, agravado por la cuantizacion a 4 bits.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Licencia lfm1.0 heredada: conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo en produccion.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatica en pipelines.
- Formato exclusivo MLX/NVFP4: no portable a GPUs NVIDIA o AMD sin reconversion.
- No hay model card detallada ni benchmarks publicados; la informacion sobre entrenamiento y capacidades es escasa.
- El tag "custom_code" implica que la carga estandar de transformers puede fallar sin el codigo especifico del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Modelo antecesor abliterated: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Dataset de afinado: https://huggingface.co/datasets/NousResearch/arete-data-pairs

# balllvin/Dory1.0-4B-abliterated-NVFP4

## Resumen

Dory1.0-4B-abliterated-NVFP4 es una variante del modelo Dory1.0-4B de NVIDIA Nemotron Labs, publicada por el usuario balllvin en Hugging Face. Se trata de un modelo de lenguaje de aproximadamente 3.975 millones de parametros (unos 4B) orientado a generacion de texto y conversacion, distribuido en formato NVFP4 (FP4 de NVIDIA, 4 bits) y etiquetado como "abliterated", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo ante determinadas peticiones.

El modelo base es nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4, una version ya cuantizada a NVFP4 del Dory1.0-4B de NVIDIA. Esta ficha corresponde a un fine-tune comunitario sobre esa base, con el objetivo declarado de eliminar comportamientos de rechazo. El repositorio ocupa 3,2 GB y usa la libreria transformers con pesos en safetensors, ademas de estar marcado como compatible con endpoints.

La relevancia de esta publicacion es limitada pero concreta: ofrece un modelo de 4B en 4 bits pensado para despliegue eficiente en hardware NVIDIA con soporte de FP4, y con la modificacion "abliterated" que interesa a quienes investigan el comportamiento de rechazo en modelos alineados. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La informacion publica disponible es escasa: no hay model card detallada, benchmarks ni datos de entrenamiento mas alla de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de NVIDIA Nemotron Labs; detalles no publicados en la informacion disponible) |
| Parametros totales | 3.975.229.440 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato FP4 de NVIDIA); el repositorio incluye tambien etiqueta de 8 bits y modelopt |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (etiquetada como license:other en los tags) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Dory1.0-4B de NVIDIA Nemotron Labs en la informacion proporcionada. Por el pipeline declarado (text-generation) y la libreria (transformers) se trata de un modelo autoregresivo de generacion de texto, pero no se especifican el tipo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO.

La innovacion tecnica documentada en los metadatos es la cuantizacion NVFP4: un formato de coma flotante de 4 bits de NVIDIA, gestionado mediante modelopt, que permite reducir el peso del modelo a 3,2 GB en repositorio. Sobre esa base, el autor ha aplicado una modificacion "abliterated", consistente en la ablacion de direcciones en el espacio de activaciones asociadas a respuestas de rechazo. No se detalla la metodologia exacta de esa ablacion, el dataset usado ni el proceso de validacion.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado (text-generation).
- Conversacion multi-turno: el tag "conversational" sugiere uso en dialogos, aunque no se especifica el formato de plantilla de chat.
- Comportamiento "abliterated": se espera una reduccion de las negativas del modelo ante peticiones que el modelo base rechazaria, si bien no hay evaluacion publicada que lo cuantifique.
- Inferencia eficiente en hardware compatible con NVFP4 (4 bits), lo que reduce requisitos de memoria frente a la version en precision completa.
- Soporte de tool calling, function calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del repositorio.

## Casos de uso

- Experimentacion con cuantizacion FP4: el modelo permite probar pipelines de inferencia en 4 bits con modelopt y transformers en GPUs NVIDIA que soporten NVFP4, evaluando calidad frente a la version en mayor precision.
- Investigacion sobre alineacion y rechazo: al ser una variante abliterated, sirve para estudiar como cambia la tasa de rechazo y la calidad de respuesta respecto al modelo base, en entornos de investigacion controlados.
- Prototipado de asistentes conversacionales en ingles: con unos 4B de parametros y pesos en 4 bits, es viable para demos de chatbot en una sola GPU, aunque sin garantias de contexto largo al no estar documentado.
- Despliegue en entornos con memoria limitada: el tamano de 3,2 GB del repositorio facilita cargar el modelo en GPUs de consumo con suficiente VRAM para FP4 o mediante offloading.
- Generacion de texto por lotes: tareas de redaccion, resumen o parafraseo en ingles donde no se requiera contexto muy largo ni capacidades multimodales.
- Evaluacion comparativa de fine-tunes comunitarios: util para medir el impacto de la ablacion sobre benchmarks de utilidad y seguridad frente al Dory1.0-4B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 3,2 GB en NVFP4; conviene prever al menos 4-6 GB de VRAM para pesos y overhead de activaciones, aunque la cifra exacta depende del contexto y del runtime.
- GPU recomendadas: GPUs NVIDIA con soporte de FP4 (generacion Blackwell y posteriores) para aprovechar NVFP4 de forma nativa; en arquitecturas anteriores el formato podria requerir conversion o no ser compatible.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM, siempre que el runtime soporte el formato NVFP4 o se convierta a otro formato.
- Opciones de despliegue: transformers (libreria declarada) y modelopt para el formato; compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| balllvin/Dory1.0-4B-abliterated-NVFP4 | ~4B | no disponible | NVFP4 (4 bits) | openmdw-1.1 | Restringido (gated) |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4 (base) | ~4B | no disponible | NVFP4 (4 bits) | openmdw-1.1 | Segun repositorio de NVIDIA |
| Otros modelos ~4B abliterated de la comunidad | ~4B | variable | GGUF/FP16 habitual | variable | Publico en general |

La comparacion con alternativas concretas no puede completarse con datos verificables en la informacion disponible; los modelos comparables de la misma categoria (4B, cuantizados, fine-tunes comunitarios) no se detallan aqui.

## Limitaciones y advertencias

- La modificacion "abliterated" reduce los rechazos del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado, danoso o no alineado con politicas de seguridad; no es recomendable para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de ~4B; no hay evaluaciones publicadas de fidelidad factual.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada: no se debe asumir una ventana larga en produccion.
- Licencia openmdw-1.1 (marcada como "other" en los tags): es necesario revisar los terminos completos antes de uso comercial, y el acceso esta restringido, requiriendo aceptar condiciones en Hugging Face.
- Ausencia de model card detallada: no se documentan dataset de ablacion, metodologia ni evaluaciones, lo que dificulta la reproducibilidad.
- Compatibilidad de NVFP4 limitada a hardware y runtimes que lo soporten; el despliegue en GPUs antiguas puede requerir conversion de formato.
- El repositorio tiene muy pocas descargas y ningun "like", por lo que no hay validacion de la comunidad sobre su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales.

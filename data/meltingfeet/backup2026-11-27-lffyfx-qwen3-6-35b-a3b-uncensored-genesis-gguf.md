# meltingfeet/Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF es una distribucion en formato GGUF publicada por el usuario meltingfeet a partir del modelo base unsloth/Qwen4-35B-A3B-GGUF. Se trata de una variante afinada y "uncensored" (sin las capas de rechazo habituales) de un modelo Qwen de arquitectura MoE (mezcla de expertos) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, segun se deduce del sufijo "35B-A3B". El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

El modelo se distribuye exclusivamente en formato GGUF, con cuantizaciones generadas mediante imatrix (importante para preservar calidad en cuantizaciones bajas), y esta pensado para ejecucion local en llama.cpp y entornos compatibles con endpoints. El repositorio ocupa 175,9 GB, lo que refleja la presencia de multiples niveles de cuantizacion del mismo modelo base. La licencia declarada es Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de esta ficha es limitada pero concreta: se trata de una publicacion con muy poca traccion (3 descargas, 0 likes) y nomenclatura poco convencional ("Backup2026-11-27", "Genesis"), lo que sugiere un artefacto de respaldo o una publicacion experimental mas que un modelo de referencia. No obstante, para quien busque una variante sin censura de un MoE Qwen multimodal en GGUF, es un punto de partida a evaluar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer, multimodal (image-text-to-text) |
| Parametros totales | 34.660.610.688 (~34,7 B) |
| Parametros activos | ~3 B (deducido del sufijo "A3B"; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un Qwen de cuarta generacion (etiquetado como "Qwen4" en los metadatos y como "Qwen3.6" en el nombre del repositorio, una discrepancia de nomenclatura no resuelta en la informacion disponible) con arquitectura MoE. La etiqueta "qwen4_moe" y el sufijo "35B-A3B" apuntan a un diseno de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El pipeline image-text-to-text y las etiquetas "vision" y "multimodal" confirman que incorpora un codificador visual para procesar imagenes junto con texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. La variante publicada por meltingfeet se presenta como "uncensored", lo que implica que se han eliminado o reducido los comportamientos de rechazo, presumiblemente mediante un proceso de fine-tuning o ablacion, aunque el metodo concreto no esta documentado en la informacion proporcionada. La cuantizacion se ha realizado con imatrix, una tecnica que calibra los pesos cuantizados con datos de activacion para minimizar la perdida de calidad, especialmente en niveles de 4 bits o inferiores. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Razonamiento y respuesta a instrucciones en ingles, chino y otros idiomas (multilingual).
- Procesamiento de imagenes junto con texto (image-text-to-text), con capacidad de describir, responder preguntas sobre imagenes o extraer informacion visual.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion, pero plausibles en un Qwen de esta generacion; se indican como no verificadas.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo "uncensored": ausencia o reduccion de rechazos ante peticiones que el modelo base rechazaria.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estandar.

## Casos de uso

- Procesamiento local de documentos con imagenes: el modelo puede recibir una pagina escaneada o una captura y generar texto descriptivo o extraer contenido, ejecutandose en GGUF sobre llama.cpp en hardware de gama alta de consumo. Es adecuado por su naturaleza multimodal y su formato cuantizado.
- Asistente conversacional sin filtros para investigacion: en entornos de estudio sobre comportamiento de modelos, la variante uncensored permite observar respuestas sin capas de rechazo, util para analisis de sesgos y alineacion.
- Generacion de descripciones de imagenes en pipelines de accesibilidad: integrado via API compatible con endpoints, puede generar texto alternativo para imagenes en catalogos o repositorios.
- Prototipado de agentes multimodales: aunque el soporte de tool calling no esta confirmado, su condicion de MoE con ~3 B activos permite iterar rapidamente en local antes de escalar a un modelo mayor.
- Traduccion y generacion multilingue (en/zh/multilingual): util para contenidos que requieran alternar entre ingles, chino y otros idiomas en un mismo flujo.
- Experimentacion con cuantizaciones imatrix: el repositorio incluye multiples niveles GGUF, lo que permite comparar calidad frente a tamano en un mismo modelo, un caso de uso metodologico para quien evalua tecnicas de cuantizacion.
- Despliegue en entornos con restricciones de privacidad: al ser ejecutable en local, los datos no salen del equipo, adecuado para prototipos con informacion sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel de cuantizacion. Para ~34,7 B parametros totales, una cuantizacion Q4_K_M requeriria del orden de 20-22 GB de VRAM o RAM unificada; Q8 rondaria los 35-37 GB; FP16 superaria los 65 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados.
- GPU recomendadas: para cuantizaciones altas, A100 80 GB o H100; para Q4, una RTX 4090 (24 GB) podria ser suficiente en el limite, y una RTX 3090 (24 GB) tambien.
- Cabe en GPU de consumo: probablemente si, en cuantizaciones Q4 o inferiores sobre GPU con 24 GB, o mediante offloading parcial a CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (la etiqueta "endpoints_compatible" lo indica). vLLM y TGI no estan confirmados para GGUF multimodal en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser MoE con ~3 B activos, el throughput por token deberia ser notablemente superior al de un denso de 35 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.6-35B-A3B Uncensored Genesis GGUF) | ~34,7 B totales, ~3 B activos | no disponible | apache-2.0 | GGUF | Variante uncensored, multimodal, acceso gated |
| unsloth/Qwen4-35B-A3B-GGUF (base) | ~34,7 B totales, ~3 B activos | no disponible | no disponible | GGUF | Modelo base oficial de cuantizacion; sin modificacion uncensored |
| Qwen denso de ~32 B (generacion anterior) | ~32 B densos | no disponible | no disponible | safetensors/GGUF | Mayor coste de inferencia al activar todos los parametros |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La variante "uncensored" elimina o reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal; no es adecuada para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- La discrepancia de nomenclatura ("Qwen3.6" en el nombre frente a "Qwen4" en los metadatos) genera incertidumbre sobre la version real del modelo base.
- No se documentan la longitud de contexto ni los niveles de cuantizacion concretos incluidos en el repositorio.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una modificacion no oficial del modelo base, conviene verificar que la licencia del modelo original se mantiene y que la variante uncensored no incumple sus terminos.
- Publicacion con muy poca traccion (3 descargas, 0 likes) y nombre que sugiere un respaldo experimental; no hay garantia de mantenimiento ni soporte.
- Idiomas: el soporte multilingue esta declarado, pero la calidad fuera de en/zh no esta verificada.
- El soporte de tool calling y de agentes no esta confirmado, lo que limita su uso en pipelines automatizados complejos sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper referenciado en los tags (arxiv:2605.29843): https://arxiv.org/abs/2605.29843 (no verificado en la informacion disponible)

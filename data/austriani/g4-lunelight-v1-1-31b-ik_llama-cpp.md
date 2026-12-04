# Austriani/G4-LuneLight-v1.1-31B-ik_llama.cpp

## Resumen

G4-LuneLight-v1.1-31B-ik_llama.cpp es una cuantizacion GGUF del modelo G4-LuneLight-v1.1-31B de zerofata, publicada por el usuario Austriani y optimizada para el motor de inferencia ik_llama.cpp. Se trata de un modelo denso de aproximadamente 30.700 millones de parametros (30.697.345.596 segun los pesos originales en safetensors), construido sobre lo que la model card etiqueta como "gemma-4", y afinado especificamente para roleplay, escritura creativa y conversacion, con soporte de vision y ventana de contexto larga.

Su relevancia practica reside en el formato de distribucion: el repo original en safetensors ocupa unos 104,8 GB, mientras que esta version ofrece pesos cuantizados en GGUF con tecnicas de calibracion imatrix (etiquetadas como v3-calibration, trellis-quant y maxoptima) para reducir el coste de memoria sin renunciar al maximo de calidad posible. El modelo ha pasado por etapas de alineamiento GRPO y DPO y dispone de modo de razonamiento (etiquetas think), lo que lo situa en la categoria de modelos conversacionales de gran tamano para uso local o en servidores con GPU de gama alta.

La ficha describe una cuantizacion, no un entrenamiento: las capacidades, sesgos y limitaciones heredan directamente del modelo base de zerofata, mientras que las decisiones de cuantizacion (tipos IQK, imatrix) son responsabilidad de Austriani. La licencia declarada es Apache 2.0 y el unico idioma oficialmente soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiquetado "gemma-4" en la model card; detalles de capas y atencion no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card menciona "long-context" sin cifra concreta) |
| Tipos de cuantizacion | GGUF con esquemas IQK, trellis-quant, imatrix y v3-calibration (variantes concretas y bits por peso no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 104,8 GB); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible describe un transformer denso de unos 30,7 B de parametros, etiquetado como "gemma-4" y con pipeline image-text-to-text, lo que implica un codificador visual acoplado al decodificador de texto. No se detallan en la model card el numero de capas, la dimension oculta, el mecanismo de atencion ni la composicion exacta del dataset de entrenamiento. Si se explicita que el modelo base paso por etapas de GRPO (optimizacion de politica con recompensas) y DPO (optimizacion de preferencias directa), tecnicas habituales para alinear respuestas conversacionales y de escritura creativa.

La innovacion tecnica de esta publicacion concreta no esta en el entrenamiento sino en la cuantizacion: se emplean matrices de importancia (imatrix) con una calibracion etiquetada como v3 y esquemas IQK propios de ik_llama.cpp, un fork de llama.cpp orientado a rendimiento en CPU y GPU. El objetivo es preservar la calidad del modelo original en el mayor numero posible de niveles de cuantizacion, algo critico en un modelo de 30 B que en FP16 requiere mas de 60 GB de memoria.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en roleplay y escritura creativa.
- Modo de razonamiento con etiquetas think, heredado del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Ventana de contexto larga, segun la model card, aunque sin cifra publicada.
- Alineamiento mediante GRPO y DPO orientado a respuestas de personaje y narrativa.
- Contenido NSFW: el modelo esta etiquetado como not-for-all-audiences y nsfw.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Roleplay y chat de personaje: el modelo esta afinado con GRPO y DPO para mantener personalidad y coherencia narrativa en conversaciones largas; su contexto extendido permite conservar el historial de una sesion completa sin truncar.
- Escritura creativa asistida: generacion de ficcion, dialogos y descripciones con control de estilo, aprovechando el enfasis del entrenamiento en prosa narrativa.
- Prototipado de videojuegos narrativos: integracion como motor de dialogo de NPC en proyectos indie, ejecutandose en local con ik_llama.cpp sobre GPU de consumo alta o servidor.
- Analisis de imagenes con narracion: al ser image-text-to-text, puede describir o comentar imagenes adjuntas en un contexto conversacional, util para herramientas de storyboarding.
- Investigacion sobre alineamiento conversacional: comparar el comportamiento del modelo base frente a esta cuantizacion permite medir la degradacion introducida por distintos niveles de imatrix e IQK.
- Despliegue local con privacidad: al distribuirse en GGUF y ejecutarse con ik_llama.cpp, permite inferencia en hardware propio sin enviar conversaciones a servicios externos, relevante para contenido sensible o NSFW.
- Evaluacion de cuantizaciones: servir como caso de estudio de la tecnica trellis-quant y v3-calibration frente a cuantizaciones estandar de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no publicarse los bits por peso de cada variante GGUF. Como referencia, el modelo en FP16 requeriria unos 61 GB solo para pesos; una cuantizacion a 4 bits rondaria los 17-18 GB y a 8 bits unos 32-33 GB, mas overhead de contexto y del codificador visual.
- GPU recomendadas: A100 80 GB o H100 para FP16 o cuantizaciones altas con contexto largo; RTX 4090 (24 GB) viable con cuantizaciones de 4 bits y contexto moderado.
- GPU de consumo: si cabe en RTX 4090 y, previsiblemente, en GPUs de 24 GB o mas con cuantizacion agresiva; en tarjetas de 16 GB el margen es muy ajustado.
- Opciones de despliegue: ik_llama.cpp (motor objetivo de esta publicacion); otras variantes GGUF del mismo modelo base podrian ejecutarse con llama.cpp u Ollama, pero no se confirma compatibilidad en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| G4-LuneLight-v1.1-31B-ik_llama.cpp | ~30,7 B denso | No disponible | Apache 2.0 | GGUF | Cuantizacion IQK con imatrix; roleplay y vision |
| G4-LuneLight-v1.1-31B (zerofata) | ~30,7 B denso | No disponible | Apache 2.0 | Safetensors | Modelo base sin cuantizar, 104,8 GB |
| Alternativas de 30 B para roleplay | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- El modelo esta etiquetado como NSFW y not-for-all-audiences: puede generar contenido para adultos y requiere filtrado o supervision en entornos productivos.
- Riesgo de alucinacion inherente a modelos de 30 B en tareas factuales; el enfasis en roleplay y ficcion agrava la tendencia a inventar detalles.
- La cuantizacion introduce degradacion respecto al modelo base, especialmente en variantes de pocos bits; no se han publicado mediciones de esa perdida.
- No hay informacion sobre sesgos demograficos o culturales del modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de zerofata antes de un uso comercial, ya que la ficha de la cuantizacion no detalla restricciones adicionales.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- No se confirma soporte de tool calling ni de flujos de agente, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Austriani/G4-LuneLight-v1.1-31B-ik_llama.cpp
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B
- ik_llama.cpp (motor de inferencia): no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada

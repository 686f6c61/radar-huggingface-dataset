# kiel2/kiel-3.4-Omni

## Resumen

kiel-3.4-Omni es un modelo de lenguaje multimodal causal desarrollado por kiel2 (KielTech Engineering) y publicado en Hugging Face bajo licencia MIT. Se construye sobre la arquitectura Janus (MultiModalityCausalLM) y deriva por fine-tuning de kieltech-models/kiel-3.2-Omni, con un total de 2.089.297.547 parámetros en FP16 y un tamaño de repositorio de 4,2 GB.

El modelo está orientado a dominios técnicos muy específicos: ingeniería de energía alternativa a escala de microwatios, cosecha de energía ambiental, diseño CMOS subumbral y sistemas embebidos de bajo consumo. Su propósito declarado es cubrir pipelines de administración backend de KielTech y tareas de visión-lenguaje sobre esquemáticos y diagramas técnicos.

La versión 3.4 incorpora mejoras respecto a la 3.2: un método nativo `generate_omni` integrado mediante código remoto, un postprocesado `clean_output` que corrige problemas de tokenización SentencePiece (clumping de tokens) y trunca "dialogue bleeding" de roles, y correcciones de estabilidad de memoria para configuraciones de una o dos GPU T4. La información pública disponible es limitada: no se detallan la longitud de contexto ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Janus MultiModalityCausalLM (transformer multimodal causal) |
| Parametros totales | 2.089.297.547 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se publica en FP16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Janus MultiModalityCausalLM, un transformer causal multimodal que combina procesamiento de texto e imagen. La implementación incluye código remoto personalizado (`modeling_kiel_omni.py`) que subclasifica `MultiModalityCausalLM` y añade los métodos nativos `generate_omni` y `clean_output`. La precisión de los pesos publicados es FP16. El modelo deriva de kieltech-models/kiel-3.2-Omni mediante fine-tuning.

El ajuste se realizó sobre datasets técnicos especializados que cubren seguimiento del punto de máxima potencia (MPPT), generadores termoeléctricos (TEG), cosechadores piezoeléctricos y compromisos de diseño de ADC. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Como innovaciones destacables, la versión 3.4 integra enrutamiento, inyección de imagen dummy y postprocesado directamente en el modelo, y añade un filtro de expresiones regulares que repara fronteras de tokens SentencePiece y elimina desbordamientos de diálogo entre roles.

## Capacidades

- Generacion de texto tecnico en ingles sobre dominios de ingenieria de potencia y sistemas embebidos.
- Comprension de imagenes y respuesta visual a preguntas (VQA) sobre esquematicos, diagramas de circuitos e ilustraciones tecnicas.
- Razonamiento tecnico sobre MPPT, generadores termoelectricos, cosechadores piezoelectricos y compromisos SAR frente a Sigma-Delta en ADC.
- Generacion multimodal texto-imagen mediante el pipeline `image-text-to-text`.
- Metodo nativo `generate_omni` para consultas solo texto y consultas multimodales con imagen.
- Postprocesado integrado `clean_output` para corregir clumping de tokens y truncar dialogue bleeding.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento explicito (thinking mode), audio u otras modalidades: no disponible.

## Casos de uso

- Analisis de esquematicos electronicos: el modelo puede recibir una imagen de un circuito y responder preguntas sobre topologia, componentes y compromisos de diseno, gracias a su pipeline image-text-to-text y a su ajuste en dominios de ADC y CMOS.
- Asistencia en diseno de cosecha de energia ambiental: puede generar explicaciones tecnicas sobre consideraciones de diseno a escala de microwatios, MPPT y generadores termoelectricos, aprovechando el SFT especifico en estos dominios.
- Documentacion tecnica de pipelines internos de KielTech: el modelo puede redactar y revisar documentacion de backend administrativo en ingles, con postprocesado integrado que mejora la legibilidad de la salida.
- Formacion tecnica interna: puede actuar como asistente de preguntas y respuestas sobre sistemas embebidos de bajo consumo y CMOS subumbral para equipos de ingenieria.
- Prototipado de asistentes de VQA tecnica: su metodo `generate_omni` permite integrar consultas texto e imagen en una sola llamada, simplificando el desarrollo de demos y herramientas internas.
- Validacion de diagramas en revisiones de diseno: puede analizar imagenes de esquematicos y senalar compromisos o alternativas de componentes, como apoyo en revisiones tecnicas.
- Integracion en entornos con GPU T4: su compatibilidad con configuraciones de una o dos T4 y `device_map="auto"` lo hace adecuado para despliegues en infraestructura modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 4,2 GB solo para los pesos (2.089.297.547 parametros a 2 bytes), mas memoria para activaciones y cache KV; el total depende de la longitud de secuencia, que no esta documentada.
- GPU recomendadas: el autor indica compatibilidad con configuraciones de una o dos NVIDIA T4; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: por el tamano de pesos (unos 4,2 GB en FP16), es plausible que quepa en GPU de consumo con 8 GB o mas de VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`, junto con el procesador `VLChatProcessor` de la libreria janus. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, benchmarks) para establecer una comparativa fiable con modelos de la misma categoria. Los metadatos indican como modelo base kieltech-models/kiel-3.2-Omni, que es la referencia directa mas cercana.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kiel-3.4-Omni | 2.089.297.547 | no disponible | MIT | Hugging Face (kiel2/kiel-3.4-Omni) |
| kiel-3.2-Omni | no disponible | no disponible | no disponible | Hugging Face (kieltech-models/kiel-3.2-Omni) |
| Otras alternativas multimodales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo esta ajustado a dominios tecnicos muy acotados y en ingles, lo que puede limitar su comportamiento fuera de esas areas.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la model card no documenta evaluaciones de fiabilidad ni tasas de alucinacion.
- Limitaciones de idioma: los metadatos solo declaran ingles; no hay garantia de calidad en castellano u otros idiomas.
- Longitud de contexto: no documentada, lo que impide planificar usos con conversaciones o documentos largos.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo depende de codigo remoto (`trust_remote_code=True`) y de la libreria janus, cuyas licencias deben verificarse por separado.
- Caveats para produccion: el modelo requiere ejecutar codigo remoto del autor, lo que implica revisar `modeling_kiel_omni.py` antes de desplegarlo; las descargas y likes son muy bajos (81 descargas, 0 likes), por lo que la validacion comunitaria es escasa; los identificadores en la model card (`kieltech-models/kiel-3.4-Omni`) no coinciden con el ID del Hub (`kiel2/kiel-3.4-Omni`), lo que puede causar errores de carga si se copia tal cual.
- La model card incluye etiquetas think en el contexto de dialogue bleeding; su gestion se realiza mediante postprocesado, no mediante un modo de razonamiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-3.4-Omni
- Modelo base: https://huggingface.co/kieltech-models/kiel-3.2-Omni
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

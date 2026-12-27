# KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile

## Resumen

KrynexAI 1.6 Instruct Mobile es un modelo de lenguaje causal de 350 M de parametros desarrollado por KrynexAI y publicado bajo licencia Apache 2.0. Deriva de HuggingFaceTB/SmolLM2-360M-Instruct (361.821.120 pesos segun los metadatos del Hub) y esta orientado a inferencia local en dispositivos con recursos limitados: el propio repositorio lo etiqueta como on-device y edge-ai, y distribuye los pesos en safetensors, ONNX y GGUF.

La model card declara un preentrenamiento de 4 billones (4T) de tokens sobre una mezcla de FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios, seguido de ajuste supervisado (SFT) y optimizacion de preferencias directa (DPO) con UltraFeedback. El modelo se presenta como una alternativa ligera para generacion de texto, razonamiento basico y function calling, con soporte declarado de ingles, frances y chino en los metadatos.

Su relevancia actual es acotada pero concreta: ocupa el nicho de modelos de menos de 500 M de parametros que pueden ejecutarse en CPU, navegador (transformers.js) o moviles, y su licencia permisiva facilita el empaquetado en aplicaciones. No obstante, la ficha del repositorio tiene cero descargas y cero likes en el momento de la consulta, y la model card presenta incoherencias internas relevantes (idioma declarado solo ingles frente a tres idiomas en los metadatos, y un identificador de checkpoint distinto al del repositorio), que se detallan en las secciones de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (causal-lm) |
| Parametros totales | 350 M (361.821.120 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se detallan niveles concretos; el repositorio incluye artefactos ONNX y GGUF y la etiqueta "quant". Precision declarada en bfloat16 |
| Idiomas soportados | Metadatos: en, fr, zh. Model card: English |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), ONNX, GGUF, compatible con transformers.js |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Framework de entrenamiento | nanotron |
| Hardware de entrenamiento | 64 H100 |
| Tokens de preentrenamiento | 4T |

## Arquitectura y entrenamiento

El modelo es un transformer decoder causal de 350 M de parametros, derivado de SmolLM2-360M-Instruct y entrenado con el framework nanotron sobre 64 GPU H100. La model card indica que el preentrenamiento uso 4 billones de tokens de una combinacion de FineWeb-Edu, DCLM y The Stack, junto con conjuntos filtrados propios que el autor anuncia sin fecha de publicacion.

La fase de instruccion se describe como SFT sobre datos publicos y propios, seguida de DPO con UltraFeedback. Tambien se mencionan conjuntos de Argilla (Synth-APIGen-v0.1) para habilitar reescritura de texto, resumen y function calling. No hay informacion disponible sobre atencion lineal, atencion con ventana deslizante, decodificacion especulativa ni sobre el tokenizador o la longitud de contexto efectiva. El modelo se distribuye en bfloat16, con variantes ONNX y GGUF para inferencia optimizada.

## Capacidades

- Seguimiento de instrucciones y conversacion de un solo turno o multi-turno, con plantilla de chat (`apply_chat_template`).
- Generacion de texto coherente en ingles segun la model card.
- Conocimiento general y razonamiento multi-paso basico, con resultados bajos en las evaluaciones publicadas.
- Reescritura de texto y resumen, soportados explicitamente por la version instruct.
- Function calling / tool calling, declarado como soportado en la version instruct.
- Capacidad multilingue: los metadatos declaran en, fr y zh; la model card solo afirma ingles. No hay datos de evaluacion por idioma.
- Ejecucion en navegador mediante transformers.js y en entornos locales con ONNX y GGUF.
- No se declaran capacidades de vision, audio, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Autocompletado y asistencia de escritura en aplicaciones de escritorio o moviles: con 350 M de parametros en bfloat16 el modelo ocupa alrededor de 0,7 GB, de modo que puede embeberse en una app instalada sin servidor y usarse para sugerencias cortas de texto y reescritura de frases.
- Reescritura y resumen de parrafos en el cliente: la model card indica soporte explicito de rewriting y summarization en la version instruct, por lo que encaja en funciones de "acortar" o "reformular" un texto antes de enviarlo, sin salida de datos del dispositivo.
- Clasificacion y enrutado ligero de intenciones con function calling: el soporte declarado de herramientas permite usar el modelo como primer nivel de un pipeline que decide que herramienta invocar, dejando el trabajo complejo a un modelo mayor.
- Prototipado rapido de chatbots locales en investigacion: la integracion directa con transformers, TRL CLI y transformers.js permite montar una demo conversacional en CPU o navegador en minutos, adecuada para pruebas de interfaz antes de escalar a modelos mayores.
- Generacion de texto en entornos sin GPU y con conectividad intermitente: al existir variantes GGUF y ONNX, se puede desplegar con llama.cpp o runtime ONNX en portatiles y Raspberry Pi para tareas de generacion offline de baja criticidad.
- Filtrado y preprocesado de datos dentro de pipelines: un modelo de esta tamano puede puntuar o reformular entradas en lotes en una CPU, incluyendo extraccion de campos y normalizacion de texto.
- Educacion y demostraciones de IA local: sirve para explicar en talleres como funciona la plantilla de chat, el ajuste SFT/DPO y la cuantizacion en un modelo cuyo coste de ejecucion es minimo.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion zero-shot con lighteval salvo indicacion expresa):

| Metrica | Base preentrenado | Instruct |
|---|---|---|
| HellaSwag | 54,5 | 52,1 |
| ARC (Average) | 53,0 | 43,7 |
| PIQA | 71,7 | 70,8 |
| MMLU (cloze) | 35,8 | 32,8 |
| CommonsenseQA | 38,0 | no disponible |
| TriviaQA | 16,9 | no disponible |
| Winogrande | 52,5 | no disponible |
| OpenBookQA | 37,4 | no disponible |
| GSM8K (5-shot) | 3,2 | 7,43 |
| BBH (3-shot) | no disponible | 27,3 |
| IFEval (prompt/inst average) | no disponible | 41,0 |
| MT-Bench | no disponible | 3,66 |

No se han publicado en la informacion disponible comparaciones del modelo frente a SmolLM2-360M-Instruct u otros modelos del mismo tamano. Los valores absolutos son propios de un modelo de 350 M: MMLU cercano a 33 y GSM8K por debajo de 8 en instruct indican razonamiento aritmetico y conocimiento academico muy limitados.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 0,7-0,8 GB para los pesos (361.821.120 parametros a 2 bytes), con margen adicional para la cache KV y el runtime; el tamano del repo completo es de 5,8 GB debido a los multiples formatos y artefactos de entrenamiento.
- En cuantizacion GGUF de 4 bits cabria en aproximadamente 0,2-0,3 GB, ejecutable en CPU; no se proporcionan tablas de cuantizacion en la model card.
- GPU recomendadas: no hay requisitos publicados. Por tamano, cualquier GPU consumer es sobredimensionada; cabe con holgura en RTX 3060, RTX 4070 o RTX 4090, y es viable en CPU y en Apple Silicon.
- Despliegue: transformers (el snippet de la model card usa `AutoModelForCausalLM` y `device_map="auto"`), TRL CLI para chat, transformers.js para navegador, runtime ONNX y llama.cpp para GGUF. La etiqueta text-generation-inference y endpoints_compatible aparece en los tags del Hub, pero no hay configuracion TGI publicada.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KrynexAI 1.6 350M Instruct Mobile | 350 M (361,8 M) | no disponible | Apache 2.0 | Derivado de SmolLM2-360M-Instruct; 4T tokens; IFEval 41,0; MT-Bench 3,66 |
| HuggingFaceTB SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | Apache 2.0 | Modelo base declarado de KrynexAI 1.6; disponible en el Hub oficial |
| Otros SLM de 300-500 M | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se han publicado comparaciones directas entre KrynexAI 1.6 y su modelo base, por lo que no es posible afirmar si la version de KrynexAI mejora o degrada el rendimiento respecto a SmolLM2-360M-Instruct.

## Limitaciones y advertencias

- Resultados bajos en razonamiento y matematicas: GSM8K 5-shot de 7,43 (instruct) y 3,2 (base), MMLU cloze de 32,8 y BBH de 27,3. No es adecuado para tareas que requieran precision factual o calculo.
- Riesgo alto de alucinacion: TriviaQA de 16,9 en el modelo base y conocimiento academico limitado implican que las respuestas factuales pueden ser incorrectas con alta frecuencia.
- Incoherencia de idiomas: los metadatos declaran en, fr y zh, mientras que la model card afirma solo ingles. No hay evaluaciones multilingues que permitan verificar el soporte de frances o chino.
- Longitud de contexto no documentada: no se especifica el limite de tokens, dato critico para planificar conversaciones largas.
- Incoherencia de identificador de checkpoint: el codigo de ejemplo de la model card usa `KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile`, distinto del ID del repositorio (`KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile`). Conviene verificar la ruta antes de cargar el modelo.
- Modelo sin traccion verificada: cero descargas y cero likes en el Hub en la fecha de consulta, con una unica version creada y actualizada el 2026-12-27. No hay evidencia externa de uso o validacion independiente.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las obligaciones de atribucion derivadas del modelo base SmolLM2.
- No se documentan sesgos, tasas de rechazo, comportamiento en idiomas distintos del ingles ni pruebas de seguridad. En produccion se recomienda moderacion externa.
- La model card anuncia conjuntos de datos propios "que se publicaran pronto" sin fecha ni garantia, lo que impide auditar la composicion exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.

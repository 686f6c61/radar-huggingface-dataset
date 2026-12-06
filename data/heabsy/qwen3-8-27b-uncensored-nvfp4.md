# heabsy/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de NVIDIA, 8 bits por defecto segun los tags del repositorio) del modelo heabsy/Qwen3.8-27B-Uncensored, un derivado afinado para eliminar los filtros de rechazo del modelo original. Lo publica el usuario heabsy en Hugging Face, no un laboratorio con infraestructura de publicacion verificable, y el modelo esta alojado tras un acceso restringido (gated) que exige aceptar una licencia propia, heabsy-model-license.

El modelo base declara la arquitectura qwen3_5 (familia Qwen 3.5) con pipeline image-text-to-text, es decir, un modelo multimodal de entrada imagen y texto. Cuenta con 27.781.427.952 parametros totales segun los safetensors del repositorio, lo que lo situa en la franja de 27B-28B, con un tamano de repositorio de 23,8 GB coherente con pesos cuantizados a 4-8 bits. Los tags indican capacidades de razonamiento, tool calling y contexto largo, aunque no se especifica la longitud exacta de la ventana.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de cuantizacion NVFP4 aplicada a un modelo de ~28B, un formato pensado para inferencia eficiente en GPUs Blackwell; por otro, advierte de que se trata de un modelo "uncensored" de procedencia no verificada, con licencia no estandar y acceso restringido, lo que condiciona seriamente su uso en produccion. No hay descargas ni likes en el momento de la consulta, lo que sugiere una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text, segun tags) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (el tag long-context no especifica cifra) |
| Tipos de cuantizacion | NVFP4 (tag 8-bit, modelopt); no se detallan otros formatos |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (acceso restringido, requiere aceptacion) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card disponible no aporta detalle sobre la arquitectura interna mas alla del tag qwen3_5, que remite a la familia Qwen 3.5 de Alibaba. El pipeline declarado es image-text-to-text, por lo que se trata de un modelo con codificador visual y decodificador de lenguaje, capaz de procesar imagenes junto a texto. El repositorio contiene unicamente la version cuantizada; el modelo base heabsy/Qwen3.8-27B-Uncensored es el que presumiblemente contiene los pesos completos y el proceso de afinado "uncensored".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion en el modelo base. Tampoco se documenta el proceso de cuantizacion NVFP4 mas alla de la referencia a modelopt (NVIDIA TensorRT Model Optimizer), herramienta habitual para generar pesos FP4. Cualquier afirmacion sobre innovaciones tecnicas como atencion lineal o decodificacion especulativa seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag conversational.
- Razonamiento explicito: el tag reasoning sugiere soporte de modo de pensamiento, aunque no se detalla el formato (probablemente etiquetas think, no verificadas).
- Tool calling / function calling declarado en los tags.
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text).
- Contexto largo declarado como tag, sin cifra concreta.
- Multilingue, con ingles como idioma principal declarado.
- Afinado "uncensored": el modelo base busca reducir rechazos y respuestas evasivas, lo que cambia el perfil de comportamiento respecto al original.

## Casos de uso

- Prototipado de asistentes multimodales: al aceptar imagen y texto, puede usarse para describir capturas, extraer datos de documentos escaneados o responder preguntas sobre figuras en un entorno de investigacion controlado.
- Evaluacion de cuantizacion NVFP4: sirve como banco de pruebas para medir la perdida de calidad de FP4 frente a BF16 en un modelo de ~28B, comparando respuestas del repositorio cuantizado con el base.
- Investigacion sobre alineacion y censura: el caracter "uncensored" lo hace util para estudiar como cambia la tasa de rechazo y el estilo de respuesta tras eliminar filtros, siempre en entornos aislados.
- Generacion de codigo asistida con tool calling: los tags declaran soporte de llamadas a funciones, lo que permite integrarlo en agentes que consultan APIs o ejecutan herramientas, con la cautela de validar cada salida.
- Pipelines de razonamiento multi-paso en contexto largo: para tareas de sintesis de documentos extensos o analisis de conversaciones largas, aunque la longitud exacta de contexto no esta documentada y debe medirse empiricamente.
- Despliegue en GPUs Blackwell con TensorRT-LLM: el formato NVFP4 esta pensado para acelerar inferencia en hardware de NVIDIA de ultima generacion, por lo que encaja en entornos que ya usan ese stack.
- Experimentacion multilingue: con soporte declarado de varios idiomas, puede probarse en tareas de traduccion o atencion al cliente en ingles y lenguas adicionales, verificando calidad por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 27.781 millones de parametros y pesos de 4-8 bits, el repositorio ocupa 23,8 GB; la inferencia requiere ademas cache KV y overhead, por lo que se recomienda al menos 24-32 GB de VRAM para FP4 puro y mas si se carga en precision superior.
- GPU recomendadas: el formato NVFP4 esta optimizado para NVIDIA Blackwell (B200, RTX 50 series); en generaciones anteriores (A100, H100) puede requerir conversion o no ser compatible de forma nativa.
- Consumer GPU: cabe potencialmente en RTX 4090 (24 GB) solo con cuantizacion agresiva y contexto corto; en RTX 5090 (32 GB) el margen es mayor, aunque la compatibilidad NVFP4 depende del soporte del runtime.
- Opciones de despliegue: transformers con modelopt; para NVFP4 nativo, TensorRT-LLM; vLLM, llama.cpp y Ollama no garantizan soporte de este formato sin conversion previa a GGUF o AWQ.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heabsy/Qwen3.8-27B-Uncensored-NVFP4 | 27,8B | no disponible | heabsy-model-license (gated) | Restringida |
| Qwen 3.5 (familia oficial, ~27B) | ~27B | no disponible en esta ficha | segun version oficial | Publica |
| Modelos "uncensored" de ~30B en Hugging Face | variable | variable | variable, a menudo no comercial | Publica o gated |

La comparacion cuantitativa con alternativas no es posible con los datos disponibles; no se han publicado benchmarks de este repositorio ni del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Procedencia no verificada: el autor heabsy no es un laboratorio reconocido y no hay validacion comunitaria (0 descargas, 0 likes en la consulta).
- Modelo "uncensored": la eliminacion de filtros aumenta el riesgo de contenido toxico, ilegal o inseguro; no apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: no hay evaluaciones publicadas que cuantifiquen la fiabilidad factual.
- Licencia no estandar (heabsy-model-license): las condiciones de uso comercial no estan claras en la informacion disponible; debe revisarse el texto completo antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la distribucion.
- Cuantizacion NVFP4: la perdida de calidad frente a BF16 no esta medida; el formato depende de hardware Blackwell y de runtimes especificos.
- Contexto e idiomas: la longitud de contexto no se documenta y el soporte multilingue es generico; la calidad fuera del ingles no esta verificada.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, por lo que no puede recomendarse para produccion sin una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

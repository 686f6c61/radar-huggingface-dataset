# Ffggdg/gpt-oss-120b

## Resumen
`gpt-oss-120b` es un modelo de lenguaje de pesos abiertos publicado por OpenAI dentro de su serie gpt-oss, disenada para razonamiento de alto nivel, tareas agenticas y casos de uso generales de desarrollador. Es un modelo de arquitectura Mixture of Experts (MoE) con 117.000 millones de parametros totales y 5.100 millones de parametros activos por token, lo que le permite ejecutarse en una unica GPU de 80 GB como NVIDIA H100 o AMD MI300X.

El modelo destaca por combinar una licencia Apache 2.0 permisiva con un esfuerzo de razonamiento configurable (bajo, medio y alto), acceso completo a la cadena de pensamiento (etiquetas think), capacidades nativas de function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas. La cuantizacion MXFP4 se aplica a los pesos del MoE durante el post-entrenamiento, y todas las evaluaciones se realizaron con esa misma cuantizacion.

La relevancia actual reside en que OpenAI libera pesos con licencia permisiva sin restricciones copyleft, algo poco habitual en modelos frontera de razonamiento, y con un formato de respuesta propio (harmony) que el modelo exige para funcionar correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; el numero de capas y cabezas no esta disponible |
| Parametros totales | 117.000 millones (117B) |
| Parametros activos | 5.100 millones (5,1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (cuantizacion de pesos MoE aplicada en post-entrenamiento); 8-bit segun tags del repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 195,8 GB) |

## Arquitectura y entrenamiento
`gpt-oss-120b` emplea una arquitectura Mixture of Experts con 117B parametros totales y 5,1B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamano equivalente. Los pesos del MoE se cuantizan a MXFP4 durante el post-entrenamiento, permitiendo que el modelo completo quepa en una unica GPU de 80 GB (H100 o MI300X) y que todas las evaluaciones publicadas se realicen sobre esa misma configuracion cuantizada.

El modelo fue entrenado sobre el formato de respuesta harmony de OpenAI y debe usarse exclusivamente con dicho formato, ya que de lo contrario no funciona correctamente. El entrenamiento incluye acceso a la cadena de pensamiento completa (etiquetas think) y un mecanismo de esfuerzo de razonamiento configurable en tres niveles (low, medium, high). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento de alto nivel con esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa accesible (etiquetas think), pensada para depuracion y no para mostrarse al usuario final.
- Capacidades agenticas nativas: function calling, navegacion web y ejecucion de codigo Python.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino completo mediante fine-tuning de parametros.
- Compatibilidad con endpoints OpenAI (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y usar function calling para consultar sistemas internos (pedidos, incidencias) gracias a sus capacidades agenticas nativas y a la cadena de pensamiento accesible para auditar decisiones.
- Generacion de codigo en produccion: soporta ejecucion de Python y salidas estructuradas, lo que permite integrarlo en pipelines de CI/CD para generar parches, escribir pruebas o validar respuestas en formato JSON.
- Agentes autonomos con navegacion web: el soporte nativo de browsing y tool calling lo hace adecuado para tareas de investigacion multi-paso donde el agente debe buscar, leer y sintetizar informacion.
- Razonamiento con presupuesto de latencia controlado: el esfuerzo de razonamiento en tres niveles permite degradar de high a low segun los requisitos de latencia del caso de uso, sin cambiar de modelo.
- Despliegue en una unica GPU de 80 GB: la cuantizacion MXFP4 y los 5,1B parametros activos permiten servir el modelo en un H100 o MI300X para cargas de produccion generalistas.
- Fine-tuning para dominios especializados: la licencia Apache 2.0 y el soporte de fine-tuning completo permiten adaptar el modelo a sectores regulados sin riesgo de copyleft.
- Procesamiento de documentos con salidas estructuradas: extraccion de entidades y generacion de JSON validado mediante Structured Outputs en flujos de automatizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo esta disenado para caber en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X) gracias a la cuantizacion MXFP4 de los pesos MoE.
- GPU recomendadas: NVIDIA H100 80 GB, AMD MI300X 80 GB.
- Consumer GPU: no se indica que quepa en GPUs de consumo; el modelo de 120B esta orientado a servidores. El modelo hermano `gpt-oss-20b` si cabe en 16 GB de memoria.
- Opciones de despliegue: Transformers (pipeline y `transformers serve`), vLLM (version 0.10.1+gptoss con wheel especifico), Ollama (`ollama pull gpt-oss:120b`), LM Studio (`lms get openai/gpt-oss-120b`) y la implementacion de referencia en PyTorch/Triton del repositorio gpt-oss.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio, vLLM |
| gpt-oss-20b | 21B | 3,6B | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio, vLLM |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo debe usarse exclusivamente con el formato de respuesta harmony; con otro formato no funciona correctamente.
- La cadena de pensamiento completa (etiquetas think) no esta pensada para mostrarse a usuarios finales.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion medido.
- La longitud de contexto no esta disponible, lo que impide planificar cargas con ventanas largas.
- La cuantizacion MXFP4 es fija en las evaluaciones publicadas; el rendimiento con otras cuantizaciones no esta documentado.
- La licencia Apache 2.0 permite uso comercial sin restricciones copyleft, pero conviene revisar los terminos de uso de OpenAI asociados al modelo.
- El repositorio `Ffggdg/gpt-oss-120b` es una copia de terceros (0 descargas, 0 likes); para produccion se recomienda usar el repositorio oficial `openai/gpt-oss-120b`.

## Enlaces
- Hugging Face (copia de terceros): https://huggingface.co/Ffggdg/gpt-oss-120b
- Hugging Face (oficial): https://huggingface.co/openai/gpt-oss-120b
- Coleccion gpt-oss en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Model card / paper: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Sitio del proyecto: https://gpt-oss.com
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Guia Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guia vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Guia Ollama: https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md

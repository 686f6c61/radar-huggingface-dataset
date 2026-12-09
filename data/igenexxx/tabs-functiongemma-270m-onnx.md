# igenexxx/tabs-functiongemma-270m-onnx

## Resumen

Tabs FunctionGemma 270M ONNX es una exportación a ONNX del modelo FunctionGemma 270M de Google, afinado con LoRA por el usuario igenexxx para una tarea muy concreta: el enrutamiento de comandos de gestión de pestañas del navegador, en ruso e inglés. El modelo base, google/functiongemma-270m-it, es un modelo pequeño de la familia Gemma 3 orientado a function calling; esta versión lo especializa para emitir llamadas a seis herramientas fijas (`group_tabs`, `close_tabs`, `filter_tabs`, `discard_tabs`, `analyze_tabs`, `search_vault`) a partir de instrucciones en lenguaje natural.

La relevancia de esta ficha es acotada y conviene subrayarla: no se trata de un modelo de propósito general, sino de un artefacto de despliegue pensado para ejecutarse íntegramente en el navegador mediante Transformers.js y WebGPU, con pesos cuantizados en q4f16. El repositorio ocupa aproximadamente 0,5 GB e incluye los ficheros ONNX necesarios para su carga desde JavaScript. Su interés práctico está en el patrón: un modelo de 270 M de parámetros, cuantizado y exportado a ONNX, que sirve como router de intenciones local sin backend.

No hay información pública sobre la composición del dataset de afinado, el número de pasos de entrenamiento ni los hiperparámetros del LoRA. La model card solo aporta métricas de validación sobre 60 prompts reservados en ruso e inglés, con una precisión de nombre de herramienta y de herramienta más argumentos de 1,0000 en ambos casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text), exportado a ONNX |
| Parametros totales | 270 M (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (fichero `onnx/model_q4f16.onnx` + `onnx/model_q4f16.onnx_data`) |
| Idiomas soportados | ruso e inglés (según tags y model card) |
| Licencia | Gemma (términos de licencia de Google) |
| Formato de pesos | ONNX compatible con Transformers.js; el modelo base original en safetensors |
| Libreria de despliegue | transformers.js (WebGPU) |
| Tamano del repositorio | ~0,5 GB |
| Modelo base | google/functiongemma-270m-it, unsloth/functiongemma-270m-it |
| Metodo de especializacion | LoRA fine-tuning sobre el modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 3 text de 270 M de parámetros, un transformer decoder-only con atención causal estándar. Sobre esa base se aplicó un ajuste fino con LoRA para especializarlo en una única tarea de enrutamiento de herramientas, y posteriormente se exportó a ONNX con cuantización q4f16 para su ejecución en WebGPU a través de Transformers.js. El repositorio incluye el grafo ONNX y su fichero de datos asociado, lo que permite cargarlo directamente desde el navegador sin servidor intermedio.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de afinado ni si se aplicaron etapas de RLHF o DPO adicionales. La model card únicamente documenta el proceso de validación: 60 prompts reservados, bilingües ruso/inglés, con una precisión de 1,0000 tanto en la identificación de la herramienta como en la generación completa de herramienta y argumentos. Esa cifra debe interpretarse con cautela, dado el tamaño reducido del conjunto de evaluación y su carácter probablemente sintético y alineado con el dominio de la aplicación.

## Capacidades

- Generación de llamadas a funciones (function calling) limitada a seis herramientas predefinidas: `group_tabs`, `close_tabs`, `filter_tabs`, `discard_tabs`, `analyze_tabs` y `search_vault`.
- Enrutamiento de comandos en lenguaje natural a la herramienta y argumentos correspondientes, en ruso e inglés.
- Comprensión de instrucciones conversacionales breves orientadas a la gestión de pestañas del navegador.
- Ejecución local en el navegador mediante Transformers.js y WebGPU, sin llamadas a un backend.
- No se documentan capacidades de razonamiento multi-paso, agentes autónomos, visión, audio ni modo thinking en la información disponible.
- El soporte multilingüe se limita a ruso e inglés según la model card; no hay evidencia de otras lenguas.

## Casos de uso

- Extensión de navegador con asistente de pestañas: el modelo interpreta órdenes como "agrupa las pestañas de trabajo" y emite la llamada `group_tabs` con los argumentos adecuados, ejecutándose íntegramente en el cliente.
- Barra de comandos por voz o texto en una web app: se integra como router de intenciones local para traducir frases en ruso o inglés a acciones concretas sobre el estado del navegador.
- Prototipado de asistentes de productividad sin backend: al ser un ONNX de 0,5 GB, permite demostraciones reproducibles en el navegador sin infraestructura de servidor.
- Filtrado y limpieza de pestañas en segundo plano: el modelo decide entre `filter_tabs` y `discard_tabs` según la intención del usuario, reduciendo el consumo de memoria del navegador.
- Búsqueda en un almacén personal (`search_vault`): enrutamiento de consultas del usuario hacia la herramienta de búsqueda con los parámetros extraídos de la frase.
- Evaluación de pipelines de function calling en el edge: sirve como banco de pruebas para medir latencia y precisión de un modelo de 270 M cuantizado en q4f16 sobre WebGPU.
- Integración en flujos de accesibilidad: comandos de voz o texto que reorganizan pestañas para usuarios con dificultades motoras, ejecutados localmente para preservar la privacidad.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Tool Name Accuracy | 1,0000 | 60 prompts reservados RU/EN |
| Full Tool + Arguments Accuracy | 1,0000 | 60 prompts reservados RU/EN |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores proceden de la model card del autor y se refieren exclusivamente a la tarea de enrutamiento de herramientas en el dominio de gestión de pestañas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en q4f16, dado que el repositorio completo ocupa unos 0,5 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador; en servidor, no aplica porque el artefacto está pensado para Transformers.js.
- Cabe en GPU de consumo: sí, en cualquier GPU integrada o dedicada con WebGPU habilitado (por ejemplo, iGPU recientes, RTX 30/40, Apple Silicon).
- Opciones de despliegue: Transformers.js con WebGPU es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| igenexxx/tabs-functiongemma-270m-onnx | 270 M | no disponible | Function calling para gestión de pestañas (RU/EN) | Gemma | ONNX q4f16 |
| google/functiongemma-270m-it | 270 M | no disponible | Function calling general | Gemma | safetensors |
| unsloth/functiongemma-270m-it | 270 M | no disponible | Function calling general (variante de Unsloth) | Gemma | safetensors |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada; la comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del dominio de gestión de pestañas y de las seis herramientas definidas, su utilidad es dudosa y no se ha evaluado.
- Las métricas de 1,0000 proceden de solo 60 prompts reservados, presumiblemente sintéticos y alineados con el dominio; no garantizan generalización a formulaciones reales de usuarios.
- Idiomas limitados a ruso e inglés según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación de nombres de herramienta o argumentos fuera de distribución, especialmente con instrucciones ambiguas o muy largas.
- La licencia Gemma impone condiciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de un despliegue en producción.
- El artefacto está atado a Transformers.js y WebGPU; no se documenta compatibilidad con runtimes de servidor como vLLM o llama.cpp.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación independiente.
- No se documentan sesgos específicos ni evaluaciones de seguridad del ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igenexxx/tabs-functiongemma-270m-onnx
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Variante base de Unsloth: https://huggingface.co/unsloth/functiongemma-270m-it
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Licencia Gemma: https://ai.google.dev/gemma/terms

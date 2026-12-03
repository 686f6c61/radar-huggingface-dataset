# bartowski/allenai_DR-Tulu2-4B-GGUF

## Resumen

DR-Tulu2-4B es un modelo de investigación profunda (deep research) desarrollado por el Allen Institute for AI (AI2) y fine-tuneado mediante aprendizaje por refuerzo a partir de Qwen3.5-4B. Está diseñado para responder preguntas de búsqueda de información ejecutando, a lo largo de múltiples turnos, llamadas a herramientas de búsqueda y lectura web, y razonando sobre los resultados obtenidos hasta producir una respuesta corta final o un informe extenso. Esta ficha describe la versión cuantizada en formato GGUF publicada por bartowski.

El modelo base cuenta con aproximadamente 4.200 millones de parámetros según los pesos en safetensors (la model card del cuantizador menciona 5B para el checkpoint de origen, discrepancia que conviene tener en cuenta). Su enfoque es agéntico: el prompt incluye definiciones de herramientas y el modelo emite llamadas estructuradas en formato XML, intercalando razonamiento en etiquetas think antes de cada acción.

La relevancia de esta publicación radica en que permite ejecutar un agente de investigación con búsqueda web en hardware de consumo, gracias a las cuantizaciones GGUF de bartowski (desde 2,55 GB en Q4_K_S hasta 8,42 GB en bf16), generadas con llama.cpp b12843 e imatrix. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2B; la model card del cuantizador indica 5B para el checkpoint de origen) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, Q4_K_S |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only, y se especializa mediante aprendizaje por refuerzo para tareas de investigación profunda. No se dispone de detalles sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset más allá de los tres conjuntos de datos referenciados en la model card: allenai/dr-tulu2-web, allenai/dr-tulu2-science y allenai/dr-tulu2-finance, que sugieren dominios de web general, ciencia y finanzas.

La innovación principal es su comportamiento agéntico entrenado con RL: el modelo ejecuta ciclos de razonamiento y llamadas a herramientas de búsqueda y lectura web a lo largo de muchos turnos, y produce como salida una respuesta corta o un informe largo. El formato de prompt emplea etiquetas ChatML (im_start/im_end) con etiquetas think para el razonamiento y un bloque XML tool_call con función y parámetros para las llamadas a herramientas. No se especifica decodificación especulativa (la model card indica "no").

## Capacidades

- Razonamiento multi-turno orientado a la búsqueda de información, con ciclos iterativos de consulta y lectura.
- Llamada a herramientas (tool calling / function calling) en formato XML estructurado dentro de etiquetas tool_call.
- Comportamiento agéntico: encadena múltiples pasos de razonamiento y acciones antes de responder.
- Generación de respuestas cortas finales o informes extensos (long-form report).
- Modo de razonamiento explícito mediante etiquetas think antes de cada acción o respuesta.
- Procesamiento exclusivo de texto (sin visión ni audio).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente de investigación documental: el modelo consulta fuentes web de forma iterativa y sintetiza un informe con las conclusiones, aprovechando su entrenamiento específico en tareas de deep research.
- Automatización de due diligence financiera: con el dataset de finanzas como referencia de entrenamiento, puede encadenar búsquedas sobre empresas o valores y consolidar hallazgos en un resumen estructurado.
- Revisión bibliográfica científica: usando herramientas de búsqueda académica, el agente recorre varios turnos para localizar y contrastar publicaciones antes de redactar una síntesis.
- Agente de monitorización de mercado: integrado en un pipeline que le pasa herramientas de consulta de precios y noticias, el modelo ejecuta llamadas sucesivas y devuelve un informe periódico.
- Backend de un chatbot de preguntas y respuestas con acceso a web: el modelo decide cuándo invocar la herramienta de búsqueda y cuándo responder con su conocimiento, siguiendo el formato de prompt documentado.
- Despliegue local en estaciones de trabajo para prototipado de agentes: gracias a las cuantizaciones GGUF de 2,5-3,3 GB, permite iterar sobre flujos agénticos en una GPU de consumo sin depender de APIs externas.
- Generación de resúmenes de investigación bajo demanda en entornos con requisitos de privacidad, ejecutando el modelo con llama.cpp en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M (2,74 GB de pesos) incluyendo overhead de contexto; unos 5-6 GB con Q8_0 (4,48 GB); en torno a 9-10 GB con bf16 (8,42 GB).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) para cuantizaciones Q4-Q6; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB con cuantizaciones Q4; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (versión b12843 o superior, usada para la cuantización), Ollama, y servidores compatibles con endpoints (el repo incluye la etiqueta endpoints_compatible); vLLM y TGI requerirían los pesos en safetensors del modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B (esta ficha) | ~4,2B | no disponible | Agente de deep research con tool calling | Apache 2.0 | GGUF (bartowski) y safetensors (allenai) |
| Qwen3.5-4B (base) | ~4B | no disponible | LLM generalista | no disponible en la informacion | safetensors |
| Alternativas de agente de busqueda de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo entrenado y evaluado principalmente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente al sintetizar información de fuentes web; conviene verificar las citas y datos devueltos.
- Depende de la calidad y disponibilidad de las herramientas de búsqueda y lectura web que se le proporcionen; sin ellas, su ventaja frente a un LLM generalista se reduce.
- La longitud de contexto no está documentada, lo que dificulta planificar flujos con muchas iteraciones o documentos largos.
- Discrepancia entre el recuento de parámetros de safetensors (~4,2B) y el indicado en la model card del cuantizador (5B); verificar antes de dimensionar el hardware.
- El formato de tool calling es específico (XML con etiquetas tool_call y function), por lo que requiere adaptar el parser del orquestador.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets de entrenamiento antes de un uso comercial en producción.
- Las cuantizaciones de baja precisión (Q4_0, Q4_K_S) pueden degradar la fiabilidad del formato de llamadas a herramientas; para agentes en producción se recomienda Q5_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/allenai_DR-Tulu2-4B-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- llama.cpp (release b12843): https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
- Dataset allenai/dr-tulu2-web: https://huggingface.co/datasets/allenai/dr-tulu2-web
- Dataset allenai/dr-tulu2-science: https://huggingface.co/datasets/allenai/dr-tulu2-science
- Dataset allenai/dr-tulu2-finance: https://huggingface.co/datasets/allenai/dr-tulu2-finance

# mradermacher/Agent-Venus-35BA3B-GGUF

## Resumen

Agent-Venus-35BA3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) orientado a casos de uso agente: razonamiento, uso de herramientas (tool use), function calling y computer use/GUI. El modelo original (Arun63/Agent-Venus-35BA3B) sirve como base y mradermacher publica esta variante cuantizada en formato GGUF para su ejecución local con llama.cpp y runtimes compatibles.

La ficha que nos ocupa corresponde a la colección de cuantizaciones estáticas en GGUF, que incluye desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), más ficheros mmproj (0,7-1,0 GB) para el componente multimodal. Los metadatos del Hub reportan 56.376.690.560 parámetros en los pesos completos y un tamaño de repositorio total de 413,0 GB (todas las cuantizaciones juntas). El soporte de idiomas declarado es inglés y chino (en, zh).

Su relevancia actual está en que ofrece una alternativa abierta, con licencia Apache-2.0 y disponibilidad en cuantizaciones aptas para GPUs de consumo, a modelos propietarios para tareas de agentes y control de interfaz gráfica. La cuantización de mradermacher permite desplegar este modelo de ~56B en máquinas con entre 24 y 64 GB de VRAM o memoria unificada, según el nivel de calidad elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según etiqueta del repositorio; detalles finos no disponibles |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); el nombre comercial indica ~35B activos |
| Parametros activos | No disponible (el nombre sugiere 3B activos en la notación "35BA3B", pero no confirmado en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, además de mmproj en Q8_0 y f16 (variantes i1/imatrix en repo separado) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos completos en formato Hugging Face del modelo base |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo MoE (etiqueta "moe" en el repositorio) con cuantización estática del modelo base Arun63/Agent-Venus-35BA3B. Los campos de arquitectura concreta (número de capas, cabezas de atención, tipo de atención, tamaño de la capa MoE) no están publicados en la model card de la cuantización.

Respecto al entrenamiento, la model card no detalla número de tokens, composición del dataset, uso de RLHF/DPO ni otras técnicas de alineación. Las etiquetas del repositorio ("reasoning", "tool-use", "function-calling", "computer-use", "gui", "safety") indican que el modelo ha sido entrenado o ajustado específicamente para tareas de agentes y control de interfaces, pero no se proporcionan detalles sobre el procedimiento. La cuantización de mradermacher emplea cuantización estática con conversión a GGUF; no se indica si el modelo base soporta decodificación especulativa u optimizaciones similares.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso ("reasoning" según etiquetas del repositorio).
- Uso de herramientas (tool use) y function calling.
- Comportamiento de agente: etiquetado con "agent" y "agent-venus".
- Computer use y control de interfaz gráfica (GUI).
- Multimodal: el repositorio incluye ficheros mmproj, lo que confirma soporte de entrada multimodal (típicamente visión) en su versión GGUF.
- Enfoque en seguridad ("safety" etiqueta).
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Capacidad conversacional multi-turno (etiqueta "conversational").

## Casos de uso

- **Automatización de tareas GUI (computer use)**: el modelo está etiquetado como "computer-use" y "gui", lo que lo hace apto para agentes que interpretan pantallas y generan acciones de ratón/teclado en escritorios o aplicaciones. Usar la cuantización Q4_K_M o Q5_K_M minimiza pérdida de calidad manteniendo la huella de memoria manejable.
- **Agentes de function calling en orquestadores**: su soporte de tool calling permite integrarlo en frameworks de agentes tipo LangGraph, AutoGen o Semantic Kernel para resolver tareas que requieren invocar APIs (consulta de bases de datos, envío de correos, ejecución de scripts) de forma estructurada.
- **Atención al cliente multi-turno**: con soporte conversation y multilingüe (en/zh), puede usarse en cadenas de atención que requieren gestionar diálogos largos y derivar acciones a herramientas. Adecuado por su licencia Apache-2.0, sin restricciones de uso comercial.
- **Despliegue local con llama.cpp u Ollama**: las cuantizaciones Q2_K a Q8_0 están pensadas para ser cargadas en runtimes locales con GPUs de consumo; puede usarse como agente de escritorio personal en un Mac con memoria unificada o en una RTX 4090 (con Q4_K_S o Q3_K_M).
- **Razonamiento en pipelines con salida estructurada**: para tareas como extracción de entidades, resolución de problemas con pasos intermedios o generación de código asistida por herramientas, usando el modo de razonamiento del modelo.
- **Agentes de investigación con tool use**: combinar el modelo con un navegador headless y buscadores como herramientas externas para investigar o resumir información; su etiqueta "agent-venus" sugiere afinidad por razonamiento agéntico.
- **Evaluación y banco de pruebas local de agentes**: por su tamaño (56B parámetros totales) y disponibilidad de cuantizaciones, es útil como comparador en experimentos de evaluación de agentes con licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la cuantización no incluye métricas (MMLU, HumanEval, GSM8K, BFCL, OSWorld, etc.) y el modelo base Arun63/Agent-Venus-35BA3B tampoco aparece con resultados en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia** (según cuantización, fichero GGUF):
  - Q2_K: ~25,7 GB
  - Q3_K_S: ~27,9 GB; Q3_K_M: ~29,6 GB; Q3_K_L: ~31,0 GB
  - IQ4_XS: ~31,8 GB
  - Q4_K_S: ~35,3 GB; Q4_K_M: ~36,7 GB
  - Q5_K_S: ~40,8 GB; Q5_K_M: ~41,6 GB
  - Q6_K: ~51,8 GB
  - Q8_0: ~60,4 GB
  - Más 0,7-1,0 GB adicionales para el mmproj si se usa la entrada multimodal.
- **GPU recomendadas**: A100 40/80 GB, H100 80 GB para las cuantizaciones altas (Q5, Q6, Q8); RTX A6000 48 GB o L40S 48 GB para Q4/Q5; RTX 4090 24 GB puede cargar Q2_K parcialmente o en modo offload (con RAM del sistema), pero queda por debajo de los 25,7 GB del Q2_K en solitario, por lo que habrá que usar memoria compartida o un runtime con offload.
- **Cabe en GPU de consumo**: con RTX 4090 24 GB/RTX 5090 32 GB, la configuración práctica es Q3_K_M o Q4_K_S con offload parcial; en Mac Studio/Ultra con memoria unificada de 64-128 GB, se pueden usar cuantizaciones Q5, Q6 y Q8 con buen rendimiento.
- **Opciones de despliegue**: llama.cpp (el formato GGUF está soportado), Ollama, LM Studio, ktransformers (para MoE en GPU+RAM), y runtimes que soporten GGUF. El etiquetado "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- **Latencia y throughput**: no disponibles. En general, al ser MoE, la latencia depende de cuántos parámetros activos por token tenga el modelo; no se ha publicado esta cifra.

## Comparativa con modelos similares

No se han publicado comparativas en la información proporcionada. Se han listado únicamente los datos del propio modelo; no se dispone de especificaciones ni benchmarks verificables de modelos alternativos de la misma categoría en este material, por lo que no se puede establecer una comparativa rigurosa.

## Limitaciones y advertencias

- **Idiomas limitados**: solo inglés y chino están declarados; no hay soporte explícito de castellano, por lo que el rendimiento en este idioma no está garantizado y será subóptimo.
- **Arquitectura MoE sin detalles**: no se han publicado hiperparámetros del MoE (número de expertos, top-k, capas); esto complica el ajuste fino o la planificación de la inferencia.
- **Contexto no documentado**: no se indica la longitud de contexto máxima, un dato crítico para casos de uso agénticos con historial largo.
- **Multimodalidad confirmada por mmproj pero no detallada**: no se indica qué modalidades concretas (probablemente visión) ni la resolución soportada.
- **Riesgo de alucinación**: como todo LLM, especialmente en tareas de uso de herramientas y control GUI donde las acciones erróneas pueden tener consecuencias; conviene combinarlo con salvaguardas.
- **Cuantización con pérdida**: las cuantizaciones Q2/Q3 pueden degradar notablemente el rendimiento en tareas de razonamiento y agentes; el autor recomienda Q4_K_S/Q4_K_M como "fast, recommended".
- **Tamaño del repositorio**: 413 GB en total, por lo que es necesario descargar solo el fichero que corresponda a la cuantización deseada (no clonar el repositorio completo).
- **Licencia Apache-2.0**: permisiva para uso comercial, pero conviene verificar los términos del modelo base Arun63/Agent-Venus-35BA3B y el cumplimiento de la atribución correspondiente.
- **Sin benchmarks publicados**: cualquier decisión en producción debería ir precedida de una evaluación propia (por ejemplo, BFCL para function calling, OSWorld para computer use).

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Agent-Venus-35BA3B-GGUF
- Modelo base: https://huggingface.co/Arun63/Agent-Venus-35BA3B
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Agent-Venus-35BA3B-i1-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#Agent-Venus-35BA3B-GGUF
- Guía sobre GGUFs: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Reflexiones sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora (nethype): https://www.nethype.de/
- Perfil de nicoboss (proveedor de cómputo para imatrix): https://huggingface.co/nicoboss

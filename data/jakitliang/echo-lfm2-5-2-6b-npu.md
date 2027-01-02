# jakitliang/Echo-LFM2.5-2.6B-NPU

## Resumen

Echo-LFM2.5-2.6B-NPU es una exportación no oficial a OpenVINO del modelo LFM2.5-2.6B de Liquid AI, realizada por el desarrollador jakitliang para su runtime Echo. El objetivo es ejecutar el modelo sobre la NPU integrada de Intel (probada en Intel NPU 3720) en lugar de GPU o CPU, convirtiendo pesos y grafo a OpenVINO IR con estado, y cuantizando a INT4 simétrico con grupo de 128 y respaldo INT8. El modelo tiene 2.600 millones de parámetros en su versión base y está orientado a generación de texto conversacional con razonamiento por defecto.

La relevancia de esta ficha es doble: por un lado, permite evaluar LFM2.5-2.6B como modelo de 2,6B para despliegue en edge; por otro, documenta una receta concreta de cuantización INT4 a OpenVINO para NPU, un objetivo poco cubierto en el ecosistema abierto. El repositorio ocupa 1,5 GB y la exportación se probó con contexto configurado de 32K mediante peticiones cortas, incluyendo streaming de tool calls y resultados de herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base LFM2.5-2.6B); grafo OpenVINO IR con estado |
| Parámetros totales | 2,6 mil millones (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K configurado en la prueba de humo (límite nativo no especificado) |
| Tipos de cuantización | INT4 simétrico, group size 128, respaldo INT8 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other", con limitación de uso comercial) |
| Formato de pesos | OpenVINO IR (grafo y pesos con estado), tokenizer y detokenizer también en IR |

## Arquitectura y entrenamiento

La exportación parte de LiquidAI/LFM2.5-2.6B (revisión 3048f2902ed66200b45e63a9610e026785fc3607). Los pesos y el grafo se convierten a OpenVINO IR con estado (*stateful*), lo que permite mantener el estado de conversación dentro del grafo y evitar el paso manual de caché KV. La cuantización aplicada es simétrica INT4 con tamaño de grupo 128 y respaldo INT8 para las capas o tensores que requieren mayor precisión. El tokenizer y el detokenizer se exportan también a OpenVINO IR, de modo que el pipeline completo puede ejecutarse en el dispositivo sin volver a CPU para el preprocesado.

La plantilla de chat original se incluye sin cambios. El modelo razona por defecto: no dispone de un interruptor nativo para desactivar el razonamiento, aunque el runtime Echo puede omitirlo experimentalmente si el cliente lo desactiva de forma explícita. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento por defecto (etiquetas think en la salida); el runtime puede omitirlo experimentalmente si el cliente lo desactiva.
- Soporte de tool calling y streaming de tool calls, verificado en la prueba de humo junto con resultados de herramientas.
- Integración con el runtime Echo mediante el comando `elm serve lfm2.5:2.6b`.
- Ejecución en Intel NPU mediante OpenVINO GenAI 2026.5.1.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente local en portátiles con NPU Intel: el modelo se ejecuta en la NPU 3720 con cuantización INT4, liberando GPU y CPU y manteniendo el consumo energético bajo para asistentes de escritorio.
- Agentes con tool calling en edge: el soporte verificado de streaming de tool calls permite integrar el modelo en flujos de agentes que llaman a herramientas locales sin depender de la nube.
- Automatización de tareas de oficina con privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para resumir correos, redactar respuestas o extraer datos de documentos sensibles sin enviarlos a servidores externos.
- Chatbot de atención al cliente embebido: con 32K de contexto configurado, puede gestionar conversaciones multi-turno con historial extenso en despliegues on-premise.
- Generación de código asistida en IDE local: el modelo puede completar y explicar fragmentos de código dentro de una extensión que invoque el runtime Echo sobre NPU.
- Prototipado de pipelines OpenVINO: sirve como referencia para equipos que quieran exportar otros modelos a IR con estado y cuantización INT4 para NPU.
- Evaluación de razonamiento en entornos con recursos limitados: al razonar por defecto y poder omitirse el razonamiento de forma experimental, permite comparar calidad y latencia en tareas de lógica y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 1,5 GB; con cuantización INT4 y respaldo INT8, el modelo cabe holgadamente en memoria de un sistema con NPU Intel.
- GPU recomendadas: no aplica como requisito principal; el destino es Intel NPU 3720. Puede ejecutarse en CPU o GPU compatibles con OpenVINO, aunque no se detallan requisitos.
- Cabe en GPU de consumo: sí, por tamaño (2,6B en INT4), aunque la exportación está optimizada para NPU y no para GPU de consumo.
- Opciones de despliegue: runtime Echo con OpenVINO GenAI 2026.5.1; OpenVINO IR es compatible con el stack de OpenVINO, aunque no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que la prueba de humo se realizó con peticiones cortas a 32K de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Echo-LFM2.5-2.6B-NPU | 2,6B | 32K configurado | OpenVINO IR INT4 | LFM Open License v1.0 | Hugging Face (repo de terceros) |
| LiquidAI/LFM2.5-2.6B | 2,6B | no disponible | safetensors (original) | LFM Open License v1.0 | Hugging Face (oficial) |
| Alternativas de 2-3B en INT4 para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base oficial de Liquid AI: misma arquitectura y licencia, pero la exportación de jakitliang añade cuantización INT4 y grafo OpenVINO con estado para NPU. No se han identificado en la información disponible otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Exportación no oficial: no está mantenida por Liquid AI y puede divergir del modelo base.
- Licencia LFM Open License v1.0 con limitación de uso comercial: es necesario revisar el archivo LICENSE antes de cualquier despliegue comercial; la licencia del software Echo no cubre los archivos del modelo.
- El modelo razona por defecto y no tiene interruptor nativo para desactivarlo; la omisión del razonamiento en Echo es experimental.
- La prueba de humo se realizó con peticiones cortas a 32K de contexto, por lo que el comportamiento en contextos largos reales no está validado.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Riesgo de alucinación inherente a modelos de 2,6B; no hay benchmarks publicados que permitan acotarlo.
- Dependencia de OpenVINO GenAI 2026.5.1 e Intel NPU 3720 para el funcionamiento verificado.
- Sin descargas ni valoraciones en el repositorio en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jakitliang/Echo-LFM2.5-2.6B-NPU
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/tree/3048f2902ed66200b45e63a9610e026785fc3607
- Runtime Echo: https://github.com/jakitliang/echo

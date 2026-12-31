# lm-kit/minicpm-o-5.5-lmk

## Resumen

MiniCPM-o 5.5 lmk es el paquete de cuantizacion GGUF y archivo LMK publicado por LM-Kit para ejecutar el modelo MiniCPM-o 5.5 de OpenBMB en el runtime LM-Kit (.NET). Se trata de un modelo multimodal de tipo imagen-texto-a-texto con un decodificador mixto de expertos (MoE) de 35B parametros totales y 3B parametros activos, acompanado de un proyector visual en precision F16, distribuido en un archivo de 22,3 GB (20,7 GiB).

El modelo resuelve dos necesidades practicas: la lectura y comprension de imagenes y documentos en aplicaciones conversacionales, y la llamada de herramientas (tool calling) en flujos de agente. Su relevancia actual radica en que sustituye en el catalogo de LM-Kit a MiniCPM-o 2.6 y 4.5 con pesos identicos byte a byte a la revision oficial de OpenBMB, manteniendo una ventana de contexto maxima de 262.144 tokens y una licencia Apache 2.0 que permite uso comercial.

El repositorio incluye el archivo listo para cargar, el GGUF del decodificador MoE en cuantizacion Q4_K_M y el codificador y proyector de vision en F16. La ruta de audio y sintesis de voz no esta incluida en este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) sobre transformer, multimodal imagen-texto-a-texto |
| Parametros totales | 34.659.988.096 (aproximadamente 35B) |
| Parametros activos | 3B (modelo 35B-A3B) |
| Longitud de contexto | 262.144 tokens maximos |
| Tipos de cuantizacion | Q4_K_M para el decodificador; F16 para el proyector visual |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y LMK (archivo LM-Kit listo para cargar) |
| Taman del repo | 44,5 GB |
| Descarga principal | 22,3 GB (20,7 GiB) |
| Modelo base | openbmb/MiniCPM-o-5_5-gguf |
| Biblioteca | lm-kit |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un decodificador de mezcla de expertos (MoE) de 35B parametros totales con 3B parametros activos por token, combinado con un codificador visual y proyector de F16 que habilita el procesamiento de imagenes. El paquete LM-Kit proporciona en tiempo de carga las coordenadas de imagen compartidas y el orden de posiciones rotatorias requeridos por el modelo, de modo que los GGUF son compatibles byte a byte con la revision publicada por OpenBMB (002d2dcc2976b2a8619b6ee9d8fd6e9898a9557b).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card documenta el soporte de un modo de razonamiento (thinking) activable en LM-Kit mediante `ReasoningLevel.High`, y recomienda los ajustes de muestreo de OpenBMB: temperatura 0,6, top-p 0,95 y top-k 20. No se describen innovaciones como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con gestion de historial de chat.
- Comprension y transcripcion de imagenes y documentos (pipeline image-text-to-text): lectura de paginas, preguntas sobre imagenes y extraccion literal de texto.
- Tool calling y function calling desde la conversacion.
- Modo de razonamiento opcional (thinking) controlado por nivel (`ReasoningLevel.None` o `ReasoningLevel.High`).
- Ventana de contexto de hasta 262.144 tokens para documentos extensos y conversaciones largas.
- Compatibilidad con endpoints tipo OpenAI segun las etiquetas del repositorio (`endpoints_compatible`).
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo sostiene conversaciones multi-turno con historial y puede invocar herramientas (consultas de pedidos, devoluciones) gracias al soporte de tool calling, con un contexto de hasta 262.144 tokens que permite arrastrar sesiones largas.
- Digitalizacion y extraccion de documentos: a partir de imagenes de paginas, el modelo transcribe lineas y responde preguntas sobre el contenido, adecuado para pipelines de carga de facturas o formularios escaneados.
- Asistencia a usuarios sobre imagenes: los usuarios suben capturas o fotos y el modelo responde preguntas concretas canalizando la imagen al proyector F16 y generando texto con el decodificador MoE.
- Agentes con herramientas en aplicaciones .NET: con LM-Kit.NET se integra `MultiTurnConversation` y la llamada a funciones desde el chat, util para automatizar tareas internas con un SDK unico.
- Analisis de documentos largos: la ventana de 262.144 tokens permite resumir y consultar manuales o informes extensos combinando texto e imagenes de paginas.
- Prototipado en equipos con restricciones de memoria: al activar solo 3B parametros por token, el modelo es viable en GPUs de gama alta de consumo usando Q4_K_M, frente a modelos densos de tamanos equivalentes.
- Generacion de codigo y respuestas tecnicas en entornos conversacionales, con razonamiento activable cuando se requieren pasos intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete Q4_K_M ocupa 20,7 GiB en disco (archivo de 22,3 GB); a esto hay que sumar memoria para el codificador de imagenes, el contexto y los buffers de trabajo. Con contexto reducido (por ejemplo 4.096 tokens) la huella se mantiene cerca del tamano del archivo; con contexto de 262.144 tokens las necesidades de memoria crecen de forma significativa.
- GPU recomendadas: no disponible en la informacion; por capacidad de memoria, se requiere una GPU con al menos ~24 GB de VRAM para el archivo completo sin offload.
- GPU de consumo: con 20,7 GiB de pesos en Q4_K_M no cabe en GPUs consumer de 8, 12 o 16 GB sin descarga parcial a RAM; solo cabe entera en tarjetas de 24 GB o superiores (p. ej. clases RTX 4090) asumiendo margen limitado para contexto.
- Opciones de despliegue: runtime LM-Kit (.NET) con el archivo LMK; GGUF compatible con runtimes de GGUF como llama.cpp y Ollama; el repositorio figura como compatible con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-o 5.5 (lm-kit GGUF/LMK) | 35B totales, 3B activos | 262.144 | Apache 2.0 | Este repositorio |
| MiniCPM-o 5.5 (OpenBMB) | 35B-A3B | 262.144 | Apache 2.0 | GGUF oficial en OpenBMB |
| MiniCPM-o 4.5 | no disponible | no disponible | no disponible | Catalogo LM-Kit |
| MiniCPM-o 2.6 | no disponible | no disponible | no disponible | Catalogo LM-Kit |

La diferencia clave frente al repositorio oficial de OpenBMB es el empaquetado: LM-Kit anade el archivo .lmk listo para cargar y la gestion de coordenadas de imagen y posiciones rotatorias en tiempo de carga, con los GGUF identicos byte a byte. No se dispone de datos de rendimiento comparativo entre versiones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; debe evaluarse antes de su uso en produccion.
- Riesgo de alucinacion: es un modelo generativo de texto sin garantias de veracidad; las transcripciones de imagenes y las respuestas sobre documentos deben verificarse cuando la exactitud sea critica.
- Cobertura funcional parcial: la ruta de texto y vision esta cubierta, pero la entrada de audio, la sintesis de voz y la conversacion full-duplex exigen el runtime y los componentes de audio de OpenBMB y no funcionan en este paquete LMK.
- Contexto: aunque el maximo es 262.144 tokens, la propia documentacion recomienda empezar con un contexto corto e incrementarlo segun necesidad, por consumo de memoria y calidad.
- Idioma: no se detallan los idiomas soportados; el comportamiento en espanol de Espana no esta verificado por el autor.
- Licencia: Apache 2.0 permite uso comercial; es necesario mantener la atribucion segun NOTICE.txt.
- Producible en produccion: requiere ~20,7 GiB para el archivo mas memoria adicional para el codificador visual, contexto y buffers; el SHA-256 del archivo LMK es cb75953659ad7f0d04635749af0d8a4ff2b49598df0dba871596bb770a7ec573 y conviene verificarlo tras la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lm-kit/minicpm-o-5.5-lmk
- Archivo LMK: https://huggingface.co/lm-kit/minicpm-o-5.5-lmk/resolve/main/minicpm-o-5.5-Q4_K_M.lmk
- Modelo base GGUF: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Revision oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf/tree/002d2dcc2976b2a8619b6ee9d8fd6e9898a9557b
- Modelo MiniCPM-o 5.5 (OpenBMB): https://huggingface.co/openbmb/MiniCPM-o-5_5
- Configuracion de generacion de OpenBMB: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/360ce87c6f5b6d88a0744d1cf1c5e267f2ca91be/generation_config.json
- Licencia: https://huggingface.co/lm-kit/minicpm-o-5.5-lmk/blob/main/LICENSE
- NOTICE: https://huggingface.co/lm-kit/minicpm-o-5.5-lmk/blob/main/NOTICE.txt

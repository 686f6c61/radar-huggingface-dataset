# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF es una redistribucion en formato GGUF, generada por mradermacher, del modelo Muse-Glimmer-1.5-30B en su variante Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster. Se trata de un modelo de lenguaje conversacional de aproximadamente 27.850 millones de parametros orientado a rol ("roleplay") y a tareas de Game Master en juegos de rol de mesa, con un ajuste "uncensored" que relaja los filtros de contenido del modelo base.

La publicacion es relevante para desarrolladores que necesitan ejecutar el modelo localmente con llama.cpp u otros motores compatibles con GGUF, ya que el repositorio incluye cuantizaciones ponderadas con imatrix que cubren un rango amplio de niveles de compresion (desde Q2_K_S e IQ1_S hasta Q6_K), lo que permite ajustar el consumo de VRAM y RAM segun el hardware disponible. El peso completo del repositorio es de 39,7 GB.

El modelo no dispone de model card detallada en la informacion proporcionada: no se especifican licencia, idiomas soportados ni el pipeline exacto. Los metadatos del Hub indican una arquitectura de transformer densa con 27.854.794.240 parametros en los pesos completos y la etiqueta "conversational", pero el resto de detalles tecnicos deben consultarse en el repositorio del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla en la informacion disponible) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; el nombre indica 30B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K_S, Q2_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (conversion type: hf; version de cuantizacion 2; output_tensor_quantised: 1) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna, los datos de entrenamiento ni si hubo fases de RLHF, DPO u otras tecnicas de alineacion. Los metadatos del Hub confirman una arquitectura de transformer densa con 27.854.794.240 parametros totales en los pesos completos, y el pipeline etiquetado como "conversational".

La variante publicada por mradermacher es una cuantizacion del modelo original Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster, realizada mediante cuantizacion ponderada con imatrix (importancia de activaciones). El repositorio incluye multiples niveles de cuantizacion generados con la herramienta de cuantizacion de GGUF (quantize_version 2) y un tensor de salida cuantizado (output_tensor_quantised: 1). No se dispone de informacion adicional sobre el dataset de entrenamiento del modelo base ni sobre el proceso de ajuste "uncensored".

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, en otros idiomas (los idiomas no se detallan en la informacion disponible).
- Roleplay y simulacion de personajes, segun el nombre del modelo ("RPG-GameMaster").
- Tareas de Game Master y direccion de partidas de rol de mesa.
- Conversacion multi-turno en el contexto que permita la ventana del modelo (no disponible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo "thinking": no disponible.

## Casos de uso

- Simulacion de Game Master en partidas de rol de mesa: el modelo, por su nombre y ajuste, esta disenado para narrar escenas, encarnar personajes no jugadores y gestionar reglas de forma conversacional.
- Roleplay conversacional: permite mantener interacciones prolongadas con personajes consistentes, aprovechando el ajuste "uncensored" para reducir rechazos en tematicas creativas o adultas.
- Generacion narrativa y escritura creativa: util para producir ficcion, dialogos y tramas en un estilo conversacional natural.
- Prototipado de asistentes virtuales de caracter ludico: se puede integrar en interfaces de chat o bots de Discord/Telegram para experiencias de juego interactivo.
- Generacion de contenido para juegos de rol digitales: ampliacion de descripciones, encuentros y respuestas aleatorias en motores de juego.
- Investigacion sobre modelos "uncensored": util para estudiar comportamiento, sesgos y seguridad en modelos con filtros relajados, ejecutandose localmente con llama.cpp.
- Despliegue local en entornos con recursos limitados: las multiples cuantizaciones (desde IQ1_S hasta Q6_K) permiten ejecutar el modelo en una amplia gama de hardware, desde GPUs de consumo hasta servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. Un modelo de 27,85B parametros en Q4_K_M ocupa aproximadamente 17-19 GB; en Q5_K_M aproximadamente 21-24 GB; en Q6_K alrededor de 25-28 GB. Las cuantizaciones bajas (Q2_K, IQ2_M) pueden situarse en el rango de 10-13 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores se recomiendan GPUs con 24 GB o mas de VRAM (RTX 4090, RTX 3090, A6000, A100, H100). Para cuantizaciones bajas son posibles GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) con posible offload de capas a CPU.
- Cabe en consumer GPU: si, en tarjetas con 16 GB o mas usando cuantizaciones bajas/medias y configurando offload parcial de capas a RAM.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (con soporte GGUF limitado). La etiqueta endpoints_compatible sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF (este modelo) | 27,85B (metadatos) | no disponible | no disponible | no disponible | Hugging Face |
| Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster (modelo base) | 27,85B | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de rol/GM de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; el ajuste "uncensored" suele implicar una reduccion de los filtros de seguridad, con riesgo de generar contenido inapropiado.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; al ser un modelo conversacional de 27,85B sin benchmarks publicados, debe validarse en el caso de uso concreto.
- Limitaciones de contexto o idioma: no se especifican; no se dispone de datos sobre la ventana de contexto ni sobre los idiomas soportados.
- Restricciones de licencia para uso comercial: licencia "no disponible" en la informacion proporcionada; debe verificarse en el repositorio del modelo original antes de cualquier uso comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la informacion, por lo que carece de validacion comunitaria; la model card no contiene detalles tecnicos. Las cuantizaciones bajas (IQ1_S, IQ2_XXS) pueden degradar significativamente la calidad de generacion.
- La cuantizacion imatrix requiere unos datos de calibracion; no se detalla el dataset usado, lo que puede afectar a la calidad en tareas especificas no cubiertas por la calibracion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Herramienta de cuantizacion GGUF: no se proporciona enlace en la informacion disponible
- Papers, blogs, repos y demos: no disponibles en la informacion proporcionada

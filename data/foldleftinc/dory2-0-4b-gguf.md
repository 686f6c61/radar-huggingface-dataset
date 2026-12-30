# foldleftinc/Dory2.0-4B-GGUF

## Resumen

Dory2.0-4B-GGUF es un conjunto de cuantizaciones GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B, un modelo de generacion de texto de 4.116.202.816 parametros (aproximadamente 4,1 mil millones) publicado originalmente por NVIDIA en su variante BF16. Esta ficha corresponde a la republicacion no oficial realizada por el usuario foldleftinc, que aplica `llama-quantize` sobre los pesos BF16 de NVIDIA para ofrecer tres niveles de cuantizacion listos para inferencia en CPU y GPU con llama.cpp.

El interes practico del modelo reside en su tamano contenido (4,1 B de parametros) combinado con un formato GGUF reproducible: los ficheros Q3_K_M (2,19 GB), Q4_K_M (2,69 GB) y Q6_K (3,39 GB) permiten desplegar un modelo conversacional en hardware de consumo, algo relevante cuando se busca una alternativa local a modelos de 7-8 B con requisitos de VRAM mas bajos. El repositorio incluye los hashes SHA-256 de cada fichero y del tokenizador, de modo que la integridad de la descarga puede verificarse.

El modelo esta etiquetado como conversacional (`conversational`), orientado a generacion de texto, con soporte declarado unicamente para ingles y licencia OpenMDW 1.1, la misma que el original de NVIDIA. El repositorio acumula 4.212 descargas y 2 likes desde su creacion el 24 de diciembre de 2026, lo que indica una adopcion inicial moderada pero consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada; modelo base NVIDIA-Nemotron-Labs-Dory2.0-4B |
| Parametros totales | 4.116.202.816 (aproximadamente 4,1 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q6_K (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (con `.tokenizer.json` por fichero) |

Detalle de los ficheros publicados:

| Fichero | Cuantizacion | Tamano | SHA-256 |
|---|---|---:|---|
| `Dory2.0-4B-Q3_K_M.gguf` | Q3_K_M | 2,19 GB | `c8ab367197d66f4cd08fe68508fdeb4a4eb8eac9a1d611fbf050ea28dc72fde4` |
| `Dory2.0-4B-Q4_K_M.gguf` | Q4_K_M | 2,69 GB | `33983d7eaee7fb9617af05f98b6cad81e636153d6cb4bd12c90c115f014ddd99` |
| `Dory2.0-4B-Q6_K.gguf` | Q6_K | 3,39 GB | `7abb2594ae1c919ce3d77db61412efee3bc1c7b6a87214c077bdc410a6de4356` |

El tokenizador es el original de NVIDIA, sin modificaciones, con SHA-256 `623c34567aebb18582765289fbe23d901c62704d6518d71866e0e58db892b5b7`. El tamano total del repositorio es de 8,3 GB.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en los materiales disponibles: no se detalla si se trata de un transformer denso, un modelo hibrido o una variante MoE, ni se especifican datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineacion). El identificador del modelo base (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`) sugiere que forma parte de la familia Nemotron de NVIDIA, pero la ficha de esta cuantizacion no aporta detalles arquitectonicos adicionales.

En cuanto al proceso de cuantizacion, si esta documentado con precision: se parte del fichero `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.gguf` de NVIDIA (SHA-256 `9cbc59e3100d768affe4372fb0cc5cbc2ed28c3e19529171aadd254f344ccd17`) y se aplica `llama-quantize` del fork `github.com/shan18/llama.cpp`, en el commit `c7a2009584dce855eb7dece379010e89f1ceb521`, que es el fork que la propia pagina de NVIDIA nombra para Dory. Las tres cuantizaciones se generan con los comandos `llama-quantize <origen> <destino> Q3_K_M`, `Q4_K_M` y `Q6_K` respectivamente. El autor senala que los mismos pasos producen los mismos ficheros, de modo que la reproducibilidad es verificable.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Inferencia local en formato GGUF compatible con llama.cpp y ecosistema derivado (Ollama, llama-cpp-python, LM Studio, entre otros).
- Tres niveles de compromiso entre tamano y fidelidad numerica: Q3_K_M para entornos muy restringidos, Q4_K_M como opcion equilibrada y Q6_K para mayor fidelidad.
- Integracion con endpoints compatibles, segun la etiqueta `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos; no se declaran otros idiomas.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en ingles: con 4,1 B de parametros y cuantizacion Q4_K_M (2,69 GB), el modelo puede ejecutarse en un portatil con 8 GB de RAM sin GPU dedicada, sirviendo como asistente personal o chatbot de escritorio que no envia datos a la nube.
- Generacion de texto en aplicaciones de escritorio con requisitos de privacidad: al ser un GGUF ejecutable con llama.cpp, puede embeberse en herramientas ofimaticas o IDE locales que redacten resumenes, correos o documentacion sin conexion externa.
- Clasificacion y etiquetado de texto en lotes: la version Q3_K_M (2,19 GB) permite procesar volumenes moderados en CPU, adecuada para tareas de moderacion, categorizacion o extraccion de campos en ingles dentro de pipelines internos.
- Prototipado rapido de aplicaciones de IA generativa: investigadores y desarrolladores pueden validar prompts y flujos conversacionales con un modelo de 4 B antes de migrar a un modelo mayor, usando Q4_K_M como punto de partida razonable.
- Despliegue en entornos con GPU de gama media o integrada: la Q6_K (3,39 GB) cabe en GPUs con 6-8 GB de VRAM y ofrece mayor fidelidad numerica para tareas donde la coherencia del texto importa mas que la velocidad.
- Educacion y experimentacion con cuantizacion: el repositorio documenta de forma reproducible el proceso de llama-quantize con hashes y comandos, lo que lo convierte en material didactico para estudiar como afecta cada nivel de cuantizacion al modelo.
- Inferencia en servidores sin acelerador: al no requerir GPU, puede desplegarse en contenedores CPU-only para servicios de baja concurrencia donde el coste de una GPU no se justifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card de esta cuantizacion ni los metadatos del Hub incluyen metricas de MMLU, HumanEval, GSM8K u otras evaluaciones, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q3_K_M aproximadamente 2,2 GB de pesos (mas overhead de contexto, del orden de 2,5-3 GB en total); Q4_K_M aproximadamente 2,7 GB de pesos (3-3,5 GB en total); Q6_K aproximadamente 3,4 GB de pesos (3,7-4,2 GB en total). Estas cifras son estimaciones basadas en el tamano de los ficheros, no datos publicados por el autor.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamano, el modelo es apto para GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070 y superiores; en gama profesional, cualquier A100, H100, L40S o similar lo ejecuta con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM para las versiones Q3_K_M y Q4_K_M, y con 6 GB o mas para Q6_K. Tambien es viable en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (herramienta de referencia del propio repositorio), Ollama, llama-cpp-python, LM Studio y servidores compatibles con GGUF. vLLM y TGI no son compatibles de forma nativa con GGUF en la mayoria de configuraciones.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa cuantitativa fiable con alternativas de la misma categoria. La siguiente tabla recoge unicamente los datos verificables de esta publicacion y deja como no disponible el resto de comparaciones.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-GGUF (foldleftinc) | 4,1 B | No disponible | GGUF (Q3_K_M, Q4_K_M, Q6_K) | OpenMDW 1.1 | Cuantizacion no oficial de NVIDIA |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4,1 B | No disponible | GGUF BF16 | OpenMDW 1.1 | Original de NVIDIA, fuente de esta cuantizacion |
| Alternativas de ~4 B en GGUF | No disponible | No disponible | GGUF | Variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Esta publicacion no es una version oficial de NVIDIA: es una cuantizacion realizada por un tercero (foldleftinc). Para uso en produccion conviene contrastar con la publicacion original de NVIDIA.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- La longitud de contexto no esta especificada, por lo que no puede planificarse su uso en tareas que requieran ventanas largas sin verificarlo en la ficha del modelo base.
- Las cuantizaciones de 3 y 4 bits introducen perdida de calidad numerica respecto al BF16 original; Q3_K_M es el nivel con mayor riesgo de degradacion en tareas de razonamiento o generacion de codigo.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion ni evaluaciones de fiabilidad, por lo que debe tratarse como un modelo de proposito general sin garantias de exactitud.
- Sesgos conocidos: no disponible; no se han publicado analisis de sesgos.
- Licencia OpenMDW 1.1: es la licencia establecida por NVIDIA para el modelo original; conviene revisar sus terminos antes de un uso comercial, ya que es una licencia especifica de NVIDIA y no una licencia permisiva generica como Apache 2.0 o MIT.
- No se ofrecen garantias de rendimiento en tool calling, agentes o razonamiento multi-paso, ya que estas capacidades no aparecen documentadas.
- El repositorio incluye hashes SHA-256 de cada fichero y del tokenizador; se recomienda verificarlos tras la descarga para descartar ficheros corruptos o manipulados.

## Enlaces

- Pagina de Hugging Face: https://huggingface.co/foldleftinc/Dory2.0-4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Fork de llama.cpp citado por NVIDIA para Dory: https://github.com/shan18/llama.cpp

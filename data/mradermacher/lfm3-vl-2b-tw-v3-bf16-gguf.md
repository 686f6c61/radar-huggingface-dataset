# mradermacher/LFM3-VL-2B-TW-v3-BF16-GGUF

## Resumen

LFM3-VL-2B-TW-v3-BF16-GGUF es una cuantizacion en formato GGUF del modelo vision-lenguaje LFM3-VL-2B-TW-v3-BF16, publicado por el usuario mradermacher. El modelo original, desarrollado por justin0711, parte de la familia LFM3 de Liquid AI y ha sido adaptado al chino tradicional de Taiwan mediante un ajuste fino con LoRA fusionado. Se trata de un modelo de 1.728.801.600 parametros (aproximadamente 1,7 mil millones) que combina capacidades de procesamiento de imagen y texto, orientado a tareas de tool calling y RAG en entornos zh-TW.

La relevancia de esta publicacion radica en que ofrece una version cuantizada y lista para desplegar en infraestructura modesta mediante llama.cpp u otros motores compatibles con GGUF. El repositorio incluye un conjunto completo de cuantizaciones estaticas, desde Q2_K hasta f16, ademas de los ficheros mmproj necesarios para el procesamiento multimodal. Al estar construido sobre la licencia LFM 1.0, su uso comercial queda sujeto a las condiciones de dicha licencia.

El modelo esta pensado para desarrolladores que necesitan un sistema vision-lenguaje ligero, con soporte de chino tradicional e ingles, que pueda ejecutarse en GPU de consumo y que incorpore capacidades de invocacion de herramientas y generacion aumentada por recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (LFM3-VL), adaptado con LoRA fusionado |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mmproj-Q8_0, mmproj-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh (chino tradicional, zh-TW), en |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un LFM3-VL, es decir, un transformer multimodal de la familia LFM3 de Liquid AI que incorpora un codificador visual para procesar imagenes junto con el decodificador de lenguaje. La variante TW-v3 ha sido sometida a un ajuste fino especifico para chino tradicional de Taiwan, empleando LoRA que posteriormente se fusiono en los pesos finales (de ahi la etiqueta lora-merged y el sufijo BF16). El resultado es un unico conjunto de pesos en bfloat16 listo para su cuantizacion.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. Las etiquetas del repositorio indican soporte para tool calling y RAG, lo que sugiere que el ajuste incluyo datos orientados a esas capacidades, pero no se especifican los detalles del proceso.

## Capacidades

- Generacion de texto conversacional en chino tradicional e ingles.
- Procesamiento de imagenes (vision-lenguaje) mediante los ficheros mmproj incluidos.
- Soporte de tool calling / function calling, segun las etiquetas del repositorio.
- Capacidades orientadas a RAG (generacion aumentada por recuperacion).
- Razonamiento multi-turno en formato conversacional.
- Adaptacion especifica al chino tradicional de Taiwan (zh-TW).
- No se ha documentado un modo de razonamiento extendido (thinking mode) ni capacidades de audio.

## Casos de uso

- Atencion al cliente en Taiwan: el modelo puede gestionar conversaciones multi-turno en chino tradicional, un requisito frecuente en empresas taiwanesas que necesitan un asistente local sin depender de APIs externas.
- Extraccion de informacion de documentos con imagenes: gracias a su componente visual, puede procesar capturas, formularios escaneados o graficos y devolver texto estructurado en zh-TW o en.
- Pipelines de RAG en entornos con recursos limitados: su tamano de 1,7 mil millones de parametros permite ejecutarlo en GPU de consumo junto con un motor de recuperacion, manteniendo latencias bajas.
- Invocacion de herramientas en agentes ligeros: el soporte de tool calling permite integrarlo en flujos donde el modelo decide que funcion externa llamar (busquedas, calculos, consultas a bases de datos).
- Clasificacion y etiquetado multimodal: puede analizar imagenes y asignar categorias o descripciones en chino tradicional para sistemas de moderacion o catalogacion.
- Prototipado rapido en local: al estar disponible en GGUF, se puede probar con llama.cpp u Ollama en un portatil con GPU modesta antes de escalar a produccion.
- Traduccion asistida zh-TW / en en contextos donde se requiere terminologia local de Taiwan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M, en torno a 1,5 GB con Q6_K y cerca de 2 GB con Q8_0; el f16 requiere unos 3,6 GB. Hay que sumar el fichero mmproj (0,3 GB en Q8_0 o 0,5 GB en f16) para el procesamiento de imagenes.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para las cuantizaciones bajas; una RTX 3060, RTX 4060 o superior ofrece margen holgado.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4-6 GB de VRAM, e incluso en CPU con llama.cpp usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 1,7 mil millones de parametros, se espera una latencia baja en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-TW-v3-BF16-GGUF (este) | 1,73 B | no disponible | lfm1.0 | GGUF | Vision-lenguaje, zh-TW, tool calling |
| Modelo base justin0711/LFM3-VL-2B-TW-v3-BF16 | 1,73 B | no disponible | lfm1.0 | safetensors | Version sin cuantizar del mismo modelo |
| Alternativas de la familia LFM3 | no disponible | no disponible | lfm1.0 | varios | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar ajustado especificamente para chino tradicional de Taiwan, puede presentar un sesgo regional en vocabulario y referencias culturales.
- Riesgo de alucinacion: inherente a los modelos de 1,7 mil millones de parametros; la capacidad de razonamiento y verificacion factica es limitada en comparacion con modelos de mayor tamano.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide garantizar ventanas largas para RAG con muchos documentos.
- Limitaciones de idioma: solo se declaran zh y en; el rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- Restricciones de licencia: la licencia lfm1.0 (other) puede imponer condiciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base antes de desplegarlo en produccion.
- Caveat de produccion: las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para tareas sensibles.
- El modelo es una cuantizacion de terceros (mradermacher), no una publicacion oficial de Liquid AI; la responsabilidad sobre el ajuste recae en el autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-VL-2B-TW-v3-BF16-GGUF
- Modelo base: https://huggingface.co/justin0711/LFM3-VL-2B-TW-v3-BF16
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#LFM3-VL-2B-TW-v3-BF16-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

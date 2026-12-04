# mradermacher/Caption3o-XL-2B-Qwen2VL-GGUF

## Resumen

Caption3o-XL-2B-Qwen2VL es un modelo de generacion de subtitulos (image captioning) construido sobre la arquitectura Qwen2-VL, desarrollado originalmente por prithivMLmods y publicado como pesos completos en Hugging Face. Esta ficha concreta corresponde a la version cuantizada en formato GGUF elaborada por mradermacher, un conocido publicador de cuantizaciones para llama.cpp. El modelo cuenta con aproximadamente 1.540 millones de parametros (1.543.714.304 segun los safetensors del modelo base) y esta disenado para tareas de descripcion de imagenes, incluyendo captions cortos y largos.

La relevancia de esta version GGUF radica en que permite ejecutar un modelo multimodal de vision-lenguaje en hardware de consumo, con cuantizaciones que van desde 0,8 GB (Q2_K) hasta 3,2 GB (f16), ademas de un fichero mmproj separado que aporta el codificador visual. Al estar licenciado bajo Apache 2.0, es apto para uso comercial sin restricciones adicionales.

El modelo esta entrenado exclusivamente en ingles y su proposito es la generacion de descripciones textuales de imagenes, no un uso general de chat o razonamiento. No se dispone de informacion publica sobre la longitud de contexto, el numero de tokens de entrenamiento ni los detalles del proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2-VL (vision-lenguaje) |
| Parametros totales | 1.543.714.304 (aprox. 1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Caption3o-XL-2B-Qwen2VL, que parte de la arquitectura Qwen2-VL: un transformer multimodal que combina un codificador visual con un modelo de lenguaje. Esta version GGUF incluye ficheros separados de tipo mmproj (multi-modal projector) en Q8_0 y f16, necesarios para procesar las imagenes de entrada junto con los pesos del lenguaje.

Los datasets empleados en el ajuste del modelo base, segun los metadatos, son Caption3o-XL-v4, Caption3o-Opt-v3-Tiny, Caption3o-LongCap-v4 y Caption3o-Opt-v3, todos ellos orientados a la generacion de subtitulos. No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta version cuantizada no aporta detalles adicionales sobre el entrenamiento, limitandose a documentar el proceso de cuantizacion.

## Capacidades

- Generacion de subtitulos de imagenes (image captioning) en ingles, tanto descripciones cortas como largas.
- Procesamiento multimodal vision-lenguaje mediante el fichero mmproj.
- Generacion de texto condicionada por imagen.
- Soporte de conversacion multi-turno segun el tag conversational del repositorio.
- Compatibilidad con text-generation-inference (TGI) segun los tags.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion automatica de texto alternativo (alt text) para imagenes en sitios web y aplicaciones de accesibilidad: el modelo puede producir descripciones en ingles de forma local y sin coste por inferencia, adecuado para catalogos de imagenes a gran escala.
- Etiquetado de datasets de vision por computador: util para preanotar imagenes con descripciones textuales antes de un entrenamiento supervisado, reduciendo el trabajo manual de anotacion.
- Indexacion y busqueda semantica de imagenes: generar captions que se almacenen junto a los embeddings visuales para permitir busquedas por texto en bibliotecas de fotos o archivos multimedia.
- Moderacion y clasificacion de contenido visual asistida: las descripciones generadas pueden alimentar pipelines de revision que detecten contenido inapropiado a partir del texto.
- Prototipado de aplicaciones multimodales en hardware de consumo: gracias a las cuantizaciones de 1 GB, se puede desplegar en portatiles con GPU modesta para experimentar con pipelines de vision-lenguaje.
- Generacion de descripciones para herramientas de gestion de activos digitales (DAM): automatizar metadatos descriptivos de imagenes corporativas para mejorar su organizacion y recuperacion.
- Educacion y demostraciones: servir como ejemplo didactico de un modelo VLM pequeno y de codigo abierto para cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M, 1,4 GB con Q6_K y 1,7 GB con Q8_0, a los que se suma el fichero mmproj (0,8 GB en Q8_0 o 1,4 GB en f16) para el procesamiento visual.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar las cuantizaciones mas pequenas; una RTX 3060, RTX 4060 o superior ofrece margen comodo. Para despliegues de mayor throughput, A100 o H100 no son necesarias dado el reducido tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), text-generation-inference (segun tags) y otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Caption3o-XL-2B-Qwen2VL (este, GGUF) | 1,54 B | no disponible | Apache 2.0 | GGUF | Especializado en captioning, solo ingles |
| Qwen2-VL-2B-Instruct | aprox. 2 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo general vision-lenguaje, multilingue |
| SmolVLM (variantes ~2B) | aprox. 2 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | VLM compacto para hardware limitado |

La comparacion se basa en la categoria (VLM de aproximadamente 2 B); no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: las descripciones en otros idiomas, incluido el castellano, pueden ser de baja calidad o incorrectas.
- Riesgo de alucinacion: como todo modelo generativo, puede describir objetos o escenas que no estan presentes en la imagen.
- No es un modelo de chat general: su uso esta orientado a captioning y generacion de texto condicionada por imagen; el rendimiento en tareas de razonamiento o codigo no esta documentado.
- Longitud de contexto no disponible: se desconoce el limite maximo de tokens, lo que dificulta planificar conversaciones largas o imagenes de alta resolucion.
- Calidad variable segun cuantizacion: las versiones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Requiere gestionar dos ficheros (pesos del lenguaje y mmproj) en el despliegue con llama.cpp.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base original.
- Sin datos de benchmarks publicos: no es posible evaluar su rendimiento frente a alternativas con cifras objetivas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Caption3o-XL-2B-Qwen2VL-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Caption3o-XL-2B-Qwen2VL
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Caption3o-XL-2B-Qwen2VL-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Caption3o-XL-2B-Qwen2VL-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

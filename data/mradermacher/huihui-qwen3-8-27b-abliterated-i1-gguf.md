# mradermacher/Huihui-Qwen3.8-27B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-i1-GGUF es una cuantizacion GGUF del modelo Huihui-Qwen3.8-27B-abliterated, publicada por mradermacher. Se trata de una variante "abliterated" (sin censura, con las direcciones de rechazo suprimidas) del modelo Qwen3 de 27B de Alibaba, adaptada por huihui-ai y posteriormente cuantizada con metodos de imatrix para su uso en llama.cpp y entornos compatibles con GGUF.

El modelo base cuenta con 27.320.697.856 parametros y una licencia Apache 2.0, lo que permite uso comercial. La cuantizacion i1 (imatrix) ofrece una amplia gama de niveles de compresion, desde IQ1_S (8,3 GB) hasta Q6_K (22,5 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores con multiples aceleradores.

La relevancia de esta ficha radica en que combina un modelo de gran tamano con la posibilidad de ejecutarse localmente gracias a la cuantizacion, y en que la variante abliterated elimina los mecanismos de rechazo del modelo original, algo que interesa a investigadores que estudian alineamiento y seguridad, asi como a desarrolladores que necesitan un modelo sin restricciones de contenido para tareas creativas o de simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_XS, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix/i1), safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso derivado de la familia Qwen3, con 27.320.697.856 parametros. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia al modelo base original de Qwen3 y a la adaptacion de huihui-ai, no incluida en la informacion proporcionada.

La innovacion tecnica principal de este repositorio es la cuantizacion con imatrix (i1), que utiliza una matriz de importancia calculada a partir de datos de calibracion para preservar mejor la calidad en niveles de compresion agresivos. El autor indica que los cuants IQ suelen ser preferibles a cuants no-IQ de tamano similar, y que IQ3_S supera a Q3_K*. Ademas, el modelo se describe como vision model, con archivos mmproj (si existen) alojados en el repositorio estatico. La variante abliterated implica que se han eliminado las direcciones de activacion asociadas al rechazo, lo que modifica el comportamiento del modelo respecto al original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidades de vision (el autor lo describe como vision model; los archivos mmproj estarian en el repositorio estatico).
- Razonamiento y generacion de codigo, heredados del modelo Qwen3 subyacente.
- Comportamiento sin censura (abliterated): no aplica los rechazos tipicos del modelo alineado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: la model card solo declara ingles (en).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo abliterated permite estudiar como cambia el comportamiento al eliminar las direcciones de rechazo, comparandolo con el Qwen3 original en experimentos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde un modelo alineado rechazaria la peticion.
- Simulacion de personajes y roleplay: conversaciones multi-turno con personajes que requieran respuestas sin filtros, aprovechando la naturaleza conversacional del modelo.
- Despliegue local en estaciones de trabajo: con cuants Q4_K_M (16,9 GB) o IQ4_XS (15,4 GB) cabe en GPUs de consumo de 24 GB, permitiendo inferencia privada sin enviar datos a la nube.
- Analisis de imagenes en local: si se dispone de los archivos mmproj del repositorio estatico, el modelo puede procesar entradas visuales junto con texto para tareas de descripcion o extraccion de informacion.
- Prototipado rapido con llama.cpp u Ollama: la disponibilidad de 23 niveles de cuantizacion permite ajustar el equilibrio entre calidad y VRAM segun el hardware disponible en cada fase de desarrollo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el archivo imatrix y multiples variantes, lo que facilita estudios sobre la perdida de calidad segun el nivel de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo, mas overhead de contexto y KV cache):
  - IQ1_S: 8,3 GB; IQ2_M: 11,0 GB; IQ3_S: 12,7 GB; IQ3_M: 12,9 GB.
  - IQ4_XS: 15,4 GB; Q4_K_S: 15,9 GB; Q4_K_M: 16,9 GB.
  - Q5_K_M: 19,6 GB; Q6_K: 22,5 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuants Q4 y Q5; A100 40/80 GB o H100 para Q6_K y contextos largos; GPUs de 12-16 GB solo con cuants IQ2/IQ3.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y modelos con 24 GB o mas para cuants Q4; en GPUs de 12 GB solo con cuants de baja calidad (IQ2/IQ3).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-i1-GGUF (este) | 27,3B | no disponible | Apache 2.0 | GGUF i1 | Variante sin censura, cuantizada con imatrix |
| Huihui-Qwen3.8-27B-abliterated (base) | 27,3B | no disponible | Apache 2.0 | safetensors | Modelo sin cuantizar del que deriva |
| mradermacher/Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF estatico | Cuants estaticos, incluye mmproj para vision |
| Qwen3 27B original | 27B (aproximado) | no disponible | Apache 2.0 | safetensors | Modelo alineado, con rechazos; datos de rendimiento no disponibles en esta busqueda |

## Limitaciones y advertencias

- Al ser un modelo abliterated, no aplica los rechazos de seguridad del modelo original; puede generar contenido danino, ofensivo o ilegal segun la jurisdiccion, y no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion falsa con apariencia de veracidad; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta documentado y podria ser inferior.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en conversaciones de contexto largo.
- Cuants de muy baja calidad (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la coherencia; el propio autor los describe como "for the desperate" o "very low quality".
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir terminos de servicio de plataformas o normativas locales sobre contenido.
- No se confirma soporte de tool calling ni de agentes en la informacion proporcionada; verificar antes de integrarlo en pipelines automatizados.
- El repositorio ocupa 311,6 GB en total; descargar solo el cuant necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Huihui-Qwen3.8-27B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Cuants estaticos: https://huggingface.co/mradermacher/Huihui-Qwen3.8-27B-abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Huihui-Qwen3.8-27B-abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

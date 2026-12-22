# mradermacher/Artemis-31B-v1.1-heretic-i1-GGUF

## Resumen

Artemis-31B-v1.1-heretic-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base sh0ck0r/Artemis-31B-v1.1-heretic, una variante "abliterated" (sin censura) de un modelo de 30.697.345.596 parametros. El repositorio no contiene pesos originales en safetensors, sino ficheros GGUF listos para usar con llama.cpp, Ollama y otros motores compatibles, ademas de un fichero imatrix para generar cuantizaciones propias.

La relevancia de esta publicacion radica en que ofrece un abanico muy amplio de niveles de cuantizacion (desde IQ1_S de 7,3 GB hasta Q6_K de 25,3 GB), lo que permite ejecutar un modelo de aproximadamente 31.000 millones de parametros en hardware muy diverso, desde GPUs de consumo con 8-12 GB de VRAM hasta estaciones de trabajo con 24 GB o mas. El modelo esta etiquetado como vision y conversacional, con soporte para endpoints compatibles, y esta orientado a un publico que busca modelos sin filtros de contenido para investigacion y experimentacion.

La informacion disponible no incluye detalles sobre la arquitectura interna, el dataset de entrenamiento, la longitud de contexto ni la licencia, por lo que varios campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no publicados) |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, mas fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en formato Hugging Face |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base sh0ck0r/Artemis-31B-v1.1-heretic. Por el numero de parametros (30.697.345.596) y la nomenclatura "31B", se trata de un modelo denso de aproximadamente 31.000 millones de parametros, pero no se especifica si emplea atencion completa, atencion lineal, arquitectura hibrida ni si usa mezcla de expertos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El rasgo tecnico mas destacable es que el modelo base ha sido modificado mediante tecnicas de "abliteration" o "decensoring", que eliminan o reducen los mecanismos de rechazo aprendidos en el ajuste de alineamiento. Las cuantizaciones de este repositorio se han generado con el metodo i1 de mradermacher, que utiliza un fichero imatrix (matriz de importancia) para ponderar la cuantizacion de cada tensor y minimizar la perdida de calidad en los niveles bajos de bits. El repositorio incluye tambien un fichero imatrix de 0,1 GB para que los usuarios puedan generar sus propias cuantizaciones. Ademas, el autor indica que es un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico de cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Modelo de vision segun la model card (requiere ficheros mmproj del repositorio estatico).
- Modelo "uncensored" / "abliterated": no aplica los rechazos tipicos de seguridad de los modelos alineados.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue via APIs compatibles con OpenAI.
- Capacidad de razonamiento y codigo: no documentada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingue: limitado a ingles segun los metadatos.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente a su version original, analizando que capacidades y sesgos se ven afectados por la eliminacion de los mecanismos de rechazo.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (16,8 GB) y Q4_K_M (18,8 GB) permiten ejecutar un modelo de 31B en GPUs de 24 GB como la RTX 4090 o la RTX 3090, con calidad cercana al modelo original.
- Servidores con poca VRAM: las cuantizaciones IQ2_M (11,0 GB) o IQ3_S (13,9 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, sacrificando calidad a cambio de viabilidad.
- Generacion creativa sin restricciones: el caracter uncensored lo hace adecuado para escritura creativa, roleplay y generacion de contenido que los modelos alineados rechazan, siempre que se cumplan las obligaciones legales y eticas del usuario.
- Prototipado de asistentes conversacionales en ingles: con el formato GGUF y la compatibilidad con endpoints, se puede integrar en llama.cpp, Ollama o servidores compatibles con OpenAI para pruebas de concepto.
- Analisis de imagenes (si se usan los ficheros mmproj): el modelo puede procesar entradas visuales junto con texto, util para prototipos de asistentes multimodales en local.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 niveles de cuantizacion, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad para un modelo de 31B concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF, con overhead adicional de contexto y KV cache de aproximadamente 1-4 GB):
  - IQ1_S (7,3 GB): aproximadamente 8-10 GB de VRAM.
  - IQ2_M (11,0 GB): aproximadamente 12-14 GB de VRAM.
  - IQ3_S (13,9 GB): aproximadamente 15-17 GB de VRAM.
  - IQ4_XS (16,8 GB): aproximadamente 18-20 GB de VRAM.
  - Q4_K_M (18,8 GB): aproximadamente 20-22 GB de VRAM.
  - Q5_K_M (21,9 GB): aproximadamente 23-25 GB de VRAM.
  - Q6_K (25,3 GB): aproximadamente 27-29 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y Q5_K_S; A100 40/80 GB, H100 o L40S para Q6_K y contextos largos; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4060 Ti 16 GB) para IQ2/IQ3.
- Cabe en consumer GPU: si, en GPUs de 24 GB con cuantizaciones Q4 y en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3. En GPUs de 8 GB solo caben las cuantizaciones IQ1, con calidad muy degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp, y servidores compatibles con la API de OpenAI que acepten GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con otras cuantizaciones del mismo modelo base y con el modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artemis-31B-v1.1-heretic-i1-GGUF (este) | 30,7B | no disponible | GGUF (24 cuantizaciones) | no disponible | Hugging Face (mradermacher) |
| Artemis-31B-v1.1-heretic | 30,7B | no disponible | Hugging Face (safetensors) | no disponible | Hugging Face (sh0ck0r) |
| Artemis-31B-v1.1-heretic-GGUF (static) | 30,7B | no disponible | GGUF (cuantizaciones estaticas) | no disponible | Hugging Face (mradermacher) |

No se identifican en la informacion disponible otros modelos de 31B abliterated con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo esta marcado como "uncensored", "decensored" y "abliterated": no aplica los filtros de seguridad habituales, por lo que puede generar contenido inapropiado, peligroso o ilegal. El usuario es responsable de su uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo abliterated, la eliminacion de mecanismos de rechazo puede afectar tambien a la calibracion y a la tendencia a inventar informacion.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto: no disponible; no se puede garantizar el rendimiento en conversaciones largas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base sh0ck0r/Artemis-31B-v1.1-heretic antes de cualquier uso en produccion.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- El repositorio ocupa 334,8 GB en total; descargar todas las cuantizaciones no es practico, conviene seleccionar solo el fichero necesario.
- El modelo es de vision solo si se dispone de los ficheros mmproj del repositorio estatico; sin ellos, funciona unicamente como modelo de texto.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Artemis-31B-v1.1-heretic-i1-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/Artemis-31B-v1.1-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Artemis-31B-v1.1-heretic-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#Artemis-31B-v1.1-heretic-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

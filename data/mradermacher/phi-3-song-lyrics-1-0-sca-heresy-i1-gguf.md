# mradermacher/Phi-3-song-lyrics-1.0-SCA-heresy-i1-GGUF

## Resumen

Phi-3-song-lyrics-1.0-SCA-heresy-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo MuXodious/Phi-3-song-lyrics-1.0-SCA-heresy. Se trata de un ajuste fino de la familia Phi-3 (3.821.079.552 parametros totales segun los metadatos del Hub) orientado a la generacion de letras de canciones, con la particularidad de haber sido sometido a un proceso de "abliteration" o "decensoring", que elimina total o parcialmente los mecanismos de rechazo del modelo original.

El modelo base es de tipo conversacional y esta etiquetado con los descriptores heretic, uncensored, decensored y abliterated, lo que indica que su comportamiento ha sido modificado para reducir las negativas a peticiones sensibles. Esta cuantizacion concreta emplea el metodo i1 (imatrix) de mradermacher, que usa un fichero de matriz de importancia para preservar mejor la calidad en cuantizaciones de baja precision.

Es relevante para desarrolladores que necesitan desplegar un modelo Phi-3 especializado en letras de canciones en hardware de consumo, con pesos GGUF listos para llama.cpp, Ollama o servidores compatibles con la API de endpoints, y con licencia MIT que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 3.821.079.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_0, Q3_K_L, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien existe version estatica en el repo hermano |
| Idiomas soportados | en (ingles) |
| Licencia | mit |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

El modelo deriva de la familia Phi-3 de Microsoft, una arquitectura transformer densa de aproximadamente 3.800 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino.

La innovacion tecnica destacable de este modelo es el proceso de abliteration ("heretic"), que identifica y modifica las direcciones de activacion responsables de los rechazos del modelo, reduciendo la censura sin reentrenar desde cero. Sobre esa base, mradermacher ha aplicado cuantizacion i1 con matriz de importancia (imatrix), que mide la sensibilidad de cada tensor a la cuantizacion para asignar mas bits a los pesos criticos, mejorando la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con ajuste especifico para letras de canciones.
- Generacion de letras de canciones con estructura, tematica y estilo controlables por prompt.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo original rechazaria.
- Conversacion multi-turno (etiqueta conversational en los metadatos).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se ha documentado soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de letras por encargo: el modelo puede producir letras completas a partir de un prompt con genero, tematica, estructura (verso, estribillo, puente) y estilo, lo que lo hace util para compositores que buscan borradores rapidos.
- Prototipado de canciones en estudios de produccion: generar multiples variantes de letra para una misma melodia y seleccionar la mejor, con coste computacional bajo al ejecutarse en GPU de consumo.
- Herramientas de escritura creativa: integrar el modelo en un editor o plugin que sugiera versos y estribillos alternativos en tiempo real, aprovechando que el GGUF cabe en VRAM modesta.
- Aplicaciones de karaoke o juegos musicales: generar letras tematicas dinamicas segun la eleccion del usuario, con latencia baja en cuantizaciones Q4_K_M o Q5_K_M.
- Investigacion sobre abliteration y seguridad en LLM: el modelo sirve como caso de estudio para medir el impacto de la eliminacion de rechazos en la calidad y la coherencia de la generacion.
- Despliegue local en entornos sin conexion: al ser GGUF con licencia MIT, puede distribuirse dentro de una aplicacion de escritorio o movil (via llama.cpp) sin dependencias de API externas ni restricciones comerciales.
- Generacion de contenido para redes sociales: crear jingles, parodias o fragmentos musicales cortos de forma automatizada en pipelines de marketing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,1 GB (IQ1_S) y 3,2 GB (Q6_K) para los pesos; anadir aproximadamente 0,5-1 GB para el contexto y overhead de llama.cpp.
- Cuantizacion recomendada: Q4_K_M (2,5 GB) por equilibrio calidad/velocidad; Q5_K_M (2,9 GB) si hay margen de VRAM.
- GPU recomendadas: cabe holgadamente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090; tambien en GPUs de 4-6 GB con cuantizaciones Q3 o Q4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q3/Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de endpoints; el modelo base en transformers puede ejecutarse con la libreria transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3-song-lyrics-1.0-SCA-heresy-i1-GGUF (este) | 3.821.079.552 | no disponible | Letras de canciones, uncensored | MIT | GGUF en Hugging Face |
| MuXodious/Phi-3-song-lyrics-1.0-SCA-heresy | 3.821.079.552 | no disponible | Modelo base sin cuantizar | MIT | Hugging Face (transformers) |
| mradermacher/Phi-3-song-lyrics-1.0-SCA-heresy-GGUF | 3.821.079.552 | no disponible | Cuantizaciones estaticas del mismo modelo | MIT | GGUF en Hugging Face |
| Phi-3-mini-4k-instruct (Microsoft) | ~3.800.000.000 | 4.096 | Instrucciones generales, con censura | MIT | Hugging Face y GGUF de terceros |

La comparativa con Phi-3-mini-instruct es la mas directa por arquitectura y tamano, pero este modelo se diferencia por el ajuste fino a letras de canciones y por la abliteration. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- El proceso de abliteration reduce los rechazos del modelo, lo que implica que puede generar contenido sensible o inapropiado; debe filtrarse en produccion si el publico objetivo lo requiere.
- El ajuste fino a letras de canciones puede degradar el rendimiento en tareas generales de razonamiento, codigo o matematicas respecto al Phi-3 original.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion en hechos, nombres de artistas y referencias musicales, especialmente con cuantizaciones de baja precision (IQ1, IQ2, Q2).
- Las cuantizaciones IQ1 e IQ2 estan marcadas por el propio autor como "for the desperate" o "mostly desperate", con calidad muy degradada.
- La licencia MIT del modelo no exime de posibles derechos de autor sobre letras generadas que imiten obras existentes; el uso comercial de letras generadas debe revisarse legalmente.
- No se dispone de informacion sobre la longitud de contexto real del ajuste fino; no asumir ventanas largas.
- El modelo base y la cuantizacion no incluyen documentacion sobre sesgos; al ser un ajuste sobre Phi-3 en ingles, hereda los sesgos del corpus original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-SCA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/Phi-3-song-lyrics-1.0-SCA-heresy
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-SCA-heresy-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Phi-3-song-lyrics-1.0-SCA-heresy-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

# mradermacher/Ornith-1.5-35B-A3B-3MPER0RR-abliterated-i1-GGUF

## Resumen

Ornith-1.5-35B-A3B-3MPER0RR-abliterated-i1-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo Ornith-1.5-35B-A3B-3MPER0RR-abliterated, publicada por el usuario mradermacher. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 34.660.610.688 parametros totales, de los cuales aproximadamente 3.000 millones se activan por token segun la nomenclatura "A3B" del identificador. Esta version concreta es una variante "abliterated", es decir, un ajuste que elimina o atenua los mecanismos de rechazo del modelo original.

La relevancia de esta ficha radica en que ofrece el modelo en cuantizaciones de 1 a 6 bits (familia i1, generadas con matriz de importancia), lo que permite ejecutar un modelo de casi 35.000 millones de parametros en hardware de consumo. El repositorio incluye 24 variantes de cuantizacion, desde IQ1_S de 7,6 GB hasta Q6_K, ademas de un fichero imatrix de 0,3 GB para generar cuantizaciones propias.

La model card del autor indica que se trata de un modelo de vision y que los ficheros mmproj, si existen, se alojan en el repositorio estatico hermano. La licencia declarada es MIT y el unico idioma soportado es el ingles. No se dispone de informacion sobre el pipeline, la longitud de contexto ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun nomenclatura A3B; detalles no disponibles |
| Parametros totales | 34.660.610.688 |
| Parametros activos | aproximadamente 3.000 millones (inferido de "A3B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (segun listado parcial de la model card) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la nomenclatura del identificador, que sugiere una mezcla de expertos con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. No se especifica el numero de expertos, la estrategia de enrutamiento ni si emplea atencion lineal o mecanismos hibridos.

Tampoco se documentan en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF o DPO. La variante "abliterated" implica un proceso de ajuste posterior orientado a suprimir el comportamiento de rechazo, pero el autor no describe la metodologia concreta. Las cuantizaciones i1 se han generado con matriz de importancia (imatrix), lo que segun el autor mejora la calidad respecto a cuantizaciones estaticas de tamano equivalente.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la model card, pero esperable en un modelo de este tamano; no disponible como dato verificado.
- Vision: la model card afirma que es un modelo de vision y remite los ficheros mmproj al repositorio estatico.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking: no disponible.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que afecta a la utilidad en dominios sensibles.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones i1-Q4_K_M (21,3 GB) o i1-Q4_K_S (20,0 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM, como una RTX 4090, manteniendo una calidad razonable gracias al uso de imatrix.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada y debe validarse empiricamente antes de desplegar.
- Despliegue en entornos con VRAM limitada: las variantes IQ2 (9,6 a 11,8 GB) e IQ3 (13,7 a 15,5 GB) permiten probar el modelo en GPUs de 12 a 16 GB, aceptando perdida de calidad.
- Generacion de cuantizaciones personalizadas: el fichero imatrix de 0,3 GB incluido permite crear cuantizaciones propias con llama.cpp para ajustar el equilibrio tamano/calidad.
- Investigacion sobre alineacion y rechazo: la variante abliterated sirve para estudiar como varian las respuestas del modelo al eliminar los mecanismos de rechazo, comparandola con el modelo base.
- Experimentacion con modelos MoE de gran tamano en local: la relacion entre parametros totales y activos permite explorar el comportamiento de arquitecturas dispersas sin infraestructura de centro de datos.
- Procesamiento de imagenes si se dispone de los ficheros mmproj del repositorio estatico: la model card declara capacidades de vision, aunque no se detallan las tareas soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,6 GB (i1-IQ1_S) y aproximadamente 28 GB (i1-Q6_K), segun el fichero elegido.
- Cuantizaciones recomendadas por el autor: i1-Q4_K_M (21,3 GB, "fast, recommended") e i1-Q4_K_S (20,0 GB, "optimal size/speed/quality").
- GPU recomendadas: RTX 4090 (24 GB) o superiores para Q4_K_M; A100 o H100 para cuantizaciones altas y contexto largo; GPUs de 12 a 16 GB para IQ2/IQ3.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4 o inferiores; las variantes IQ1 e IQ2 caben en GPUs de 8 a 12 GB con calidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (etiqueta declarada), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-3MPER0RR-abliterated-i1-GGUF | 34,7 B totales, ~3 B activos | no disponible | MIT | GGUF | Variante abliterated cuantizada por mradermacher |
| Ornith-1.5-35B-A3B-3MPER0RR-abliterated (modelo base) | 34,7 B totales, ~3 B activos | no disponible | MIT | safetensors | Pesos sin cuantizar |
| Ornith-1.5-35B-A3B-3MPER0RR-abliterated-GGUF (static) | 34,7 B totales, ~3 B activos | no disponible | MIT | GGUF | Cuantizaciones estaticas del mismo autor |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina o atenua los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin filtros.
- Riesgo de alucinacion: no cuantificado; debe evaluarse en el dominio de aplicacion antes de usar en produccion.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Las cuantizaciones de 1 y 2 bits (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Licencia MIT: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo.
- Capacidades de vision no verificadas: los ficheros mmproj no estan en este repositorio y no se detalla su contenido.
- No hay benchmarks publicados que permitan comparar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-3MPER0RR-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Ornith-1.5-35B-A3B-3MPER0RR-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-3MPER0RR-abliterated-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Ornith-1.5-35B-A3B-3MPER0RR-abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-3MPER0RR-abliterated-i1-GGUF/resolve/main/Ornith-1.5-35B-A3B-3MPER0RR-abliterated.imatrix.gguf

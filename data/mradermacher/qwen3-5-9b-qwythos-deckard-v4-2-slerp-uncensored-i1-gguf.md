# mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-i1-GGUF

## Resumen
`mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-i1-GGUF` es una cuantizacion en formato GGUF del modelo fusionado `fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored`, publicada por mradermacher. Se trata de un merge generado con mergekit (tecnica SLERP) a partir de la familia Qwen3.5 de 9B, sin censura, orientado a generacion de texto conversacional en ingles.

El modelo cuenta con 8.953.803.264 parametros segun los metadatos del Hub y se distribuye en un repositorio de 50,0 GB con multiples cuantizaciones GGUF de tipo i1/imatrix. Incluye ademas un archivo imatrix para generar cuantizaciones propias.

Su relevancia es limitada en el momento de la publicacion (0 descargas, 0 likes el 30 de diciembre de 2026), aunque resulta representativo del ecosistema de merges y cuantizaciones comunitarias sobre modelos base de ultima generacion, con las implicaciones de licencia y calidad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 de 9B; merge SLERP) |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1/imatrix: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones), imatrix incluido |

## Arquitectura y entrenamiento
El modelo es un merge SLERP (Spherical Linear Interpolation) de varios modelos derivados de Qwen3.5 en tamanos de aproximadamente 9B, generado mediante mergekit. No se dispone de informacion sobre la arquitectura interna del modelo base (transformer, atencion, etc.), el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco consta si se aplico RLHF o DPO en el modelo original o en los modelos fusionados.

La cuantizacion ha sido realizada por mradermacher con cuantizacion ponderada basada en imatrix (i1 quants), lo que segun la documentacion del autor suele ofrecer mejor calidad que las cuantizaciones no IQ de tamano equivalente. Adicionalmente, el autor indica que el modelo base es un modelo de vision y que los archivos mmproj, si existen, se encuentran en el repositorio de cuantizaciones estaticas asociado.

## Capacidades
- Generacion de texto conversacional en ingles (unico idioma declarado).
- Capacidades de vision segun la indicacion del autor ("This is a vision model"), aunque los archivos mmproj no estan en este repositorio sino en el de cuantizaciones estaticas.
- Modelo sin censura ("uncensored"), es decir, con menos restricciones de contenido que el modelo base.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento ("thinking"): no disponible.
- Capacidades multilingues: solo ingles.

## Casos de uso
- Generacion de texto creativo sin filtros en ingles: el modelo, al ser un merge uncensored, puede emplearse para escritura narrativa o conversacional donde los modelos alineados introducen rechazos, aunque sin datos de calidad publicados.
- Experimentacion e investigacion sobre merges: permite evaluar el efecto de la tecnica SLERP sobre la familia Qwen3.5 y comparar sus cuantizaciones i1 frente a las estaticas.
- Evaluacion local en GPU de consumo: las cuantizaciones Q4_K_M o Q4_K_S de un modelo de ~9B caben en tarjetas de 8-12 GB, lo que facilita pruebas de razonamiento y generacion con llama.cpp.
- Despliegue en entornos sin conexion: los archivos GGUF permiten ejecucion completamente local con herramientas como llama.cpp u Ollama, para pruebas de prototipado.
- Generacion de datos sinteticos en ingles: util para tareas de aumento de corpus conversacional en investigacion, con supervision humana obligatoria dada la ausencia de benchmarks.
- Pruebas de vision si se descarga el repositorio estatico: el autor indica que el modelo es de vision y que los archivos mmproj estarian en el repositorio estatico, permitiendo experimentar con entrada de imagenes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia a 4 bits (Q4_K_M/Q4_K_S): aproximadamente 5-6 GB de pesos mas overhead de contexto, del orden de 7-9 GB en total.
- VRAM estimada a 8 bits (Q6_K): aproximadamente 8-9 GB de pesos, con overhead adicional.
- VRAM estimada a Q2_K/IQ2: aproximadamente 3-4 GB, con perdida de calidad notable.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070 Ti Super 16 GB, RTX 4090 24 GB; en datacenter, A100 o H100 con margen sobrado.
- Cabe en GPU de consumo: si, las cuantizaciones de 4 bits y menores caben en GPUs de 8-12 GB; las de 6-8 bits requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio; vLLM y TGI requieren pesos completos, no disponibles directamente en este repositorio (habria que usar el modelo base).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-i1-GGUF (este) | ~8,95B | no disponible | no disponible | GGUF | repositorio comunitario, 0 descargas |
| fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored | ~8,95B | no disponible | no disponible | safetensors (no confirmado) | modelo base del merge |
| mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-GGUF | ~8,95B | no disponible | no disponible | GGUF estatico | cuantizaciones estaticas del mismo modelo |
| Qwen3.5 base (modelo no especificado) | ~9B | no disponible | no disponible en la informacion | no disponible | familia original |

## Limitaciones y advertencias
- Licencia no disponible: al no declararse licencia, no se puede asumir permiso para uso comercial; conviene contactar con el autor del modelo base.
- Modelo uncensored: el merge elimina parte del alineamiento, por lo que puede generar contenido sensible o inadecuado; requiere filtros propios en produccion.
- Solo ingles declarado: no se garantiza calidad en castellano u otros idiomas.
- Calidad no verificada: no hay benchmarks publicados, y los merges SLERP pueden degradar capacidades por alienacion imperfecta de pesos.
- Numero de descargas y likes nulos: sin evidencia de uso en produccion ni validacion por la comunidad.
- Vision no empaquetada en este repositorio: los archivos mmproj, si existen, estan en el repositorio estatico, por lo que este repo por si solo no habilita vision.
- Riesgo de alucinacion: al no estar alineado y no haber evaluacion, el riesgo es alto, especialmente en tareas facticas.
- Contexto no disponible: no se puede planificar aplicaciones de ventana larga sin confirmar la longitud de contexto del modelo base.

## Enlaces
- Modelo GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-GGUF
- Indice de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-i1-GGUF
- Imatrix: https://huggingface.co/mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-i1-GGUF/resolve/main/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored.imatrix.gguf
- Requests y FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

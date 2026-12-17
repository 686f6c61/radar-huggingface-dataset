# mradermacher/Experiment26Neuralsirkrishna_YamOgno-GGUF

## Resumen

Experiment26Neuralsirkrishna_YamOgno es un modelo de generacion de texto en ingles de aproximadamente 7.240 millones de parametros, creado por MaziyarPanahi mediante la tecnica de model merging (fusion de modelos). La version aqui documentada es la cuantizacion en formato GGUF realizada por mradermacher, publicada el 29 de diciembre de 2024 y actualizada el 16 de diciembre de 2026.

Se trata de un modelo experimental (el prefijo "Experiment26" sugiere una iteracion dentro de una serie de pruebas de fusion) orientado a generacion de texto en ingles. Su relevancia practica radica en la disponibilidad de cuantizaciones GGUF en un rango amplio de tamanos (desde 2,8 GB en Q2_K hasta 14,6 GB en f16), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y herramientas compatibles.

La informacion publicada sobre el modelo es escasa: la model card del repositorio GGUF no incluye detalles sobre arquitectura, datos de entrenamiento, contexto ni benchmarks. Todos los datos no verificables se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers, probablemente transformer decoder-only; no confirmado) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base usa Safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. Los metadatos indican que el modelo base es MaziyarPanahi/Experiment26Neuralsirkrishna_YamOgno, etiquetado como "merge", lo que indica que fue creado fusionando pesos de otros modelos. El numero de parametros (7.241.732.096) es consistente con un transformer decoder-only de aproximadamente 7B, pero no se confirma la arquitectura exacta.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las cuantizaciones GGUF son estaticas (no se ofrecen cuantizaciones con imatrix ponderada en el momento de la publicacion, segun indica el autor).

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado exclusivamente para el idioma ingles.
- Razonamiento, codigo y matematicas: no hay informacion publicada que confirme capacidades especificas en estas areas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto en ingles en local: el modelo puede ejecutarse en equipos de consumo mediante llama.cpp u Ollama usando cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB), lo que permite desplegar generacion de texto sin GPU dedicada de gama alta.
- Prototipado de aplicaciones de chat en ingles: con 7,24B de parametros y licencia Apache 2.0, es adecuado para experimentar con pipelines de generacion de texto en entornos de desarrollo antes de escalar a modelos mayores.
- Evaluacion de tecnicas de model merging: al ser un modelo experimental fusionado, sirve como caso de estudio para investigadores que analizan el comportamiento de modelos mergeados frente a sus componentes originales.
- Integracion en pipelines de text-generation-inference: los tags incluyen endpoints_compatible y text-generation-inference, lo que facilita su despliegue en infraestructuras basadas en TGI.
- Generacion de texto offline en estaciones de trabajo: la cuantizacion Q8_0 (7,8 GB) o f16 (14,6 GB) permite ejecucion en GPU de consumo con 12-24 GB de VRAM para tareas de generacion de texto en ingles sin conexion.
- Experimentacion docente y de investigacion: la disponibilidad de 12 niveles de cuantizacion permite comparar calidad y rendimiento entre formatos (Q2_K frente a Q8_0) en un mismo modelo de 7B, util para estudios sobre el impacto de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K aproximadamente 2,8 GB; Q3_K_M aproximadamente 3,6 GB; Q4_K_M aproximadamente 4,5 GB; Q5_K_M aproximadamente 5,2 GB; Q6_K aproximadamente 6,0 GB; Q8_0 aproximadamente 7,8 GB; f16 aproximadamente 14,6 GB. A estas cifras hay que anadir el overhead de contexto KV, no cuantificado en la informacion disponible.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamano, el modelo en Q4_K_M o Q5_K_M cabe en GPU de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070); en Q8_0 requiere aproximadamente 8-10 GB (RTX 4070 Super, RTX 4080); en f16 requiere 16 GB o mas (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q8_0 segun la VRAM disponible; f16 requiere GPU de gama alta o profesional.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF), text-generation-inference (segun tags del repositorio), y cualquier runtime compatible con GGUF. El modelo base en Safetensors puede servirse con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a otros modelos de aproximadamente 7B con licencia permisiva y cuantizaciones GGUF disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Experiment26Neuralsirkrishna_YamOgno (este) | 7,24B | no disponible | Apache 2.0 | Si (12 cuantizaciones) | Modelo merge experimental, solo ingles |
| Mistral 7B | 7,24B | 32K (segun version) | Apache 2.0 | Si | Referencia de la categoria 7B |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | Si | Licencia no Apache, con restricciones |
| Qwen2.5 7B | 7,62B | 128K | Apache 2.0 (segun variante) | Si | Multilingue |

Nota: los datos de contexto de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada sobre sesgos del modelo. Al ser un merge experimental sin documentacion de entrenamiento, el riesgo de sesgos no evaluados es elevado.
- Riesgo de alucinacion: no cuantificado; al no existir benchmarks ni evaluaciones publicadas, no puede estimarse su fiabilidad en tareas factuales.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; la longitud de contexto es desconocida, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. No obstante, el modelo base es un merge cuyos componentes originales no se detallan, por lo que conviene verificar la procedencia de los modelos fusionados antes de un uso comercial.
- Caveats para produccion: la ausencia de benchmarks, de documentacion de arquitectura y de datos de entrenamiento hace que este modelo no sea recomendable para produccion sin una evaluacion propia previa. Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun las notas del autor; se recomienda Q4_K_M o superior. No hay cuantizaciones imatrix ponderadas disponibles en el momento de la publicacion.
- El modelo tiene 108 descargas y 0 likes en el Hub, lo que indica una adopcion muy baja y ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment26Neuralsirkrishna_YamOgno-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment26Neuralsirkrishna_YamOgno
- Pagina de descargas del autor: https://hf.tst.eu/model#Experiment26Neuralsirkrishna_YamOgno-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/

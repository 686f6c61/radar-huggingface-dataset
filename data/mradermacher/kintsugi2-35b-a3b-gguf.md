# mradermacher/Kintsugi2-35B-A3B-GGUF

## Resumen

Kintsugi2-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por schneewolflabs y distribuido en formato GGUF por mradermacher. Con 35.000 millones de parametros en la nomenclatura del autor (56.376.690.560 parametros totales segun los metadatos del Hub) y aproximadamente 3.000 millones activos por token, esta afinado mediante SFT completo sobre el conjunto de datos Kintsugi-v2-Stage1-SFT. El modelo esta orientado a conversacion, con etiquetas que indican especial atencion al japones, a tareas de "decensoring" y a un perfil de entrenamiento que el autor asocia con los terminos merlina y grimoire.

Su relevancia practica reside sobre todo en la distribucion en cuantizaciones GGUF de amplia cobertura (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB), lo que permite ejecutar un modelo de tamano 35B con arquitectura MoE en hardware de gama alta de consumo o en un unico acelerador profesional, un escenario antes reservado a modelos densos mucho mas pequenos. Se publica bajo licencia Apache 2.0, lo que facilita su adopcion en entornos comerciales.

La model card no documenta la longitud de contexto, el numero de tokens de entrenamiento ni resultados de benchmarks, por lo que la evaluacion debe basarse en pruebas propias y en los datos del modelo base schneewolflabs/Kintsugi2-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia qwen4, transformer |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B en la nomenclatura del nombre |
| Parametros activos | aproximadamente 3.000 millones (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj en Q8_0 y f16; variante i1 (imatrix/weighted) en mradermacher/Kintsugi2-35B-A3B-i1-GGUF |
| Idiomas soportados | en, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (weights estaticos derivados del modelo base en transformers/bfloat16) |

Tamano del repositorio: 413,0 GB (incluye todas las cuantizaciones). Descargas registradas: 4488. Creado el 2026-12-28, actualizado el 2026-12-29.

## Arquitectura y entrenamiento

La arquitectura es la de un transformer con mezcla de expertos (MoE) de la familia qwen4, segun las etiquetas del modelo. Con cerca de 56.400 millones de parametros totales y unos 3.000 millones activos por token, razon aproximada de 1:18, el modelo busca combinar el conocimiento de un 35B con el coste de inferencia de un modelo de 3B. El checkpoint original esta en bfloat16 y fue afinado mediante full fine-tuning con FSDP (fully sharded data parallelism), segun las etiquetas del autor.

El entrenamiento de ajuste se realizo con SFT sobre el dataset schneewolflabs/Kintsugi-v2-Stage1-SFT. Las etiquetas indican especializacion en japones, en tareas de "decensoring" y en generacion conversacional multilingue (en, ja, zh). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO o tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno, la tarea principal para la que existe pipeline_teremonial "conversational" en las etiquetas.
- Razonamiento y respuesta a instrucciones tras el afinado SFT.
- Multilingue en ingles, japones y chino.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 de 0,7 GB y f16 de 1,0 GB), lo que indica soporte de entrada de imagen o audio al estilo de los modelos qwen con vision.
- Ajuste orientado a contenido japones y a tareas de "decensoring", segun las etiquetas del autor.
- Tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada (el modelo base qwen4 suele soportarlo, pero la model card no lo confirma).
- Modo de razonamiento explicito (thinking): no documentado en la informacion disponible.

## Casos de uso

- Asistencia conversacional en japones: el modelo esta afinado especificamente para este idioma y se distribuye en GGUF, lo que permite desplegar un asistente de 35B (3B activos) en servidores modestos o en una unica RTX 4090 con Q4_K_M a 36,7 GB (requiere preferentemente dos GPU o una de 48 GB).
- Prototipado local con llama.cpp u Ollama: la amplia matriz de cuantizaciones (Q2_K a Q8_0) permite ajustar el presupuesto de memoria entre 25,7 GB y 60,4 GB, adecuado para experimentar con un MoE grande en estaciones de trabajo.
- Traduccion y generacion multilingue ingles-japones-chino: el soporte nativo de los tres idiomas permite usarlo en pipelines de localizacion con un unico modelo.
- Aplicaciones de investigacion sobre SFT, FSDP y decensoring: el modelo publicado y el dataset Kintsugi-v2-Stage1-SFT sirven de base para estudios comparativos de tecnicas de ajuste.
- Generacion de texto en produccion con vLLM/TGI: si la arquitectura es compatible, los 3B activos permiten throughput alto por token generado; la cuantizacion Q4_K_M de 36,7 GB cabe en una A100 40GB o en una H100.
- Despliegue multimodal basico: los ficheros mmproj permiten combinar el LLM con un codificador de vision/audio en llama.cpp para tareas de descripcion o pregunta-respuesta sobre imagenes o audio, si el modelo base lo soporta.
- Evaluacion comparativa de cuantizaciones: el repositorio publica Q2_K, Q3, Q4, Q5, Q6, Q8_0 e IQ4_XS del mismo modelo, util como banco de pruebas de calidad/velocidad en MoE.

Nota: no hay informacion verificada sobre soporte de tool calling o agentes, por lo que los casos anteriores se basan en las capacidades inferidas del base qwen4 y del formato GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion del propio repositorio): Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Añadir overhead de contexto KV (no disponible su calculo exacto).
- GPU recomendadas: H100 80GB o A100 80GB para Q8_0 y Q6_K; A100 40GB o L40S 48GB para Q4_K_M y Q5_K_M; 2x RTX 4090 24GB para Q4_K_M/Q5; una RTX 4090 24GB solo permite Q2_K/Q3_K_S/Q3_K_M con contexto corto o descarga en CPU.
- Cabe en GPU de consumo con cuantizaciones bajas (Q3_K_S ~27,9 GB, Q2_K ~25,7 GB), en configuracion de una GPU de 32GB o superior, o en dos GPU de 16-24GB.
- Opciones de despliegue: llama.cpp, Ollama (ambos nativos GGUF), text-generation-inference y vLLM para el modelo base en transformers/bfloat16 si la arquitectura qwen4 esta soportada en la version correspondiente. No se documenta en la model card.
- Latencia y throughput estimados: no disponibles. Las etiquetas indican que, al ser MoE con 3B activos, se espera throughput alto en relacion al tamano del checkpoint, pero no hay cifras medidas en la informacion proporcionada.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. No se han listado modelos comparables en la busqueda web ni en la model card. Los candidatos tipicos de la categoria (otros MoE de ~35B con 3B activos publicados en GGUF) no estan documentados en los datos aportados.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; el modelo esta orientado a contenido "decensoring", lo que puede implicar menor alineacion de seguridad y mayor probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: al ser un modelo afinado por SFT sin datos de RLHF/DPO documentados, no hay evidencia en la model card de mitigaciones frente a alucinaciones.
- Cobertura de idiomas limitada a en, ja y zh segun la model card; el rendimiento en castellano no esta verificado.
- Longitud de contexto no disponible; no adecuado para tareas que requieran ventanas muy largas sin medir antes la degradacion.
- Licencia Apache 2.0 permite uso comercial con obligacion de mantener avisos de copyright y atribucion; no hay clausulas adicionales documentadas.
- El modelo es una cuantizacion estatica de terceros (mradermacher) sobre el base de schneewolflabs; quality loss en Q2/Q3 puede ser significativa segun la propia notacion "lower quality" en Q3_K_M.
- El nombre "Kintsugi2-35B-A3B" y los parametros reales (56,4B) sugieren que el rotulo es comercial; planificar infraestructura en base a los 56,4B de pesos y no a 35B.
- La variante multimodal mmproj no se detalla; verificar compatibilidad con la version de llama.cpp antes de usarla en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kintsugi2-35B-A3B-GGUF
- Modelo base: https://huggingface.co/schneewolflabs/Kintsugi2-35B-A3B
- Dataset de SFT: https://huggingface.co/datasets/schneewolflabs/Kintsugi-v2-Stage1-SFT
- Variante imatrix/weighted: https://huggingface.co/mradermacher/Kintsugi2-35B-A3B-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Kintsugi2-35B-A3B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2, sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa patrocinadora: https://www.nethype.de/

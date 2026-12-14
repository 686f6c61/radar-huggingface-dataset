# mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-GGUF es una distribucion de cuantizaciones estaticas en formato GGUF del modelo dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated, publicada por el usuario mradermacher. No se trata de un modelo original, sino de un trabajo de conversion y cuantizacion orientado a facilitar la inferencia local en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo subyacente pertenece a la familia Nemotron de NVIDIA, en su variante Bolt con etiqueta E2B, aunque la model card no aporta detalles sobre arquitectura, entrenamiento ni capacidades.

El repositorio pone a disposicion doce variantes de cuantizacion que van desde Q2_K (3,1 GB) hasta f16 (9,4 GB), pasando por opciones intermedias como Q4_K_M, Q5_K_M y Q8_0. Con aproximadamente 4.630 millones de parametros segun los metadatos del Hub, el modelo esta etiquetado como conversacional y en ingles, y cuenta con cerca de 4.000 descargas, lo que sugiere un uso moderado dentro de la comunidad de inferencia local.

La relevancia de esta ficha radica en que permite acceder a un modelo de la familia Nemotron en un formato ligero y desplegable en GPU de consumo, si bien la ausencia de informacion tecnica detallada en la model card limita la evaluacion rigurosa de sus capacidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.628.569.635 (aprox. 4,63 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio no proporciona informacion sobre la arquitectura del modelo original, los datos de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico dato estructural disponible es el recuento de parametros (4.628.569.635) y la pertenencia a la familia Nemotron de NVIDIA en su variante Bolt E2B, cuyo significado exacto no se detalla en la documentacion consultada.

El trabajo de mradermacher consiste en cuantizaciones estaticas generadas con llama.cpp (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se ha aplicado cuantizacion con imatrix en este repositorio; el autor remite a un repositorio separado (NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF) para las variantes ponderadas con imatrix. Tampoco se incluye el proyector multimodal (skip_mmproj 1), lo que sugiere que el modelo base podria tener componentes multimodales no preservados en esta conversion.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" en el Hub, lo que indica uso previsto para dialogos multi-turno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta endpoints_compatible, lo que sugiere despliegue mediante infraestructura de inferencia estandar.

## Casos de uso

- Despliegue local en equipos de desarrollo: con cuantizaciones de 3,1 a 3,7 GB (Q2_K a Q5_K_M), el modelo puede ejecutarse en portatiles con GPU de 6-8 GB de VRAM mediante llama.cpp u Ollama, lo que permite prototipar asistentes conversacionales sin conexion.
- Prototipado de chatbots en ingles: al estar etiquetado como conversacional y en ingles, es adecuado para construir demos de atencion al cliente o asistentes internos en ese idioma antes de migrar a un modelo mayor.
- Experimentacion con cuantizaciones: la disponibilidad de doce variantes permite comparar la degradacion de calidad entre Q2_K, Q4_K_M y Q8_0 en tareas concretas, util para calibrar el equilibrio tamano/calidad en produccion.
- Educacion e investigacion: sirve como caso de estudio de un pipeline de cuantizacion GGUF completo (conversion HF a GGUF, cuantizacion estatica y publicacion de multiples variantes) para quienes aprenden tecnicas de compresion de modelos.
- Integracion en pipelines de CI/CD: la variante Q4_K_S, marcada como "fast, recommended", puede integrarse en pruebas automatizadas de generacion de texto donde no se requiere maxima calidad pero si velocidad.
- Evaluacion de modelos de la familia Nemotron: permite a investigadores comparar el comportamiento de esta variante Bolt E2B con otros modelos Nemotron sin necesidad de descargar los pesos completos en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB (Q2_K), 3,5 GB (Q4_K_M), 5,0 GB (Q8_0) y 9,4 GB (f16), mas overhead de contexto y KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB o superiores para cuantizaciones Q4-Q8; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM para cuantizaciones Q4_K_S/Q4_K_M; 8 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; tambien es posible servir mediante vLLM si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-GGUF | 4,63 B | no disponible | no disponible | GGUF | Cuantizaciones estaticas de mradermacher |
| NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated (base) | 4,63 B | no disponible | no disponible | safetensors | Modelo original de dragonx2302 |
| NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF | 4,63 B | no disponible | no disponible | GGUF | Variante con cuantizacion imatrix del mismo autor |

No se dispone de informacion suficiente para comparar con modelos de otras familias (Llama, Qwen, Mistral) en terminos de rendimiento o contexto.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad; se desconoce el comportamiento del modelo en dominios sensibles.
- La etiqueta "Abliterated" en el nombre sugiere que el modelo base ha sido modificado para eliminar o reducir ciertos comportamientos (posiblemente rechazos de seguridad), lo que puede implicar una disminucion de las salvaguardas y un mayor riesgo de generar contenido inapropiado.
- El modelo esta limitado al ingles segun la etiqueta de idioma; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La licencia no esta especificada en el repositorio, por lo que no se puede confirmar si el uso comercial esta permitido; es necesario consultar el modelo base y la licencia original de NVIDIA Nemotron antes de cualquier despliegue en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- La ausencia del proyector multimodal (skip_mmproj 1) implica que, si el modelo base tenia capacidades de vision, estas no estan disponibles en esta conversion.
- El repositorio no incluye informacion sobre la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-GGUF
- Modelo base: https://huggingface.co/dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated
- Variante imatrix: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al autor: https://huggingface.co/mradermacher/model_requests

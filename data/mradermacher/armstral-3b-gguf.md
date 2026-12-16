# mradermacher/Armstral-3B-GGUF

## Resumen

Armstral-3B-GGUF es la version cuantizada en formato GGUF de Armstral-3B, un modelo de vision-lenguaje-accion (VLA) de 3.429 millones de parametros desarrollado por el usuario styal y distribuido en cuantizaciones por mradermacher. El modelo esta orientado a robotica, concretamente al control del brazo robotico SO-101 en el entorno LeRobot, y fue entrenado en el contexto de la competicion White Circle Halo. La ficha que nos ocupa corresponde al repositorio de cuantizaciones GGUF, no al modelo original en pesos completos.

El modelo resuelve el problema de traducir instrucciones en lenguaje natural y observaciones visuales en acciones de control para un brazo robotico de bajo coste. Su relevancia actual radica en que permite ejecutar un VLA de 3B en hardware de consumo mediante cuantizacion GGUF, algo impracticable con los pesos en precision completa (7 GB en f16) en GPUs modestas o en CPU.

La informacion disponible procede principalmente de la model card del repositorio de cuantizacion y de los metadatos del Hub; no se dispone de detalles sobre la arquitectura interna, el dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); arquitectura interna no disponible |
| Parametros totales | 3.429.006.336 (aproximadamente 3,43B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun metadatos del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos mmproj separados para el componente multimodal) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los tags indican que se trata de un modelo de vision-language-action (VLA) para robotica, con soporte multimodal (los archivos mmproj confirman la presencia de un proyector vision-lenguaje). El pipeline declarado en el Hub es "robotics" y el modelo base es styal/Armstral-3B, del que este repositorio es una cuantizacion estatica realizada por mradermacher.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los tags mencionan el entorno SO-101, LeRobot y la competicion White Circle Halo, lo que sugiere que el entrenamiento se realizo sobre datos de demostraciones o interacciones con ese brazo robotico, pero no hay detalles tecnicos confirmados.

## Capacidades

- Generacion de acciones de control para robotica de manipulacion (brazo SO-101) a partir de entradas multimodales.
- Procesamiento de vision y lenguaje combinados (modelo VLA con proyector multimodal).
- Integracion con el ecosistema LeRobot para despliegue en robots reales.
- Conversacion en ingles (tag "conversational" y "en").
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- No se dispone de informacion sobre soporte de tool calling, agentes, modo de razonamiento o capacidades multilingues mas alla del ingles.

## Casos de uso

- Control de brazo robotico SO-101 en laboratorio: el modelo recibe imagenes de la camara y una instruccion en lenguaje natural y genera la accion de control correspondiente, integrándose en el bucle de control de LeRobot.
- Prototipado de tareas de manipulacion en entornos de investigacion: al caber en GPU de consumo en cuantizaciones Q4_K_M (2,2 GB), permite iterar sobre politicas VLA sin acceso a clusters.
- Reproduccion de la competicion White Circle Halo: el modelo esta entrenado para ese escenario, por lo que sirve como referencia o baseline en la competicion.
- Educacion y formacion en robotica: la cuantizacion Q4_K_S o Q4_K_M permite ejecutar el modelo en portatiles con GPU modesta o incluso en CPU, facilitando demostraciones docentes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion mas dos proyectores, lo que permite medir el impacto de la cuantizacion en la calidad de las acciones generadas.
- Despliegue en robot con computo embebido: las variantes Q2_K (1,6 GB) y Q3_K_S (1,7 GB) reducen el requisito de memoria para placas como Jetson, a costa de calidad.
- Integracion en pipelines de investigacion via transformers o llama.cpp: el tag "transformers" y el formato GGUF permiten cargar el modelo en distintos runtimes segun el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo, sin contar el proyector ni el contexto): aproximadamente 1,6 GB en Q2_K, 2,2 GB en Q4_K_M, 2,9 GB en Q6_K, 3,8 GB en Q8_0 y 7,0 GB en f16. El proyector multimodal anade 0,6 GB (Q8_0) o 0,9 GB (f16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4 o superiores; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones validas, aunque el modelo es lo bastante pequeno para no requerir GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas en cuantizaciones Q4_K_M o superiores; en Q2_K o Q3_K_S puede ejecutarse en GPUs de 2 GB o en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos VLA comparables (como OpenVLA u otros modelos de robotica de tamano similar), ya que no hay datos de benchmarks ni especificaciones detalladas del modelo base en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Armstral-3B-GGUF | 3,43B | no disponible | Apache 2.0 | GGUF | VLA para SO-101 / LeRobot |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La documentacion disponible es muy escasa: no hay datos de arquitectura, contexto, entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- El modelo esta especializado en un unico entorno robotico (SO-101 / LeRobot); su generalizacion a otros robots o tareas no esta documentada.
- El idioma soportado es unicamente ingles, lo que limita su uso con instrucciones en castellano.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar significativamente la precision de las acciones generadas; para robotica real se recomienda Q4_K_M o superior.
- Riesgo de alucinacion y de acciones inseguras en robotica: al ser un modelo VLA, los errores se traducen en movimientos fisicos, por lo que requiere limites de seguridad en el controlador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener restricciones adicionales no documentadas aqui.
- El repositorio tiene 0 likes y 680 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se ofrecen cuantizaciones con imatrix/weighted por parte del autor en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Armstral-3B-GGUF
- Modelo base: https://huggingface.co/styal/Armstral-3B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Armstral-3B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes del cuantizador: https://huggingface.co/mradermacher/model_requests

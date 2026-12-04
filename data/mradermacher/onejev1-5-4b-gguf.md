# mradermacher/OneJev1.5-4B-GGUF

## Resumen

OneJev1.5-4B-GGUF es la version cuantizada en formato GGUF del modelo OmniJev/OneJev1.5-4B, un modelo multimodal de 4.841.450.496 parametros (aproximadamente 4,8 mil millones) orientado a la toma de decisiones calibrada, el control de agentes de interfaz grafica (GUI agents) y el procesamiento de video. El trabajo de cuantizacion lo firma mradermacher, un perfil conocido en Hugging Face por publicar versiones GGUF de modelos populares para su uso con llama.cpp y entornos de inferencia local. La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal especializado en hardware de consumo, algo poco habitual en la categoria de agentes GUI.

El modelo base pertenece a la familia OneJev, que segun sus etiquetas se posiciona como un "system-one decision model" con capacidades de calibracion: es decir, no solo genera respuestas, sino que produce estimaciones de confianza o decisiones calibradas en tareas de interaccion con entornos visuales. Incorpora modulos multimodales (el archivo mmproj separado en los quants lo confirma) para procesar imagenes y video, lo que lo hace adecuado para tareas de automatizacion de interfaces y analisis de secuencias visuales.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, y el modelo esta etiquetado unicamente en ingles. La informacion publica disponible es limitada: la model card del repositorio GGUF es una plantilla generica de mradermacher y no incluye detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks, por lo que muchos apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con modulo mmproj separado; probable transformer con proyector visual) |
| Parametros totales | 4.841.450.496 (aprox. 4,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 para el modulo multimodal |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (original en safetensors segun el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base OmniJev/OneJev1.5-4B en la documentacion proporcionada. Las etiquetas del repositorio indican que se trata de un modelo multimodal con soporte para video e imagenes, lo que implica la presencia de un codificador visual y un proyector que mapea las representaciones visuales al espacio del modelo de lenguaje. El hecho de que los quants GGUF incluyan archivos mmproj separados (en f16 y Q8_0) confirma esta separacion entre el tronco linguistico y el modulo de proyeccion multimodal.

El modelo se presenta como un "system-one decision model" con capacidades de calibracion, terminos que sugieren un entrenamiento orientado a producir decisiones con estimaciones de confianza, probablemente mediante tecnicas de ajuste supervisado o aprendizaje por refuerzo con senales de calibracion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Toda esta informacion se marca como no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Procesamiento multimodal de imagenes y video mediante el modulo mmproj, orientado a tareas de comprension visual.
- Control de agentes de interfaz grafica (GUI agents): interpretacion de capturas de pantalla y generacion de acciones sobre interfaces.
- Toma de decisiones calibrada: el modelo esta disenado para producir decisiones acompanadas de estimaciones de confianza (etiqueta "calibration").
- Razonamiento de tipo "system-one": terminologia que sugiere respuestas rapidas e intuitivas en lugar de cadenas de razonamiento largas, aunque no se detalla el mecanismo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: parcialmente implicito por su orientacion a GUI agents, pero no documentado explicitamente.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio: vision y video confirmados por las etiquetas; audio no disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz de usuario: el modelo puede interpretar capturas de pantalla de aplicaciones y decidir la siguiente accion (clic, escritura, navegacion), lo que permite construir suites de test end-to-end que se adaptan a cambios de layout sin selectores fragiles.
- Agentes de escritorio y RPA inteligente: integrado en un pipeline de automatizacion de procesos robóticos, el modelo analiza el estado visual de la pantalla y genera acciones calibradas, reduciendo errores en flujos con estados ambiguos gracias a su capacidad de calibracion.
- Analisis de video para monitorizacion: al aceptar entradas de video, puede emplearse para resumir secuencias, detectar eventos o responder preguntas sobre el contenido visual en tareas de vigilancia o analisis de grabaciones.
- Asistente de accesibilidad: un agente que describe el estado de una interfaz grafica y sugiere acciones a usuarios con discapacidad visual, ejecutandose localmente en hardware de consumo gracias a la cuantizacion Q4_K_M (3,2 GB).
- Prototipado rapido de agentes multimodales en local: investigadores que necesiten validar hipotesis sobre calibracion de decisiones pueden desplegar el modelo con llama.cpp u Ollama en una estacion de trabajo sin GPU dedicada de gama alta.
- Clasificacion y enrutamiento de tickets con capturas: en atencion al cliente, el modelo puede recibir una captura de pantalla del error del usuario y decidir la categoria del ticket con un nivel de confianza asociado, permitiendo escalado automatico cuando la calibracion es baja.
- Educacion y demostraciones: al ser un modelo pequeno y de licencia permisiva, sirve para ensenar tecnicas de agentes GUI y calibracion en cursos y talleres sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF es una plantilla generica de cuantizacion y no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de agentes GUI o calibracion. Tampoco se dispone de datos del modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,2 GB (Q2_K) y 9,8 GB (f16), pasando por 3,0-3,2 GB en Q4_K_S/Q4_K_M y 5,3 GB en Q8_0. A estas cifras hay que sumar el modulo mmproj (0,5 GB en Q8_0 o 0,8 GB en f16) si se usa la parte multimodal.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM puede ejecutar los quants Q4 en adelante; una RTX 3060 de 12 GB o una RTX 4070 permiten Q8_0 con comodidad. Para f16 se recomienda una RTX 4090 o una A100/H100, aunque el modelo es lo bastante pequeno para que GPU de datacenter sean innecesarias.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas con 6 GB o mas, e incluso en GPUs integradas con memoria unificada suficiente para los quants Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modulo multimodal se requiere un runtime con soporte mmproj (llama.cpp reciente o Ollama). vLLM y TGI no consumen GGUF de forma nativa, por lo que habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. En un modelo de 4,8 B con quant Q4 en una GPU consumer moderna es razonable esperar decenas de tokens por segundo, pero no se aportan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.5-4B (este) | 4,8 B | no disponible | Si (imagen/video) | Apache 2.0 | GGUF y safetensors |
| Qwen2.5-VL-3B | 3,75 B | 32k (aprox., segun version) | Si (imagen/video) | Apache 2.0 | safetensors, GGUF de terceros |
| Llama 3.2 3B | 3,2 B | 128k | No (solo texto en esta talla) | Llama 3.2 Community License | safetensors, GGUF oficial |
| SmolVLM-2B | 2,25 B | no disponible | Si (imagen) | Apache 2.0 | safetensors, GGUF |

La comparacion es orientativa: OneJev1.5-4B se distingue por su enfoque especifico en agentes GUI y calibracion de decisiones, un nicho que los modelos generalistas multimodales de talla similar no cubren de forma explicita. No se dispone de datos de rendimiento comparativo para respaldar afirmaciones de superioridad en ninguna tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse presumiblemente con datos en ingles y capturas de interfaces, puede heredar sesgos de representacion visual y cultural de dichos datasets.
- Riesgo de alucinacion: no cuantificado. En tareas de decision sobre interfaces, una alucinacion puede traducirse en acciones erroneas sobre el sistema, por lo que se recomienda validacion externa y limites de confianza.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; su uso en castellano no esta garantizado ni evaluado. La longitud de contexto no se especifica, lo que impide planificar tareas con historiales largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base por si anade condiciones adicionales no reflejadas en el repositorio GGUF.
- Caveats para produccion: la model card es una plantilla generica sin informacion sobre seguridad, evaluacion o limitaciones; el modelo tiene 0 likes y 719 descargas, lo que sugiere poca validacion comunitaria. Los quants ponderados/imatrix no estan disponibles, solo los estaticos. Para uso multimodal es imprescindible emparejar el quant del tronco con el mmproj correspondiente y un runtime con soporte adecuado.
- Al ser un modelo "system-one", puede no ser adecuado para tareas que requieran razonamiento profundo en multiples pasos; su punto fuerte declarado es la decision rapida y calibrada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OneJev1.5-4B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev1.5-4B
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#OneJev1.5-4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de quant (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png

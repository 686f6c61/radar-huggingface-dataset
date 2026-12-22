# Asher-1/map_anything_vggt

## Resumen

`Asher-1/map_anything_vggt` es un repositorio de pesos en formato GGUF publicado por el usuario Asher-1 que contiene el modelo MapAnything dentro del proyecto MultiViewRecon, un runtime en C++ para reconstruccion 3D multi-vista. El modelo no es un modelo de lenguaje: es una red de vision para reconstruccion geometrica (estimar camaras, profundidad y nubes de puntos a partir de varias imagenes de una misma escena), empaquetada en GGUF para ser cargada por el runtime C++ del proyecto MultiViewRecon en lugar de PyTorch.

El repositorio tiene 98,8 GB y los metadatos del Hub indican 571.170.440 parametros de pesos completos. Segun la model card del proyecto, MapAnything es una de las nueve arquitecturas soportadas por MultiViewRecon y se distribuye en tres niveles de cuantizacion (f16, q8_0 y q5_K), con soporte de "encoders de priors geometricos multimodales" desde el 21 de diciembre de 2026. Es relevante porque permite ejecutar reconstruccion 3D multi-vista de forma local con backend ggml (CUDA, Vulkan y CPU) sin depender de PyTorch, algo poco habitual en este tipo de modelos.

La informacion disponible sobre el modelo concreto es escasa: la model card es en realidad la documentacion agregada de todo el proyecto MultiViewRecon y no detalla la ficha individual de MapAnything. No hay pipeline, licencia ni idiomas declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de reconstruccion 3D multi-vista; arquitectura "unificada multimodal" segun la model card del proyecto) |
| Parametros totales | 571.170.440 (metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa conjuntos de 2, 4, 8 y 16 vistas en los benchmarks) |
| Tipos de cuantizacion | f16, q8_0, q5_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (runtime C++ MultiViewRecon sobre ggml v0.27.0) |

## Arquitectura y entrenamiento

La model card del proyecto describe MapAnything como una "arquitectura unificada multimodal" que acepta priors geometricos oficiales como entrada nativa en C++: rayos, profundidad a lo largo del rayo (`depth_along_ray`), poses de camara (cuaterniones y traslaciones) y escala metrica. El resto de modelos del proyecto (vggt, pi3, pi3x, pi4, dust3r, moge2, moge3) no tienen ruta de entrada de priors y operan solo con imagenes. Los pesos se distribuyen en GGUF y el runtime los carga con ggml; desde el 17 de octubre de 2026 el runtime almacena los pesos f16 como f32, por lo que f16 es el nivel de maxima precision en todos los modelos.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si hubo ajuste por refuerzo o preferencias. Tampoco se detalla la innovacion arquitectonica concreta de MapAnything mas alla de su capacidad de fusionar priors geometricos multimodales. El proyecto si documenta innovaciones de ingenieria del runtime: backend ggml 0.27.0 con cuatro parches por backend (generico, CUDA, Vulkan y CPU), y el uso de `NV_coopmat2` en Vulkan (desactivado por defecto desde el 10 de diciembre de 2026).

## Capacidades

- Reconstruccion 3D multi-vista a partir de 2, 4, 8 y 16 imagenes de una misma escena.
- Estimacion de poses de camara, profundidad y escala metrica.
- Entrada nativa de priors geometricos: rayos, profundidad a lo largo del rayo, poses de camara y escala metrica.
- Ejecucion en C++ mediante ggml con backends CUDA, Vulkan y CPU.
- Tres niveles de cuantizacion para ajustar precision y tamano (f16, q8_0, q5_K).
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta tool calling ni agentes, y no tiene capacidades multilingues.

## Casos de uso

- Reconstruccion de escenas en local sin PyTorch: el runtime C++ de MultiViewRecon carga el GGUF y reconstruye la geometria de una escena a partir de un conjunto de fotografias, util en entornos sin GPU de datacenter o con requisitos de privacidad.
- Fotogrametria de bajo coste en CPU: con el backend CPU de ggml y cuantizacion q8_0 o q5_K se puede procesar un conjunto de vistas en una maquina sin GPU, aceptando mayor latencia a cambio de no requerir acelerador.
- Integracion en pipelines de vision por computador: al ser un binario C++ con GGUF, se puede invocar desde scripts o servicios para generar nubes de puntos y poses de camara en un flujo de post-procesado.
- Reconstruccion asistida por priors: cuando se dispone de poses aproximadas o profundidad previa (por ejemplo de un SLAM o de un sensor), MapAnything puede consumirlas nativamente y refinar la reconstruccion, algo que los otros modelos del proyecto no permiten.
- Evaluacion comparativa de metodos de reconstruccion: el proyecto incluye harness de benchmark sobre ETH3D con vistas 2/4/8/16 y 50 conjuntos, por lo que el modelo sirve para reproducir y comparar resultados frente a vggt, pi3, dust3r o moge.
- Prototipado de realidad aumentada o robotica: la salida de poses y profundidad sirve para inicializar mapas o alinear camaras en aplicaciones de captura 3D, siempre que se acepte la latencia del runtime C++.
- Despliegue en GPU de consumo: con cuantizacion q8_0 o q5_K y backend Vulkan o CUDA, el modelo puede ejecutarse en equipos de escritorio para experimentacion.

## Benchmarks y rendimiento

La model card del proyecto menciona evaluaciones de precision multi-vista sobre ETH3D con protocolo TDX-style (muestreo aleatorio de MapAnything, semilla 777, covisibilidad 0,025, vistas 2/4/8/16, 50 conjuntos, parches 512x336 patch-16 y 518x336 patch-14, pesos iguales por numero de vistas, C++ f16), pero no incluye en la informacion proporcionada la tabla de resultados numericos por modelo. Tampoco se han publicado en la informacion disponible resultados de benchmarks individuales de MapAnything (MMLU, HumanEval, GSM8K u otros no aplican por no ser un modelo de lenguaje).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 571 millones de parametros, en f16 los pesos ocupan aproximadamente 1,1 GB; en q8_0 alrededor de 0,6 GB; en q5_K alrededor de 0,4 GB. El repositorio completo ocupa 98,8 GB porque incluye los 32 GGUF de todo el proyecto, no solo MapAnything.
- GPU recomendadas: no disponibles en la informacion proporcionada. El proyecto soporta backends CUDA y Vulkan de ggml, por lo que cabe esperar compatibilidad con GPUs NVIDIA y con GPUs con soporte Vulkan, pero no se detallan modelos concretos.
- GPU de consumo: por el tamano de pesos (inferior a 2 GB en f16), es plausible que quepa en GPUs de consumo, aunque la informacion no lo confirma con modelos concretos.
- Opciones de despliegue: runtime C++ propio de MultiViewRecon sobre ggml 0.27.0 con parches para generico, CUDA, Vulkan y CPU. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card cita mediciones de latencia CUDA/Vulkan del 27 y 28 de noviembre de 2026 y de CPU del 28 de noviembre de 2026, pero los valores numericos no estan incluidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / vistas | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MapAnything (este) | 571.170.440 | 2/4/8/16 vistas en benchmark | f16, q8_0, q5_K | no disponible | GGUF en Asher-1/map_anything_vggt |
| VGGT (vggt-omega-1b, vggt-1b) | no disponible | 2/4/8/16 vistas | f16, q8_0, q6_K (omega); f16, q8_0 (vggt-1b) | no disponible | GGUF en el mismo proyecto |
| Pi3 / Pi3X / Pi4 | no disponible | 2/4/8/16 vistas | f16, q8_0, q5_K / q6_K segun variante | no disponible | GGUF en el mismo proyecto |
| DUSt3R | no disponible | 2/4/8/16 vistas | f16, q8_0, q6_K | no disponible | GGUF en el mismo proyecto |

La comparativa se limita a los modelos del mismo proyecto MultiViewRecon, ya que no se dispone de datos de parametros, licencia ni rendimiento de alternativas externas. MapAnything se distingue de ellos por aceptar priors geometricos multimodales de forma nativa y por usar q5_K como nivel de cuantizacion K-quant (frente a q6_K en omega, pi3x y dust3r).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo, razonamiento ni tareas conversacionales.
- La informacion del Hub no declara licencia; antes de un uso comercial o redistribucion hay que consultar el repositorio GitHub del proyecto.
- La model card disponible es la documentacion agregada del proyecto MultiViewRecon, no una ficha individual de MapAnything; faltan datos de entrenamiento, sesgos y limitaciones especificas.
- El repositorio ocupa 98,8 GB porque agrupa 32 GGUF de nueve arquitecturas; descargar el repo completo no es necesario para usar solo MapAnything.
- Los resultados de precision dependen del protocolo de evaluacion (ETH3D, vistas 2/4/8/16, 50 conjuntos) y de la cuantizacion elegida; no se han facilitado los numeros concretos.
- El runtime depende de ggml 0.27.0 con parches propios; versiones distintas de ggml pueden no ser compatibles.
- El modelo requiere el runtime C++ de MultiViewRecon; no hay integracion documentada con ecosistemas como llama.cpp, vLLM u Ollama.
- Riesgo de alucinacion geometrica: como todo metodo de reconstruccion, puede producir poses o profundidades plausibles pero incorrectas en escenas con poca textura, oclusiones severas o cambios de iluminacion; no se documentan tasas de fallo.
- No se declaran idiomas ni sesgos; al no procesar texto, los sesgos linguisticos no aplican, pero si los sesgos de los datos de imagenes de entrenamiento, que no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-1/map_anything_vggt
- Repositorio GitHub del proyecto: https://github.com/Asher-1/MultiViewRecon
- Repositorio del proyecto hermano loopmap-ggml: https://github.com/Asher-1/loopmap-ggml
- Repositorio Hugging Face del proyecto completo (32 GGUF): https://huggingface.co/Asher-1/multi_view_recon

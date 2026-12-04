# Chungulus/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por Alibaba Qwen, distribuido en este repositorio como cuantizaciones GGUF por el usuario Chungulus. El modelo base combina una arquitectura de mezcla de expertos (MoE) con capacidad de procesamiento de imagen y texto, lo que lo sitúa en la categoría de modelos multimodales de gran tamano con activacion eficiente. La nomenclatura "35B-A3B" indica 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, un diseno que busca reducir el coste computacional de inferencia manteniendo la capacidad del modelo.

El repositorio proporciona un conjunto completo de cuantizaciones GGUF (desde Q2_K hasta Q8_0, incluyendo variantes IQ4_NL e IQ4_XS) pensadas para su uso con llama.cpp. Incluye ficheros de proyeccion multimodal ("ple-" y "mmproj") necesarios para el procesamiento de imagenes, lo que permite desplegar el modelo completo en entornos locales con hardware de consumo.

La relevancia de esta ficha radica en que facilita el acceso a un modelo multimodal MoE de ultima generacion en formato cuantizado, con licencia Apache 2.0, lo que permite uso comercial y despliegue en infraestructura propia. No obstante, el repositorio es de creacion muy reciente y no presenta descargas ni validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer (detalles no disponibles) |
| Parametros totales | 35B (segun nomenclatura); 20.480.458.752 segun safetensors del modelo base |
| Parametros activos | Aproximadamente 3B (segun nomenclatura "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token. Esta configuracion permite que cada token active solo una fraccion de los expertos, reduciendo el coste de computo en inferencia respecto a un modelo denso del mismo tamano total. La pipeline declarada es image-text-to-text, lo que confirma capacidades multimodales de entrada (imagen y texto) con salida de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal. La model card del repositorio cuantizado se limita a describir los ficheros GGUF y las instrucciones de uso con llama.cpp, sin aportar detalles sobre el entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de imagen y texto (image-text-to-text): acepta imagenes como entrada junto con prompts de texto mediante el proyector multimodal incluido en el repositorio.
- Capacidades de codigo y matematicas: presumibles por la familia Qwen, aunque no confirmadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo de razonamiento extendido (thinking mode): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto con preguntas en texto, gracias a su pipeline image-text-to-text y al proyector F16 incluido. Adecuado para extraccion de informacion de facturas o formularios.
- Asistencia en escritorio local: con cuantizaciones Q4_K_M o Q5_K_M puede desplegarse en llama.cpp sobre GPU de consumo, ofreciendo un asistente multimodal sin conexion para tareas de resumen y descripcion de imagenes.
- Generacion de codigo en entornos con recursos limitados: la activacion de solo ~3B parametros por token reduce el coste de inferencia frente a modelos densos de 35B, lo que lo hace viable en estaciones de trabajo con una sola GPU.
- Prototipado de agentes multimodales: la licencia Apache 2.0 permite integrar el modelo en pipelines de agentes que combinen vision y texto sin restricciones comerciales.
- Investigacion en cuantizacion y eficiencia: el repositorio ofrece doce niveles de cuantizacion, lo que permite estudiar el impacto de la precision en tareas multimodales de forma controlada.
- Despliegue en servidores sin GPU de gama alta: las variantes Q2_K y Q3_K permiten ejecutar el modelo en CPU o GPU con poca VRAM, util para entornos de pruebas o demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q8_0 ronda los 35-38 GB; Q6_K en torno a 27-29 GB; Q5_K_M aproximadamente 24-25 GB; Q4_K_M cerca de 20-22 GB; Q3_K_M alrededor de 16-18 GB; Q2_K en torno a 12-14 GB. Estimaciones orientativas basadas en el tamano de parametros; no confirmadas por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; RTX 3090 o 4080 para Q4_K_S y Q3_K_L.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y Q3 en tarjetas de 16-24 GB; Q2_K podria caber en 12-16 GB.
- Opciones de despliegue: llama.cpp (build compatible con Qwen4, commit 59b7165), con soporte de `--shard` para ficheros divididos y `--mmproj` para imagenes. Otros motores no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF, safetensors | Multimodal MoE |
| Modelos densos de ~7-8B | 7-8B | Variable | Variable | GGUF, safetensors | Menor capacidad, sin MoE |
| Modelos MoE de ~30B con ~3B activos | ~30B / ~3B | Variable | Variable | GGUF, safetensors | Categoria comparable; datos concretos no disponibles |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; los ficheros no han sido verificados por terceros.
- La discrepancia entre los 35B declarados en el nombre y los 20.480.458.752 parametros reportados en safetensors del modelo base debe tenerse en cuenta al planificar recursos.
- No se especifican idiomas soportados, contexto maximo ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente el rendimiento, especialmente en tareas multimodales.
- Requiere un build de llama.cpp especifico (commit 59b7165) para funcionar; otros motores no estan confirmados.
- La licencia Apache 2.0 permite uso comercial, pero debe consultarse el fichero LICENSE del repositorio para los terminos exactos de redistribucion.
- El modelo base procede de un commit concreto (849378c8); cambios posteriores en el modelo original no se reflejan aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Build de llama.cpp compatible: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Repositorios de cuantizacion individual (ejemplos): https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q4_K_M-GGUF , https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q8_0-GGUF

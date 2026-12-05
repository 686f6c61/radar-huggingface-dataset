# goodmai/Qwen3.6-35B-A3B-8bit

## Resumen

Qwen3.6-35B-A3B-8bit es una cuantizacion a 8 bits del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicada por el usuario goodmai en formato MLX para su ejecucion nativa en Apple Silicon. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 35.107.181.936 parametros totales y, segun la nomenclatura "A3B", aproximadamente 3.000 millones de parametros activos por token. Esta version concreta es una conversion realizada con mlx-vlm 0.4.4 a partir de la version oficial de mlx-community, empaquetada en safetensors y pensada para inferencia multimodal imagen-texto.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes en un mismo artefacto: arquitectura MoE de gran tamano total pero bajo coste de computo por token, capacidad de entrada de imagenes (pipeline image-text-to-text) y un formato optimizado para hardware Apple. Sin embargo, la informacion publicada por el autor es extremadamente escasa: la model card es practicamente un volcado de la conversion de mlx-community, sin datos de entrenamiento, benchmarks ni idiomas declarados explicitamente.

Por tanto, esta ficha debe leerse con cautela: los datos tecnicos proceden del repositorio y de la metadata de Hugging Face, mientras que las capacidades y el rendimiento se infieren de la familia Qwen3.6 y del modelo base referenciado, no de una evaluacion independiente de esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3.6; tag qwen3_5_moe |
| Parametros totales | 35.107.181.936 (35,1 B) |
| Parametros activos | aproximadamente 3 B por token (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (unica variante publicada en este repo); el modelo base admite otras conversiones en mlx-community |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |
| Tamano del repositorio | 37,7 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Herramienta de conversion | mlx-vlm 0.4.4 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts de la familia Qwen3.6, identificado en los tags como `qwen3_5_moe`. La nomenclatura "35B-A3B" indica 35.100 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que implica un enrutamiento disperso hacia un subconjunto de expertos en cada capa MoE. Esta configuracion reduce el coste computacional de la inferencia respecto a un modelo denso del mismo tamano total, a cambio de un mayor consumo de memoria para almacenar todos los expertos. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta imagenes como entrada ademas de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo original en la informacion proporcionada. La unica operacion documentada es la conversion a MLX mediante mlx-vlm 0.4.4 a partir de la version de mlx-community, que a su vez deriva del checkpoint oficial Qwen/Qwen3.6-35B-A3B. La cuantizacion a 8 bits reduce el peso en disco y en memoria respecto al original en precision completa, pero no altera la arquitectura.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto, segun el tag "conversational" del repositorio.
- Procesamiento multimodal imagen-texto: el pipeline image-text-to-text implica capacidad de describir, analizar y responder preguntas sobre imagenes.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3.6-35B-A3B.
- Capacidad potencial de generacion de codigo y matematicas, coherente con la familia Qwen, aunque no verificada en esta cuantizacion.
- Soporte multilingue presumible por la familia Qwen, aunque los idiomas no estan declarados en la model card.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking ni agentes multi-paso para esta version concreta.

## Casos de uso

- Asistente multimodal local en macOS: el modelo puede ejecutarse en Apple Silicon mediante mlx-vlm o Basalt v0.11.0 para describir imagenes y mantener conversaciones multi-turno, sin depender de servicios en la nube.
- Analisis de documentos escaneados o capturas: al aceptar entrada de imagen, puede extraer informacion de facturas, formularios o graficos y responder preguntas sobre ellos en local.
- Prototipado rapido de aplicaciones de vision-lenguaje: investigadores que trabajan en Mac pueden validar pipelines image-text-to-text antes de migrar a infraestructura GPU, gracias a la conversion MLX.
- Generacion asistida de codigo en entornos de desarrollo para macOS: integrable en editores o scripts mediante la CLI de mlx-vlm, con la ventaja de mantener los datos en la maquina.
- Experimentacion con arquitecturas MoE: util para estudiar el comportamiento de un modelo de 35 B totales y 3 B activos en hardware de consumo, comparando latencia y calidad frente a modelos densos.
- Despliegue de un servidor REST local: la model card menciona `basalt serve --rest`, lo que permite exponer el modelo como API local para pruebas de integracion en aplicaciones de escritorio.
- Educacion e investigacion sin conexion: uso en entornos con requisitos de privacidad donde no se permite enviar imagenes ni texto a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra metrica, y tampoco se aportan mediciones de latencia o throughput para esta cuantizacion de 8 bits.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 37,7 GB, por lo que se necesita al menos esa cantidad de memoria disponible para cargar los pesos en 8 bits; en la practica, conviene disponer de 40-48 GB libres para margen de contexto y cache.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente. Un Mac con 48 GB o 64 GB (M2 Max, M2 Ultra, M3 Max, M4 Max o superiores) es el escenario realista; un equipo de 32 GB no podria cargar el modelo completo.
- GPU NVIDIA: no es el formato nativo; requeriria conversion a otro runtime. No se documenta compatibilidad con CUDA en esta version.
- Cabe en GPU de consumo: no en tarjetas de 24 GB (RTX 4090) por el tamano del repositorio; si en configuraciones con memoria unificada amplia o en GPUs profesionales de 48 GB o mas tras conversion.
- Opciones de despliegue: mlx-vlm (CLI `python -m mlx_vlm.generate`), Basalt v0.11.0 (macOS, Swift, con `--expert-streaming`), y potencialmente otras herramientas MLX. No se documenta vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles. La opcion `--expert-streaming` de Basalt sugiere que el autor contempla escenarios con memoria limitada mediante carga dinamica de expertos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.6-35B-A3B-8bit | 35,1 B totales, ~3 B activos | no disponible | Apache 2.0 | MLX safetensors 8-bit | Hugging Face, 123 descargas |
| mlx-community/Qwen3.6-35B-A3B-8bit | 35,1 B totales, ~3 B activos | no disponible | Apache 2.0 | MLX safetensors 8-bit | Hugging Face (origen de esta conversion) |
| Qwen/Qwen3.6-35B-A3B | 35,1 B totales, ~3 B activos | no disponible | Apache 2.0 | safetensors (precision original) | Hugging Face (modelo oficial) |

Las tres variantes comparten arquitectura y licencia; difieren en el formato y el nivel de cuantizacion. Esta version es una redistribucion de la de mlx-community con un wrapper de ejecucion propio (Basalt). No se dispone de datos de rendimiento comparado entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Informacion documental muy escasa: la model card no describe datos de entrenamiento, idiomas, contexto ni evaluaciones, lo que dificulta validar el modelo para produccion.
- Es una cuantizacion a 8 bits: puede presentar una ligera perdida de calidad respecto al checkpoint original en precision completa, no cuantificada en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de benchmarks publicados para esta version.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.6-35B-A3B enlazada en la model card antes de desplegar.
- Dependencia de hardware Apple Silicon: el formato MLX limita su uso a macOS con chips M-series; no es portable directamente a CUDA sin conversion.
- Repositorio con muy baja adopcion (123 descargas, 0 likes) y creado en noviembre de 2026: no hay evidencia de comunidad que valide su calidad.
- La model card incluye enlaces a herramientas de terceros (Basalt) y contenido en ruso; verificar la procedencia y el soporte de dichas herramientas antes de usarlas en entornos productivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/Qwen3.6-35B-A3B-8bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Conversion upstream en mlx-community: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-8bit
- Repositorio Basalt (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo de ejecucion en Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.6-35B-A3B-8bit&role=moe-stream
- Libreria mlx-vlm: no se proporciona enlace directo en la informacion disponible

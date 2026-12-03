# mradermacher/Qwen3.5-2B-MoE-A1.3B-abliterated-i1-GGUF

## Resumen

Qwen3.5-2B-MoE-A1.3B-abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo base luvette/Qwen3.5-2B-MoE-A1.3B-abliterated, publicada por mradermacher, un autor conocido en Hugging Face por generar versiones cuantizadas de modelos open source con la libreria llama.cpp. El modelo parte de una variante "abliterated" (es decir, con los mecanismos de rechazo suavizados o eliminados mediante tecnicas de edicion de pesos) de un modelo Qwen3.5 con arquitectura de mezcla de expertos (MoE) y un total de 1.888.165.696 parametros.

La propuesta del modelo es ofrecer una version ligera y ejecutable en hardware de consumo, con un unico archivo GGUF que oscila entre 0,9 GB (IQ1_S) y 1,7 GB (Q6_K), lo que lo hace apto para equipos con poca VRAM o incluso para inferencia en CPU. La arquitectura MoE con aproximadamente 1.300 millones de parametros activos (segun el nombre del modelo) permite un equilibrio entre calidad de generacion y velocidad de inferencia, algo relevante para prototipado rapido y despliegues en el borde.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado como conversacional, con soporte para transformers y endpoints compatibles. No obstante, la informacion publica disponible es limitada: no se detallan los datos de entrenamiento, la longitud de contexto, los idiomas soportados ni los resultados de benchmarks, por lo que muchas especificaciones deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen3.5, con tag delta_net |
| Parametros totales | 1.888.165.696 (1,89 mil millones) |
| Parametros activos | Aproximadamente 1.300 millones (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, Q2_K_S, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, IQ4_NL, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix y estaticas) |
| Idiomas soportados | Ingles (segun la model card); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) derivada de la familia Qwen3.5, con un total de 1.888.165.696 parametros y aproximadamente 1.300 millones activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano. La etiqueta delta_net sugiere la presencia de componentes de atencion lineal o mecanismos delta en la arquitectura, aunque la model card no proporciona detalles tecnicos sobre la configuracion de capas, numero de expertos, funcion de activacion ni estrategia de enrutamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. El modelo base es una version "abliterated", lo que implica que se han modificado los pesos para reducir la tendencia a rechazar peticiones, una tecnica habitual en la comunidad open source para obtener modelos menos restrictivos. Esta cuantizacion concreta ha sido generada con imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precision, y se ofrecen tanto versiones i1 (imatrix) como estaticas en el repositorio hermano.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como conversacional y puede mantener dialogos multi-turno.
- Razonamiento basico y respuesta a instrucciones, aunque sin datos publicos que cuantifiquen su rendimiento.
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles; no se confirman otros idiomas.
- Modo "uncensored"/abliterated: el modelo ha sido modificado para reducir rechazos, lo que puede ser util en escenarios creativos o de investigacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido en local: gracias a su tamano reducido (1,4 GB en Q4_K_M) y a la cuantizacion GGUF, se puede ejecutar en un portatil con 8 GB de RAM para probar flujos conversacionales sin depender de la nube.
- Generacion de texto creativo sin restricciones: la variante abliterated reduce los rechazos, lo que la hace adecuada para escritura de ficcion, guiones o contenido experimental donde otros modelos aplican filtros.
- Asistentes conversacionales embebidos: su bajo consumo de recursos permite integrarlo en aplicaciones de escritorio o moviles mediante llama.cpp u Ollama, ofreciendo respuestas locales y privadas.
- Investigacion sobre alineacion y seguridad: util para estudiar el comportamiento de modelos abliterated frente a modelos alineados, comparando tasas de rechazo y calidad de respuesta.
- Generacion de codigo en entornos con recursos limitados: aunque no se confirma soporte especifico, el modelo puede emplearse para autocompletado o explicacion de fragmentos en editores ligeros.
- Educacion y demos: su facilidad de despliegue lo convierte en una opcion para talleres, tutoriales y demostraciones de arquitecturas MoE en hardware de consumo.
- Filtrado y clasificacion de texto: puede utilizarse para tareas de etiquetado o resumen en pipelines de bajo coste, siempre que se valide su calidad en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 GB (IQ1_S) y 2 GB (Q6_K) para los pesos; se recomienda al menos 4 GB de VRAM/RAM para margen de contexto y overhead.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU gracias al formato GGUF.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en Raspberry Pi o dispositivos de borde con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para transformers se requeriria el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion elegida. En CPU moderna se esperan velocidades de decenas de tokens por segundo con cuantizaciones Q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-MoE-A1.3B-abliterated-i1-GGUF (este) | 1,89 B totales / ~1,3 B activos | no disponible | Apache 2.0 | GGUF | Cuantizado por mradermacher, abliterated |
| Qwen3.5-2B-MoE-A1.3B-abliterated (base) | 1,89 B totales / ~1,3 B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Qwen3.5-2B-MoE-A1.3B (original, si existe) | ~1,89 B | no disponible | Apache 2.0 | safetensors | Version no abliterated, no confirmada en la informacion |
| Otros modelos MoE pequenos (p. ej., Qwen1.5-MoE-A2.7B) | 14,3 B totales / 2,7 B activos | 32k (tipico) | Apache 2.0 | safetensors/GGUF | Mayor tamano y coste, no directamente comparable |

La comparativa con alternativas de la misma categoria es limitada porque no se dispone de datos de rendimiento ni de contexto del modelo. Se recomienda evaluar directamente contra otros modelos pequenos (p. ej., TinyLlama, Phi-2, Qwen2.5-1.5B) en las tareas concretas de interes.

## Limitaciones y advertencias

- La informacion publica es muy escasa: no se detallan datos de entrenamiento, contexto, idiomas ni benchmarks, lo que dificulta evaluar su calidad real.
- El modelo es una variante abliterated, lo que puede aumentar el riesgo de generar contenido sesgado, ofensivo o inapropiado; no se recomienda su uso en produccion sin filtros adicionales.
- Riesgo de alucinacion: al ser un modelo pequeno (1,3 B activos), la probabilidad de inventar informacion es alta, especialmente en tareas de conocimiento factual.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la legalidad del contenido generado.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso practico.
- No se confirma soporte de tool calling, agentes ni vision; no asumir estas capacidades sin validacion.
- El repositorio tiene 27,2 GB debido a la multitud de cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-2B-MoE-A1.3B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/luvette/Qwen3.5-2B-MoE-A1.3B-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Qwen3.5-2B-MoE-A1.3B-abliterated-i1-GGUF
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

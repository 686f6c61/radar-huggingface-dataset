# mradermacher/Zedev-134m-GGUF

## Resumen

Zedev-134m-GGUF es la version cuantizada en formato GGUF del modelo base Meridian-MRM/Zedev-134m, un modelo de lenguaje causal de tipo base (no instruido) con 134.467.968 parametros (aproximadamente 134 millones). Lo desarrolla Meridian-MRM y lo cuantiza mradermacher, un autor conocido en Hugging Face por publicar versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo se etiqueta como qwen3, lo que sugiere que su arquitectura deriva de la familia Qwen3, aunque la model card no detalla la arquitectura con precision.

La relevancia de este modelo radica en su tamano reducido (134 M de parametros) y su licencia Apache 2.0, que permite uso comercial sin restricciones. Esta pensado como modelo base para experimentacion, ajuste fino y despliegue en entornos con recursos muy limitados, no como un asistente listo para produccion. Al ser un modelo base, no ha pasado por un proceso de alineacion tipo RLHF o DPO, por lo que genera continuaciones de texto en lugar de respuestas conversacionales.

La informacion disponible es escasa: la model card del repositorio GGUF se limita a listar las cuantizaciones estaticas generadas y no incluye detalles sobre el entrenamiento, la longitud de contexto ni resultados de benchmarks. Esta ficha refleja unicamente los datos verificables en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (etiquetado qwen3; detalles no disponibles) |
| Parametros totales | 134.467.968 |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de la etiqueta qwen3 y la clasificacion como causal-lm y base-model. Por la nomenclatura y el tamano, se trata de un transformer decoder-only de aproximadamente 134 millones de parametros, probablemente con una configuracion de capas y dimensiones similar a la de modelos pequenos de la familia Qwen3. No se dispone de datos sobre el numero de capas, dimension del hidden state, numero de cabezas de atencion ni tipo de atencion (completa o lineal).

En cuanto al entrenamiento, la model card lista dos datasets: HuggingFaceTB/dclm-edu y teknium/OpenHermes-2.5. El primero es un corpus educativo filtrado derivado de DCLM, orientado a texto de alta calidad; el segundo es un dataset de instrucciones y conversaciones. No se especifica el numero de tokens de entrenamiento, la mezcla exacta de datos, ni si hubo fases de RLHF o DPO. Al tratarse de un modelo base, es esperable que no haya pasado por alineacion por preferencias, aunque no se confirma en la informacion disponible. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles, como modelo causal base.
- Continuacion de texto y modelado de lenguaje; no esta disenado para seguir instrucciones de forma fiable al no ser un modelo instruido.
- Capacidad potencial de ajuste fino supervisado para tareas especificas gracias a su licencia permisiva y su tamano reducido.
- Soporte de tool calling / function calling: no disponible (no documentado; improbable en un modelo base de este tamano).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentacion academica y docencia: el modelo, con 134 M de parametros y cuantizaciones de 0,2 GB, permite ejecutar experimentos de generacion de texto en portatiles y equipos sin GPU dedicada, ideal para cursos sobre transformers y cuantizacion.
- Ajuste fino supervisado para dominios concretos: al ser un modelo base con licencia Apache 2.0, se puede reentrenar sobre corpus especializados (legal, medico, tecnico) en una sola GPU consumer y desplegar la version ajustada.
- Prototipado rapido de pipelines de generacion: sirve para validar infraestructura de inferencia (llama.cpp, servidores compatibles con la API de OpenAI) antes de migrar a modelos mayores, gracias a su bajo coste de computo.
- Generacion de texto en dispositivos de borde: las cuantizaciones Q4_K_M y Q5_K_M, de unos 0,2 GB, caben en telefonos, Raspberry Pi y sistemas embebidos para tareas de autocompletado o generacion de texto ligera.
- Investigacion sobre cuantizacion: el repositorio ofrece doce variantes de cuantizacion del mismo modelo, lo que permite estudiar el impacto de la cuantizacion en la perplejidad y la calidad de generacion con un modelo de referencia pequeno.
- Generacion de datos sinteticos a pequena escala: puede emplearse para producir continuaciones de texto en ingles que sirvan como datos auxiliares en pipelines de entrenamiento, siempre con revision humana dada su limitada calidad.
- Base para modelos de chat experimentales: partiendo de este modelo base, un equipo puede aplicar instruccion tuning y DPO para crear un asistente conversacional ligero y comparar su comportamiento con el modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: las cuantizaciones Q2_K a Q5_K_M ocupan aproximadamente 0,2 GB en disco; la Q8_0 y la f16 alcanzan 0,2 GB y 0,4 GB respectivamente. En la practica, la VRAM necesaria es inferior a 1 GB en todos los casos, incluyendo el contexto y los buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tambien funciona en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3060, RTX 4090, iGPU modernas) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (endpoints_compatible segun los tags), y transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zedev-134m (este) | 134 M | no disponible | Apache 2.0 | GGUF, safetensors | Base, solo ingles, cuantizaciones multiples |
| Qwen3 pequeno (familia) | no disponible | no disponible | no disponible | no disponible | El modelo se etiqueta qwen3; no se confirman variantes comparables en la informacion |
| Otros modelos base de ~100-150 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes o repetitivas; no debe usarse como asistente sin ajuste previo.
- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion y de generar contenido factualmente incorrecto, agravado por su reducido tamano y por no haber pasado por alineacion.
- Sesgos conocidos: no documentados en la informacion disponible; los datasets de origen (dclm-edu, OpenHermes-2.5) pueden introducir sesgos que no se han evaluado.
- Longitud de contexto no documentada; no se debe asumir una ventana larga en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda conservar los avisos de licencia y verificar las obligaciones de los datasets de entrenamiento.
- Calidad de las cuantizaciones: las variantes Q2_K y Q3_K_M se marcan como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- No hay garantias de soporte ni mantenimiento por parte del autor; el repositorio tiene un volumen de descargas muy bajo (101) y un solo like, lo que limita la validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zedev-134m-GGUF
- Modelo base: https://huggingface.co/Meridian-MRM/Zedev-134m
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Zedev-134m-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes del cuantizador: https://huggingface.co/mradermacher/model_requests
- Dataset dclm-edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5

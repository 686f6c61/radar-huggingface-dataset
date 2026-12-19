# merge-pt/Muse-Glimmer-1.5-30B-oQ6e

## Resumen

Muse-Glimmer-1.5-30B-oQ6e es una cuantizacion mixta de precision del checkpoint Muse-Glimmer-1.5-30B, publicada por el usuario merge-pt en Hugging Face. La cuantizacion se ha realizado con la herramienta oQ (oMLX v0.8.7), pensada para ejecucion en Apple Silicon mediante la libreria MLX, y combina pesos en 6 bits, 8 bits y BF16 dentro de un mismo checkpoint para equilibrar tamano y fidelidad numerica.

El checkpoint ocupa 25,307 GiB en disco (27,174 GB) y comprende 29,777B parametros logicos, con un promedio efectivo de 7,301 bits por peso. Incluye tanto el modelo de lenguaje (27,855B parametros) como un componente de vision (1,922B parametros), lo que sugiere una arquitectura multimodal de tipo vision-language.

Su relevancia radica en que permite ejecutar un modelo de aproximadamente 30.000 millones de parametros en hardware Apple Silicon con un consumo de almacenamiento reducido respecto al BF16 completo, manteniendo capas criticas en mayor precision. No obstante, la model card es muy escueta: no documenta la arquitectura interna, los datos de entrenamiento, los idiomas ni la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura; incluye modulo de lenguaje y modulo de vision) |
| Parametros totales | 29,777B (27,855B en el modelo de lenguaje y 1,922B en vision) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 64 y BF16; promedio efectivo 7,301 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento

La informacion disponible solo detalla la distribucion de cuantizacion, no la arquitectura del modelo base. El checkpoint se compone de dos bloques: un modelo de lenguaje de 27,855B parametros logicos que ocupa 21,728 GiB, y un modulo de vision de 1,922B parametros logicos que ocupa 3,580 GiB. La presencia de este ultimo indica que el modelo base es multimodal, aunque no se especifica el tipo de encoder visual ni el mecanismo de fusion con el lenguaje.

En cuanto a la cuantizacion, el reparto es el siguiente: 25,069B parametros (84,189% del total) en affine 6-bit con grupo de 64, con un coste de 18,969 GiB y 6,50 bits/peso efectivos; 2,785B parametros (9,352%) en affine 8-bit con grupo de 64, con 2,756 GiB y 8,50 bits/peso; y 1,923B parametros (6,459%) mantenidos en BF16, con 3,582 GiB y 16,00 bits/peso. Esta estrategia de precision mixta reserva la maxima fidelidad para un subconjunto reducido de pesos, presumiblemente capas sensibles, mientras comprime el grueso del modelo a 6 bits. La model card indica que el checkpoint se volvio a cuantizar con oMLX v0.8.7 el 19 de diciembre de 2026 y recomienda volver a descargarlo si se tenia una copia anterior. No se documentan datos de entrenamiento, tokens vistos, tecnicas de alineacion (RLHF, DPO) ni innovaciones de inferencia como decodificacion especulativa.

## Capacidades

- Generacion de texto en el modelo de lenguaje, con la calidad que ofrezca el modelo base (no documentada).
- Procesamiento de imagenes mediante el modulo de vision de 1,922B parametros, lo que apunta a capacidades multimodales de entrada visual.
- Razonamiento, codigo y matematicas: no disponible, no se documentan capacidades especificas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado en formato MLX y cuantizado a 7,301 bits/peso efectivos, por lo que puede cargarse con la libreria `mlx` en Macs con memoria unificada suficiente para alojar 25,307 GiB de pesos, evitando depender de GPUs dedicadas.
- Prototipado de aplicaciones multimodales en local: al incluir un modulo de vision de 1,922B parametros, sirve para experimentar con tareas de imagen y texto en un entorno de desarrollo sin servidores externos.
- Evaluacion comparativa de cuantizaciones: el reparto detallado por precision (6-bit, 8-bit, BF16) permite estudiar el impacto de la cuantizacion mixta frente al modelo base en tareas de generacion de texto.
- Despliegue en estaciones de trabajo con memoria unificada: el tamano de 25,307 GiB es compatible con equipos de gama alta de Apple Silicon, lo que facilita entornos de investigacion sin infraestructura de centro de datos.
- Investigacion sobre eficiencia de inferencia: el checkpoint sirve como caso de estudio de la herramienta oQ y de la estrategia de mantener un 6,459% de los pesos en BF16.
- Generacion de texto asistida por imagen en entornos offline: para escenarios con requisitos de privacidad donde no se puede enviar contenido visual a la nube, siempre que el modelo base tenga las capacidades correspondientes (no verificadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: al menos 25,307 GiB solo para los pesos en disco; con overhead de ejecucion (KV cache, activaciones) se recomienda disponer de 32 GB o mas de memoria unificada.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (series M), no a GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no disponible para NVIDIA; en Apple Silicon, modelos con 32 GB o mas de memoria unificada son el minimo razonable.
- Opciones de despliegue: libreria `mlx` de Apple y el ecosistema oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base.

## Limitaciones y advertencias

- La model card no documenta la licencia del modelo base ni del checkpoint, por lo que no puede confirmarse el uso comercial.
- No se especifican los idiomas soportados, lo que impide garantizar cobertura multilingue.
- No se documenta la longitud de contexto, un dato critico para aplicaciones de conversacion o documentos largos.
- La cuantizacion a 6 bits en el 84,189% de los pesos puede degradar la calidad respecto al modelo original; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- La cuantizacion se realizo con una version concreta de la herramienta (oMLX v0.8.7) y la model card advierte de que versiones anteriores deben volver a descargarse, lo que indica posible inestabilidad entre revisiones.
- El checkpoint esta limitado al ecosistema MLX; no es directamente utilizable en GPUs NVIDIA sin conversion adicional.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano real de los pesos.
- El modelo base no tiene informacion publica en esta ficha sobre sesgos, riesgo de alucinacion ni comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/merge-pt/Muse-Glimmer-1.5-30B-oQ6e
- Herramienta de cuantizacion oQ / oMLX: https://github.com/jundot/omlx

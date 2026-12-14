# ehzawad/ThinkingCap-gemma-4-26B-A4B-it-INT4-W4A16-experts

## Resumen

ThinkingCap-gemma-4-26B-A4B-it-INT4-W4A16-experts es una cuantizacion INT4 del modelo bottlecapai/ThinkingCap-gemma-4-26B-A4B-it, publicada por el usuario ehzawad en Hugging Face. El modelo base es un derivado de la familia Gemma 4 con arquitectura Mixture-of-Experts (MoE), segun indican las etiquetas del repositorio (gemma4, moe) y el sufijo A4B del nombre, que en la convencion de nomenclatura de Gemma indica parametros activos por token. La cuantizacion se ha realizado con llm-compressor y el formato compressed-tensors, empleando un esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) aplicado especificamente a los expertos del modelo.

El interes de esta publicacion reside en que reduce el peso del repositorio a 18,8 GB, lo que facilita el despliegue en infraestructura mas modesta que la requerida por el modelo en precision completa, manteniendo las activaciones en 16 bits para preservar calidad numerica. El modelo esta orientado a tareas agenticas y de razonamiento (etiquetas thinkingcap, agentic) y soporta entrada image-text-to-text, es decir, es multimodal. La libreria declarada es vLLM, lo que indica que el formato de pesos esta pensado para inferencia de alto rendimiento en servidor.

La licencia es restrictiva: ehzawad-research-noncommercial-1.0, con etiquetas explicitas research-only y non-commercial. Ademas, el repositorio esta sujeto a acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Gemma 4 |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16 (pesos 4 bits, activaciones 16 bits) sobre expertos |
| Idiomas soportados | no disponible |
| Licencia | ehzawad-research-noncommercial-1.0 (research-only, non-commercial) |
| Formato de pesos | safetensors con compressed-tensors (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 en configuracion MoE, con enrutamiento por token hacia un subconjunto de expertos. Esta variante cuantizada aplica cuantizacion de solo pesos a 4 bits (W4A16) exclusivamente a las capas de expertos, manteniendo las activaciones en 16 bits. La herramienta empleada es llm-compressor y el formato de serializacion es compressed-tensors, el estandar soportado nativamente por vLLM para modelos cuantizados. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base, ni sobre si se aplicaron fases de RLHF o DPO.

La innovacion tecnica principal de esta publicacion es la cuantizacion selectiva de expertos: al comprimir solo las matrices de los expertos y no el resto de la red, se reduce el peso total del repositorio a 18,8 GB conservando la precision de las capas de atencion y del router. No se han publicado detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo de pensamiento (etiquetas think), segun la denominacion ThinkingCap del modelo base.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que habilita tareas de VQA y descripcion de imagenes.
- Orientacion a flujos agenticos y razonamiento multi-paso, segun las etiquetas agentic del repositorio.
- Compatibilidad con vLLM para servir el modelo con batching continuo.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue de un asistente conversacional multimodal en servidor: el formato compressed-tensors permite cargar el modelo directamente en vLLM y servirlo con batching continuo, reduciendo el peso en memoria frente al modelo en precision completa.
- Investigacion sobre cuantizacion de modelos MoE: la publicacion sirve como referencia para estudiar el impacto de W4A16 aplicado solo a expertos en calidad y latencia, comparandolo con el modelo base sin cuantizar.
- Prototipado de agentes con entrada visual: la combinacion de pipeline image-text-to-text y etiqueta agentic permite construir prototipos que reciben capturas de pantalla o documentos escaneados y razonan sobre ellos en varios pasos.
- Evaluacion academica de modelos Gemma 4 cuantizados: util para laboratorios que necesitan ejecutar el modelo en GPUs de gama alta consumer o en nodos con VRAM limitada sin renunciar al formato nativo de vLLM.
- Experimentos de razonamiento con modo de pensamiento: el modelo base esta disenado para tareas de razonamiento extendido, y esta variante permite reproducir esos experimentos con menor huella de memoria.
- Analisis de calidad de cuantizacion en tareas de vision-lenguaje: comparar las respuestas del modelo INT4 frente al base en tareas image-text-to-text para medir la degradacion introducida por la compresion de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el. El tamano del repositorio es de 18,8 GB, dato que orienta sobre el espacio en disco pero no sobre la VRAM de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de un formato pensado para vLLM, se requiere una GPU NVIDIA con soporte de las extensiones de vLLM.
- GPU consumer: no confirmado; depende del tamano real de pesos y de la longitud de contexto, datos no disponibles.
- Opciones de despliegue: vLLM es la libreria declarada y el formato compressed-tensors es nativo de vLLM. No se confirma compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-gemma-4-26B-A4B-it-INT4-W4A16-experts (este) | no disponible (recuento sin verificar) | no disponible | INT4 W4A16 en expertos | ehzawad-research-noncommercial-1.0 | Gated en Hugging Face |
| bottlecapai/ThinkingCap-gemma-4-26B-A4B-it (base) | no disponible | no disponible | Sin cuantizar | no disponible | Hugging Face |
| Otros derivados Gemma 4 MoE cuantizados | no disponible | no disponible | Variables | Variables | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia estrictamente no comercial y solo para investigacion (research-only, non-commercial): no apta para uso en produccion comercial sin autorizacion explicita.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- La cuantizacion INT4 de expertos puede degradar la calidad en tareas de razonamiento complejo o vision-lenguaje; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El recuento de parametros no esta verificado: no deben extraerse conclusiones de tamano, VRAM ni rendimiento a partir del mismo.
- No hay informacion sobre sesgos, idiomas soportados ni tasa de alucinacion.
- El modelo base es un derivado de terceros (bottlecapai) sobre Gemma 4; las condiciones de uso de Gemma podrian aplicar en cascada, dato no confirmado en la informacion disponible.
- Compatibilidad de despliegue limitada al ecosistema vLLM y compressed-tensors; no se confirma soporte en otras herramientas.
- Repositorio con muy poca traccion (36 descargas, 0 likes) y sin validacion comunitaria conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ehzawad/ThinkingCap-gemma-4-26B-A4B-it-INT4-W4A16-experts
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Formato compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm

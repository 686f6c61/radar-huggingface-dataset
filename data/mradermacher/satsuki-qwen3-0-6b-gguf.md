# mradermacher/satsuki-qwen3-0.6b-GGUF

## Resumen

Satsuki-qwen3-0.6b es un modelo de lenguaje conversacional de pequeno tamano (596.049.920 parametros) construido sobre la arquitectura Qwen3. Lo desarrolla el usuario AkaneTendo25 y esta orientado a interfaces generativas (generative-ui), ejecucion en navegador mediante WebGPU y transformers.js, y despliegue ligero en entornos con recursos limitados. Esta ficha documenta la version cuantizada en GGUF publicada por mradermacher, que facilita su uso con llama.cpp y herramientas compatibles.

El modelo base se distribuye bajo licencia Apache 2.0 y declara soporte unicamente para ingles. Su interes actual radica en su reducido tamano: con cuantizaciones de 0,4 a 0,7 GB, cabe holgadamente en GPU de consumo e incluso en entornos de navegador, lo que lo hace adecuado para prototipos de UI conversacional, asistentes embebidos y pruebas de concepto de agentes ligeros.

Esta publicacion concreta es una coleccion de cuantizaciones estaticas (Q2_K a Q8_0 y f16) generadas por mradermacher a partir del modelo original. No incluye pesos sin cuantizar ni resultados de evaluacion propios; toda la informacion tecnica sobre arquitectura y entrenamiento proviene del modelo base, del cual no se dispone de model card detallada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de la familia Qwen3, un transformer decoder-only con atencion por query/key/value y las innovaciones propias de esa generacion (normalizacion RMSNorm, activaciones SwiGLU y atencion con RoPE). El numero exacto de capas, dimensiones ocultas y cabezas de atencion no se detalla en la informacion disponible. Con 596 millones de parametros, se situa en la gama de modelos pequenos, pensados para inferencia de baja latencia y despliegue en hardware modesto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o destilacion. Las etiquetas del repositorio mencionan QAT (quantization-aware training) e int4/q4f16 junto a ONNX y transformers.js, lo que sugiere que el modelo base fue preparado para ejecucion en navegador con cuantizacion de 4 bits, pero no se aportan detalles del proceso. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de dialogos multi-turno.
- Orientacion a interfaces generativas (generative-ui): el modelo esta etiquetado para producir o asistir en la generacion de componentes de interfaz.
- Ejecucion en navegador mediante WebGPU y transformers.js, gracias a las variantes ONNX e int4/q4f16 del modelo base.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible) y con el ecosistema transformers.
- Capacidad de razonamiento y codigo: no confirmada en la informacion disponible; al derivar de Qwen3 podria heredar parte de estas habilidades, pero no hay datos que lo verifiquen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistentes conversacionales embebidos en navegador: con cuantizaciones Q4_K de aproximadamente 0,5 GB, el modelo puede ejecutarse en el cliente via WebGPU y transformers.js, evitando el coste de servidor para prototipos de chat.
- Generacion de interfaces de usuario: dado su etiquetado como generative-ui, puede usarse para producir borradores de componentes o descripciones de UI en herramientas de prototipado, siempre con validacion humana.
- Pruebas de concepto de agentes ligeros: su tamano permite iterar rapidamente en pipelines de agentes en local antes de migrar a modelos mayores, aunque el soporte de tool calling no esta confirmado.
- Educacion y demos de IA en el navegador: ideal para talleres y articulos tecnicos que muestren inferencia LLM sin infraestructura, gracias a los formatos ONNX e int4.
- Clasificacion y etiquetado de texto simple en ingles: tareas de extraccion o categorizacion de baja complejidad donde la latencia y el coste importan mas que la precision maxima.
- Filtrado previo en pipelines de retrieval: puede actuar como primer filtro de relevancia en sistemas RAG para reducir llamadas a modelos grandes, con la cautela de su limitada ventana de contexto.
- Desarrollo offline en equipos sin GPU dedicada: las variantes Q2_K y Q3_K caben en CPU y memoria RAM modesta, utiles para entornos de desarrollo aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB con Q2_K a Q4_K; 0,6-0,7 GB con Q6_K y Q8_0; 1,3 GB con f16 (sin contar overhead de contexto).
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM libre; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Tambien viable en iGPU y CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, transformers.js (con ONNX), WebGPU en navegador, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no estan confirmados para este formato/tamano.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera latencia de decenas de milisegundos por token en GPU de consumo y de cientos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| satsuki-qwen3-0.6b (este) | 596 M | no disponible | Apache 2.0 | GGUF, base en HF | Enfoque generative-ui y WebGPU |
| Qwen2.5-0.5B | 494 M | 32 K (segun familia) | Apache 2.0 | Amplia (GGUF, safetensors) | Base generalista multilingue |
| Qwen3-0.6B | 596 M | no disponible en esta ficha | Apache 2.0 | Amplia | Modelo original del que deriva |
| SmolLM2-360M | 360 M | 8 K (segun familia) | Apache 2.0 | Amplia | Alternativa ultraligera en ingles |

La comparativa con Qwen2.5-0.5B y SmolLM2-360M se ofrece como referencia de categoria; los datos de contexto corresponden a sus familias y no han sido verificados en esta busqueda. No hay benchmarks de este modelo que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; su uso en castellano no esta garantizado y probablemente degrade la calidad.
- Riesgo elevado de alucinacion por su reducido tamano y por la ausencia de datos de evaluacion publicados.
- Ventana de contexto no documentada; no debe asumirse un contexto largo en produccion sin verificacion empirica.
- No hay informacion sobre sesgos; al ser un modelo pequeno entrenado con datos no descritos, puede reproducir sesgos presentes en ellos.
- El soporte de tool calling, agentes y razonamiento multi-paso no esta confirmado; no conviene disenar sistemas que dependan de estas capacidades sin pruebas previas.
- Licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no documenta condiciones adicionales; conviene revisar el repositorio original antes de desplegar.
- Esta publicacion son solo cuantizaciones estaticas; no se ofrecen variantes weighted/imatrix, lo que puede afectar a la calidad en cuantizaciones bajas (Q2_K, Q3_K).
- Para tareas criticas se recomienda validacion humana y, si es posible, un modelo mayor; este modelo encaja mejor en prototipos y entornos de recursos limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/satsuki-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/AkaneTendo25/satsuki-qwen3-0.6b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#satsuki-qwen3-0.6b-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/

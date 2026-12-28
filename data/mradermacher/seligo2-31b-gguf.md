# mradermacher/Seligo2-31B-GGUF

## Resumen

Seligo2-31B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Seligo2-31B, publicado originalmente por OmniJev y convertido por mradermacher. Con 32.106.631.740 parametros (aproximadamente 32,1 mil millones), el modelo se presenta en su model card como un "decision model" orientado a calibracion y etiquetado con las etiquetas seligo, system-one y flide.

Esta version GGUF resuelve el problema de despliegue en entornos con recursos limitados: ofrece once variantes de cuantizacion desde Q2_K (12,5 GB) hasta Q8_0 (34,2 GB), lo que permite ejecutar un modelo de 32B en hardware de consumo o servidores sin GPU de gran memoria. La relevancia practica es alta porque el repositorio acumula 14.375 descargas desde su creacion el 25 de diciembre de 2026, y las cuantizaciones estan listas para usarse en llama.cpp y herramientas compatibles.

La licencia es Apache 2.0, lo que facilita el uso comercial, aunque el modelo solo declara soporte para ingles y no se han publicado especificaciones detalladas de contexto, arquitectura o entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como transformers; no se especifica si es transformer denso, MoE o hibrido) |
| Parametros totales | 32.106.631.740 (~32,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La model card del repositorio GGUF indica que se trata de cuantizaciones estaticas ("static quants") del modelo OmniJev/Seligo2-31B, con origen en formato transformers y salida GGUF. Las etiquetas del modelo sugieren un enfoque de "decision model" con calibracion y las referencias seligo, system-one y flide, pero no se aportan datos sobre numero de capas, tipo de atencion, funcion de activacion ni mecanismo de decodificacion.

Tampoco se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion. La model card de esta version es exclusivamente tecnica respecto al proceso de cuantizacion (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin detalles sobre el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como "conversational" y presenta endpoints compatibles.
- Modelo de decision y calibracion: las etiquetas system-one, decision-model y calibration apuntan a tareas de toma de decisiones y calibracion de salidas, aunque no se documentan procedimientos concretos.
- Soporte en ingles: unico idioma declarado.
- Compatibilidad con transformers y formatos GGUF para inferencia local.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (thinking) en la informacion disponible.
- No se documentan capacidades multilingues mas alla del ingles.

## Casos de uso

- Despliegue local en estaciones de trabajo sin GPU de datacenter: usar la cuantizacion Q4_K_M (19,6 GB) o Q4_K_S (18,7 GB) en llama.cpp para ejecutar un modelo de 32B en una RTX 4090 o en un equipo con 24 GB de VRAM y RAM de sistema, manteniendo calidad razonable.
- Evaluacion de modelos de decision en entornos de investigacion: el modelo se etiqueta como decision-model y calibration, por lo que puede emplearse en experimentos comparativos sobre calibracion de respuestas y toma de decisiones automatizadas, siempre que se valide su comportamiento empírico.
- Prototipado de asistentes conversacionales en ingles: las cuantizaciones Q5_K_M (22,9 GB) o Q6_K (26,5 GB) ofrecen un equilibrio de calidad para pruebas de conversacion multi-turno en aplicaciones internas.
- Servidores con memoria restringida: la variante Q2_K (12,5 GB) permite cargar un 32B en GPU de 16 GB o en CPU con 16 GB de RAM, a costa de una calidad inferior (el propio autor advierte de "lower quality" en Q3_K_M y recomienda Q4_K_S/Q4_K_M como opciones rapidas).
- Inferencia en edge o portatiles con cuantizacion agresiva: Q3_K_S (14,5 GB) o IQ4_XS (17,7 GB) son opciones para portatiles con 16-24 GB de memoria unificada, utiles en demostraciones sin conexion.
- Pipeline de cuantizacion y validacion de calidad: usar las distintas variantes para medir degradacion de perplejidad frente al modelo base, aprovechando la disponibilidad de once niveles de cuantizacion en el mismo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun variante GGUF): Q2_K ~12,5 GB; Q3_K_S ~14,5 GB; Q3_K_M ~16,0 GB; Q3_K_L ~17,3 GB; IQ4_XS ~17,7 GB; Q4_K_S ~18,7 GB; Q4_K_M ~19,6 GB; Q5_K_S ~22,4 GB; Q5_K_M ~22,9 GB; Q6_K ~26,5 GB; Q8_0 ~34,2 GB. A estas cifras hay que sumar el overhead de contexto KV cache, no cuantificado en la model card.
- GPU recomendadas: no se especifican; por tamano, Q4_K_M (19,6 GB) encaja en RTX 4090 (24 GB) o A6000 (48 GB); Q8_0 (34,2 GB) requiere A100 40/80 GB o H100; las variantes Q2_K a Q4_K_S pueden ejecutarse en GPU de 16-24 GB con contexto corto.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M y contexto moderado; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido; en portatiles con memoria unificada de 24-32 GB para Q4-Q6.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) por el formato GGUF; el modelo base OmniJev/Seligo2-31B puede cargarse con transformers y servirse con TGI o vLLM en formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Seligo2-31B-GGUF (mradermacher) | ~32,1B | no disponible | Apache 2.0 | GGUF (11 cuantizaciones) | Hugging Face, 14.375 descargas |
| OmniJev/Seligo2-31B (base) | ~32,1B | no disponible | Apache 2.0 | transformers | Hugging Face |
| Alternativas de 30-34B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base y su version cuantizada.

## Limitaciones y advertencias

- Solo soporte en ingles: no hay evidencia de capacidades multilingues; el uso en castellano u otros idiomas no esta garantizado.
- Arquitectura, contexto y datos de entrenamiento no documentados: dificulta evaluar la idoneidad para tareas de contexto largo o razonamiento complejo.
- Riesgo de alucinacion no cuantificado: al ser un modelo de 32B sin benchmarks publicados, no se puede estimar su fiabilidad en tareas factuales.
- Cuantizaciones de baja precision: el autor advierte de "lower quality" en Q3_K_M; Q2_K y Q3_K_S degradan notablemente la calidad frente a Q4_K_M o superiores.
- Sin cuantizaciones imatrix ponderadas: la model card indica que no hay quants weighted/imatrix disponibles (por el autor) en el momento de la publicacion, lo que limita la calidad maxima en tamanos reducidos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las obligaciones de atribucion y las condiciones del modelo base OmniJev/Seligo2-31B.
- Sin resultados de benchmarks ni latencia medida: no se puede garantizar rendimiento en produccion sin validacion propia.
- El modelo esta etiquetado como "decision-model" y "calibration" sin documentacion de metodologia: requiere validacion empirica antes de confiar en sus salidas para decisiones automatizadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Seligo2-31B-GGUF
- Modelo base: https://huggingface.co/OmniJev/Seligo2-31B
- Listado y descarga de cuants: https://hf.tst.eu/model#Seligo2-31B-GGUF
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

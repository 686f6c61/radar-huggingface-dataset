# mradermacher/JustAttack-4B-GGUF

## Resumen

JustAttack-4B-GGUF es la version cuantizada en formato GGUF del modelo JustAttack-4B, desarrollado originalmente por Yunhao-Feng y convertida a GGUF por mradermacher. Se trata de un modelo de 4.841.450.496 parametros (aproximadamente 4,8 mil millones) orientado a evaluacion de seguridad en LLM (llm-safety) y red-teaming, segun las etiquetas declaradas en el repositorio. El modelo base esta pensado para tareas de evaluacion conversacional en ingles.

La relevancia de esta ficha radica en que el formato GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y sus derivados, algo especialmente util en flujos de red-teaming y evaluacion de seguridad que requieren ejecucion local y repetible. El repositorio incluye 12 variantes de cuantizacion desde Q2_K (2,3 GB) hasta f16 (9,8 GB), lo que facilita el despliegue en un rango amplio de GPUs y CPUs.

No se dispone de informacion publicada sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.841.450.496 (~4,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | mitnc-1.0 (declarada como "other" en metadatos del Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas; el modelo base usa transformers) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base JustAttack-4B en la documentacion disponible: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas especificas.

La unica informacion tecnica concreta disponible corresponde al proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas en formato GGUF a partir del modelo base Yunhao-Feng/JustAttack-4B, con un total de 12 variantes. La model card indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion. El repo ocupa 44,6 GB en total, lo que refleja la suma de todas las variantes cuantizadas mas el f16.

## Capacidades

- Evaluacion de seguridad de LLM: el modelo esta etiquetado con `llm-safety` y `evaluation`, lo que sugiere su uso para tareas de evaluacion y clasificacion relacionadas con seguridad.
- Red-teaming: etiquetado con `red-teaming`, orientado a la generacion o evaluacion de ataques y casos adversarios en modelo de lenguaje.
- Generacion conversacional: el repositorio declara la etiqueta `conversational`, lo que indica soporte para interacciones multi-turno.
- Idiomas: exclusivamente ingles (`en`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion automatizada de seguridad de modelos: usar JustAttack-4B-GGUF como evaluador local en pipelines de red-teaming para generar o puntuar casos adversarios contra otros LLM, aprovechando el formato GGUF para ejecucion reproducible en maquinas sin GPU de datacenter.
- Simulacion de ataques adversariales en investigacion academica: investigadores en seguridad de IA pueden desplegar el modelo en local con llama.cpp para generar prompts adversarios y medir las tasas de exito de jailbreaks sobre modelos objetivo.
- Suite de regresion de seguridad en CI/CD: con las cuantizaciones Q4_K_M o Q8_0 (3,2 GB y 5,3 GB respectivamente) se puede integrar el modelo en un pipeline que ejecute evaluaciones de seguridad de forma periodica en runners con GPU de consumo.
- Auditoria de contenido en entornos aislados: para organizaciones que no pueden enviar datos a servicios en la nube, la variante Q4_K_S (3,0 GB) permite ejecutar el modelo completamente offline en un portatil con GPU consumer.
- Benchmarking interno de defensas frente a ataques conocidos: el modelo puede servir como generador de casos etiquetados por peligrosidad, permitiendo construir conjuntos de prueba propios.
- Prototipado docente: en cursos sobre seguridad de IA, la variante Q2_K (2,3 GB) permite demostrar en aulas con hardware limitado como funciona un modelo especializado en red-teaming.
- Comparacion de precision entre cuantizaciones: el repositorio proporciona 12 cuantizaciones del mismo modelo, lo que permite estudiar el impacto de la cuantizacion en el comportamiento del modelo en tareas de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos): desde ~2,3 GB en Q2_K hasta ~9,8 GB en f16, pasando por ~3,0-3,2 GB en Q4_K_S/Q4_K_M y ~5,3 GB en Q8_0. Hay que sumar la memoria asociada al contexto activo (KV cache), que depende de la longitud de contexto y del backend; no disponible el dato de contexto para hacer una estimacion precisa.
- GPU recomendadas: para las variantes Q4 a Q8, cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) puede ejecutar el modelo con margen. Para la variante f16 se recomienda una GPU con al menos 12-16 GB (RTX 4080/4090, A10, A100 40 GB).
- Cabe en GPU de consumo: si, todas las cuantizaciones Q4 a Q8 caben en GPUs consumer de 6 GB o mas; las cuantizaciones Q2 y Q3 pueden ejecutarse incluso en GPUs de 4 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y cualquier runtime compatible con GGUF (llama-cpp-python, text-generation-webui). No esta indicado soporte con vLLM ni TGI (estos suelen requerir los pesos en safetensors).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos directamente comparables en la informacion disponible (mismo tamano y enfoque de seguridad/red-teaming). Como referencia generica de categoria:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JustAttack-4B-GGUF | ~4,8 B | no disponible | Evaluation, llm-safety, red-teaming | mitnc-1.0 | GGUF en Hub |
| Modelos competidores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo especializado en red-teaming y ataques adversariales, es previsible que este optimizado para generar contenido ofensivo o manipulador dentro de su tarea, lo que debe considerarse al desplegarlo.
- Riesgo de alucinacion: no cuantificado en la documentacion, pero es comun en modelos de este tamano (~4,8 B); cualquier salida debe tratarse como dato a verificar.
- Limitaciones de idioma: el modelo solo declara soporte para ingles; no esta recomendado para tareas en castellano.
- Restricciones de licencia: la licencia se declara como `mitnc-1.0` y el autor indica `license: other`. El modelo base Yunhao-Feng/JustAttack-4B requiere aprobacion manual mediante un gate (`extra_gated_prompt`: the model owner reviews each request individually). Antes de un uso comercial debe revisarse el fichero LICENSE del modelo base; no se detallan las condiciones completas en la informacion disponible.
- Prohibicion probable de uso dual: un modelo orientado a red-teaming no debe integrarse en productos de cara al usuario sin filtros adicionales.
- Cuantizaciones de baja precision: las variantes Q2_K y Q3_K_S pueden degradar el comportamiento del modelo (el propio autor marca Q3_K_M como "lower quality"); se recomienda Q4_K_M o superior para evaluaciones serias.
- Repositorio recien publicado (2027-01-01) con 0 descargas y 0 likes: no hay trayectoria de uso ni comprobaciones independientes de calidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/JustAttack-4B-GGUF
- Modelo base original: https://huggingface.co/Yunhao-Feng/JustAttack-4B
- Pagina de vista rapida del autor: https://hf.tst.eu/model#JustAttack-4B-GGUF
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png

# mradermacher/aletheia-prover-0.5b-GGUF

## Resumen

`aletheia-prover-0.5b-GGUF` es una version cuantizada en formato GGUF del modelo `ahrazzle/Qwen2.5-0.5B-Aletheia-Prover-LoRA-mlabs`, un especialista de 0,5 mil millones de parametros orientado a demostracion de teoremas en Lean 4, verificacion formal y auditoria de seguridad. Lo publica mradermacher, un conocido cuantizador de la comunidad open source, a partir del modelo base Qwen2.5-0.5B de Alibaba, sobre el que se ha aplicado un ajuste fino con LoRA posteriormente fusionado en los pesos.

El modelo resuelve un nicho muy concreto: generar y verificar pruebas formales en Lean 4 y asistir en tareas de auditoria de seguridad donde se requiere rigor formal. Su tamano reducido lo hace ejecutable en hardware muy modesto, incluso en CPU, lo que facilita integrarlo en pipelines de verificacion continua o como componente ligero dentro de sistemas mas grandes.

Su relevancia radica en que demuestra que un modelo de menos de 1.000 millones de parametros puede especializarse en una tarea tecnica de alta dificultad mediante ajuste fino dirigido, con una licencia permisiva (Apache 2.0) y multiples cuantizaciones listas para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-0.5B) |
| Parametros totales | 0,5 mil millones (aproximado, segun el nombre del modelo y el modelo base Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original esta en formato Hugging Face/transformers |
| Tamano del repo | 5,4 GB |
| Pipeline | no disponible |
| Dataset de entrenamiento | ahrazzle/Aletheia-Specialists-Dataset-mlabs |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atencion causal estandar de la familia Qwen2. Sobre esa base se ha aplicado un ajuste fino mediante LoRA (Low-Rank Adaptation) que posteriormente se ha fusionado en los pesos del modelo, dando lugar al checkpoint `Qwen2.5-0.5B-Aletheia-Prover-LoRA-mlabs`. El ajuste se realizo con el dataset `ahrazzle/Aletheia-Specialists-Dataset-mlabs`, orientado a tareas de demostracion de teoremas en Lean 4, verificacion formal y auditoria de seguridad.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La contribucion principal de mradermacher es la generacion de cuantizaciones GGUF estaticas (sin cuantizaciones ponderadas/imatrix en el momento de la publicacion) que permiten ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

## Capacidades

- Generacion de texto especializada en ingles.
- Demostracion de teoremas en Lean 4 y generacion de pruebas formales.
- Verificacion formal de propiedades y aserciones.
- Auditoria de seguridad asistida con enfoque formal.
- Razonamiento tecnico de dominio restringido a las tareas de especializacion.
- Soporte conversacional (etiqueta `conversational` en los metadatos).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Generacion de pruebas Lean 4 en pipelines de verificacion continua: el modelo puede recibir un enunciado de teorema y proponer una tactica o prueba completa que luego se valida con el compilador de Lean, integrándose en un bucle de intento y correccion.
- Asistencia a investigadores en formalizacion matematica: como modelo ligero, sirve para autocompletar borradores de pruebas y sugerir tacticas en entornos interactivos como LeanDojo o VS Code con Lean 4.
- Auditoria de seguridad formal: el modelo puede asistir en la redaccion de especificaciones y aserciones formales que despues se verifican con herramientas como Lean o SMT solvers, dentro de un flujo de revision de contratos inteligentes o protocolos.
- Componente de bajo coste en sistemas multi-agente: al caber en hardware muy modesto, puede actuar como especialista invocado por un orquestador mayor para subtareas de formalizacion, reduciendo el coste frente a usar un modelo grande para todo.
- Educacion y prototipado: permite a estudiantes experimentar con demostracion automatica de teoremas en local, sin GPU dedicada, gracias a las cuantizaciones Q4_K_M o Q5_K_M de ~0,5 GB.
- Filtrado y pre-clasificacion de enunciados: puede usarse para etiquetar o priorizar problemas de Lean 4 en un corpus antes de pasarlos a un prover mas potente, aprovechando su baja latencia en CPU.
- Despliegue en entornos air-gapped: al ser un GGUF pequeno y con licencia Apache 2.0, es adecuado para entornos sin conexion donde se requiere verificacion formal local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 0,6 GB (Q6_K/Q8_0) en cuantizaciones bajas y medias; 1,1 GB para f16. El modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); tambien es viable en CPU gracias a su tamano.
- Cabe en consumer GPU: si, en practicamente todas las GPU consumer actuales, e incluso en Raspberry Pi o mini-PC con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo original en transformers puede servirse con vLLM o TGI si se dispone del checkpoint Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (0,5B) se espera una latencia muy baja en GPU consumer y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aletheia-prover-0.5b-GGUF | ~0,5B | no disponible | Lean 4 / verificacion formal | Apache 2.0 | GGUF en HF |
| Qwen2.5-0.5B (base) | 0,5B | 32K (segun documentacion de Qwen2.5) | Proposito general | Apache 2.0 | HF / GGUF |
| DeepSeek-Prover (variantes) | 1,3B a 7B+ | variable | Demostracion formal en Lean | MIT/Apache segun variante | HF |
| Goedel-Prover | 7B+ | variable | Demostracion formal en Lean | segun repositorio | HF |

Nota: los datos de contexto y licencia de los modelos comparables provienen de conocimiento general y pueden variar; verificar en las fichas oficiales. La comparativa se ofrece como referencia cualitativa, no como benchmark medido.

## Limitaciones y advertencias

- El modelo esta especializado en Lean 4 y verificacion formal; su rendimiento en tareas generales de conversacion o codigo sera inferior al de un modelo base del mismo tamano sin especializar.
- Solo soporta ingles segun la model card; no hay garantia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion en pruebas formales: las pruebas generadas deben validarse siempre con el compilador de Lean antes de considerarse correctas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la calidad en una tarea tan sensible como la demostracion formal; se recomienda Q4_K_M o superior para uso serio.
- No hay cuantizaciones ponderadas/imatrix publicadas por el autor en el momento de la ficha; pueden aparecer mas adelante o solicitarse.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (enlazada en la model card) que conviene revisar.
- El recuento de parametros no esta verificado en la ficha de Hugging Face; el tamano de 0,5B se infiere del nombre y del modelo base.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de sesgo; en produccion conviene anadir capas de validacion y supervision.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/aletheia-prover-0.5b-GGUF
- Modelo base (LoRA fusionado): https://huggingface.co/ahrazzle/Qwen2.5-0.5B-Aletheia-Prover-LoRA-mlabs
- Modelo base original Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/ahrazzle/Aletheia-Specialists-Dataset-mlabs
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#aletheia-prover-0.5b-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

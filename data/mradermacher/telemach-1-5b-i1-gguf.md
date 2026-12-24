# mradermacher/Telemach-1.5B-i1-GGUF

## Resumen

Telemach-1.5B-i1-GGUF es la version cuantizada en formato GGUF del modelo LaertesAI/Telemach-1.5B, un modelo de lenguaje de 1.500 millones de parametros orientado a generacion de codigo y uso como agente. La cuantizacion la realiza mradermacher, que aplica cuantizacion con matriz de importancia (imatrix) para producir ficheros ligeros compatibles con llama.cpp, Ollama, LM Studio y vLLM. El modelo original esta desarrollado por LaertesAI y se distribuye bajo licencia Apache 2.0.

El modelo se presenta como un "small language model" entrenado con GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), tecnicas de aprendizaje por refuerzo que refuerzan la correccion de las respuestas en tareas verificables como generacion de codigo. Los tags incluyen agent-harness, evalplus, penelope y laertes, lo que sugiere un enfoque en evaluacion de codigo y ejecucion de agentes. Los idiomas declarados son ingles y aleman.

Su relevancia radica en que ofrece un modelo de codigo y agentes de ~1.000 millones de parametros cuantizable a menos de 1 GB, ejecutable en hardware consumer sin GPU dedicada, bajo una licencia permisiva. Sin embargo, la information disponible en el Hub es escasa (0 descargas, sin pipeline declarado y sin benchmarks publicados en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del formato HF/GGUF; no se detalla en la model card) |
| Parametros totales | ~1.500 millones (base Telemach-1.5B); 1.020.404 pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix; Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde safetensors del modelo base en Hugging Face) |

## Arquitectura y entrenamiento

La model card del cuantizador no describe la arquitectura del modelo base. Por los tags (transformers, GGUF, base_model LaertesAI/Telemach-1.5B) y el nombre (1.5B), se deduce un transformer decoder-only de aproximadamente 1.500 millones de parametros. El entrenamiento del modelo base incluye tecnicas de aprendizaje por refuerzo: GRPO y RLVR, orientadas a la generacion de codigo verificable. Los tags evalplus, agent-harness, laertes y penelope apuntan a un posible pipeline de evaluacion y ejecucion de agentes con verificacion de codigo.

No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO adicional. La cuantizacion i1-GGUF aplicada por mradermacher se realizo con cuantizacion de tensiones de salida ponderada (weighted/imatrix) para preservar calidad en cuantizaciones de baja precision. Tambien se ofrece un fichero imatrix (Telemach-1.5B.imatrix.gguf, ~0,1 GB) para generar cuantizaciones propias. Hay una version alternativa de cuantizaciones estaticas en mradermacher/Telemach-1.5B-GGUF.

## Capacidades

- Generacion de texto tecnico y de codigo en ingles y aleman.
- Razonamiento orientado a tareas de programacion (GRPO/RLVR orientado a recompensas verificables).
- Soporte declarado para uso como agente (tag agent-harness) y ejecucion de pasos encadenados.
- Integracion con herramientas de inferencia local: Ollama, LM Studio, llama.cpp y vLLM (tag endpoints_compatible).
- Compatibilidad con transformers (tag y libreria).
- No se reporta soporte de vision, audio, tool calling estructurado ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Autocompletado de codigo en editor local: con cuantizaciones Q4_K_M o Q3_K_M de menos de 1 GB, el modelo puede ejecutarse en portatiles sin GPU dedicada para asistencia de codigo en tiempo real.
- Generacion de funciones unitarias para pruebas: el modelo se orienta a codigo verificable (evalplus), por lo que puede generar candidatos de funcion y tests simple en pipelines de integracion.
- Agente de desarrollo en entornos aislados: el tag agent-harness sugiere su uso como modelo base para agentes que ejecutan comandos y verifican resultados en un bucle de multiples pasos.
- Prototipado de copilotos de codigo multilingue (ingles/aleman): permite desplegar en Europa con requisitos de idioma aleman sin depender de API externa.
- Evaluacion de tecnicas de RLVR/GRPO: al ser un modelo pequeno entrenado con refuerzo verificable, es util como referencia en experimentos academicos de RL para codigo.
- Despliegue en contenedores de bajo coste: la cuantizacion a Q4_0 o Q2_K reduce el peso a unos cientos de MB, lo que permite servir en instancias CPU-only para tareas puntuales de extraccion y generacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia la evaluacion de modelos mediante evalplus (tag) y una comparativa grafica de perplejidad entre tipos de cuantizacion (ikawrakow y Artefact2), sin cifras del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantizacion): IQ1_S/Q2_K ~0,5-0,6 GB; Q3_K_M ~0,7-0,9 GB; Q4_K_M ~0,9-1,0 GB; Q6_K ~1,2 GB; en FP16 el base ~3 GB.
- GPU recomendadas: cualquier GPU consumer con >=2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060); tambien uso CPU-only con llama.cpp o Ollama.
- Cabe en consumer GPU: si, de forma holgada en cuantizaciones Q4 y Q3; en Q6 tambien dentro de 4 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (fichero GGUF), y transformers cargando el base en safetensors. El autor indica endpoints_compatible.
- Latencia y throughput estimados: no disponible; a 1.5B parametros y Q4, orientativamente decenas de tokens/s en RTX 4090 y una decena en CPU moderna, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telemach-1.5B-i1-GGUF | ~1.5B | no disponible | no disponible | Apache 2.0 | HF (0 descargas) |
| Qwen2.5-Coder-1.5B (referencia) | 1.5B | 32k (declarado) | publica benchmarks de codigo | Apache 2.0 | HF muy descargado |
| DeepSeek-Coder-1.3B (referencia) | 1.3B | no disponible | publica benchmarks de codigo | licencia propia | HF |
| StarCoder2-3B (referencia) | 3B | 16k | publica benchmarks de codigo | BigCode License | HF |

Nota: los modelos de referencia son alternativas habituales en la categoria de generacion de codigo de tamano pequeno; los datos del modelo objeto de esta ficha son los indicados en las secciones previas y la comparativa se limita a lo disponible.

## Limitaciones y advertencias

- Datos de evaluacion escasos: la model card no publica benchmarks ni resultados de evalplus para el modelo base, por lo que no es posible validar su calidad frente a alternativas.
- Sesgos: no se reportan analisis de sesgos; al entrenarse en ingles y aleman, el comportamiento en otros idiomas es desconocido.
- Riesgo de alucinacion: como modelo de ~1.5B, propenso a errores en codigo complejo, APIs no vistas y matematica; verificar siempre la salida en produccion.
- Contexto e idiomas: la longitud de contexto no esta declarada; los idiomas declarados son solo en y de, sin cobertura fiable de castellano.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el autor no proporciona garantias ni soporte.
- Cuantizacion: las cuantizaciones muy bajas (IQ1, Q2) degradan la calidad; para uso de codigo se recomienda Q4_K_M o superior.
- Repositorio recien creado (0 descargas, 0 likes) y sin actualizacion posterior; conviene verificar integridad de los pesos en produccion.

## Enlaces

- Modelo cuantizado: https://huggingface.co/mradermacher/Telemach-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/LaertesAI/Telemach-1.5B
- Cuantizaciones estaticas alternativas: https://huggingface.co/mradermacher/Telemach-1.5B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Telemach-1.5B-i1-GGUF
- Solicitudes y FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

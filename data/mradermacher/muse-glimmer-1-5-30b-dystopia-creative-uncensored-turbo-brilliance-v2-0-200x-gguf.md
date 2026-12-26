# mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x es un modelo de lenguaje especializado en escritura creativa, ficcion y roleplaying, derivado del modelo base de DavidAU del mismo nombre. Se distribuye como un ajuste fino (finetune) con tecnicas de ablation y desbloqueo de contenido (uncensored/abliterated), orientado a usos creativos sin las restricciones habituales de los modelos comerciales. El repositorio analizado es la version cuantizada en formato GGUF publicada por mradermacher, que facilita su ejecucion local en hardware de consumo.

El modelo tiene aproximadamente 27.854.794.240 parametros segun los metadatos del Hub (etiquetado como 30B), y su model card menciona tanto arquitectura densa como Mixture of Experts en las etiquetas, lo que genera cierta ambiguedad sobre su configuracion real. La model card destaca caracteristicas como 54 modos de instruccion, 54 modos de razonamiento bajo, 54 modos de razonamiento alto, 54 modos de razonamiento Xhigh, asi como multiples "AI Constructs" (agentes, programador, profesor universal, brainstorming). El repo GGUF ocupa 191,6 GB y ofrece un amplio abanico de cuantizaciones desde Q2_K hasta Q8_0.

Su relevancia actual radica en que permite ejecutar un modelo grande de 30B parametros con cuantizaciones de 10 a 30 GB, democratizando el acceso a modelos creativos sin censura en equipos con GPUs de consumo, aunque con advertencias importantes sobre calidad y sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (etiqueta "dense") y Mixture of Experts (etiqueta "MOE"), segun la model card; configuracion exacta no disponible |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub, ~30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (GGUF), ademas de bfloat16 en el modelo base |
| Idiomas soportados | Ingles (en), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/bfloat16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: la model card menciona tanto "dense" como "Mixture of Experts" y "MOE" en las etiquetas, sin especificar el numero de expertos, parametros activos ni la longitud de contexto. Tampoco se indican datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, ni si se utilizo RLHF o DPO. La model card del repo GGUF es generada por mradermacher y solo documenta el proceso de cuantizacion estatica desde el modelo base de DavidAU.

En cuanto a innovaciones tecnicas, la model card menciona tecnicas de "abliteracion" (eliminacion de la negativa a responder) y un sistema denominado "Turbo-Brilliance V2.0" con 216 modos de interaccion (54 de cada tipo: instruct, razonamiento bajo, alto y Xhigh) y multiples "Constructs" especializados (agentes, coder, profesor universal, brainstorming). Sin embargo, no se documenta en la informacion proporcionada como estan implementados estos modos ni que metodos de entrenamiento se emplearon.

## Capacidades

- Generacion de texto en ingles, con enfasis en escritura creativa, ficcion, narrativa y roleplaying.
- Modos de razonamiento y "thinking" (etiquetas think) declarados en la model card, con variantes de baja, alta y Xhigh profundidad.
- Soporte de herramientas y agentes ("tools", "agents", "harness" en las etiquetas).
- Capacidad de programacion ("Coder AI Construct").
- Modos especializados de asistente: agente, profesor universal, brainstorming de negocio y creativo.
- Comportamiento "uncensored/abliterated": el modelo ha sido modificado para reducir las negativas a ciertos contenidos.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Escritura creativa y ficcion: generacion de relatos, novelas y guiones en ingles, aprovechando las etiquetas de "all genres", "story" y "writing".
- Roleplaying y juegos de rol interactivos: la orientacion "roleplaying" y la ausencia de censura lo hacen adecuado para personajes sin restricciones tematicas.
- Generacion de codigo asistida: el "Coder AI Construct" permite tareas de programacion, aunque la model card no detalla benchmarks de calidad.
- Agentes automatizados: el soporte de herramientas y el "Agent AI Construct" permiten integrar el modelo en flujos multi-paso.
- Busqueda de ideas y brainstorming: los constructos de brainstorming creativo y de negocio permiten sesiones de ideacion.
- Experimentacion en investigacion sobre alineacion y censura: la variante abliterated es util para estudiar la eficacia de tecnicas de supresion de rechazo.
- Despliegue local de bajo coste: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,0 GB) permiten ejecutarlo en GPU de consumo de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,8 GB (Q2_K), 16,2-17,0 GB (Q4_K_S/Q4_K_M), 19,4-19,9 GB (Q5), 23,0 GB (Q6_K) y 29,7 GB (Q8_0), mas overhead para la ventana de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_S; A6000/A100/H100 para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores con cuantizaciones Q2_K a Q4_K_S; Q4_K_M en 24 GB con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; el modelo base en transformers/vLLM al ser formato HF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x (este) | ~27,85B | No disponible | Apache 2.0 | GGUF y modelo base | Finetune creativo sin censura con 216 modos y constructos |
| Modelo base DavidAU/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x | ~27,85B | No disponible | Apache 2.0 | HF | Version original en bfloat16 |
| Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF | ~27,85B | No disponible | Apache 2.0 | GGUF imatrix | Cuantizaciones con imatrix/weighted |
| Otros finetunes creativos de 30B sin censura | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos fiables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo "uncensored/abliterated", puede generar contenido ofensivo, chocante o inadequado sin filtro, lo que requiere moderacion externa en produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; los finetunes creativos tienden a priorizar coherencia creativa sobre veracidad factual.
- Limitaciones de contexto o idioma: solo ingles declarado; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el usuario; el origen del modelo base es de terceros y conviene verificar su licencia original.
- Caveats para produccion: la model card usa etiquetas comerciales ("AGI Constructs", "200x", "Turbo-Brilliance") sin validacion tecnica publica; no hay benchmarks que avalen las afirmaciones de rendimiento.
- Ambiguedad arquitectonica: las etiquetas mezclan "dense" y "MOE", lo que impide determinar parametros activos o coste real de inferencia.
- Repo de 191,6 GB: descarga voluminosa si se quieren todas las cuantizaciones; conviene elegir una sola.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Listado de cuantizaciones: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests

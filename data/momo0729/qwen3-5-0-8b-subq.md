# momo0729/qwen3.5-0.8b-subq

## Resumen

qwen3.5-0.8b-subq es un ajuste fino supervisado del modelo base Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) publicado por el usuario momo0729. No es un modelo conversacional generalista: su unico proposito es actuar como planificador de subconsultas dentro de la fase de recuperacion de un sistema RAG en japones. Dada una pregunta del usuario, el modelo emite un objeto JSON que clasifica la pregunta (unica, comparativa o composicional) y propone la primera subconsulta que debe resolverse.

El ajuste se realizo con LoRA+ y posteriormente se fusiono en los pesos originales con un factor de mezcla de 1.0, de modo que la arquitectura, configuracion, tokenizador y plantilla de chat son identicas a las del modelo base. Segun la model card, solo se modifican las matrices lineales de la parte textual; el resto de pesos permanece intacto. El modelo no genera respuestas finales, solo la descomposicion de la consulta.

Con 873.438.784 parametros reales (inferidos de los safetensors) y licencia Apache-2.0, es un modelo muy pequeno orientado a una tarea estrecha. Su relevancia practica esta en que permite resolver el paso de descomposicion de consultas multi-salto en pipelines RAG japoneses con un coste de inferencia minimo, aunque su alcance esta estrictamente limitado al dominio y formato de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), identica al modelo base |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Metodo de ajuste | LoRA+ fusionado en los pesos base (factor W = 1.0) |
| Tamano del repo | 7.0 GB |
| Descargas | 57 |
| Fecha de creacion | 2026-11-28 |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.5-0.8B original: un transformer decoder-only con tokenizador y plantilla de chat sin modificar. El ajuste se aplico unicamente a las capas lineales de la parte textual mediante LoRA+, y despues se integro en los pesos con la formula nuevo = original + W x (ajustado - original), con W = 1.0. No se modifican la estructura, el config ni el tokenizador, por lo que el modelo conserva las capacidades de contexto y tokenizacion del base.

Los datos de entrenamiento son completamente sinteticos y generados por reglas. Para preguntas comparativas y composicionales se derivaron subconsultas a partir de las derivaciones (sujeto, relacion, objeto) del corpus JEMHopQA (RIKEN, CC BY-SA 4.0), incluyendo el split de desarrollo. La primera subconsulta de una pregunta composicional copia el fragmento sujeto-relacion de la pregunta original, y la segunda se construye con el prefijo #1 seguido del resto de la pregunta; cuando no es posible copiar, se usa la plantilla "relacion de sujeto" o "relacion de #1". Si el objeto es una fecha, un nombre de persona o un toponimo detectado por analisis morfologico, se anade el interrogativo correspondiente (cuando, quien, donde). Para preguntas unicas se usaron las preguntas en japones de TyDi QA (Apache-2.0), usando la propia pregunta como primera subconsulta. Todas las salidas se reformatearon como objetivos JSON. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificacion de la pregunta en tres tipos: unica, comparativa y composicional.
- Generacion de la primera subconsulta en formato JSON, con los campos q1 y, cuando aplica, q2.
- Descomposicion multi-salto guiada por reglas: la segunda subconsulta referencia el resultado de la primera mediante el marcador #1.
- Generacion de interrogativos especificos (cuando, quien, donde) cuando el objeto de la derivacion es una fecha, persona o lugar.
- Salida estructurada JSON, adecuada para consumo programatico en un pipeline RAG.
- No soporta generacion de respuestas finales, tool calling, function calling, agentes autonomos, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Planificacion de subconsultas en RAG japones: el modelo recibe la pregunta del usuario y devuelve el JSON con el tipo de pregunta y la primera subconsulta, que el orquestador lanza contra el indice de recuperacion antes de generar la respuesta con otro modelo.
- Descomposicion de preguntas comparativas: ante una pregunta del tipo "que diferencia hay entre A y B", emite q1 y q2 con las subconsultas de cada entidad, permitiendo recuperar evidencia de ambas por separado.
- Preguntas composicionales encadenadas: para preguntas que requieren un salto logico, genera una primera subconsulta y una segunda que referencia el resultado de la primera con #1, habilitando la resolucion secuencial en el pipeline.
- Enrutado de consultas en buscadores corporativos: la clasificacion unica/comparativa/composicional permite decidir si se lanza una sola busqueda o varias y en que orden, con un coste de inferencia muy bajo por su tamano.
- Preprocesado en sistemas de QA sobre documentos japoneses: el JSON de salida se puede validar y registrar, lo que facilita la depuracion del pipeline de recuperacion.
- Prototipado y evaluacion de estrategias de descomposicion: al ser un modelo pequeno y de licencia permisiva, sirve como linea base reproducible frente a alternativas mas grandes en experimentos academicos sobre multi-hop QA en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 millones de parametros, en precision completa (fp32) requiere aproximadamente 3,5 GB; en fp16/bf16, unos 1,8 GB; en cuantizacion de 8 bits, alrededor de 1 GB; en 4 bits, en torno a 0,5-0,6 GB mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; una RTX 3060 de 12 GB o superior permite ejecutar varias instancias en paralelo para servir peticiones concurrentes.
- Cabe holgadamente en GPU consumer: RTX 4090, RTX 4080, RTX 3090, RTX 3060, e incluso en GPUs de portatil con 4 GB o mas en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI para servir en produccion con batching; llama.cpp y Ollama si se generan pesos GGUF a partir de los safetensors; transformers con PyTorch para integracion directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia por peticion sera de decenas de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A continuacion se recogen los datos objetivos conocidos del modelo frente a su base:

| Modelo | Parametros | Contexto | Licencia | Ajuste especifico | Uso previsto |
|---|---|---|---|---|---|
| momo0729/qwen3.5-0.8b-subq | 873.438.784 | no disponible | Apache-2.0 | LoRA+ fusionado (subconsultas RAG en japones) | Planificacion de subconsultas |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | Apache-2.0 | ninguno | Modelo base generalista |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de proposito muy especifico: no genera respuestas finales; su unica funcion documentada es clasificar la pregunta y emitir la primera subconsulta en JSON. Usarlo fuera de ese formato producira salidas poco fiables.
- Entrenamiento con datos sinteticos generados por reglas: la calidad de las subconsultas depende de las plantillas y del analisis morfologico, no de supervision humana. Puede fallar en preguntas que se desvien de los patrones de JEMHopQA y TyDi QA.
- Dominio limitado al japones y a los dominios de los corpus de entrenamiento (multi-hop QA y TyDi QA). El rendimiento en otros dominios o idiomas no esta evaluado.
- Riesgo de alucinacion en la clasificacion del tipo de pregunta o en la construccion de subconsultas cuando la pregunta original no encaja en las plantillas vistas.
- No se han publicado benchmarks, evaluaciones ni metricas de calidad en la model card; no hay evidencia cuantitativa de su rendimiento frente al modelo base.
- Licencia Apache-2.0, lo que permite uso comercial, pero los datos derivados de JEMHopQA estan bajo CC BY-SA 4.0; conviene revisar las obligaciones de atribucion y comparticion si se redistribuye el modelo o sus derivados en contextos que impliquen esos datos.
- El factor de mezcla W = 1.0 implica que los pesos ajustados sustituyen completamente a los originales en las capas lineales; no hay mecanismo de interpolacion para recuperar el comportamiento del modelo base.
- El repo ocupa 7.0 GB para un modelo de 873 millones de parametros, lo que sugiere la presencia de pesos duplicados o en varias precisiones; conviene verificar que ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/momo0729/qwen3.5-0.8b-subq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Articulo JEMHopQA (Ishii et al., LREC-COLING 2024): no disponible como enlace directo en la informacion proporcionada
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Articulo TyDi QA (Clark et al., TACL 2020): no disponible como enlace directo en la informacion proporcionada
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

# gnshx/codepulse-coach-qwen25-3b-v2-lora

## Resumen

codepulse-coach-qwen25-3b-v2-lora es un adaptador LoRA (PEFT) desarrollado por el usuario gnshx sobre el modelo base Qwen/Qwen2.5-3B-Instruct, orientado a la generacion de respuestas estructuradas en JSON para coaching de programacion competitiva. El adaptador se ha entrenado con QLoRA de 4 bits sobre un dataset propio denominado CodePulse AI Coach v2, construido a partir de un banco de problemas reales obtenidos de la API de Codeforces.

El modelo resuelve un problema muy concreto: dado un problema de programacion competitiva (identificado por su ID de Codeforces), devolver una respuesta JSON con campos verificables como identificador del problema, lista de pitfalls y prerequisitos. Segun la model card, el adaptador alcanza un 100 % de validez JSON, esquema, IDs de Codeforces verificados, pitfalls y prerequisitos sobre el conjunto de evaluacion en una RTX 3060 de 12 GB.

Su relevancia radica en que demuestra que un adaptador LoRA pequeno (repo de 0,1 GB) sobre un modelo de 3B puede especializarse de forma fiable en una tarea de salida estructurada con requisitos estrictos de formato y verificabilidad, con un coste de inferencia muy bajo. No obstante, se trata de un modelo experimental con 0 descargas y 0 likes en el momento de la consulta, y sin resultados de benchmarks publicos mas alla de la evaluacion propia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible para el adaptador; modelo base de 3B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador puede combinarse con el base en BF16 (6,5 GB segun la model card) o cuantizarse en inferencia |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con cuantizacion 4-bit NF4, rango r=16, alpha=32, dropout=0,05 y aplicado a todas las proyecciones lineales del modelo base. El entrenamiento se realiza durante 1 epoca con tasa de aprendizaje 3e-4 y enmascaramiento de perdida solo en los tokens de completacion (completion-only loss masking), de modo que el modelo aprende a generar la respuesta JSON sin penalizar la reconstruccion del prompt.

El dataset de entrenamiento, CodePulse AI Coach v2 RAG-grounded, contiene 1.600 ejemplos de entrenamiento, 120 de validacion y 60 de test reservado, construidos a partir de un banco de problemas reales de la API de Codeforces. La model card no detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de respuestas en JSON estricto con esquema verificable, segun la evaluacion del autor (100 % de validez JSON y de esquema).
- Identificacion y verificacion de IDs de problemas de Codeforces (100 % de IDs verificados en la evaluacion).
- Generacion de listas de pitfalls (errores comunes) y prerequisitos para problemas de programacion competitiva.
- Coaching especializado en algoritmos y estructuras de datos (DSA) en el dominio de programacion competitiva.
- Capacidad de condicionamiento sobre contexto recuperado (RAG-grounded), segun el nombre del dataset de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de fichas de problemas para plataformas de practica: dado un ID de Codeforces, el adaptador devuelve un JSON con pitfalls y prerequisitos que puede almacenarse directamente en una base de datos de ejercicios, gracias a la validez de esquema del 100 % reportada.
- Tutorizacion automatizada en un chatbot de programacion competitiva: el modelo puede integrarse como capa de coaching que, a partir de un problema concreto, sugiere errores tipicos y conceptos previos necesarios antes de que el estudiante intente resolverlo.
- Pipeline de enriquecimiento de datasets de DSA: el adaptador permite anotar automaticamente un banco de problemas con metadatos estructurados (prerequisitos, pitfalls) para entrenar o evaluar otros modelos, con la ventaja de un coste de inferencia bajo (7,81 s por muestra en RTX 3060 12 GB).
- Evaluacion de sistemas RAG en dominios tecnicos: al estar entrenado sobre datos RAG-grounded, sirve como banco de pruebas para medir la fidelidad de respuestas estructuradas cuando el contexto recuperado contiene informacion de problemas de Codeforces.
- Prototipado de asistentes de estudio en entornos con recursos limitados: con 6,5 GB en BF16 y ejecucion verificada en una RTX 3060 de 12 GB, es adecuado para desplegar un coach local en estaciones de trabajo de gama media sin GPU de datacenter.
- Generacion de contenido educativo verificable: la exigencia de IDs de Codeforces verificados y esquema fijo permite producir material de estudio auditable automaticamente, reduciendo la necesidad de revision manual del formato.
- Investigacion sobre SFT con LoRA en tareas de salida estructurada: el adaptador y su dataset asociado (repositorio publico en GitHub) sirven como referencia reproducible para estudiar QLoRA con enmascaramiento de perdida solo en completacion.

## Benchmarks y rendimiento

La model card reporta la siguiente evaluacion propia en una RTX 3060 de 12 GB con max_new_tokens=600:

| Metrica | Resultado |
|---|---|
| Validez JSON | 100,0 % |
| Cumplimiento de esquema | 100,0 % |
| IDs de Codeforces verificados | 100,0 % |
| Pitfalls | 100,0 % |
| Prerequisitos | 100,0 % |
| VRAM en BF16 | 6,5 GB |
| Latencia | 7,81 s por muestra |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores proceden exclusivamente de la evaluacion del autor sobre su propio conjunto de test de 60 ejemplos, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,5 GB en BF16 segun la model card (modelo base de 3B mas adaptador LoRA). Con cuantizacion de 4 bits del modelo base, el consumo seria previsiblemente inferior, aunque no se reporta una cifra concreta.
- GPU recomendadas: RTX 3060 de 12 GB (verificada por el autor); cualquier GPU consumer con 8 GB o mas deberia ser suficiente en BF16, y GPUs de datacenter (A100, H100) no son necesarias para este tamano.
- Cabe en GPU consumer: si, en RTX 3060 12 GB y previsiblemente en RTX 4070, RTX 4080, RTX 4090 y GPUs con 8 GB o mas en cuantizacion.
- Opciones de despliegue: el adaptador se carga con PEFT y Transformers (fragmento de codigo en la model card con PeftModel.from_pretrained). No se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un adaptador LoRA sobre Qwen2.5-3B-Instruct podria combinarse con el base para su despliegue en esos motores.
- Latencia y throughput estimados: 7,81 s por muestra con max_new_tokens=600 en RTX 3060 12 GB (dato del autor). No se reporta throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor frente a otros adaptadores o modelos de coaching de programacion competitiva. La comparativa se limita a caracteristicas estructurales frente al modelo base y a alternativas genericas de la misma categoria:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codepulse-coach-qwen25-3b-v2-lora | 3B (base) + adaptador LoRA | No disponible | 100 % validez JSON y esquema en evaluacion propia (60 ejemplos) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen2.5-3B | 3B (base) + LoRA | No disponible | No disponible | Variable | Hugging Face |

No se identifican en la informacion proporcionada alternativas especificas de coaching de programacion competitiva con las que comparar metricas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre problemas de Codeforces, el dominio queda restringido a programacion competitiva y algoritmos.
- Riesgo de alucinacion: aunque la evaluacion reporta un 100 % de IDs de Codeforces verificados en el conjunto de test, esta metrica procede de solo 60 ejemplos y de la evaluacion del propio autor; no hay validacion independiente.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles en la informacion; el dataset de entrenamiento parece estar en ingles (la model card esta en ingles), por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-3B-Instruct, cuya licencia tambien debe respetarse.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, fue creado y actualizado el mismo dia (22 de diciembre de 2026) y no cuenta con benchmarks estandar publicados. La evaluacion se limita a metricas de formato y verificabilidad, no a calidad pedagogica de las respuestas. No se documenta el esquema JSON exacto ni el prompt de entrenamiento en la informacion disponible, lo que dificulta su integracion directa sin consultar el repositorio de GitHub.
- El adaptador esta disenado para una tarea muy acotada (generacion de JSON de coaching sobre problemas de Codeforces); su uso fuera de ese dominio no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/gnshx/codepulse-coach-qwen25-3b-v2-lora
- Repositorio de codigo, datasets e informe completo: https://github.com/gnshx/dsa-coach-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct

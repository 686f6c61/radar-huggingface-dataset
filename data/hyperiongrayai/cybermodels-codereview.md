# HyperionGrayAI/cybermodels-codereview

## Resumen

HyperionGrayAI/cybermodels-codereview (v0.3) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray para especializacion en revision de codigo, refactorizacion y codificacion segura dentro del ambito de la seguridad defensiva. El adaptador se centra en preguntas y respuestas de Code Review StackExchange con mayor puntuacion, cubriendo refactorizacion idiomatica, claridad algoritmica, prevencion de bugs y patrones de codigo limpio.

El entrenamiento se realizo con una tecnica denominada GPUless native averaged MeZO combinada con pTPU VNNI, con una adaptacion rank-4 dispersa sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El repositorio incluye el adaptador en safetensors, la configuracion PEFT, un indice SQLite FTS5 offline para recuperacion (RAG) y los resultados exactos de evaluacion held-out.

Es relevante porque demuestra un flujo de especializacion de bajo coste (sin GPU dedicada durante el entrenamiento, segun la model card) sobre un modelo de codigo moderno, con evaluacion reproducible y sin contaminacion entre particiones. El tamano del repo es de 0.0 GB, lo que sugiere que solo se publican los artefactos del adaptador y no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; adaptacion rank-4 dispersa en `lm_head` |
| Parametros totales | No disponible (solo se publica el adaptador; el tamano del modelo base no se indica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (safetensors en el adaptador; el base no se especifica) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT acoplado a Qwen/Qwen3-Coder-Next. La adaptacion se aplica con rango 4 y estructura dispersa sobre la capa `lm_head`, lo que reduce el numero de parametros entrenables respecto a un LoRA estandar. El entrenamiento emplea una variante llamada GPUless native averaged MeZO (zeroth-order optimization con promediado) junto con pTPU VNNI, una tecnica de aceleracion en CPU orientada a inferencia/entrenamiento de bajo coste sin GPU dedicada.

El dataset se compone de preguntas y respuestas de Code Review StackExchange con mayor votacion, orientadas a refactorizacion idiomatica, claridad algoritmica, prevencion de bugs y patrones de codigo limpio. La model card afirma explicitamente que no hay fuga de pasajes entre el conjunto de entrenamiento y el de evaluacion held-out, y que el alcance se restringe a seguridad defensiva e ingenieria de sistemas. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles orientada a revision de codigo y refactorizacion.
- Razonamiento sobre calidad de codigo, patrones idiomaticos y prevencion de bugs.
- Capacidad de recuperacion aumentada (RAG) mediante el indice SQLite FTS5 incluido (`references.sqlite`), con resultados medidos en la evaluacion `test-rag`.
- Especializacion en seguridad defensiva y conocimiento de ingenieria de sistemas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitado a ingles segun la metadata de idioma.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo automatizada en pull requests: el adaptador puede analizar diffs y sugerir refactorizaciones idiomaticas o detectar patrones propensos a bugs, aprovechando su especializacion en Code Review StackExchange.
- Asistente de codificacion segura en IDE: integrado sobre el modelo base, puede señalar practicas inseguras y proponer alternativas defensivas dentro del alcance de seguridad defensiva declarado.
- Generacion de guias internas de estilo y refactorizacion: el modelo puede redactar recomendaciones a partir de patrones de codigo limpio aprendidos del dataset.
- Soporte a pipelines de analisis estatico: puede combinarse con herramientas de linting o SAST para explicar hallazgos y proponer correcciones en lenguaje natural.
- Formacion y onboarding de desarrolladores: el modelo puede responder preguntas tecnicas sobre claridad algoritmica y prevencion de bugs con un indice FTS5 de referencia para citar fuentes.
- Evaluacion de calidad de codigo en entornos sin GPU: gracias al enfoque GPUless del entrenamiento y a la ligereza del adaptador, es desplegable en infraestructura CPU para tareas de revision por lotes.
- Asistente de documentacion tecnica defensiva: puede generar notas de seguridad y explicaciones de cambios de codigo para equipos de ingenieria.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la evaluacion held-out del adaptador frente al modelo base, sin fuga de pasajes:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1812 | 51.71% | 51.32% | 2.642 | 2.650 |
| Con recuperacion FTS5 (`test-rag`) | 2233 | 92.92% | 93.24% | 0.346 | 0.338 |

En la condicion cerrada el LoRA queda ligeramente por debajo del base (51.32% frente a 51.71% de Top-1, y NLL 2.650 frente a 2.642). En la condicion con recuperacion FTS5 el LoRA mejora ligeramente al base (93.24% frente a 92.92% de Top-1, y NLL 0.338 frente a 0.346). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Qwen/Qwen3-Coder-Next, cuyos pesos no se especifican en la ficha.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; el adaptador es ligero, pero el modelo base condiciona el requisito.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen/Qwen3-Coder-Next, es compatible con el stack de PEFT y, previsiblemente, con frameworks que soporten LoRA sobre el base (vLLM, TGI, llama.cpp con conversion a GGUF, Ollama). No se confirma compatibilidad explicita en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-codereview | No disponible (adaptador LoRA sobre Qwen3-Coder-Next) | No disponible | Top-1 93.24% con RAG FTS5 en su eval propia | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-Next (modelo base) | No disponible | No disponible | Top-1 92.92% con RAG FTS5 en la misma eval | No disponible | Hugging Face |
| Otros adaptadores LoRA de revision de codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) mas alla del propio modelo base.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- En la condicion sin recuperacion (`test-closed`) el LoRA no supera al base e incluso empeora ligeramente (51.32% frente a 51.71% de Top-1 y NLL 2.650 frente a 2.642), por lo que su valor añadido se manifiesta principalmente con RAG.
- El alcance declarado es estrictamente seguridad defensiva e ingenieria de sistemas; usos ofensivos quedan fuera del proposito del modelo.
- Riesgo de alucinacion: no se han publicado tasas especificas; al ser un adaptador sobre un modelo de codigo, persiste el riesgo habitual de generar APIs o patrones inexistentes.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse tambien las condiciones de la licencia del modelo base Qwen/Qwen3-Coder-Next, no detalladas aqui.
- El repositorio tiene tamano 0.0 GB y 0 descargas, lo que sugiere un artefacto reciente o poco validado por la comunidad; conviene evaluar antes de uso en produccion.
- No se especifican requisitos de contexto ni cuantizaciones soportadas; el despliegue depende de las capacidades del modelo base.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/HyperionGrayAI/cybermodels-codereview
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next

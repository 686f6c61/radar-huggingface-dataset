# lugman/Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42

## Resumen

Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42 es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario independiente lugman. El modelo se ha entrenado sobre 2.000 preguntas multi-salto del conjunto MuSiQue (con 2 y 3 saltos) cuyas soluciones paso a paso fueron generadas por Claude Haiku 5.5, empleadas tal cual se escribieron (lo que el autor denomina conjunto Flow). La semilla de entrenamiento es la 42.

El objetivo es especializar un modelo pequeno de 1.540 millones de parametros en razonamiento multi-salto sobre documentos, una tarea en la que los modelos de esta escala suelen degradarse. Al partir de Qwen2.5-1.5B-Instruct, hereda la arquitectura transformer decoder-only del original, con atencion por grupos de consultas (GQA) y un contexto nativo de 32.768 tokens.

Es relevante por dos motivos: demuestra que un ajuste fino de bajo coste sobre un modelo de 1,5B puede elevar de forma medible el rendimiento en MuSiQue (F1 de 44,8 y exact match de 35,9), y lo hace bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 9,3 GB e incluye ramas con los pesos tras la primera y la segunda epoca de las tres totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con atencion por grupos de consultas (GQA) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el modelo base admite cuantizaciones GGUF/AWQ de la comunidad) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.543 millones de parametros. Conserva la tokenizacion, la configuracion de atencion y la ventana de contexto del modelo base; no se documentan cambios arquitectonicos en la model card.

El entrenamiento es un SFT sobre el dataset lugman/MuSiQue-Haiku-5.5-Flow-2K, configuracion `flow`, compuesto por 2.000 preguntas multi-salto de MuSiQue (2 y 3 saltos) con soluciones paso a paso redactadas por Claude Haiku 5.5 y usadas sin filtrado adicional. Se realizaron tres epocas con semilla 42; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos intermedios. No se documentan fases de RLHF ni DPO, ni el numero total de tokens de entrenamiento, ni la composicion detallada del dataset mas alla de la fuente indicada.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Instruct.
- Razonamiento multi-salto sobre documentos: el ajuste esta disenado especificamente para encadenar 2 o 3 saltos de evidencia hasta una respuesta.
- Resolucion de problemas matematicos (MATH, 34,1 % de acierto) y razonamiento cientifico (ARC-Challenge, 65,6 %).
- Generacion de codigo basica (MBPP, 37,0 % de pass rate).
- Seguimiento de instrucciones con formato (IFEval, 26,2 %), con margen de mejora claro.
- Capacidad multilingue limitada al ingles segun la model card, aunque el modelo base soporta mas idiomas.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no validado especificamente en este ajuste).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Preguntas multi-salto sobre bases documentales: el modelo encadena evidencia de varios pasajes para responder, lo que lo hace util en sistemas de retrieval-augmented generation (RAG) donde la respuesta exige combinar dos o tres fuentes.
- Analisis de informes y articulos largos: con 32.768 tokens de contexto puede procesar documentos extensos y responder preguntas que requieren relacionar secciones distantes.
- Asistente de investigacion academica: para sintetizar hallazgos de varios papers o secciones de un mismo texto, dado su entrenamiento en razonamiento encadenado.
- Verificacion de hechos con cadenas de evidencia: el formato de solucion paso a paso del entrenamiento favorece respuestas trazables, util en pipelines de fact-checking.
- Generacion de codigo en entornos con recursos limitados: sus 1,5B de parametros permiten desplegarlo en una sola GPU consumer, adecuado para autocompletado o generacion de scripts en herramientas de desarrollo.
- Educacion y tutoria automatizada: puede explicar la resolucion de problemas matematicos y cientificos paso a paso, aunque con precision limitada en MATH.
- Prototipado rapido de agentes: al heredar el formato de chat y las capacidades de tool calling de Qwen2.5-Instruct, sirve para validar flujos de agente antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion en ingles: tareas de NLP supervisadas con contexto largo y bajo coste de inferencia.

## Benchmarks y rendimiento

Resultados publicados por el autor, media de tres ejecuciones de evaluacion, en porcentaje:

| Benchmark | Metrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 44,8 |
| MuSiQue | exact match | 35,9 |
| MATH | accuracy | 34,1 |
| IFEval | accuracy | 26,2 |
| ARC-Challenge | accuracy | 65,6 |
| MBPP | pass rate | 37,0 |

No se proporcionan resultados del modelo base en los mismos benchmarks, por lo que no es posible cuantificar la mejora atribuible al ajuste con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB con contexto moderado.
- En cuantizacion de 8 bits: alrededor de 1,6-2 GB de pesos.
- En cuantizacion de 4 bits: alrededor de 0,8-1 GB de pesos, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y cualquier GPU de datacenter (A100, H100) para despliegues de alta concurrencia.
- Cabe en GPU consumer de gama media e incluso en equipos con 8 GB de VRAM usando cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y por compatibilidad con el modelo base, vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MuSiQue (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42 | 1,54B | 32.768 | 44,8 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 131.072 | no disponible | Llama 3.2 Community | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8.192 | no disponible | Gemma Terms | Hugging Face |

La comparacion cuantitativa con alternativas no es posible porque no se han publicado resultados de MuSiQue para los modelos de referencia en la informacion disponible. La ventaja principal de este ajuste frente a sus competidores directos es la licencia Apache 2.0 sin restricciones de uso comercial y el contexto de 32.768 tokens, superior al de Gemma 2 2B.

## Limitaciones y advertencias

- El ajuste esta especializado en preguntas multi-salto en ingles; su rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- IFEval de 26,2 % y MBPP de 37,0 % indican un seguimiento de instrucciones y una generacion de codigo debiles para uso en produccion sin validacion adicional.
- Riesgo de alucinacion inherente a modelos de 1,5B, especialmente en tareas de razonamiento abierto y en preguntas fuera de la distribucion de MuSiQue.
- El entrenamiento se realizo con soluciones generadas por otro modelo (Claude Haiku 5.5), lo que puede introducir sesgos de estilo y errores sistematicos heredados del generador.
- Solo 2.000 ejemplos de entrenamiento: riesgo de sobreajuste al formato de MuSiQue y de degradacion en tareas generales (olvido catastrofico).
- El repositorio incluye ramas con pesos intermedios (epoch-1, epoch-2); conviene verificar cual es la rama principal antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Haiku-5.5-Flow-2K
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

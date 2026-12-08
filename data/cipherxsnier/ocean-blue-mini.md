# cipherxsnier/ocean-blue-mini

## Resumen

Ocean Blue Mini v1 es un ajuste fino del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario cipherxsnier dentro del proyecto Ocean Blue. El modelo parte de la base instruct de Alibaba Qwen y se ha entrenado sobre 4.878 "lecciones verificadas" generadas por un pipeline propio: respuestas cientificas validadas mediante codigo, respuestas de codigo de profesores abiertos que superaron sus tests, tareas de ensayo de codigo y respuestas de persona. El resultado se distribuye como un unico fichero GGUF de 4 bits (Q4_K_M) orientado a llama.cpp y ejecucion en CPU.

El modelo tiene 3.085.938.688 parametros (aproximadamente 3,09 mil millones) y hereda la arquitectura transformer densa y la ventana de contexto de Qwen2.5-3B-Instruct. Su propuesta de valor es una mejora medible en razonamiento y generacion de codigo respecto al modelo base, segun el arnes de evaluacion propio del autor, con un formato de pesos que facilita el despliegue en hardware modesto.

Es relevante ahora por dos motivos: primero, porque demuestra un flujo de destilacion y curacion de datos a pequena escala sobre una base abierta de 3B; segundo, porque el autor publica las verificaciones de sus evaluaciones en su web. No obstante, conviene tratarlo con cautela: la model card incluye enlaces promocionales a servicios de pago, la licencia es no comercial y el propio autor advierte que es un modelo pequeno que puede equivocarse con confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M) publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial) |
| Formato de pesos | GGUF (ocean-blue-mini-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer densa de Qwen2.5-3B-Instruct, con atencion por ventanas deslizantes y atencion completa combinadas segun el diseno de la familia Qwen2.5, aunque la model card no detalla modificaciones estructurales. No se ha cambiado el tokenizador ni la configuracion de atencion; el trabajo se concentra en el ajuste fino supervisado sobre un corpus curado.

El entrenamiento se realizo sobre 4.878 lecciones verificadas procedentes del pipeline Ocean Blue: respuestas cientificas comprobadas mediante codigo, respuestas de codigo de profesores abiertos que pasaron sus propios tests, tareas de ensayo de codigo y respuestas de persona. La model card no especifica el numero de tokens de entrenamiento, la mezcla exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el proceso de curacion y verificacion automatica de los datos, no una modificacion arquitectonica. El modelo se publica exclusivamente como GGUF cuantizado a 4 bits, sin pesos en safetensors ni version full precision en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de la base instruct de Qwen2.5.
- Razonamiento y resolucion de problemas de codigo, con mejora declarada por el autor sobre el modelo base en su arnes de 300 problemas calificados por codigo.
- Generacion de codigo y tareas de ensayo de codigo (code rehearsal), orientadas a la practica y validacion automatica.
- Respuestas de tipo "persona", es decir, respuestas con un estilo o rol definido, segun la composicion del dataset de entrenamiento.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; se asume el de la base Qwen2.5-3B-Instruct, pero no hay verificacion especifica.
- Capacidades de agente y razonamiento multi-paso: no confirmadas especificamente para este ajuste.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del modelo.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y explicar fragmentos de codigo en ingles y ejecutarse en CPU mediante llama.cpp con el GGUF Q4_K_M, lo que lo hace adecuado para entornos sin GPU o con GPU de gama baja.
- Practica de codigo y ensayo de tareas: gracias a su entrenamiento en tareas de code rehearsal, puede usarse como tutor que propone ejercicios y revisa soluciones, siempre con validacion externa de los tests.
- Prototipado rapido de chatbots en ingles: su formato GGUF y su tamano de 3B permiten desplegar un asistente conversacional en una maquina de desarrollo para pruebas de concepto.
- Filtrado y generacion de respuestas cientificas de dominio acotado: el pipeline de entrenamiento incluyo respuestas cientificas verificadas por codigo, por lo que puede emplearse como primer generador de respuestas tecnicas que luego se validan programaticamente.
- Educacion y explicaciones paso a paso: puede generar explicaciones de conceptos de programacion y ciencia en ingles, util en plataformas de aprendizaje con supervision humana.
- Evaluacion de pipelines de destilacion: sirve como caso de estudio para equipos que quieran replicar un flujo de curacion de datos y verificacion automatica sobre una base Qwen2.5 de 3B.
- Tareas de generacion con persona o rol: el dataset incluye respuestas de persona, por lo que puede adaptarse a asistentes con un tono definido en ingles.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del arnes propio del autor, no de un leaderboard publico. Se presentan tal cual, con la advertencia de que no son comparables con evaluaciones estandarizadas.

| Modelo | Razonamiento (300 problemas calificados por codigo) | Codigo (arnes del autor) |
|---|---|---|
| Qwen2.5-3B-Instruct (base) | 14,7 % | 44,0 % |
| Ocean Blue Mini v1 (30 nov 2026) | 23,3 % | 52,5 % |
| Ocean Blue Mini Wave 1 (2 dic 2026) | 31,3 % | 52,5 % |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M de un modelo de 3B ocupa aproximadamente 1,9 GB en disco, por lo que la VRAM necesaria ronda los 2-3 GB incluyendo el contexto; el calculo exacto no esta disponible en la informacion proporcionada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente para el GGUF de 4 bits; en GPU de datacenter (A100, H100) el modelo queda muy infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien puede ejecutarse solo en CPU.
- Opciones de despliegue: llama.cpp es la opcion principal por el formato GGUF; tambien es compatible con Ollama y otros runners de GGUF. vLLM y TGI no son adecuados para GGUF en su configuracion habitual, aunque podrian usarse con pesos convertidos, no disponibles en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ocean Blue Mini v1 | 3,09 B | no disponible | qwen-research (no comercial) | GGUF Q4_K_M | Ajuste fino sobre Qwen2.5-3B-Instruct con datos verificados |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (segun la familia Qwen2.5; no confirmado en esta ficha) | Apache-2.0 | safetensors, GGUF | Modelo base, uso comercial permitido |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto mucho mayor |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | MIT | safetensors, GGUF | Alternativa con licencia permisiva y contexto largo |

La comparativa se limita a datos publicos de cada modelo; no se dispone de evaluaciones cruzadas en el mismo arnes. La diferencia clave de Ocean Blue Mini frente a sus alternativas es la licencia no comercial y la ausencia de pesos en safetensors, lo que restringe su uso en produccion comercial.

## Limitaciones y advertencias

- Modelo pequeno (3B): el propio autor advierte que puede equivocarse, a veces con confianza; el codigo generado debe revisarse antes de ejecutarlo.
- Licencia qwen-research: solo permite uso no comercial. Cualquier despliegue en produccion con fines comerciales requiere otra base o una licencia adicional.
- Solo ingles: la etiqueta de idioma del modelo es "en"; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: no se especifica en la model card; se hereda de Qwen2.5-3B-Instruct, pero no hay confirmacion ni medicion propia.
- Riesgo de alucinacion: inherente a un modelo de 3B ajustado con un dataset pequeno (4.878 lecciones); no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no se documentan analisis de sesgo ni evaluaciones de seguridad en la informacion disponible.
- Benchmarks no estandarizados: los resultados publicados proceden de un arnes propio del autor, sin verificacion independiente; no son comparables con MMLU, HumanEval u otros benchmarks publicos.
- Contenido promocional en la model card: incluye enlaces a servicios de pago del autor, lo que conviene tener en cuenta al evaluar la independencia de las metricas.
- Modelo superado: el propio autor indica que esta version ha sido reemplazada por ocean-blue-mini-wave1.
- Sin pesos en safetensors: solo se distribuye GGUF Q4_K_M, lo que limita el ajuste fino posterior y el uso con frameworks que requieran pesos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-mini
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Version sucesora: https://huggingface.co/cipherxsnier/ocean-blue-mini-wave1
- Verificaciones de evaluacion del autor: https://aioceanblue.com/weights/
- Prueba de modelo del autor: https://aioceanblue.com/agentproof/prove/

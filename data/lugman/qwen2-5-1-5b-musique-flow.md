# lugman/Qwen2.5-1.5B-MuSiQue-Flow

## Resumen

Qwen2.5-1.5B-MuSiQue-Flow es un ajuste fino del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman, orientado especificamente a la resolucion de preguntas de razonamiento multi-salto (multi-hop). El modelo parte de la base instructiva de Alibaba Qwen y se entrena sobre 2.000 preguntas del conjunto MuSiQue (de 2 y 3 saltos) con soluciones paso a paso generadas por Claude Haiku 5.5, empleadas tal cual (el denominado conjunto "Flow"). La semilla de entrenamiento utilizada es la 3407.

Se trata de un ajuste fino de proposito acotado: no busca competir como modelo generalista, sino mejorar el comportamiento del modelo base en tareas de encadenamiento de evidencia a traves de multiples documentos. Con 1.543.714.304 parametros (1,5B) y un contexto heredado de la familia Qwen2.5, es un modelo ligero que puede ejecutarse en hardware de consumo y sirve como banco de pruebas para investigar el efecto del ajuste fino sobre razonamiento multi-salto.

Su relevancia actual es metodologica: demuestra como un modelo pequeno puede especializarse en una tarea concreta con un dataset reducido (2.000 ejemplos) y soluciones sinteticas de alta calidad, manteniendo la licencia permisiva Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se publican en safetensors; admite cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion causal estandar, sin mecanismos MoE ni capas de estado (SSM). El ajuste fino se realiza sobre el checkpoint instructivo original, por lo que hereda su tokenizador, su ventana de contexto y sus capacidades de generacion conversacional.

El entrenamiento utiliza el dataset `lugman/MuSiQue-Haiku-5.5-Flow-2K`, configuracion `flow`, compuesto por 2.000 preguntas de MuSiQue de 2 y 3 saltos con soluciones paso a paso redactadas por Claude Haiku 5.5 y usadas literalmente. Se ejecutan tres epocas con semilla 3407; el repositorio publica ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda epoca. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno, heredada del modelo base instructivo.
- Razonamiento multi-salto: encadenamiento de evidencia a traves de varios pasajes para responder preguntas de 2 y 3 saltos, objetivo central del ajuste fino.
- Resolucion de problemas matematicos y razonamiento cuantitativo basico (evaluado en MATH).
- Generacion de codigo a nivel basico (evaluado en MBPP).
- Seguimiento de instrucciones (evaluado en IFEval).
- Razonamiento de sentido comun y conocimiento general (evaluado en ARC-Challenge).
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso autonomo: no documentadas mas alla del encadenamiento multi-hop supervisado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Preguntas multi-salto sobre corpus documentales: el modelo esta entrenado para encadenar evidencia de varios pasajes; se usaria en pipelines de question answering sobre bases documentales donde la respuesta requiere combinar dos o tres fuentes.
- Investigacion sobre ajuste fino en razonamiento: sirve como referencia reproducible (semilla 3407, dataset publico, ramas por epoca) para estudiar como afecta el numero de epocas al rendimiento en MuSiQue.
- Extraccion de respuestas con evidencia en sistemas RAG: integrado tras un recuperador, el modelo puede formular respuestas breves (formato exact match) utiles para evaluacion automatica.
- Evaluacion comparativa de modelos pequenos: con 1,5B de parametros es adecuado como linea base ligera en estudios de escalado y destilacion de razonamiento.
- Prototipado en hardware de consumo: su tamano permite desplegarlo en GPU de gama media para experimentos de razonamiento sin infraestructura dedicada.
- Generacion de cadenas de razonamiento paso a paso: util para producir trazas intermedias en tareas de matemáticas y logica que luego se validan con un verificador externo.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Metrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 45,9 |
| MuSiQue | Exact match | 36,9 |
| MATH | Accuracy | 32,0 |
| IFEval | Accuracy | 25,1 |
| ARC-Challenge | Accuracy | 66,0 |
| MBPP | Pass rate | 33,9 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct ni de modelos comparables en la informacion disponible, por lo que no es posible calcular la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, mas memoria para KV cache y activaciones (en torno a 4-5 GB en total con contexto moderado).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB para pesos; en 4 bits, en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; RTX 3060/4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en practicamente cualquier GPU moderna con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (la model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-Flow | 1,5B | no disponible | Apache 2.0 | Ajuste fino para razonamiento multi-hop (MuSiQue) |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Apache 2.0 | Modelo base instructivo generalista |
| Otros ajustes MuSiQue de la misma familia | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con el modelo base no puede realizarse porque la model card no publica sus resultados en los mismos benchmarks. No se dispone de informacion sobre alternativas comparables de terceros.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se limita a 2.000 preguntas de MuSiQue; el rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo de 1,5B, puede producir respuestas plausibles pero incorrectas, especialmente en cadenas de razonamiento largas.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- IFeval bajo (25,1%): el seguimiento de instrucciones estrictas es debil, lo que limita su uso en produccion con formatos de salida rigidos.
- Datos de entrenamiento sinteticos: las soluciones paso a paso fueron generadas por Claude Haiku 5.5, por lo que el modelo puede heredar sesgos o errores del generador.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base Qwen2.5 y de los datos de entrenamiento.
- Sin datos de contexto ni de cuantizacion publicados: es necesario consultar la configuracion del modelo base para planificar despliegues con ventanas largas.
- Modelo de baja adopcion (146 descargas, 0 likes en el momento de la consulta): no cuenta con validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-Flow
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Haiku-5.5-Flow-2K
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de MuSiQue: no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada

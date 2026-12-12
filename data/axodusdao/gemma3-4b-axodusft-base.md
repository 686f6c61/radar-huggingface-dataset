# AxodusDAO/gemma3-4B-AxodusFT-BASE

## Resumen

AxodusDAO/gemma3-4B-AxodusFT-BASE es un ajuste fino (fine-tuning) del modelo Gemma 3 de 4.000 millones de parametros en su variante instruct, desarrollado por AxodusDAO. El modelo parte de la version cuantizada a 4 bits publicada por Unsloth (unsloth/gemma-3-4b-it-bnb-4bit) y se ha reentrenado y exportado en FP16, lo que permite desplegarlo con mayor fidelidad numerica que el checkpoint cuantizado original. La arquitectura subyacente es la de Gemma 3, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y generar texto.

El modelo hereda la ventana de contexto y las capacidades multimodales de Gemma 3 4B, pero orientadas a un caso de uso especifico definido por AxodusDAO, del que la model card no ofrece detalles sobre el dataset de entrenamiento ni el objetivo concreto del ajuste. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado exclusivamente para ingles.

Su relevancia practica es limitada por ahora: el repositorio no registra descargas ni interacciones, y la documentacion publicada es minima (unicamente indica el proceso de entrenamiento con Unsloth y TRL). Resulta util como base para quien quiera partir de un Gemma 3 4B ya ajustado y en FP16, pero conviene validar su comportamiento antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), vision-lenguaje |
| Parametros totales | 4.300.079.472 (aprox. 4,3 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 3 4B) |
| Tipos de cuantizacion | pesos publicados en FP16; el modelo base era bnb-4bit; cuantizaciones adicionales no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 3 4B instruct. Gemma 3 es una familia de transformers multimodales que combina un codificador de vision con un decodificador de lenguaje, permitiendo tareas image-text-to-text. El checkpoint de partida era la version cuantizada a 4 bits de Unsloth (bnb-4bit), sobre la que se aplico un fine-tuning con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. El resultado se exporto en FP16, lo que reduce la perdida de precision respecto al checkpoint cuantizado de origen.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado clasico. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth para acelerar el entrenamiento (el autor afirma que fue "2x mas rapido"). Toda la informacion sobre datos y metodologia de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Gemma 3 4B instruct.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), con capacidad de responder preguntas sobre imagenes.
- Razonamiento basico y respuesta a instrucciones, segun el comportamiento del modelo base.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.
- Soporte de tool calling y agentes: no documentado en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no documentado para este ajuste.
- Capacidades de codigo y matematicas: no verificadas especificamente para este fine-tuning.

## Casos de uso

- Asistente conversacional en ingles: el modelo puede gestionar dialogos multi-turno gracias a su naturaleza instruct, adecuado para prototipos de atencion al cliente en entornos de habla inglesa.
- Descripcion y analisis de imagenes: al ser un modelo image-text-to-text, sirve para generar descripciones, extraer informacion o responder preguntas sobre fotografias y capturas.
- Base para ajustes adicionales: al estar en FP16 y bajo Apache 2.0, es un punto de partida comodo para quien quiera aplicar su propio fine-tuning sin partir del checkpoint cuantizado.
- Prototipado rapido en investigacion: util para experimentar con modelos multimodales de ~4B en una sola GPU consumer.
- Generacion de contenido asistida por imagen: redaccion de pies de foto, resumenes de documentos escaneados o interpretacion de diagramas sencillos.
- Evaluacion comparativa de fine-tunings: sirve como referencia para medir el efecto de ajustes especificos frente al Gemma 3 4B original.
- Despliegue en entornos con recursos limitados: su tamano permite ejecucion en GPU de gama media para tareas de inferencia no criticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda entre 12 y 16 GB de VRAM.
- Cuantizacion a 8 bits: en torno a 5 GB de pesos; a 4 bits: en torno a 3 GB, aunque estas cuantizaciones no estan publicadas en el repositorio y habria que generarlas.
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso comodo en FP16.
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion, en tarjetas de 8-12 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: transformers (libreria nativa del repositorio), text-generation-inference (etiqueta TGI), vLLM y llama.cpp/Ollama si se generan pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AxodusDAO/gemma3-4B-AxodusFT-BASE | 4,3B | no disponible | Si (imagen-texto) | Apache 2.0 | Hugging Face |
| google/gemma-3-4b-it | 4,3B | no disponible en esta ficha | Si (imagen-texto) | Gemma Terms of Use | Hugging Face |
| unsloth/gemma-3-4b-it-bnb-4bit | 4,3B (4 bits) | no disponible en esta ficha | Si (imagen-texto) | Apache 2.0 (segun repo) | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3,8B | no disponible en esta ficha | Si (imagen-texto) | Apache 2.0 | Hugging Face |

El modelo de referencia directo es el Gemma 3 4B instruct original; este ajuste se diferencia por el fine-tuning de AxodusDAO y por estar en FP16 en lugar de 4 bits. No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe el dataset, el objetivo del ajuste ni los hiperparametros, lo que dificulta evaluar su calidad y sesgos.
- Idiomas: etiquetado solo para ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: como todo modelo de lenguaje de 4B, puede generar contenido incorrecto, especialmente en tareas de razonamiento complejo o matematicas.
- Sesgos: al no documentarse el dataset de fine-tuning, no es posible identificar sesgos especificos introducidos por el ajuste; hereda los del modelo base Gemma 3.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Gemma 3, ya que el ajuste deriva de una version de Unsloth distribuida bajo Apache 2.0.
- Sin validacion externa: cero descargas y cero likes en el repositorio; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Contexto y cuantizaciones: no se documentan la ventana de contexto ni versiones GGUF/AWQ/GPTQ, lo que limita el despliegue directo en algunos entornos.
- Fecha de creacion futura (2026-12-11) en los metadatos del repositorio, dato anomalo que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AxodusDAO/gemma3-4B-AxodusFT-BASE
- Modelo base en Hugging Face: https://huggingface.co/unsloth/gemma-3-4b-it-bnb-4bit
- Gemma 3 (Google): https://huggingface.co/google/gemma-3-4b-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl

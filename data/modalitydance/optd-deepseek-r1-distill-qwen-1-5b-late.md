# ModalityDance/OPTD-DeepSeek-R1-Distill-Qwen-1.5B-Late

## Resumen

OPTD-DeepSeek-R1-Distill-Qwen-1.5B-Late es un ajuste fino del modelo DeepSeek-R1-Distill-Qwen-1.5B desarrollado por ModalityDance. Se trata de un checkpoint que aplica la tecnica denominada On-Policy Transition Distillation (OPTD), descrita en el articulo arXiv 2610.28048 de You, Li, Yu y Li. El objetivo es transferir al modelo estudiante no solo la prediccion final del profesor, sino tambien como evolucionan esas predicciones a traves de las capas intermedias, usando respuestas generadas por el propio estudiante (on-policy).

El modelo parte de la arquitectura Qwen2, con 1.777 millones de parametros en precision completa BF16 y un repositorio de 3,6 GB. Esta especializado en matematicas y programacion, los dos dominios usados durante el entrenamiento. La variante "Late" hace referencia a la ubicacion de la supervision de transicion en las capas 11, 15 y 19 (indexadas desde cero), no a una version de lanzamiento ni a un ranking de calidad.

Es relevante porque propone una alternativa ligera (1.5B) a los modelos de razonamiento de mayor tamano, con un coste de inferencia muy bajo y un enfoque de destilacion que incorpora informacion de capas intermedias. El modelo se publica con pesos completos en safetensors, tokenizer y configuracion de generacion, aunque la licencia no esta declarada de forma explicita en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; compatible con cuantizacion estandar al ser Qwen2) |
| Idiomas soportados | en |
| Licencia | no disponible (se remite a las licencias upstream del modelo base y de los modelos especialistas) |
| Formato de pesos | safetensors (BF16), tokenizer y generation config incluidos |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, inicializado desde deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. El entrenamiento aplica On-Policy Transition Distillation: el estudiante genera sus propias respuestas y se le ensena tanto la prediccion final del profesor como la transicion de predicciones entre capas. La supervision de transicion se coloca en las capas 11, 15 y 19 (zero-based) en esta variante "Late". El entrenamiento consta de 150 actualizaciones y cubre los dominios de matematicas y programacion.

El checkpoint incluye los pesos completos en BF16, el tokenizer, la configuracion de generacion, un fichero `training_metadata.json` con la configuracion de entrenamiento y un `checksums.json` con hashes SHA256 del checkpoint y del tokenizer. No se incluye el estado del optimizador. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo debe usarse con la plantilla de chat de razonamiento nativa que proporciona su tokenizer.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento matematico: resolucion de ecuaciones y problemas aritmeticos/algebraicos (el ejemplo de la model card es "Solve 2x + 5 = 17").
- Generacion de codigo, al haber sido entrenado con especialistas en programacion.
- Plantilla de chat de razonamiento nativa incluida en el tokenizer.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo de razonamiento del modelo base sugiere capacidad de cadenas de pensamiento, pero no se documenta integracion con agentes.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver ecuaciones paso a paso y explicar el procedimiento, aprovechando su especializacion en matematicas y su plantilla de razonamiento.
- Asistente de programacion en entornos con recursos limitados: al tener 1.5B parametros, puede desplegarse en una sola GPU consumer para autocompletar codigo o explicar fragmentos, con la precaucion de ejecutar el codigo generado en un sandbox aislado.
- Generacion de explicaciones didacticas de problemas de codigo: util para plataformas de aprendizaje que necesitan justificar soluciones sin coste elevado de inferencia.
- Prototipado rapido de pipelines de razonamiento: sirve como modelo de referencia para comparar tecnicas de destilacion (OPTD frente a destilacion clasica) en investigacion.
- Evaluacion de tecnicas de destilacion on-policy: investigadores pueden usar este checkpoint como baseline para medir el efecto de la supervision de transicion en capas intermedias.
- Despliegue en edge o entornos con VRAM reducida: su tamano permite inferencia en CPU o GPU de gama baja para tareas de generacion de texto acotadas.
- Filtrado y clasificacion de contenido tecnico: puede usarse para resumir o clasificar fragmentos de codigo y enunciados matematicos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion debe hacerse con el modo de prompt, las revisiones de dataset, el numero de muestras y los graders del articulo, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,6 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomiendan 6-8 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 1-1,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060/4060, RTX 4090, A100, H100). Cabe en GPU consumer de gama media.
- Despliegue: transformers con accelerate (documentado en la model card); tambien compatible con text-generation-inference segun las etiquetas. No se documentan vLLM, llama.cpp u Ollama de forma explicita, aunque al ser Qwen2 son opciones tecnicas habituales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OPTD-DeepSeek-R1-Distill-Qwen-1.5B-Late | 1,777B | no disponible | no disponible | Destilacion OPTD, especializado en matematicas y codigo |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B aprox. | no disponible en esta ficha | licencia del modelo base (consultar) | Modelo base del que parte este checkpoint |
| Qwen2.5-1.5B (familia Qwen) | 1,5B aprox. | no disponible en esta ficha | licencia Qwen (consultar) | Alternativa generalista de tamano similar; no es un modelo de razonamiento destilado de R1 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; hereda los sesgos del modelo base y de los datos de entrenamiento.
- Riesgo de alucinacion: la model card advierte explicitamente de que las respuestas generadas pueden ser incorrectas.
- Codigo generado: debe ejecutarse unicamente en un sandbox aislado.
- Idioma: solo se declara soporte de ingles.
- Licencia: no se concede una licencia nueva para los pesos upstream; se remite a las condiciones del modelo base y de los modelos especialistas. Antes de uso comercial o redistribucion hay que consultar la licencia del modelo base.
- Contexto: la longitud de contexto no esta especificada en la informacion disponible.
- Entrenamiento acotado: solo 150 actualizaciones y dominios limitados a matematicas y codigo, por lo que el rendimiento fuera de esos dominios puede degradarse.
- El nombre "Late" no indica calidad ni version; no debe interpretarse como ranking frente a las variantes Mid u otras.
- No se incluye estado del optimizador, por lo que no es reanudable para entrenamiento a partir del checkpoint publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModalityDance/OPTD-DeepSeek-R1-Distill-Qwen-1.5B-Late
- Articulo arXiv: https://arxiv.org/abs/2610.28048
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2610.28048
- Coleccion de modelos OPTD: https://huggingface.co/collections/ModalityDance/optd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B

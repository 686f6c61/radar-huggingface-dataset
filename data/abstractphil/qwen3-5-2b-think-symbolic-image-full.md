# AbstractPhil/qwen3.5-2b-think-symbolic-image-full

## Resumen

Lucia 2B es un ajuste fino completo (full fine-tune) del modelo multimodal Qwen/Qwen3.5-2B, desarrollado por AbstractPhil. El modelo parte de una base de 2.213.241.664 parametros y se especializa en una tarea muy concreta: mirar una imagen y producir una "fila" estructurada de pensamiento simbolico-visual, compuesta por una cadena corta de pensamientos en lenguaje natural (un paso nombrado por linea), seguida de una leyenda, un prompt, etiquetas, una critica y las preguntas que un observador cuidadoso aun se haria, cada una con su respuesta y su fundamento.

La propuesta es deliberadamente estrecha y formal: el modelo aprende una gramatica de observacion (pasos como see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say) y la aplica con distinta profundidad segun se le pida "a quick look" (1-2 pensamientos), "a closer look" (3-5) o "a long look" (6-10). Segun la model card, esta variante de 2B iguala al miembro de 9B de la familia en la forma y en el termino medio, aunque respalda sus pensamientos con algo menos de frecuencia y define mas en las filas de especificacion larga.

Es relevante ahora porque demuestra un patron de especializacion por destilacion de formato sobre modelos pequenos: en lugar de competir en capacidades generales, el modelo se entrena para reproducir una estructura de cadena de pensamiento muy pautada sobre imagenes de arte, fotografia y museo. La licencia Apache 2.0 y el soporte de transformers 5 lo hacen facil de probar, aunque su utilidad queda acotada al dominio de descripcion y critica visual estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-2B; vision-language con cadena de pensamiento |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un full fine-tune del base Qwen/Qwen3.5-2B, un modelo multimodal de tipo image-text-to-text. No se documenta en la informacion disponible el detalle interno de la arquitectura del base (numero de capas, dimension oculta, mecanismo de atencion, encoder visual), por lo que esos datos deben consultarse en la model card de Qwen3.5-2B. Lo que si se especifica es el proceso de ajuste: se entrena sobre dos datasets del propio autor, AbstractPhil/thought-symbolic-image-captions y AbstractPhil/qwen-symbolic-thinking-image-training, que contienen filas de pensamiento simbolico-visual con pasos nombrados, leyendas, prompts, etiquetas, criticas y preguntas con su respuesta y su justificacion.

La innovacion tecnica no esta en la arquitectura sino en el formato de salida y en el procedimiento de evaluacion. El autor publica un paquete, qwen-symbolic-thinking, con parser, scorer y trainer (funciones chain.parse y chain.score), que extrae y puntua las filas generadas. La evaluacion se hace sobre 60 imagenes y 40 especificaciones no vistas en entrenamiento, comparando contra las filas del propio dataset (forma de la fila, "said/backed", definiciones), y ademas sobre 500 imagenes de la National Gallery of Art y 200 de AIC, NGA, Cleveland y el Met. Se indica que todas las tallas de la familia Lucia se entrenan con la misma receta y las mismas filas, diferenciandose en lo que cada tamano puede retener. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de descripciones visuales estructuradas: produce una fila con pasos nombrados (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say).
- Cadena de pensamiento en lenguaje natural con profundidad controlable: "a quick look" (1-2 pensamientos), "a closer look" (3-5), "a long look" (6-10).
- Generacion de leyenda (caption), prompt y etiquetas a partir de una imagen.
- Critica visual y definicion de terminos de medio y forma.
- Formulacion de preguntas de seguimiento con su respuesta y su fundamento, etiquetadas como [record], [chain] o [unknown].
- Descripcion de arte, fotografia, dibujo, grabado y objetos de museo.
- Conversacion multimodal de un turno orientada a la tarea (image-text-to-text).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Catalogacion de colecciones de museo: el modelo puede generar filas estructuradas con medio, forma, color, mood y preguntas pendientes para cada pieza, lo que facilita la revision humana de fichas de catalogo y la deteccion de campos sin resolver ([unknown]).
- Generacion de metadatos para bancos de imagenes de arte: producir caption, prompt y etiquetas coherentes con un formato fijo permite alimentar sistemas de busqueda y recomendacion sin postprocesado complejo.
- Asistencia a documentalistas y comisarios: la salida con preguntas y su justificacion sirve como lista de comprobacion de lo que aun falta por verificar en una obra, separando hechos de la imagen de inferencias de la cadena.
- Creacion de descripciones accesibles: generar leyendas detalladas y criticas de medio para imagenes de exposiciones, utiles en audioguias o textos alternativos enriquecidos.
- Entrenamiento y evaluacion de pipelines de vision-lenguaje: al publicar parser y scorer, el modelo sirve como referencia para medir la adherencia a un formato de cadena de pensamiento en modelos pequenos.
- Prototipado de asistentes de analisis visual en el dominio del arte: con 2B parametros y licencia Apache 2.0, es viable desplegarlo en entornos de investigacion o demos interactivas donde no se requiere un modelo generalista.
- Generacion de prompts para sintesis de imagen: la linea de prompt de la fila puede reutilizarse como entrada para modelos de generacion, manteniendo coherencia con la descripcion original.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion ("the reads") que compara Lucia 2B full fine-tune con el adaptador LoRA de la misma receta y con Lucia v1 (9B), sobre 60 imagenes y 40 especificaciones no vistas, y sobre 500 imagenes de la National Gallery of Art y 200 de AIC, NGA, Cleveland y el Met. Sin embargo, en la informacion proporcionada la tabla aparece truncada y no se incluyen los valores numericos de las metricas. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.213.241.664 parametros, en bfloat16 el peso ronda los 4,4 GB; a esa cifra hay que sumar el encoder visual, el procesador y la cache de activaciones, por lo que se recomienda al menos 8-10 GB de VRAM para inferencia comoda.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 o cualquier GPU con 10 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 10-12 GB o mas (por ejemplo RTX 3080 12 GB, RTX 4070 Ti, RTX 4090).
- Opciones de despliegue: transformers 5 con AutoModelForMultimodalLM y AutoProcessor (metodo documentado por el autor); el adaptador LoRA requiere ademas peft 0.18 o superior. No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucia 2B (este modelo) | 2,21 B | no disponible | Cadena de pensamiento visual estructurada sobre arte | Apache 2.0 | Hugging Face |
| Lucia 2B LoRA (AbstractPhil/qwen3.5-2b-think-symbolic-image) | 2,21 B (base + adaptador) | no disponible | Misma receta, adaptador ligero | Apache 2.0 | Hugging Face |
| Lucia v1 9B (familia Lucia) | no disponible | no disponible | Misma receta, mayor tamano | no disponible | Referenciado en la model card |
| Qwen/Qwen3.5-2B (base) | 2 B aprox. | no disponible | Modelo multimodal generalista | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento numericos para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado para producir un formato concreto de fila de pensamiento visual; fuera de esa tarea su comportamiento generalista no esta garantizado.
- Solo ingles: la model card declara unicamente el idioma en, por lo que la calidad en castellano u otros idiomas no esta soportada.
- Riesgo de alucinacion en las respuestas marcadas como [record]: el modelo puede afirmar como hecho de la imagen algo que no lo es; la propia estructura [record]/[chain]/[unknown] ayuda a detectarlo, pero no lo elimina.
- Dependencia del formato: el autor advierte que debe ejecutarse con thinking off, decodificacion greedy y sin system prompt, ya que un turno de sistema no visto en entrenamiento provoca sobreescritura. Esto limita la integracion en pipelines que requieran prompts de sistema.
- Requiere transformers 5 (y peft 0.18 o superior para el adaptador), lo que puede suponer incompatibilidades con entornos mas antiguos.
- No se documentan sesgos especificos, pero al entrenarse sobre imagenes de arte y museo (NGA, AIC, Cleveland, Met) puede heredar sesgos de ese corpus en cuanto a genero, origen cultural o tipo de obra representada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el comportamiento en produccion antes de desplegarlo.
- Sin datos publicos de benchmarks numericos en la informacion disponible, la evaluacion de calidad debe hacerse por cuenta propia con el parser y el scorer del repositorio qwen-symbolic-thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image-full
- Adaptador LoRA de la misma receta: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de leyendas: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/qwen-symbolic-thinking-image-training
- Repositorio con parser, scorer y trainer: https://github.com/AbstractEyes/qwen-symbolic-thinking

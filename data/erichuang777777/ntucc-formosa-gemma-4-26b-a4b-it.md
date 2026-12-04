# Erichuang777777/ntucc-Formosa-Gemma-4-26B-A4B-IT

## Resumen

ntucc-Formosa-Gemma-4-26B-A4B-IT es un ajuste fino (finetune) del modelo multimodal google/gemma-4-26B-A4B-it, publicado por el usuario Erichuang777777 en Hugging Face. El nombre sugiere un vinculo con la NTUCC (National Taiwan University Computer Center, o una institucion homonima) y con Formosa, termino historico asociado a Taiwan, lo que apunta a un ajuste orientado a contenido o idioma de esa region. Se distribuye bajo licencia Apache 2.0 y con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto.

El modelo hereda la arquitectura del Gemma 4 26B A4B de Google: un transformer de tipo mezcla de expertos (MoE) con aproximadamente 25.800 millones de parametros totales segun los pesos en safetensors y, por la nomenclatura A4B, del orden de 4.000 millones de parametros activos por token. El repositorio ocupa 51,6 GB, coherente con pesos en precision bf16/fp16. Al ser un finetune del modelo instruct de Google, conserva sus capacidades conversacionales y multimodales, aunque la model card publica no detalla el dataset de ajuste ni los hiperparametros empleados.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo derivado de una familia reciente (Gemma 4) con acceso restringido (gated), cero descargas y cero likes en el momento de la consulta, y sin documentacion tecnica publicada. Resulta util como ejemplo de finetune comunitario multimodal, pero su evaluacion rigurosa queda bloqueada por la ausencia de benchmarks, de descripcion del dataset y de idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.933.872 (25,8 B) |
| Parametros activos | Del orden de 4 B segun la nomenclatura A4B del modelo base; no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors, admite conversion a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Modalidad | Image-text-to-text (multimodal entrada imagen + texto) |
| Acceso | Restringido (gated) en Hugging Face |
| Tamano del repositorio | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo es un finetune del Gemma 4 26B A4B instruct de Google. La arquitectura es un transformer con capas de mezcla de expertos: 25,8 mil millones de parametros totales y una activacion dispersa de aproximadamente 4 mil millones por token (de ahi "A4B"). Esta configuracion busca un equilibrio entre capacidad de un modelo de ~26 B y coste de inferencia de un modelo de ~4 B activos. El modelo base es multimodal, con un codificador visual que permite procesar imagenes junto con texto.

No se dispone de informacion sobre el proceso de ajuste: no se indica el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF, DPO o SFT supervisado, ni si se congelaron capas del codificador visual. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias del modelo base. La model card publica no incluye hiperparametros, semillas ni curvas de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct de Gemma 4.
- Procesamiento conjunto de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas de OCR o comprension de documentos, sujeto a las capacidades reales del modelo base.
- Razonamiento y respuesta a instrucciones en formato chat.
- Capacidades multilingues: no declaradas en la model card; dependen del modelo base.
- Tool calling y function calling: no documentado en la model card de este finetune; probablemente heredado del modelo base, pero sin confirmacion.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento explicito (etiquetas think): no documentado en esta ficha.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo acepta imagen y texto, por lo que puede usarse para construir demos de preguntas y respuestas sobre capturas, diagramas o fotografias, aprovechando la base Gemma 4.
- Investigacion sobre finetunes comunitarios: util como caso de estudio de como un usuario ajusta un modelo MoE multimodal de ~26 B y lo publica con licencia Apache 2.0.
- Experimentos academicos en la NTUCC o entornos vinculados a Formosa: el nombre sugiere un uso orientado a contenido en chino tradicional o contextos taiwaneses, aunque no hay confirmacion en la model card.
- Evaluacion comparativa de finetunes frente al modelo base: permite medir cuanto se desvia un ajuste comunitario del Gemma 4 original en tareas de vision-lenguaje.
- Generacion de descripciones de imagenes en pipelines internos: con cuantizacion adecuada puede integrarse en flujos de etiquetado o accesibilidad, siempre que se validen sus salidas.
- Base para nuevos ajustes: al estar en safetensors y con licencia Apache 2.0, sirve como punto de partida para finetunes adicionales con LoRA o QLoRA en entornos con GPUs de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 60-80 GB o mas segun contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: del orden de 26-30 GB, viable en una A100 40 GB o en dos RTX 4090.
- VRAM estimada en cuantizacion de 4 bits: del orden de 14-18 GB, potencialmente ejecutable en una RTX 4090 (24 GB) o RTX 3090, con perdida de calidad no evaluada.
- GPUs recomendadas: A100 80 GB o H100 80 GB para precision completa; A100 40 GB o dos RTX 4090 para 8 bits; RTX 4090/3090 para 4 bits.
- Despliegue: transformers (libreria declarada), con soporte esperado para vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF, aunque no esta verificado para este finetune concreto.
- Latencia y throughput: no disponibles; al ser MoE con ~4 B activos, el throughput deberia ser superior al de un denso de 26 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| ntucc-Formosa-Gemma-4-26B-A4B-IT | 25,8 B totales / ~4 B activos | No disponible | Imagen + texto | Apache 2.0 | Gated |
| google/gemma-4-26B-A4B-it (base) | 25,8 B totales / ~4 B activos | No disponible | Imagen + texto | Gemma (terminos propios) | Gated |
| Modelos MoE multimodales de ~25-30 B de otras familias | Variable | Variable | Variable | Variable | Variable |

No se dispone de datos de rendimiento comparado para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay dataset, hiperparametros, idiomas ni benchmarks publicados, lo que impide evaluar su calidad frente al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; sin evaluacion especifica para este finetune.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no puede descartarse la introduccion de sesgos nuevos respecto al modelo base.
- Idiomas no declarados: no hay garantia de soporte de castellano ni de otros idiomas mas alla de lo que ofrezca el modelo base.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion a su uso en produccion.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- Licencia Apache 2.0 declarada por el autor, pero conviene verificar que los terminos del modelo base de Google lo permitan para el uso previsto.
- Contexto no documentado: no puede planificarse su uso en tareas de contexto largo sin verificacion empirica.
- Fecha de creacion futura respecto a la mayoria de referencias disponibles, lo que sugiere que puede tratarse de un artefacto reciente o de metadata no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/Erichuang777777/ntucc-Formosa-Gemma-4-26B-A4B-IT
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it

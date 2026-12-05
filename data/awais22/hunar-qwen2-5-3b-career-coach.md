# awais22/hunar-qwen2.5-3b-career-coach

## Resumen

Hunar Qwen2.5-3B Career Coach es un adaptador LoRA (PEFT) publicado por el usuario awais22 sobre el modelo base unsloth/Qwen2.5-3B-Instruct-bnb-4bit. Se trata de un ajuste fino supervisado (SFT) orientado, segun el nombre del repositorio, a tareas de orientacion profesional y coaching de carrera. El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5 y sus 3.085.938.688 parametros, aunque el adaptador en si solo contiene los pesos diferenciales de la capa LoRA.

El interes practico de esta ficha es limitado: la model card es una plantilla sin rellenar (todos los campos aparecen como "More Information Needed"), no se declaran idiomas, licencia ni datos de entrenamiento, y el repositorio no registra descargas ni interacciones. El valor tecnico reside en que demuestra el flujo habitual de especializacion de un modelo pequeno mediante Unsloth y TRL, con pesos publicados en safetensors y GGUF.

Para un desarrollador que evalue opciones, este modelo debe considerarse un experimento de ajuste fino, no un producto listo para produccion. Cualquier uso serio requeriria validar el comportamiento del adaptador, revisar la licencia del modelo base (Qwen2.5) y asumir que no existen garantias documentadas por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3.085.938.688 (modelo base subyacente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, dato del modelo base, no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible en la model card; el repositorio incluye artefactos GGUF y el base se entreno a partir de una variante bnb-4bit |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Qwen2.5, multilingue, no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros aproximadamente. El adaptador se entreno con la libreria PEFT 0.22.0 y, segun las etiquetas del repositorio, con Unsloth y TRL mediante SFT (supervised fine-tuning). El modelo base utilizado es la variante cuantizada a 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit), lo que sugiere un entrenamiento con QLoRA sobre GPU de consumo.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, hiperparametros, regimen de precision ni si se aplico RLHF o DPO. La model card no documenta ninguna innovacion tecnica adicional. El unico dato verificable de infraestructura es la version de PEFT empleada.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-3B-Instruct.
- Orientacion profesional y coaching de carrera, segun la denominacion del repositorio; no hay evaluacion que lo confirme.
- Razonamiento basico y respuesta a instrucciones propias de un modelo Instruct de 3B.
- Soporte de tool calling y function calling: no documentado para este adaptador; el modelo base Qwen2.5-Instruct lo soporta, pero no se ha verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes de orientacion profesional: el adaptador puede emplearse para generar respuestas conversacionales sobre busqueda de empleo, entrevistas o desarrollo de carrera, siempre que se valide su calidad con un conjunto de prueba propio.
- Experimentacion academica con QLoRA: sirve como ejemplo reproducible de especializacion de un modelo de 3B con Unsloth y TRL sobre una GPU de consumo.
- Base para un segundo ajuste fino: al ser un adaptador PEFT, puede combinarse o continuar entrenandose con datos propios del dominio de recursos humanos.
- Despliegue ligero en local: los artefactos GGUF permiten ejecutar el modelo con llama.cpp u Ollama en equipos sin GPU dedicada, util para demos internas.
- Generacion de borradores de contenido formativo: descripciones de puestos, guiones de entrevistas simuladas o planes de aprendizaje, con revision humana obligatoria.
- Chatbot de acompanamiento en portales de empleo: integrable mediante la API de transformers con el adaptador cargado sobre el base, para conversaciones multi-turno de baja criticidad.
- Evaluacion comparativa de tecnicas de ajuste: util como punto de referencia frente a otros adaptadores del mismo modelo base en tareas de dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 6-7 GB para los 3.085 millones de parametros del modelo base, mas el overhead del adaptador (minimo).
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 2-3 GB, adecuado para GPUs de consumo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para fp16; cualquier GPU con 4 GB o mas para GGUF cuantizado.
- Cabe en GPU de consumo: si, tanto en fp16 en tarjetas de 8 GB o mas como en cuantizacion 4 bits en tarjetas de 4 GB.
- Opciones de despliegue: transformers con PEFT, llama.cpp y Ollama para los GGUF, vLLM y TGI para el modelo base con el adaptador si se fusionan los pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hunar Qwen2.5-3B Career Coach | 3,09 B (base) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct (base) | 3,09 B | 32.768 tokens | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | MIT | Hugging Face, ampliamente usado |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento de este adaptador que permitan contrastarlo con las alternativas. El modelo base Qwen2.5-3B-Instruct es la referencia natural, ya que el adaptador solo anade un ajuste de dominio no documentado.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Riesgo alto de alucinacion en recomendaciones profesionales, ya que no se ha validado el ajuste con datos de evaluacion.
- Licencia no declarada: no se puede confirmar el uso comercial; ademas, el modelo base Qwen2.5 tiene su propia licencia que debe respetarse.
- Idiomas no declarados: el comportamiento en castellano no esta verificado.
- Longitud de contexto no confirmada para este adaptador.
- El repositorio no registra descargas ni likes, lo que indica ausencia de validacion por parte de la comunidad.
- Al ser un adaptador LoRA, requiere cargar el modelo base; el uso de la variante bnb-4bit limita la precision numerica.
- No apto para produccion sin una evaluacion propia exhaustiva y sin claridad sobre la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awais22/hunar-qwen2.5-3b-career-coach
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Referencia citada en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact#compute

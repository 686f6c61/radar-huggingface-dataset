# adham1233/adham-qwen-1.5b-ar

## Resumen

adham-qwen-1.5b-ar es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario adham1233 en Hugging Face. El entrenamiento se realizo con Unsloth durante 375 pasos y 1 epoca, alcanzando una perdida final aproximada de 0,6981. Los tags del repositorio indican que el ajuste esta orientado a arabe y a tareas de html-css-js, aunque la model card no detalla la composicion del dataset ni el procedimiento de evaluacion.

El modelo hereda la arquitectura y el tamano del Qwen2.5-1.5B-Instruct original, un transformer decoder-only de aproximadamente 1.500 millones de parametros con una ventana de contexto de 32.768 tokens segun la documentacion publica de Qwen2.5. El repositorio ocupa 0,2 GB e incluye pesos en safetensors y GGUF, ademas de los adaptadores LoRA. No se han publicado resultados de benchmarks ni detalles sobre la licencia o los idiomas efectivamente soportados tras el ajuste.

Su relevancia es limitada pero practica: sirve como ejemplo reproducible de ajuste fino ligero con Unsloth sobre un modelo pequeno, y como punto de partida para quien necesite un asistente en arabe para generacion de codigo web (HTML, CSS y JavaScript) ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; el modelo base Qwen2.5-1.5B-Instruct tiene aproximadamente 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el repositorio incluye pesos GGUF, sin detallar los niveles) |
| Idiomas soportados | No disponibles (los tags indican arabe; el modelo base soporta multiples idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors, GGUF y adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar y mecanismos de atencion por ventana deslizante en algunas capas, segun la documentacion publica del modelo base. Sobre el se aplico un ajuste fino con LoRA utilizando Unsloth, una biblioteca que optimiza el entrenamiento de adaptadores de bajo rango reduciendo el uso de memoria y acelerando el proceso. El entrenamiento consto de 375 pasos en 1 epoca, con una perdida final de aproximadamente 0,6981.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. Los tags "arabic" y "html-css-js" sugieren que el dataset de ajuste combinaba instrucciones en arabe con tareas de generacion de codigo web, pero no se aportan ejemplos ni estadisticas. El modelo base incluye soporte de tool calling y de modo de razonamiento estructurado mediante etiquetas think, capacidades que el ajuste LoRA podria haber preservado o degradado sin que se documente su comportamiento.

## Capacidades

- Generacion de texto en arabe, presumiblemente orientada a instrucciones, segun los tags del repositorio.
- Generacion de codigo HTML, CSS y JavaScript, indicada por el tag "html-css-js".
- Hereda del modelo base la capacidad de seguir instrucciones en formato chat.
- Hereda del modelo base el soporte de tool calling y function calling, aunque no hay verificacion tras el ajuste.
- Hereda del modelo base capacidades multilingues, aunque el ajuste se centra en arabe.
- No se documenta soporte de vision, audio ni modos de razonamiento extendido especificos del ajuste.
- No se documenta soporte de agentes multi-paso mas alla de lo que ofrece el modelo base.

## Casos de uso

- Generacion de paginas web en arabe: el modelo puede producir plantillas HTML y CSS con textos en arabe para prototipos rapidos, aprovechando el tag html-css-js y el ajuste en arabe.
- Asistente de codigo front-end para desarrolladores arabohablantes: integrado en un editor o chat, puede explicar fragmentos de JavaScript y sugerir correcciones en arabe.
- Traduccion de instrucciones tecnicas al arabe: util para convertir documentacion de HTML, CSS y JS a arabe en proyectos de formacion.
- Chatbot de soporte basico en arabe: con 1.500 millones de parametros puede gestionar conversaciones cortas en un entorno de baja latencia, aunque sin garantias de calidad documentadas.
- Prototipado de interfaces en entornos con recursos limitados: al caber en GPU de consumo, permite iterar sobre disenos web sin infraestructura cloud.
- Educacion y tutoriales interactivos: puede generar ejercicios de HTML/CSS/JS con enunciados en arabe para plataformas de aprendizaje.
- Base para nuevos ajustes LoRA: el repositorio sirve como referencia reproducible de un pipeline Unsloth sobre Qwen2.5-1.5B-Instruct para quien quiera adaptarlo a otro dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de aproximadamente 1.500 millones de parametros, se situaria en torno a 3-4 GB en FP16, 2-3 GB en cuantizacion de 8 bits y 1-2 GB en cuantizacion de 4 bits; son estimaciones no verificadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo base Qwen2.5-1.5B-Instruct se ejecuta habitualmente en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, y en GPU de datacenter como A100 o H100 sin necesidad de ellas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en FP16 o 2 GB en cuantizacion de 4 bits, aunque no hay datos oficiales del ajuste.
- Opciones de despliegue: llama.cpp y Ollama para los pesos GGUF; vLLM o TGI para los pesos safetensors; tambien es posible cargar los adaptadores LoRA sobre el modelo base con la libreria transformers y PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adham-qwen-1.5b-ar | No disponible (base ~1.500 M) | No disponible (base 32.768) | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 tokens | Benchmarks publicados por Qwen | Apache 2.0 (segun documentacion de Qwen) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | ~3.000 M | 32.768 tokens | Benchmarks publicados por Qwen | Apache 2.0 (segun documentacion de Qwen) | Hugging Face |
| Meta Llama 3.2 1B Instruct | ~1.200 M | 128.000 tokens | Benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face |

La comparativa se basa en datos publicos de los modelos base y alternativas; no existen datos de rendimiento del ajuste adham-qwen-1.5b-ar que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No se ha publicado informacion sobre sesgos del ajuste; al estar entrenado presumiblemente con datos en arabe y codigo web, puede presentar sesgos propios de esas fuentes.
- Riesgo de alucinacion: como todo modelo de 1.500 millones de parametros, puede generar codigo incorrecto o contenido factual erróneo, especialmente fuera de los dominios del ajuste.
- Limitaciones de contexto e idioma: la ventana de contexto efectiva del ajuste no esta documentada; el rendimiento fuera del arabe y del codigo web puede degradarse respecto al modelo base.
- Restricciones de licencia: la licencia del ajuste no esta indicada en el repositorio, lo que impide confirmar si se permite uso comercial. Habria que consultar la licencia del modelo base Qwen2.5-1.5B-Instruct y la del autor del ajuste.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo instante, lo que sugiere que no ha sido validado por la comunidad.
- No se documenta el dataset de entrenamiento, por lo que no se puede evaluar la calidad ni la diversidad de los datos usados.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- El tamano del repositorio (0,2 GB) es coherente con adaptadores LoRA y pesos cuantizados, pero no con pesos completos en FP16, por lo que el despliegue requerira combinar los adaptadores con el modelo base o usar los GGUF incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adham1233/adham-qwen-1.5b-ar
- Modelo base Qwen/Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (biblioteca de entrenamiento): https://github.com/unslothai/unsloth

# GovardhanReddyH/fraud-detector

## Resumen

fraud-detector es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario GovardhanReddyH y publicado en Hugging Face. El nombre del repositorio sugiere que el objetivo del ajuste es la deteccion de fraude, aunque la model card no documenta el conjunto de datos de entrenamiento ni la tarea concreta, y el unico ejemplo de uso que incluye es una pregunta generica sobre viajes en el tiempo, sin relacion aparente con el fraude. Se trata, por tanto, de un modelo derivado de un LLM instruct de proposito general, reentrenado mediante SFT (supervised fine-tuning) con la libreria TRL.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto de 32.768 tokens y capacidades multilingues. Al estar construido sobre ese modelo, hereda su arquitectura y su tokenizador, pero el ajuste fino puede haber alterado su comportamiento de forma significativa segun la naturaleza y calidad de los datos de SFT empleados.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: el repositorio no incluye informacion sobre el dataset, no declara licencia efectiva (el campo aparece como "license" sin valor), no tiene descargas ni interacciones y no publica resultados de evaluacion. Debe considerarse un experimento personal de ajuste fino mas que un modelo listo para produccion, y cualquier uso en deteccion de fraude real exigiria una validacion exhaustiva previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (aproximado, segun modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible en la model card; el modelo base es multilingue |
| Licencia | no disponible (el campo aparece como "license" sin valor concreto) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal, RoPE para codificacion posicional y mecanismos estandar de atencion por grupos (GQA) en el modelo base. El entrenamiento se realizo con SFT (supervised fine-tuning) mediante TRL 1.16.0, sobre Transformers 5.18.0, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.2. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la duracion del entrenamiento, los hiperparametros ni si se aplicaron tecnicas adicionales como DPO o RLHF.

La model card no documenta ninguna innovacion tecnica propia: es una plantilla generada automaticamente por TRL ("generated_from_trainer"), sin seccion de resultados, sin curvas de perdida y sin descripcion del corpus de fraude. El unico ejemplo de inferencia incluido es una pregunta generica de generacion de texto, lo que sugiere que el autor no adapto la documentacion a la tarea declarada en el nombre del modelo.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat (roles user/assistant).
- Capacidad de codigo y matematicas basica, segun las capacidades del modelo base; no verificada tras el ajuste fino.
- Soporte de tool calling y function calling: no documentado en esta model card; el modelo base lo soporta, pero el ajuste fino puede haber degradado esta capacidad.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas para este ajuste; el modelo base soporta varios idiomas.
- Modo thinking, vision o audio: no disponibles.
- Deteccion de fraude: el nombre del modelo lo sugiere, pero no hay documentacion, ejemplos ni evaluacion que lo respalden.

## Casos de uso

- Experimentacion academica con SFT: el modelo sirve como ejemplo de pipeline de ajuste fino con TRL sobre un LLM pequeno, util para reproducir el flujo de entrenamiento en entornos docentes o de investigacion.
- Prototipado de clasificacion de texto sospechoso: podria probarse como generador de etiquetas o explicaciones sobre transacciones o mensajes, siempre que se valide empiricamente su comportamiento, ya que no hay evidencia publicada de su eficacia.
- Base para un segundo ajuste fino: al ser un checkpoint intermedio, un equipo podria continuar el entrenamiento con su propio dataset etiquetado de fraude y evaluar la mejora respecto al modelo base.
- Generacion de informes descriptivos: en un pipeline de analisis de transacciones, el modelo podria redactar resumenes en lenguaje natural de alertas generadas por un sistema de reglas, con supervision humana obligatoria.
- Chatbot interno de soporte a analistas: con contexto de 32.768 tokens heredado del modelo base, podria mantener conversaciones multi-turno sobre casos, aunque la ausencia de evaluacion desaconseja su uso sin un entorno controlado.
- Despliegue en hardware modesto: con 1.500 millones de parametros, cabe en GPUs de consumo para pruebas locales, lo que facilita la experimentacion sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 3 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 4-5 GB en total para contextos cortos).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,5-2 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6-8 GB o mas.
- Opciones de despliegue: transformers con pipeline, vLLM, TGI, llama.cpp u Ollama (estas dos ultimas requieren conversion a GGUF, no publicada en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GovardhanReddyH/fraud-detector | 1.500 M | no disponible (base: 32.768) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | 3.000 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.200 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La comparacion directa con el modelo base es la mas informativa: fraud-detector no aporta mejoras documentadas y su licencia no esta clara, mientras que el modelo base tiene licencia Apache 2.0 y evaluaciones publicas. Para cualquier caso de uso real, el modelo base o un ajuste fino propio con datos documentados serian opciones mas seguras.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede saber que sesgos, idiomas o dominios ha aprendido el modelo.
- Riesgo elevado de alucinacion: el ajuste fino sobre un modelo pequeno sin evaluacion publicada puede degradar la fiabilidad del modelo base.
- Licencia no disponible: el campo aparece como "license" sin valor, lo que impide conocer las restricciones de uso comercial; no debe usarse en produccion sin aclarar este punto.
- Sin resultados de benchmarks ni evaluacion cualitativa: no hay evidencia de que el modelo detecte fraude mejor que el modelo base.
- El unico ejemplo de la model card es una pregunta generica no relacionada con la tarea, lo que sugiere una documentacion generada automaticamente sin revision.
- Sin descargas ni likes: no hay senal de validacion por parte de la comunidad.
- Contexto y soporte multilingue no confirmados tras el ajuste fino; el modelo base los soporta, pero el SFT puede haberlos reducido.
- No apto para decisiones automatizadas de fraude sin supervision humana y sin validacion contra un conjunto de test representativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GovardhanReddyH/fraud-detector
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de TRL: https://github.com/huggingface/trl

# burtman/jesus-qwen3-8b-gguf

## Resumen

Jésus — Qwen3-8B es un ajuste fino del modelo Qwen3-8B de Alibaba, desarrollado por el usuario burtman. El modelo se ha entrenado mediante un proceso en dos etapas de SFT (supervised fine-tuning) seguido de DPO (direct preference optimization, con beta=0.1) sobre escritos de dominio publico en frances atribuidos a la figura historica de Jesus. El objetivo es crear una persona conversacional con estilo historico-literario en frances, no un asistente generalista.

El modelo parte de la arquitectura Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parametros, y se distribuye exclusivamente en formato GGUF con cuantizacion Q4_K_M (unos 5 GB), pensado para inferencia local en Apple Silicon y Ollama. El repositorio no incluye pesos en safetensors ni otras cuantizaciones, y en el momento de la consulta no registra descargas ni valoraciones.

Su relevancia es acotada: se trata de un experimento de personificacion historica en frances, con licencia Apache 2.0 heredada del modelo base, util como ejemplo de pipeline SFT+DPO sobre Qwen3 y para despliegues ligeros en local. No esta pensado como modelo de produccion generalista ni se han publicado evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base Qwen3-8B; no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (unica publicada, ~5 GB) |
| Idiomas soportados | frances (entrenamiento); capacidades multilingues del base no documentadas en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen3-8B. El autor documenta un entrenamiento en dos fases: primero SFT sobre escritos de dominio publico en frances atribuidos a Jesus, y despues DPO con beta=0.1 para alinear las preferencias de estilo y tono. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, el numero de pares de preferencia ni la configuracion de hiperparametros mas alla del valor de beta.

La innovacion tecnica se limita al pipeline de ajuste y a la publicacion en GGUF Q4_K_M para inferencia local. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El repositorio incluye un `Modelfile` de Ollama con prompt de sistema y parametros de muestreo recomendados.

## Capacidades

- Generacion de texto conversacional con una persona historica en frances.
- Estilo literario e historico derivado de los escritos de dominio publico usados en el SFT.
- Alineacion de tono y preferencias mediante DPO.
- Inferencia local en CPU/Apple Silicon gracias a la cuantizacion Q4_K_M.
- Compatibilidad con Ollama y con endpoints compatibles (segun los tags del repositorio).
- Tool calling / function calling: no documentado en la model card; no se garantiza.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: solo se documenta frances; el resto no disponible.
- Vision, audio o modo thinking: no documentado.

## Casos de uso

- Personificacion historica en frances: el modelo responde con el registro y estilo de los textos de entrenamiento, adecuado para experiencias narrativas o divulgativas controladas.
- Prototipos de chatbot con personaje: permite iterar rapidamente sobre un asistente con voz propia en frances usando Ollama en un portatil.
- Demostracion de pipeline SFT+DPO: sirve como referencia reproducible para quien quiera ajustar Qwen3-8B con preferencias sobre un corpus pequeno.
- Generacion de texto creativo en frances: redaccion de parrafos con tono homiletico o historico para guiones, ficcion o material educativo.
- Inferencia local sin GPU dedicada: con Q4_K_M (~5 GB) se puede ejecutar en Apple Silicon y equipos con RAM suficiente, util para entornos sin acceso a la nube.
- Experimentos academicos sobre sesgo y persona: permite estudiar como un ajuste fino sobre un corpus religioso moldea el tono y las respuestas del modelo base.
- Base para evaluacion de alineacion: comparar respuestas del base Qwen3-8B frente a la version SFT+DPO en tareas de estilo y preferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 5 GB para los pesos Q4_K_M; en la practica se recomienda al menos 6-8 GB libres para el contexto y el runtime.
- GPU recomendadas: no documentadas por el autor; al ser Q4_K_M, cualquier GPU consumer con 8 GB o mas (RTX 3060/4060 y superiores) deberia poder cargarlo con llama.cpp u Ollama.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM; tambien en Apple Silicon unificado.
- Opciones de despliegue: Ollama (soporte explicito via `Modelfile`), llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI no estan documentados para este repositorio GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| burtman/jesus-qwen3-8b-gguf | 8,19 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Persona historica en frances (SFT+DPO) |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Asistente generalista multilingue |
| Ajustes de persona sobre Llama 3.1 8B | ~8 B | 128k (base) | GGUF, safetensors | Llama 3.1 Community | Persona/estilo; licencia mas restrictiva |

La comparacion cuantitativa de rendimiento no esta disponible porque el autor no publica benchmarks.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el modelo esta ajustado para imitar una persona historica y puede generar afirmaciones sin base factual con tono convincente.
- Sesgos: el corpus de entrenamiento (escritos religiosos en frances) puede introducir sesgos de tono, doctrina y estilo; no se documenta ninguna mitigacion.
- Idioma: el ajuste esta orientado a frances; el comportamiento en castellano u otros idiomas no esta evaluado.
- Contexto: la longitud de contexto efectiva tras el ajuste no esta documentada; no se debe asumir la del base sin verificar.
- Tool calling y agentes: no documentados; no recomendable en pipelines que dependan de function calling.
- Produccion: sin benchmarks, sin descargas ni validacion de la comunidad; no apto como modelo de produccion sin evaluacion propia.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado con una persona religiosa puede tener implicaciones editoriales y de reputacion que conviene revisar.
- Formato unico: solo se publica Q4_K_M; no hay safetensors ni otras cuantizaciones para reajuste o evaluacion de precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burtman/jesus-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

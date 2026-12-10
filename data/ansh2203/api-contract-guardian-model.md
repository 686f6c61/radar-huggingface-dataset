# Ansh2203/api-contract-guardian-model

## Resumen

api-contract-guardian-model es un ajuste fino (finetune) del modelo Llama-3.2-3B-Instruct, desarrollado por el usuario Ansh2203 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 3.212.749.824 parametros (aproximadamente 3,2 mil millones) derivado de la version cuantizada en 4 bits de Unsloth del Llama-3.2-3B-Instruct de Meta. El nombre sugiere una especializacion en tareas de validacion o vigilancia de contratos de API, aunque la model card no documenta explicitamente el dataset de entrenamiento ni la tarea concreta.

El modelo se entrenó utilizando Unsloth y la libreria TRL de Hugging Face, lo que permitio, segun el autor, un entrenamiento dos veces mas rapido que con el flujo estandar. Al estar basado en Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de Meta, su ventana de contexto de 128.000 tokens y su capacidad de seguir instrucciones y mantener conversaciones multi-turno.

Su relevancia practica es limitada por el momento: cuenta con cero descargas y cero likes, la model card es minima (no incluye detalles de dataset, hiperparametros ni evaluacion) y el modelo solo declara soporte para ingles. Resulta util como ejemplo de finetune ligero con Unsloth sobre una base pequena, pero no debe considerarse un modelo validado para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba en 4 bits; los pesos publicados son safetensors) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion causal, correspondiente a la familia Llama 3.2 de Meta en su variante de 3B parametros. Parte de la version Llama-3.2-3B-Instruct, que incorpora atencion con RoPE, normalizacion RMSNorm y activacion SwiGLU, y que en su version original soporta contextos de hasta 128.000 tokens. El punto de partida concreto fue la variante de Unsloth cuantizada en 4 bits (unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit), pensada para reducir requisitos de memoria durante el ajuste fino.

El entrenamiento se realizo con Unsloth y la libreria TRL, segun indica el autor, logrando un entrenamiento dos veces mas rapido. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni los hiperparametros utilizados. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del uso de Unsloth para el ajuste eficiente. El nombre del modelo sugiere un entrenamiento orientado a tareas de validacion de contratos de API, pero esta hipotesis no esta confirmada por la documentacion disponible.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas de Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a preguntas en ingles.
- Generacion de codigo y posible asistencia en tareas relacionadas con APIs (inferido del nombre, no documentado).
- Soporte de conversaciones multi-turno gracias al formato instruct de la base.
- Capacidad de tool calling y function calling: no documentada en la model card; probablemente presente por herencia de Llama 3.2 Instruct, pero sin garantia.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque la base Llama 3.2 soporta oficialmente varios idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Validacion de contratos de API en pipelines de CI/CD: el modelo podria revisar especificaciones OpenAPI o esquemas JSON y senalar incoherencias, aprovechando su nombre y su base instruct; requiere validacion propia antes de usarlo en produccion.
- Asistente de revision de pull requests: dado su tamano reducido, puede desplegarse en infraestructura modesta para comentar cambios en definiciones de endpoints y detectar rupturas de compatibilidad.
- Generacion de documentacion tecnica de APIs: puede redactar descripciones de endpoints y ejemplos de peticiones a partir de esquemas, en ingles.
- Chatbot de soporte para desarrolladores: con 128.000 tokens de contexto (heredados), puede mantener conversaciones largas sobre una base de codigo o documentacion.
- Prototipado rapido de agentes: su bajo coste de inferencia permite experimentar con flujos multi-paso y tool calling en entornos de desarrollo.
- Educacion y demos: util como ejemplo de finetune ligero con Unsloth para quienes quieran replicar el flujo de entrenamiento en una GPU de consumo.
- Clasificacion y extraccion de informacion en textos tecnicos en ingles: por ejemplo, identificar campos obligatorios o tipos de datos en especificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5 a 4 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): alrededor de 2 a 2,5 GB, con margen para contexto.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4 o superiores para FP16; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 8 GB o mas en cuantizacion, y en 4-6 GB con GGUF Q4.
- Opciones de despliegue: transformers, vLLM, TGI (etiqueta text-generation-inference presente), llama.cpp y Ollama mediante conversion a GGUF, y Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3B, se espera una latencia baja en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| api-contract-guardian-model | 3,2B | 128.000 (heredado) | Apache 2.0 | Hugging Face, 0 descargas | Finetune no evaluado, solo ingles |
| Llama-3.2-3B-Instruct (Meta) | 3,2B | 128.000 | Llama 3.2 Community License | Amplia, muy usado | Base oficial, multilingue, con evaluacion publica |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 (ampliable) | Apache 2.0 | Hugging Face, amplia adopcion | Multilingue, buenos resultados en codigo |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Hugging Face, amplia adopcion | Buen rendimiento en razonamiento y codigo |

## Limitaciones y advertencias

- La model card es minima: no documenta dataset, hiperparametros, evaluacion ni tarea objetivo, lo que impide conocer su calidad real.
- Riesgo alto de alucinacion y de comportamiento impredecible al no haberse publicado evaluaciones.
- Solo declara soporte para ingles; el rendimiento en castellano no esta garantizado.
- El modelo base era una version cuantizada en 4 bits; los pesos publicados en safetensors pueden presentar diferencias de calidad respecto al modelo original de Meta.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el modelo base Llama 3.2 esta sujeto a la Llama 3.2 Community License; conviene revisar la compatibilidad para uso comercial.
- No debe usarse en produccion sin una evaluacion propia en la tarea concreta y sin pruebas de robustez frente a entradas adversarias.
- El nombre sugiere una especializacion en contratos de API, pero no hay evidencia documentada de que el finetune realmente la implemente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ansh2203/api-contract-guardian-model
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo original Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

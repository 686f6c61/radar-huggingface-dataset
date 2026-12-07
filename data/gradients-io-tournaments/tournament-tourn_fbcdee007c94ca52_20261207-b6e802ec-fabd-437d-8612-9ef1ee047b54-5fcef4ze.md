# gradients-io-tournaments/tournament-tourn_fbcdee007c94ca52_20261207-b6e802ec-fabd-437d-8612-9ef1ee047b54-5FCef4ZE

## Resumen

TinyLlama-1.1B-v1.1 es un modelo de lenguaje de tipo transformer decoder-only con 1.100 millones de parametros, desarrollado por el proyecto TinyLlama (repositorio jzhang38/TinyLlama) y publicado bajo licencia Apache 2.0. El checkpoint aqui descrito se distribuye a traves del espacio de torneos de Gradients.io, que replica la model card del modelo original de Hugging Face (TinyLlama/TinyLlama_v1.1). Su proposito es ofrecer capacidades basicas de generacion de texto y razonamiento de sentido comun con un coste computacional y de memoria muy reducido.

La relevancia del modelo radica en su compacidad: con 1,1B de parametros y una arquitectura y tokenizador identicos a Llama 2, puede integrarse sin cambios en proyectos construidos sobre el ecosistema Llama y ejecutarse en hardware de consumo. El entrenamiento se realizo sobre 2 billones (2T) de tokens divididos en tres fases: preentrenamiento basico sobre SlimPajama (1,5T tokens), preentrenamiento continuo con corpus especificos de dominio y una fase de cooldown con ajuste del tamano de batch.

Es un modelo base (no instruido ni alineado con RLHF/DPO), orientado a completar texto en ingles. No debe confundirse con las variantes posteriores de la familia TinyLlama afinadas para chat. Su interes actual es como punto de partida para fine-tuning, experimentacion academica y despliegues con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (misma arquitectura que Llama 2) |
| Parametros totales | 1,1B (aproximadamente 1.100 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (arquitectura Llama 2, contexto nativo de 2048 tokens segun el paper referenciado) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en precision completa; admite cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / PyTorch (repo de 4,4 GB) |

## Arquitectura y entrenamiento

TinyLlama-1.1B-v1.1 emplea exactamente la misma arquitectura y tokenizador que Llama 2, lo que garantiza compatibilidad directa con el ecosistema de herramientas y proyectos construidos sobre Llama. El modelo se entreno en tres etapas: preentrenamiento basico sobre SlimPajama durante 1,5T tokens con un batch de aproximadamente 1,8M tokens (cluster de 4 A100-40G por nodo, sharding de pesos intra-nodo); preentrenamiento continuo con corpus de dominio especifico, donde se incorporaron StarCoder y Proof-Pile para la variante Math&Code y SkyPile para la variante Chinese, con un calentamiento lineal del muestreo durante los primeros 6B tokens de esta fase; y una fase de cooldown en la que se incremento el batch de 1,8M a 7,2M tokens manteniendo el schedule de learning rate coseno original.

El modelo base v1.1 se entreno exclusivamente con SlimPajama (100 % en las tres fases). No se menciona el uso de RLHF, DPO ni SFT en la model card; se trata, por tanto, de un modelo base sin alineacion. La innovacion tecnica destacable es el enfoque de cooldown mediante ajuste del tamano de batch en lugar de modificacion del learning rate, una alternativa practica cuando ya se ha fijado un schedule coseno.

## Capacidades

- Generacion de texto en ingles y completado de secuencias.
- Razonamiento de sentido comun basico, derivado del preentrenamiento sobre SlimPajama.
- Capacidades de matematicas y codigo limitadas en la version estandar (existen variantes especificas Math&Code y Chinese de la familia).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues muy limitadas: solo ingles declarado.
- No incluye modo thinking, vision ni audio.
- No es un modelo instruido: no sigue instrucciones de forma fiable sin fine-tuning adicional.

## Casos de uso

- Fine-tuning para tareas especificas de dominio: al ser un modelo base de 1,1B con licencia Apache 2.0, es adecuado como punto de partida para ajuste supervisado en clasificacion de texto, extraccion de entidades o generacion especializada con presupuestos de GPU reducidos.
- Experimentacion academica y prototipado rapido: permite reproducir pipelines de entrenamiento e inferencia en una sola GPU de consumo, lo que facilita la investigacion sobre tecnicas de preentrenamiento y cooldown sin grandes clusters.
- Generacion de texto en entornos con memoria restringida: su tamano permite desplegarlo en dispositivos edge o contenedores con pocos GB de RAM/VRAM, por ejemplo para completar plantillas o resumir fragmentos cortos en ingles.
- Educacion y divulgacion: sirve para demostrar el funcionamiento interno de un transformer tipo Llama y para comparar estrategias de cuantizacion o decodificacion en cursos y talleres.
- Base para destilacion: puede actuar como modelo profesor o alumno en experimentos de destilacion de conocimiento hacia modelos aun mas pequenos o desde modelos mayores.
- Evaluacion de infraestructura de despliegue: por su bajo coste, es util para validar configuraciones de vLLM, llama.cpp u Ollama antes de escalar a modelos mayores en produccion.
- Generacion aumentada por recuperacion (RAG) en ingles con corpus acotados: combinado con un recuperador externo, puede generar respuestas sobre documentos cortos, aunque su ventana de contexto y su falta de alineacion limitan la calidad frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp16 (1,1B parametros x 2 bytes); en torno a 1,1 GB en cuantizacion de 8 bits y 0,6-0,7 GB en 4 bits, mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o L40S para despliegues de mayor throughput; RTX 3090/4090 sobradas para inferencia individual.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060 en adelante) e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (>=4.31, segun la model card), vLLM, llama.cpp, Ollama y TGI, entre otras, al ser compatible con la arquitectura Llama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyLlama-1.1B-v1.1 | 1,1B | no disponible (Llama 2: 2048) | Apache 2.0 | Hugging Face | Base, solo ingles |
| TinyLlama-1.1B-Chat-v1.0 | 1,1B | no disponible (Llama 2: 2048) | Apache 2.0 | Hugging Face | Variante afinada para chat |
| Llama 2 7B | 7B | 4096 | Llama 2 Community License | Hugging Face (con registro) | Mayor calidad, mayor coste |
| Qwen2.5-1.5B | 1,5B | 32768 | Apache 2.0 | Hugging Face | Multilingue, contexto amplio |

La comparativa se basa en caracteristicas publicas de cada familia; no se dispone de datos de benchmarks del modelo descrito para establecer diferencias de rendimiento cuantitativas.

## Limitaciones y advertencias

- Es un modelo base sin alineacion (sin RLHF/DPO): puede generar contenido sesgado, toxico o incoherente y no sigue instrucciones de forma fiable.
- Riesgo elevado de alucinacion en tareas de conocimiento factual, especialmente por su reducido tamano.
- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas sera deficiente.
- La longitud de contexto no se explicita en la model card; con arquitectura Llama 2 se asume 2048 tokens, insuficiente para documentos largos.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no esta preparado para produccion sin fine-tuning y evaluacion previas.
- El checkpoint distribuido por gradients-io-tournaments replica la model card original; conviene verificar la integridad de los pesos frente al repositorio oficial TinyLlama/TinyLlama_v1.1.
- No dispone de soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para pipelines agenticos.

## Enlaces

- Hugging Face (checkpoint descrito): https://huggingface.co/gradients-io-tournaments/tournament-tourn_fbcdee007c94ca52_20261207-b6e802ec-fabd-437d-8612-9ef1ee047b54-5FCef4ZE
- Hugging Face (modelo original): https://huggingface.co/TinyLlama/TinyLlama_v1.1
- Repositorio de codigo: https://github.com/jzhang38/TinyLlama
- Informe tecnico (arXiv): https://arxiv.org/pdf/2401.02385
- Dataset SlimPajama: https://huggingface.co/datasets/cerebras/SlimPajama-627B
- Nota del equipo sobre la posposicion de checkpoints de 1,5T: https://whimsical-aphid-86d.notion.site/Release-of-TinyLlama-1-5T-Checkpoints-Postponed-01b266998c1c47f78f5ae1520196d194
- Actualizaciones del equipo TinyLlama (2023-12-18): https://whimsical-aphid-86d.notion.site/2023-12-18-Updates-from-TinyLlama-Team-7d30c01fff794da28ccc952f327c8d4f

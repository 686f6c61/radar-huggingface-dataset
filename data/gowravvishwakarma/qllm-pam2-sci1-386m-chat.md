# gowravvishwakarma/qllm-pam2-sci1-386m-chat

## Resumen

qllm-pam2-sci1-386m-chat es un modelo de lenguaje conversacional de 386 millones de parametros desarrollado por el usuario independiente gowravvishwakarma bajo el paraguas del proyecto QLLM. Su particularidad principal es que no se basa en la arquitectura Transformer clasica: emplea Phase-Associative Memory 2 (PAM2), un mecanismo de memoria asociativa con regla delta que sustituye la atencion tradicional por una formulacion libre de atencion (attention-free). El modelo deriva de un checkpoint base (qllm-pam2-sci1-386m) afinado para chat, y esta orientado a generacion de texto en ingles.

El modelo resulta relevante como pieza de investigacion: explora si arquitecturas no-Transformer con memoria asociativa pueden competir en tareas conversacionales a escala pequena, y esta vinculado a un preprint (arXiv:2604.05030) sobre inferencia tipo o1 y mecanismos PAM. Con 386M de parametros y un repositorio de 1,5 GB, esta pensado para experimentacion en hardware modesto, no para produccion a gran escala.

El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es MIT, lo que facilita su reutilizacion, aunque la informacion publica sobre datos de entrenamiento, contexto y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phase-Associative Memory 2 (PAM2), attention-free, no-Transformer, regla delta |
| Parametros totales | 386M (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 1,5 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La arquitectura se basa en Phase-Associative Memory 2 (PAM2), un mecanismo de memoria asociativa que aplica una regla delta para actualizar el estado de memoria. Segun los tags del repositorio, el modelo es explicitamente attention-free y non-transformer, lo que lo situa en la familia de alternativas a la atencion cuadratica (junto a SSM, linear attention y variantes de memoria recurrente). El tag `o1-inference` sugiere que el proyecto explora tecnicas de inferencia con razonamiento extendido, aunque no se detalla como se implementa en este checkpoint concreto.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. El modelo es un fine-tune del checkpoint base qllm-pam2-sci1-386m, presumiblemente ajustado para formato conversacional, pero los detalles del proceso de alineacion no estan documentados en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Orientado a dialogos multi-turno segun su sufijo `-chat`.
- Posible soporte de razonamiento tipo o1 (tag `o1-inference`), sin detalles publicos sobre su implementacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Experimentacion en arquitecturas no-Transformer: util para investigadores que quieran comparar PAM2 frente a Transformers de tamano similar en tareas de lenguaje, con un coste computacional bajo.
- Prototipado de chatbots ligeros en ingles: el modelo puede generar respuestas conversacionales en entornos de prueba donde el hardware sea limitado (386M de parametros).
- Investigacion sobre memoria asociativa: permite estudiar como la regla delta y el mecanismo PAM2 se comportan en tareas de recuperacion de contexto y dialogos.
- Educacion y divulgacion: sirve como ejemplo practico de arquitecturas attention-free para cursos o talleres sobre modelos de lenguaje alternativos.
- Evaluacion de tecnicas de inferencia tipo o1: el tag sugiere que puede usarse para probar estrategias de razonamiento extendido en modelos pequenos.
- Fine-tuning posterior: al tener licencia MIT y un tamano reducido, puede servir como base para ajustes especificos en dominios concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 386M de parametros, en FP16 requeriria aproximadamente 0,8 GB de pesos; en cuantizacion de 8 bits, unos 0,4 GB; en 4 bits, unos 0,2 GB (estimaciones teoricas, no confirmadas para este modelo).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia lenta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: no se especifican; al ser una arquitectura no-Transformer, es probable que requiera el codigo propio del proyecto QLLM y no sea compatible directamente con vLLM, llama.cpp u Ollama sin adaptaciones. No disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qllm-pam2-sci1-386m-chat | 386M | no disponible | PAM2 (attention-free) | MIT | Gated en HF |
| SmolLM2-360M-Instruct | 360M | 8K (tipico) | Transformer | Apache 2.0 | Publico en HF |
| Qwen2.5-0.5B-Instruct | 500M | 32K | Transformer | Apache 2.0 | Publico en HF |
| TinyLlama-1.1B-Chat | 1,1B | 2K | Transformer | Apache 2.0 | Publico en HF |

Nota: los datos de los modelos comparativos son orientativos y pueden variar; no se dispone de benchmarks del modelo PAM2 para comparar rendimiento real.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en pipelines de CI.
- Documentacion muy escasa: no hay informacion sobre datos de entrenamiento, contexto, cuantizaciones ni benchmarks, lo que dificulta evaluar su calidad real.
- Solo ingles: no se declara soporte multilingue.
- Riesgo de alucinacion: como cualquier modelo de lenguaje pequeno, especialmente sin datos de alineacion documentados.
- Arquitectura no estandar: la integracion con herramientas habituales (vLLM, TGI, llama.cpp) puede no ser directa y requerir codigo propio.
- Tamano reducido: 386M de parametros implica capacidad limitada para razonamiento complejo, codigo o matematicas.
- Sesgos: no documentados, pero previsibles en un modelo entrenado con datos no especificados.
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigacion sin garantias, conviene validar su comportamiento antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/gowravvishwakarma/qllm-pam2-sci1-386m-chat
- Modelo base: https://huggingface.co/gowravvishwakarma/qllm-pam2-sci1-386m
- Preprint referenciado: arXiv:2604.05030 (segun tag del repositorio)
- Repositorio del proyecto QLLM: no disponible en la informacion proporcionada.

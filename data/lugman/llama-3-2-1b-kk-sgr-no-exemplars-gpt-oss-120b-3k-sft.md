# lugman/Llama-3.2-1B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT

## Resumen

Llama-3.2-1B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT es un ajuste fino (SFT) del modelo base unsloth/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se genero con un conjunto de datos sintetico producido por GPT-OSS-120B, con unas 3.000 muestras ("3K"), en un regimen "sin ejemplares" (no exemplars) y con un formato de respuesta etiquetado como "KK-SGR". No obstante, la model card no documenta el dataset, la metodologia ni los hiperparametros, por lo que estas inferencias son solo interpretaciones del nombre.

El modelo conserva la arquitectura y el tamano del original: 1.235.814.400 parametros (aproximadamente 1,24 mil millones), lo que lo situa en la categoria de modelos pequenos orientados a inferencia en hardware modesto. Es relevante para quienes necesitan un modelo compacto, ligero y con licencia Apache 2.0, pero no aporta innovaciones arquitectonicas ni de entrenamiento documentadas.

La publicacion es de caracter experimental y con muy poca traccion (282 descargas, 0 likes en el momento de la consulta). No se han publicado benchmarks ni evaluaciones que permitan determinar si el ajuste fino mejora al modelo base en alguna tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 (aprox. 1,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B-Instruct soporta 131.072 tokens, pero no se confirma que el ajuste lo preserve) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo contiene safetensors; no se publican versiones GGUF ni AWQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint unsloth/Llama-3.2-1B-Instruct, que a su vez es una version optimizada para entrenamiento de Llama 3.2 1B Instruct de Meta. La arquitectura subyacente es un transformer decoder-only con atencion causal, en la linea de la familia Llama 3.2 de 1B parametros. El autor indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere el uso de LoRA o QLoRA y tecnicas de optimizacion de memoria, aunque no se especifican los detalles del proceso.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El nombre del repositorio apunta a un dataset sintetico de unas 3.000 muestras generadas por GPT-OSS-120B, pero esta informacion no aparece confirmada en la model card. Tampoco se indica si el contexto largo del modelo base se mantiene tras el ajuste.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1,24 B parametros.
- No hay evidencia publicada de soporte de tool calling o function calling especifico en este ajuste.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- Multilingue limitado: la model card declara unicamente ingles.
- No se documentan capacidades especiales como modo thinking, vision o audio.
- El ajuste fino podria haber especializado el modelo en un formato de respuesta concreto ("KK-SGR"), pero no se detalla en que consiste.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en GPUs de consumo y permite iterar sobre prompts y flujos sin coste elevado de infraestructura.
- Experimentacion academica con ajuste fino: sirve como punto de partida para estudiar el efecto de SFT con datos sinteticos en modelos pequenos.
- Generacion de texto en entornos con recursos limitados: al tener 1,24 B parametros, puede desplegarse en CPU o GPUs modestas para tareas de baja latencia y bajo volumen.
- Clasificacion y etiquetado de texto sencillo: puede adaptarse mediante prompting a tareas de extraccion o categorizacion en ingles.
- Evaluacion comparativa de tecnicas de entrenamiento: util para contrastar el rendimiento de un SFT con Unsloth frente al modelo base en tareas controladas.
- Educacion y demos: adecuado para demostraciones de pipelines de transformers y text-generation-inference por su tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no confirmada por el autor).
- En cuantizacion de 8 bits: alrededor de 1,3 GB de pesos; en 4 bits: alrededor de 0,7 GB (estimaciones teoricas, no se publican versiones cuantizadas).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para FP16; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer sin problema por su tamano reducido.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye el tag correspondiente), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT | 1,24 B | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Llama-3.2-1B-Instruct (modelo base) | 1,24 B | 131.072 tokens (segun Meta) | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct (Meta) | 1,24 B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, Meta |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para este ajuste concreto, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan dataset, hiperparametros, evaluaciones ni limitaciones, lo que dificulta su uso responsable en produccion.
- Riesgo elevado de alucinacion, inherente a modelos de 1,24 B parametros y agravado por la falta de evaluacion.
- Sesgos desconocidos: al no documentarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, raza, idioma o dominio.
- Idioma limitado al ingles; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Contexto no confirmado: no se especifica si el ajuste preserva la ventana de 131.072 tokens del modelo base.
- Posible sobreajuste al formato "KK-SGR" del dataset sintetico, lo que podria degradar la calidad en prompts fuera de ese formato.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos sinteticos generados por GPT-OSS-120B antes de un uso comercial.
- Sin soporte comunitario ni mantenimiento aparente (0 likes, 282 descargas, publicado y actualizado el mismo dia).

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl

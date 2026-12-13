# dipongkar01/changma-chatbot-test

## Resumen

changma-chatbot-test es un ajuste fino (fine-tuning) del modelo Gemma 2 9B Instruct de Google, publicado por el usuario dipongkar01 en Hugging Face. El autor lo ha entrenado y convertido a formato GGUF mediante Unsloth, una libreria que acelera el entrenamiento y la conversion de modelos de lenguaje. El repositorio contiene un unico archivo de pesos cuantizado en Q4_K_M, pensado para su uso con llama.cpp y Ollama.

El modelo parte de la arquitectura transformer decoder-only de Gemma 2, con aproximadamente 9.240 millones de parametros segun los datos de safetensors, y conserva la ventana de contexto de 8.192 tokens propia de la familia Gemma 2. Su proposito declarado es servir como chatbot conversacional, aunque la model card no detalla el dataset de ajuste, los idiomas cubiertos ni la licencia aplicable.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin descargas ni valoraciones, sin benchmarks publicados y con informacion tecnica muy escasa. Resulta util unicamente como ejemplo de flujo de trabajo Unsloth + GGUF sobre Gemma 2, no como modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 2 9B) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Gemma 2 9B soporta 8.192 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (gemma-2-9b-it.Q4_K_M.gguf); repo de 5,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 9B: un transformer decoder-only con atencion por ventanas alternada y atencion global, normalizacion RMSNorm y activacion GeGLU, disenado por Google DeepMind. Sobre esa base, el autor ha realizado un ajuste fino supervisado cuyo dataset, numero de tokens, composicion e hiperparametros no se documentan en la model card. Tampoco se indica si hubo RLHF, DPO u otra fase de alineacion adicional.

La innovacion tecnica declarada se limita al proceso: el entrenamiento y la conversion a GGUF se hicieron con Unsloth, que el autor describe como "2x mas rapido". Ademas, se ajusto el comportamiento del token BOS para garantizar la compatibilidad con llama.cpp. No se aportan detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en formato chat, segun el proposito declarado del modelo.
- Razonamiento y conocimiento general heredados de Gemma 2 9B Instruct (no verificados en este ajuste).
- Soporte de plantillas de chat mediante el flag `--jinja` de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- Despliegue sencillo en Ollama mediante el Modelfile incluido.
- Capacidades multilingues: no disponibles (la base Gemma 2 es multilingue, pero el ajuste no documenta idiomas).
- Tool calling, function calling, agentes y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de chatbots conversacionales: el modelo puede cargarse con `llama-cli -hf dipongkar01/changma-chatbot-test --jinja` para probar rapidamente un asistente de chat local sin infraestructura adicional.
- Despliegue local en Ollama: el Modelfile incluido permite levantar el modelo como servicio en una maquina de desarrollo para experimentar con prompts y plantillas de chat.
- Evaluacion de pipelines Unsloth + GGUF: sirve como caso de referencia para validar el flujo de ajuste fino y conversion de Gemma 2 a cuantizacion Q4_K_M.
- Pruebas de integracion con llama.cpp: util para verificar el comportamiento del token BOS ajustado y la compatibilidad de plantillas Jinja en entornos de CI.
- Experimentacion academica con modelos pequenos: con 9.240 millones de parametros y cuantizacion Q4_K_M, cabe en GPUs de consumo para estudios de caso sobre ajuste fino.
- Base para nuevos ajustes: al estar en formato GGUF y derivar de Gemma 2, puede servir como punto de partida para experimentos de cuantizacion o merging, aunque la falta de licencia clara limita su uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con cuantizacion Q4_K_M (archivo de 5,8 GB en el repo).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama mediante el Modelfile incluido; vLLM y TGI no estan documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| changma-chatbot-test | 9.241 M | no disponible (base 8.192) | no disponible | GGUF Q4_K_M | Hugging Face, 0 descargas |
| Gemma 2 9B Instruct (Google) | 9.241 M | 8.192 | Gemma Terms of Use | safetensors, GGUF | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct (Meta) | 8.030 M | 131.072 | Llama 3.1 Community License | safetensors, GGUF | Hugging Face, ampliamente usado |
| Mistral 7B Instruct v0.3 | 7.248 M | 32.768 | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |

La comparativa se basa en caracteristicas publicas de los modelos base; no hay datos de rendimiento del ajuste changma-chatbot-test que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede determinar si el uso comercial esta permitido; hereda las restricciones de los Gemma Terms of Use de Google.
- Sin benchmarks ni evaluacion publicada: el rendimiento real del ajuste es desconocido y podria degradar las capacidades del modelo base.
- Dataset de ajuste no documentado: riesgo de sesgos desconocidos y de sobreajuste al dominio del autor.
- Riesgo de alucinacion: inherente a los modelos de 9B, agravado por la falta de validacion del ajuste.
- Idiomas no declarados: no se garantiza un rendimiento multilingue correcto fuera del idioma de entrenamiento.
- Un solo archivo GGUF (Q4_K_M): no hay variantes de mayor o menor cuantizacion para ajustar el equilibrio calidad/VRAM.
- Repositorio sin descargas ni likes: sin evidencia de uso en la comunidad ni de mantenimiento.
- Ajuste del token BOS: puede provocar diferencias de comportamiento respecto al Gemma 2 original en algunas plantillas de chat.

## Enlaces

- Hugging Face: https://huggingface.co/dipongkar01/changma-chatbot-test
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
- Gemma 2 (modelo base, Google DeepMind): https://huggingface.co/google/gemma-2-9b-it
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue local): https://ollama.com

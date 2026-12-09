# mradermacher/BioMistral-v0.2-GGUF

## Resumen

BioMistral-v0.2-GGUF es la version cuantizada en formato GGUF del modelo BioMistral-v0.2, un ajuste fino de Mistral-7B orientado al dominio biomedico. El modelo original lo desarrolla Ba2han y esta especializado en contenido de biologia y ciencias de la salud, tomando como base el modelo Mistral de 7.000 millones de parametros. Esta version concreta la publica mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad, y esta pensada para ejecucion local con llama.cpp, Ollama y herramientas compatibles.

El modelo resuelve el problema de disponer de un asistente conversacional especializado en biologia que pueda ejecutarse en hardware de consumo. Al estar cuantizado en multiples formatos (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), permite desplegar el modelo en GPUs consumer con VRAM limitada, algo imposible con el modelo original en precision completa. Su licencia CC-BY-4.0 facilita el uso comercial con atribucion.

Con 7.241.732.096 parametros totales y un unico idioma soportado (ingles), se posiciona como una herramienta acotada pero util para tareas de consulta y generacion de texto en el ambito biologico, no como un modelo generalista. La fecha de creacion del repositorio es diciembre de 2024, con actualizacion posterior en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en Mistral-7B) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Ba2han/BioMistral-v0.2 es un ajuste fino de Mistral-7B, un transformer decoder-only con atencion por ventanas deslizantes (sliding window attention) y activacion SwiGLU, caracteristico de la familia Mistral. El ajuste se realizo sobre el dataset camel-ai/biology, un conjunto de datos orientado a contenido biologico. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La version aqui descrita es una cuantizacion estatica (static quants) realizada por mradermacher, con version de cuantizacion 2 y conversion de tipo hf. El autor indica que tambien existen cuantizaciones con imatrix (weighted/imatrix quants) en un repositorio separado, que suelen ofrecer mejor calidad a igual tamano. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, orientada al dominio de biologia y ciencias de la salud.
- Respuesta a preguntas y explicacion de conceptos biologicos, segun el dataset de ajuste camel-ai/biology.
- Generacion de texto general heredada del modelo base Mistral-7B.
- Soporte de conversacion multi-turno (etiqueta conversational en Hugging Face).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion proporcionada.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistente de consulta biologica para estudiantes: el modelo puede responder preguntas sobre conceptos de biologia en ingles, aprovechando su ajuste sobre camel-ai/biology, y ejecutarse en un portatil con GPU consumer usando la cuantizacion Q4_K_M de 4,5 GB.
- Generacion de material didactico en ingles: redaccion de explicaciones y resumenes de temas biologicos para plataformas educativas, desplegando el modelo con llama.cpp u Ollama en servidores modestos.
- Prototipado rapido de chatbots especializados: al ser un GGUF de 7B, permite iterar en local sin coste de API, usando la cuantizacion Q8_0 (7,8 GB) cuando se busca maxima calidad.
- Investigacion en procesamiento de lenguaje biomedico: uso como linea base cuantizada para comparar tecnicas de ajuste fino en dominio cientifico, dado su tamano manejable.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (2,8 GB) permite ejecutar el modelo en GPUs con poca VRAM o incluso en CPU, para tareas de generacion de texto no criticas.
- Traduccion asistida de contenido biologico del ingles a otros idiomas: aunque el modelo solo declara ingles, puede usarse como generador de texto fuente en ingles que luego se traduzca con otro sistema.
- Educacion y divulgacion cientifica: generacion de borradores de articulos o guiones divulgativos sobre biologia en ingles, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (mas overhead de contexto y runtime).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100 o H100 para despliegues concurrentes o f16.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4-Q5; las cuantizaciones Q2-Q3 caben en GPUs de 4 GB o incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion CUDA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BioMistral-v0.2-GGUF (este) | 7,24 B | no disponible | CC-BY-4.0 | GGUF | Ajuste en biologia, solo ingles |
| Mistral-7B-Instruct (base) | 7,24 B | 32k (segun version) | Apache 2.0 | safetensors, GGUF | Generalista, multilingue |
| BioMistral-7B (original) | 7,24 B | no disponible | CC-BY-NC-4.0 (segun version) | safetensors | Especializado en medicina |
| Meditron-7B | 7 B | no disponible | Llama 2 (uso restringido) | safetensors | Especializado en medicina |

Nota: los datos de contexto y licencia de los modelos comparables pueden variar segun la version concreta; verificar en cada repositorio. La comparativa se ofrece como referencia general y no se han consultado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Mistral-7B y ajustarse sobre un dataset concreto (camel-ai/biology), puede heredar sesgos del modelo base y del corpus de entrenamiento; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: como todo modelo generativo de 7B, puede producir afirmaciones incorrectas, especialmente en contenido cientifico; requiere revision humana en contextos de salud.
- Limitacion de idioma: solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitacion de contexto: no se especifica la longitud de contexto en la informacion disponible; conviene verificar en el modelo base antes de desplegar conversaciones largas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero exige mantener el reconocimiento de autoría y licencia.
- Caveat para produccion: es una cuantizacion estatica; para mayor calidad a igual tamano, el autor recomienda las versiones imatrix del repositorio i1-GGUF.
- No es un dispositivo medico: el modelo no debe usarse para diagnostico ni consejo clinico sin supervision profesional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/BioMistral-v0.2-GGUF
- Modelo base: https://huggingface.co/Ba2han/BioMistral-v0.2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/BioMistral-v0.2-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#BioMistral-v0.2-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/camel-ai/biology
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

# mradermacher/Nejtron-25M-Base-GGUF

## Resumen

Nejtron-25M-Base-GGUF es la version cuantizada en formato GGUF del modelo base Jadro-ML/Nejtron-1-25M-Base, un modelo de lenguaje de 24,6 millones de parametros entrenado sobre el dataset TinyStories. La cuantizacion la realiza mradermacher, un autor conocido por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo esta pensado para generacion de texto en ingles a muy pequena escala, orientado a experimentacion, prototipado y despliegue en entornos con recursos extremadamente limitados. Su relevancia radica en que permite ejecutar inferencia en CPU o en hardware muy modesto con un peso de fichero de aproximadamente 0,1 GB, lo que lo hace util para pruebas de pipelines, educacion y validacion de infraestructura de inferencia.

Al tratarse de un modelo base (no ajustado con instrucciones) y entrenado exclusivamente con TinyStories, su dominio es muy restringido: narrativa infantil sencilla en ingles. No es adecuado para tareas generales de razonamiento, codigo o conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (según tags del repo) |
| Parametros totales | 24.648.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo llama con 24,6 millones de parametros, según la informacion disponible en los metadatos del repositorio. No se dispone de detalles adicionales sobre el numero de capas, dimensiones de atencion, cabezas o funcion de activacion en la informacion proporcionada.

El entrenamiento se realizo sobre el dataset roneneldan/TinyStories, un corpus sintetico de historias infantiles en ingles disenado para estudiar el aprendizaje de lenguaje en modelos pequenos. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El modelo es un base model, sin fine-tuning conversacional.

## Capacidades

- Generacion de texto en ingles dentro del dominio de historias infantiles sencillas (TinyStories).
- Continuacion de prompts narrativos cortos y coherentes con el estilo del dataset de entrenamiento.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no hay evidencia de soporte de otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- Al ser un modelo base, no esta optimizado para seguir instrucciones ni para mantener conversaciones multi-turno.

## Casos de uso

- Experimentacion educativa con modelos de lenguaje: permite ilustrar el funcionamiento de un transformer y el proceso de cuantizacion GGUF en un entorno controlado y con recursos minimos.
- Pruebas de infraestructura de inferencia: util para validar pipelines con llama.cpp, Ollama o servidores compatibles GGUF antes de desplegar modelos mayores.
- Generacion de microcuentos infantiles en ingles: el modelo puede producir historias cortas coherentes con el estilo TinyStories, adecuadas para demos o prototipos.
- Benchmarking de cuantizaciones: permite comparar la calidad relativa de distintas cuantizaciones (Q2_K a Q8_0) en un modelo pequeno y rapido de evaluar.
- Desarrollo de aplicaciones embebidas o en dispositivos con RAM muy limitada: el peso de 0,1 GB permite cargar el modelo en entornos donde otros modelos no caben.
- Generacion de datos sinteticos de texto simple en ingles para tareas de aumento de datos o pruebas de pipelines de procesamiento.
- Validacion de tokenizadores y formatos GGUF en flujos de trabajo de conversion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en todas las cuantizaciones; aproximadamente 0,1 GB para Q2_K a Q8_0 y f16.
- GPU recomendadas: cualquier GPU consumer, integrada o incluso CPU; no requiere GPU dedicada.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) y en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en milisegundos en CPU moderna, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nejtron-25M-Base-GGUF | 24,6M | no disponible | Apache 2.0 | GGUF | Base model, TinyStories, ingles |
| Jadro-ML/Nejtron-1-25M-Base | 24,6M | no disponible | Apache 2.0 | safetensors (transformers) | Modelo original sin cuantizar |
| Otros modelos TinyStories | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde de forma fiable a ordenes directas ni mantiene conversaciones.
- Entrenado exclusivamente con TinyStories: el dominio de generacion es muy restringido a narrativa infantil en ingles; fuera de ese dominio la calidad sera baja.
- Riesgo alto de alucinacion y de generacion de texto incoherente fuera de su dominio de entrenamiento.
- Solo soporta ingles; no hay evidencia de capacidad multilingue.
- Longitud de contexto no documentada; se recomienda no asumir ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para aplicaciones en produccion que requieran fiabilidad general.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso general.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Nejtron-25M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Pagina de resumen del modelo: https://hf.tst.eu/model#Nejtron-25M-Base-GGUF
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor de la cuantizacion: https://www.nethype.de/

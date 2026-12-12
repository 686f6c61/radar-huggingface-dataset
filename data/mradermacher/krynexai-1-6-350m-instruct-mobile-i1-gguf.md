# mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-i1-GGUF

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile-i1-GGUF es una cuantizacion GGUF del modelo KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje causal de tipo transformer, disenado para inferencia en dispositivo (on-device) y entornos de borde (edge-ai), con 361.821.120 parametros totales segun los pesos en safetensors. El modelo base esta etiquetado como parte de la familia SmolLM y orientado a generacion de texto conversacional ligera.

El repositorio objeto de esta ficha contiene unicamente cuantizaciones en formato GGUF generadas con el metodo imatrix (etiqueta i1), lo que permite ejecutar el modelo en hardware con recursos muy limitados, incluyendo telefonos moviles y placas SBC. El tamano del repo es de 5,7 GB, aunque cada cuantizacion individual ocupa entre 0,3 y 0,4 GB aproximadamente, lo que refleja la vocacion de despliegue en entornos con poca memoria.

La relevancia de esta publicacion radica en su caracter practico: ofrece una via directa para ejecutar un modelo conversacional de ~350M de parametros en local mediante llama.cpp u otras herramientas compatibles con GGUF, con licencia Apache 2.0 y soporte declarado para ingles, frances y chino. No obstante, la informacion disponible sobre arquitectura detallada, datos de entrenamiento y benchmarks es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), familia SmolLM segun etiquetas |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_S, i1-IQ3_XS, i1-Q2_K, i1-Q3_K_S, i1-IQ3_M, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S (y superiores segun listado truncado) |
| Idiomas soportados | Ingles (en), frances (fr), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors y bfloat16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de Hugging Face, que lo clasifican como modelo causal de lenguaje (causal-lm) y lo asocian a la familia SmolLM. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). Tampoco se documenta el proceso de entrenamiento: numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones mas alla de la denominacion "Instruct" en el nombre.

Lo unico verificable es que el modelo base se distribuye en bfloat16 y safetensors, y que esta publicacion aplica cuantizacion con imatrix (importancia matricial) para generar los distintos niveles de compresion. El autor de la cuantizacion indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y recomienda i1-Q4_K_M como opcion rapida y i1-Q4_K_S como equilibrio optimo entre tamano, velocidad y calidad.

## Capacidades

- Generacion de texto conversacional en ingles, frances y chino.
- Modelo ajustado para instrucciones (Instruct), orientado a dialogos multi-turno.
- Disenado explicitamente para despliegue en dispositivo (on-device) y edge-ai, con pesos ligeros.
- Compatibilidad con transformers.js segun las etiquetas del repositorio, lo que habilita ejecucion en navegador.
- Soporte de formato ONNX mencionado en las etiquetas del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones moviles: con cuantizaciones de ~0,3-0,4 GB, el modelo puede integrarse en apps Android o iOS mediante llama.cpp o MLC, ofreciendo respuestas de chat sin conexion a la nube y con baja latencia en dispositivos de gama media.
- Prototipado rapido de chatbots en local: un desarrollador puede descargar la cuantizacion i1-Q4_K_M y ejecutarla en un portatil sin GPU dedicada para validar flujos conversacionales antes de escalar a modelos mayores.
- Inferencia en navegador con transformers.js: gracias a la etiqueta transformers.js y al formato GGUF/ONNX, el modelo puede desplegarse en aplicaciones web que ejecutan el modelo en el cliente, reduciendo costes de servidor y mejorando la privacidad.
- Educacion y demostraciones de IA: su tamano reducido permite explicar el funcionamiento de un LLM en talleres o cursos ejecutandolo en hardware asequible, sin necesidad de infraestructura cloud.
- Filtrado y clasificacion de texto ligera: para tareas de etiquetado simple, resumen corto o generacion de respuestas plantilla en pipelines de bajo coste donde un modelo grande seria sobredimensionado.
- Despliegue en dispositivos de borde industriales o IoT: en placas SBC (Raspberry Pi, Jetson Nano) con memoria limitada, el modelo puede gestionar interacciones de voz-a-texto o texto-a-texto en asistentes locales.
- Traduccion basica entre ingles, frances y chino en entornos sin conectividad, aprovechando el soporte multilingue declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 y 0,4 GB para las cuantizaciones i1 de 2 a 5 bits; las cuantizaciones de mayor calidad (Q5_K_M y superiores) pueden acercarse a 0,5 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con al menos 1 GB de VRAM es suficiente (GTX 1050, RTX 3050, etc.).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en graficos integrados.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), transformers.js, y cualquier runtime compatible con GGUF. El modelo base admite transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en tiempo real en CPU moderna, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct-Mobile (esta ficha) | 361,8 M | No disponible | Apache 2.0 | GGUF, safetensors, ONNX | Enfoque on-device, multilingue en/fr/zh |
| SmolLM-360M (familia referenciada por etiquetas) | ~360 M | No disponible en esta ficha | Apache 2.0 (segun familia) | safetensors, GGUF | Referencia de la familia; no se dispone de datos comparativos verificados |
| Qwen3-30B-A3B-abliterated (cuantizado por el mismo autor) | 30 B (MoE) | No disponible | No disponible | GGUF | Categoria muy distinta (mayor tamano); solo como referencia del ecosistema del cuantizador |

No se dispone de datos de rendimiento comparativo verificables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card del repositorio es una plantilla generica de cuantizacion de mradermacher; no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo elevado de alucinacion: con ~350M de parametros, la capacidad de razonamiento y la fidelidad factual son limitadas en comparacion con modelos de mayor tamano.
- Las cuantizaciones de 1 y 2 bits (i1-IQ1_S, i1-IQ2_XXS, etc.) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Longitud de contexto no documentada; no debe asumirse una ventana amplia para tareas de contexto largo.
- Soporte multilingue limitado a ingles, frances y chino; no se declara soporte de castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento no estan documentados, por lo que la procedencia del contenido no es verificable.
- El repositorio tiene 0 likes y 1244 descargas en el momento de la consulta; se trata de una publicacion de nicho sin validacion comunitaria amplia.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-i1-GGUF
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#KrynexAI-1.6-350M-Instruct-Mobile-i1-GGUF
- Perfil de GitHub del cuantizador: https://github.com/mradermacher
- Repositorio de peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Ejemplo de README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

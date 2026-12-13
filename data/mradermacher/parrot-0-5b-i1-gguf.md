# mradermacher/Parrot-0.5B-i1-GGUF

## Resumen

Parrot-0.5B-i1-GGUF es la distribucion en formato GGUF del modelo Parrot-0.5B, un modelo de lenguaje de pequeno tamano (SLM) desarrollado originalmente por Axam-industries y cuantizado por mradermacher mediante la tecnica imatrix de llama.cpp. El modelo base cuenta con 470.070.272 parametros (aproximadamente 0,5 mil millones) y esta disenado especificamente para inferencia local en CPU y entornos de recursos muy limitados, con un enfoque declarado de "edge AI" y "1 GB de VRAM".

La relevancia de esta publicacion radica en su orientacion explicita a despliegues de bajisimo consumo: el autor lo etiqueta como "distilled" y "pruned", y ofrece cuantizaciones que van desde IQ1_S (0,3 GB) hasta Q6_K (0,5 GB), lo que permite ejecutarlo en hardware modesto. Una caracteristica diferencial es la etiqueta "zero-tool-calling" / "no-tools", que indica que el modelo no esta pensado ni entrenado para invocar herramientas externas, lo que lo posiciona como un generador conversacional puro y ligero.

El modelo soporta ingles y espanol, se distribuye bajo licencia Apache 2.0 y esta disponible tanto en formato GGUF (para llama.cpp) como en ONNX/ONNX Runtime, lo que amplia sus opciones de integracion en aplicaciones de escritorio, moviles y sistemas embebidos. Esta ficha describe la version cuantizada i1-GGUF; los datos de arquitectura y entrenamiento del modelo base no estan detallados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun tags de la model card) |
| Parametros totales | 470.070.272 (aprox. 0,5 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix y versiones estaticas en el repo Parrot-0.5B-GGUF) |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), ONNX / ONNX Runtime; el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de atencion ni funcion de activacion). Los tags de la model card indican que se trata de un modelo transformer conversacional, etiquetado como "small-language-model", "distilled" y "pruned", lo que sugiere que deriva de un modelo mayor mediante destilacion y poda. El tag "nanbeige" apunta a una posible relacion con la familia Nanbeige, aunque no se confirma en la documentacion disponible.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card de esta version cuantizada se limita a describir el proceso de cuantizacion (imatrix, quantize_version 2, output_tensor_quantised 1, convert_type hf) y a listar los ficheros generados. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y espanol.
- Inferencia local en CPU y en GPUs de gama muy baja (orientado a "1 GB de VRAM").
- Ejecucion en entornos edge y dispositivos con recursos restringidos.
- Compatibilidad con llama.cpp y ONNX Runtime.
- No soporta tool calling ni function calling (etiquetas "zero-tool-calling" y "no-tools").
- No se documentan capacidades de razonamiento multi-paso, agentes, vision ni audio.
- No se documenta modo de razonamiento explicito (thinking mode).

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones de escritorio: el modelo puede gestionar dialogos simples en local sin depender de la nube, gracias a su tamano de 0,5 B y a cuantizaciones de 0,3-0,5 GB que caben en memoria de sistemas modestos.
- Prototipado rapido de chatbots en espanol e ingles: util para validar flujos conversacionales antes de migrar a modelos mayores, con licencia Apache 2.0 que permite uso comercial.
- Inferencia en dispositivos edge y sistemas embebidos: su formato ONNX y sus cuantizaciones IQ permiten desplegarlo en placas con poca RAM y sin GPU dedicada.
- Filtrado y clasificacion de texto ligera: generacion de respuestas cortas o reformulaciones en pipelines de preprocesamiento donde el coste computacional es critico.
- Educacion y demostraciones: modelo adecuado para ensenar conceptos de cuantizacion, imatrix y despliegue local con llama.cpp sin requerir hardware caro.
- Pruebas de integracion en CI/CD para pipelines de NLP: al ser ligero, puede ejecutarse en runners de bajo coste para tests de humo de aplicaciones que consumen modelos via API compatible con endpoints.
- Generacion de texto offline en entornos sin conectividad: aplicaciones de campo, kioscos o herramientas de escritorio que requieren funcionamiento desconectado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,3 GB para IQ1_S/IQ2_* y hasta 0,5 GB para Q6_K; el tag "1gb-vram" sugiere que el modelo completo cabe holgadamente en 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre; tambien funciona en CPU pura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), ONNX Runtime, y servidores compatibles con endpoints que acepten GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en tiempo real en CPU moderna, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Parrot-0.5B-i1-GGUF | 0,47 B | no disponible | Apache 2.0 | GGUF, ONNX | Enfoque edge, sin tool calling |
| Qwen2.5-0.5B | 0,49 B | 32 K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Soporta tool calling y contexto amplio |
| SmolLM2-360M | 0,36 B | 8 K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Orientado a edge, multilingue limitado |
| TinyLlama-1.1B | 1,1 B | 2 K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Mayor tamano, contexto corto |

Nota: los datos de contexto y capacidades de los modelos comparados provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; se incluyen solo como referencia orientativa.

## Limitaciones y advertencias

- Modelo de 0,5 B: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparacion con modelos de mayor tamano; alta probabilidad de alucinacion en tareas abiertas.
- No soporta tool calling ni function calling, lo que restringe su uso en arquitecturas de agentes.
- Solo soporta ingles y espanol; no se documenta cobertura de otros idiomas.
- No se dispone de informacion sobre sesgos especificos del modelo base; se recomienda evaluacion propia antes de uso en produccion.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el propio autor advierte "for the desperate" o "very low quality" en varias de ellas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base no documenta en esta ficha los terminos de su dataset de entrenamiento.
- No hay benchmarks publicados que permitan validar su rendimiento frente a alternativas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face (version cuantizada): https://huggingface.co/mradermacher/Parrot-0.5B-i1-GGUF
- Modelo base: https://huggingface.co/Axam-industries/Parrot-0.5B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Parrot-0.5B-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Parrot-0.5B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

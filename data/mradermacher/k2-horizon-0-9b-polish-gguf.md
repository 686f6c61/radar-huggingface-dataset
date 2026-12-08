# mradermacher/K2-Horizon-0.9B-Polish-GGUF

## Resumen

K2-Horizon-0.9B-Polish-GGUF es la version cuantizada en formato GGUF del modelo shefowl/K2-Horizon-0.9B-Polish, un modelo de lenguaje de aproximadamente 1.100 millones de parametros (1.102.861.824 segun los pesos en safetensors) especializado en polaco mediante adaptacion de idioma. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de versiones GGUF de la comunidad, mientras que el modelo base lo desarrolla shefowl. La relevancia de esta ficha radica en que permite ejecutar un modelo afinado para polaco en hardware de consumo gracias a las cuantizaciones de 0,6 a 2,3 GB.

El modelo parte de un proceso de continued pretraining y extension de vocabulario sobre una base de 0,9B, orientado a mejorar la competencia en polaco sin renunciar al ingles. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta disenado para tareas conversacionales y de generacion de texto. El repositorio GGUF ofrece doce variantes de cuantizacion (Q2_K hasta f16), lo que lo hace atractivo para despliegues en CPU, portatiles y GPUs modestas.

Al tratarse de un modelo de menos de 1.100 millones de parametros, su interes no esta en competir con modelos frontera, sino en ofrecer una opcion ligera, local y multilingue (polaco e ingles) para aplicaciones donde el coste, la latencia o la privacidad son criticos. La ficha recoge la informacion disponible y senala explicitamente los datos no publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 1.102.861.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base se construyo mediante continued pretraining y adaptacion de idioma con extension de vocabulario, partiendo de una arquitectura transformer de aproximadamente 0,9B de parametros. Los datasets citados en la model card incluyen shefowl/polish-sft-synthetic y shefowl/polish-writing-eval, junto con corpus generales como HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb-edu, lo que sugiere una mezcla de datos sinteticos de instruccion en polaco y datos web de alta calidad.

No se especifica en la informacion proporcionada el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La extension de vocabulario es la innovacion tecnica mas destacable, ya que permite representar el polaco con mayor eficiencia de tokens que un tokenizador disenado solo para ingles. El repositorio GGUF es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) realizada por mradermacher; no se ofrecen cuantizaciones ponderadas o con imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Razonamiento basico y respuesta a instrucciones derivadas del ajuste sintetico en polaco.
- Generacion de texto en polaco con mejor cobertura lexica gracias a la extension de vocabulario.
- Soporte de conversaciones multi-turno (etiqueta conversational en el repositorio).
- Capacidades multilingues limitadas a polaco e ingles.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Atencion al cliente en polaco: el modelo puede gestionar conversaciones multi-turno en polaco con una huella de memoria reducida, adecuado para chatbots desplegados en servidores sin GPU dedicada.
- Generacion de contenido editorial en polaco: redaccion de borradores, resumenes y parafrasis para medios o blogs polacos, aprovechando la adaptacion de vocabulario.
- Traduccion asistida polaco-ingles: apoyo a pipelines de traduccion o postedicion, dado que el modelo maneja ambos idiomas.
- Despliegue en el borde (edge): con cuantizaciones de 0,6 a 1,3 GB, puede ejecutarse en portatiles, Raspberry Pi de gama alta o moviles con llama.cpp para asistentes offline.
- Prototipado rapido de aplicaciones NLP en polaco: investigadores que necesiten un modelo ligero para experimentar con prompts y evaluaciones sin coste de API.
- Educacion y tutoria en polaco: generacion de explicaciones y ejercicios para plataformas de aprendizaje, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Filtrado y clasificacion de textos en polaco: tareas de etiquetado o moderacion donde la latencia baja y el coste importan mas que la precision de un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB con Q2_K/Q4_K, 1,0-1,3 GB con Q6_K/Q8_0 y 2,3 GB con f16 (pesos); anadir margen para el contexto KV.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, GTX 1650 o superiores funcionan con holgura en cuantizaciones bajas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el repositorio indica endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera alta velocidad en CPU y muy alta en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-Polish (este) | ~1,1B | No disponible | pl, en | Apache 2.0 | GGUF |
| Qwen2.5-0.5B / 1.5B | 0,5B / 1,5B | 32K (serie Qwen2.5) | Multiples | Apache 2.0 | Safetensors, GGUF |
| Llama 3.2 1B | 1,2B | 128K | Multiples | Llama 3.2 Community | Safetensors, GGUF |
| Gemma 2 2B | 2,6B | 8K | Multiples | Gemma Terms | Safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo en benchmarks, por lo que no es posible establecer una comparacion cuantitativa con las alternativas. La ventaja principal de este modelo es su especializacion en polaco y su licencia permisiva; las alternativas generalistas ofrecen mayor contexto y ecosistema, pero menor adaptacion al polaco.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; un modelo entrenado con datos web y sinteticos en polaco puede reproducir sesgos presentes en esas fuentes.
- Riesgo de alucinacion propio de modelos pequenos (aproximadamente 1,1B de parametros), especialmente en tareas de conocimiento factual.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificacion empirica.
- Cobertura limitada a polaco e ingles; otros idiomas no estan soportados de forma fiable.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los datasets de entrenamiento citados para usos comerciales especificos.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No se documentan capacidades de tool calling ni de agentes; no disenar flujos que dependan de ellas sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/K2-Horizon-0.9B-Polish-GGUF
- Modelo base: https://huggingface.co/shefowl/K2-Horizon-0.9B-Polish
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#K2-Horizon-0.9B-Polish-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset polish-sft-synthetic: https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- Dataset polish-writing-eval: https://huggingface.co/datasets/shefowl/polish-writing-eval
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu

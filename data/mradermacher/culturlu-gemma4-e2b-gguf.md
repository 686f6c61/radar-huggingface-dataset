# mradermacher/CulTURLU-Gemma4-E2B-GGUF

## Resumen

CulTURLU-Gemma4-E2B-GGUF es la version cuantizada en formato GGUF del modelo CulTURLU-Gemma4-E2B, desarrollado por el grupo de investigacion ytu-ce-cosmos (Universidad Tecnica de Yildiz) y cuantizado por mradermacher. Se trata de un modelo de lenguaje conversacional orientado a la cultura turca, construido sobre la base de Gemma 4 (variante E2B), con soporte para turco e ingles.

El modelo original tiene 4.628.569.635 parametros en sus pesos completos y esta disenado para tareas de comprension y generacion de contenido cultural en turco. Esta version GGUF facilita su despliegue en entornos locales mediante llama.cpp, Ollama y otras herramientas compatibles con este formato, ofreciendo 12 variantes de cuantizacion que van desde Q2_K (3,1 GB) hasta f16 (9,4 GB).

Su relevancia actual radica en la escasez de modelos abiertos especializados en cultura turca con pesos cuantizados listos para produccion, lo que lo convierte en una opcion practica para aplicaciones de PLN en turco que requieran ejecucion local con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, variante E2B); detalles especificos no disponibles |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | other (licencia personalizada; consultar terminos del modelo base) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base CulTURLU-Gemma4-E2B deriva de la familia Gemma 4 de Google, en su variante E2B, y ha sido adaptado por ytu-ce-cosmos para tareas relacionadas con la cultura turca. La informacion disponible no detalla la arquitectura interna concreta (numero de capas, dimensiones de atencion, mecanismos de atencion), ni el volumen de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), lo que indica que los tensores se cuantizaron de forma estatica sin imatrix ponderada. El autor senala que las cuantizaciones ponderadas/imatrix no estan disponibles en el momento de publicacion y que podrian solicitarse mediante discusion comunitaria.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con enfasis en contenido cultural turco.
- Razonamiento y respuesta a preguntas dentro del dominio cultural.
- Capacidad conversacional multi-turno (etiqueta `conversational` en metadatos).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento extendido.

## Casos de uso

- Asistente cultural en turco para turismo: el modelo puede responder preguntas sobre tradiciones, historia, gastronomia y patrimonio cultural de Turquia, aprovechando su ajuste especifico en el dominio y su capacidad conversacional.
- Chatbot de atencion al cliente en turco para empresas locales: al ejecutarse en local con cuantizaciones Q4_K_M (3,5 GB), permite desplegar un asistente en infraestructura propia sin depender de APIs externas.
- Educacion y aprendizaje de turco: generacion de explicaciones culturales y ejercicios de idioma para estudiantes, con la ventaja de estar especializado en el contexto cultural turco.
- Sistemas de recomendacion de contenido editorial: generacion de descripciones, resumenes y fichas de contenido cultural en turco para plataformas editoriales.
- Prototipado rapido en investigacion de PLN turco: la disponibilidad de 12 cuantizaciones permite experimentar en GPUs de consumo con distintos compromisos de calidad y tamano.
- Despliegue en dispositivos con recursos limitados: las variantes Q2_K (3,1 GB) y Q3_K_S (3,2 GB) permiten ejecutar el modelo en equipos con 4-6 GB de VRAM o incluso CPU, habilitando aplicaciones offline.
- Generacion de contenido cultural para redes sociales: redaccion de publicaciones y textos divulgativos en turco sobre patrimonio, festividades y tradiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 3,5-4 GB para Q2_K/Q3_K_S, 4-4,5 GB para Q4_K_M, 4,5-5 GB para Q5_K_M, 5-6 GB para Q6_K, 6-7 GB para Q8_0 y 10-11 GB para f16 (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 6 GB o superior para cuantizaciones Q4/Q5; RTX 4070/4080 para Q8_0; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPUs de consumo: si, desde GPUs con 4 GB de VRAM para cuantizaciones bajas; con 6-8 GB se ejecutan comodamente las cuantizaciones recomendadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores compatibles con GGUF; el modelo base (safetensors) es compatible con transformers y vLLM/TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CulTURLU-Gemma4-E2B-GGUF | 4.628.569.635 | no disponible | tr, en | other | GGUF |
| Gemma 2 2B (Google) | ~2.600 millones | 8K | multilingue | Gemma Terms | safetensors, GGUF |
| Gemma 4 E2B (base) | ~4.600 millones (segun metadatos) | no disponible | multilingue | Gemma Terms | safetensors |
| Qwen2.5 3B | ~3.100 millones | 32K | multilingue (incluye turco) | Apache 2.0 | safetensors, GGUF |

Nota: los datos de contexto y rendimiento de los modelos comparables son orientativos y no se han verificado contra la informacion proporcionada en esta ficha; el modelo CulTURLU se distingue por su especializacion cultural en turco y por disponer de cuantizaciones GGUF listas para uso local.

## Limitaciones y advertencias

- Sesgos conocidos: al estar especializado en cultura turca, puede presentar sesgos culturales y una cobertura limitada de otros dominios o idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo de 4,6B parametros, es esperable un riesgo notable de alucinacion en tareas factuales.
- Limitaciones de contexto o idioma: solo se documentan turco e ingles; el contexto maximo no esta disponible, lo que impide planificar aplicaciones de contexto largo.
- Restricciones de licencia: la licencia es "other", heredada del modelo base Gemma; es imprescindible revisar los terminos de uso de Gemma antes de cualquier despliegue comercial.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior. No hay cuantizaciones imatrix ponderadas disponibles, lo que puede afectar la calidad en tamanos bajos. El modelo no ha sido evaluado con benchmarks publicos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/CulTURLU-Gemma4-E2B-GGUF
- Modelo base: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma4-E2B
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#CulTURLU-Gemma4-E2B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

# mradermacher/Legion-V1.5-LLaMa-70B-GGUF

## Resumen

Legion-V1.5-LLaMa-70B-GGUF es la version cuantizada en formato GGUF del modelo Legion-V1.5-LLaMa-70B, un merge de modelos basado en la arquitectura LLaMa con 70.553.722.944 parametros (aproximadamente 70,5 mil millones). El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad, mientras que el modelo original procede de TareksTesting. El modelo esta etiquetado con las herramientas mergekit y merge, lo que indica que se construyo combinando pesos de otros modelos derivados de LLaMa, una practica habitual para obtener variantes afinadas sin un entrenamiento completo desde cero.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 70B en hardware de consumo mediante cuantizaciones que van desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), pasando por opciones intermedias como Q4_K_M (42,6 GB) o Q5_K_M (50,0 GB). El repositorio pesa 481,3 GB e incluye todos los niveles de cuantizacion, lo que facilita elegir el equilibrio entre calidad y requisitos de memoria.

Se trata de un modelo conversacional orientado al ingles (unico idioma declarado), sin datos publicados sobre contexto, licencia o benchmarks en la informacion disponible. Su utilidad practica esta ligada a despliegues locales con llama.cpp u Ollama, donde el formato GGUF es el estandar de facto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en LLaMa (modelo fusionado con mergekit) |
| Parametros totales | 70.553.722.944 (~70,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un merge construido con mergekit a partir de modelos de la familia LLaMa, segun indican las etiquetas del repositorio. No se dispone de informacion detallada sobre la receta de fusion (que modelos se combinaron, con que pesos o metodo de merge), ni sobre el volumen de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. La model card del repositorio cuantizado no aporta estos datos y se limita a describir el proceso de cuantizacion estatica.

La cuantizacion la realiza mradermacher con su pipeline habitual, que genera variantes estaticas (este repositorio) y variantes ponderadas con imatrix en un repositorio separado (Legion-V1.5-LLaMa-70B-i1-GGUF). Las cuantizaciones IQ suelen ofrecer mejor relacion calidad/tamano que las K equivalentes en tamano, segun la propia nota del autor. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base fusionado.
- Generacion de codigo y matematicas: capacidad esperable en un modelo de 70B de la familia LLaMa, aunque no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en estaciones de trabajo con GPU de 48 GB o configuraciones multi-GPU, usando Q4_K_M (42,6 GB) para equilibrar calidad y memoria.
- Prototipado de chatbots sin dependencia de la nube: al estar en GGUF, se ejecuta con llama.cpp u Ollama en hardware propio, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generacion de texto y redaccion asistida: la variante Q8_0 (75,1 GB) preserva la mayor calidad del modelo original para tareas de escritura donde la fidelidad importa.
- Experimentacion con modelos fusionados: investigadores que estudian el efecto de los merges pueden comparar este modelo con sus componentes originales usando las distintas cuantizaciones.
- Despliegue en servidores con multiples GPU: la variante Q5_K_M (50,0 GB) cabe en dos GPU de 24 GB o una de 80 GB, adecuada para servicios internos de generacion de texto.
- Evaluacion de calidad frente a cuantizacion: el repositorio ofrece todos los niveles (Q2 a Q8), lo que permite medir la degradacion por cuantizacion en tareas concretas antes de fijar una variante en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~26,5 GB (Q2_K) hasta ~75,1 GB (Q8_0); Q4_K_M requiere ~42,6 GB y Q5_K_M ~50,0 GB, mas overhead de contexto y cache KV.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0); dos RTX 3090/4090 de 24 GB en paralelo para Q4_K_M y Q5_K_M; una sola RTX 4090 no basta para las variantes de mayor tamano.
- Cabe en GPU de consumo: solo las cuantizaciones mas bajas (Q2_K ~26,5 GB, Q3_K_S ~31,0 GB) en configuraciones de 32 GB o mediante offload parcial a RAM; en una RTX 4090 de 24 GB no cabe ninguna variante completa.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de memoria suficiente.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Legion-V1.5-LLaMa-70B-GGUF | ~70,5B | no disponible | no disponible | GGUF | Merge de la familia LLaMa, solo ingles |
| Llama 3.1 70B Instruct (GGUF) | 70B | 128K | Llama 3.1 Community License | GGUF | Referencia de la familia, multilingue, benchmarks publicos |
| Qwen2.5 72B Instruct (GGUF) | 72B | 128K | Apache 2.0 (segun variante) | GGUF | Alternativa multilingue con tool calling documentado |

La comparativa se limita a caracteristicas estructurales: no hay datos de rendimiento de Legion-V1.5 que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor del modelo base antes de usarlo en produccion.
- Solo ingles: no se declaran capacidades multilingues, por lo que el rendimiento en castellano es incierto.
- Longitud de contexto desconocida: no hay datos sobre la ventana maxima, lo que dificulta planificar tareas con documentos largos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; al no haber benchmarks publicados, no se puede acotar su fiabilidad.
- Modelo fusionado sin evaluacion publica: los merges pueden heredar sesgos y comportamientos impredecibles de sus componentes, y no se documenta la receta de fusion.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable; el autor recomienda Q4_K_M o superior para uso practico.
- Repositorio muy grande (481,3 GB): la descarga completa es costosa; conviene descargar solo la variante necesaria.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que dependan de function calling sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Legion-V1.5-LLaMa-70B-GGUF
- Modelo base: https://huggingface.co/TareksTesting/Legion-V1.5-LLaMa-70B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Legion-V1.5-LLaMa-70B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Legion-V1.5-LLaMa-70B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

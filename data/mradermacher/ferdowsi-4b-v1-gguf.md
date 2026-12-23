# mradermacher/ferdowsi-4b-v1-GGUF

## Resumen

Ferdowsi-4b-v1 es un modelo de lenguaje bilingue (persa/farsi e ingles) desarrollado por ClueyLabs, publicado como vista previa de investigacion ("research-preview"). Esta ficha corresponde a la version cuantizada en formato GGUF realizada por mradermacher a partir del modelo base `ClueyLabs/ferdowsi-4b-v1`. El modelo cuenta con aproximadamente 4.330 millones de parametros y esta orientado a tareas conversacionales con soporte de tool calling y modo de razonamiento con etiquetas think.

La relevancia de este modelo radica en su enfoque especifico en persa, un idioma con relativamente poca representacion en modelos open source de tamano medio, combinado con capacidades de llamada a herramientas y razonamiento. La disponibilidad de cuantizaciones GGUF desde Q2_K hasta f16, junto con un proyector multimodal (mmproj), facilita su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama.

La licencia Apache 2.0 permite uso comercial y modificacion sin restricciones significativas, lo que lo hace atractivo para integracion en productos. Los tags del repositorio indican compatibilidad con vLLM y endpoints compatibles con la API de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen 3.5, segun tags del repositorio); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (aprox. 4,33 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base pertenece a la familia Qwen 3.5, segun los tags del repositorio, y sigue una arquitectura transformer con aproximadamente 4.330 millones de parametros. El modelo es bilingue (persa e ingles) y esta disenado para tareas conversacionales con soporte de tool calling y modo de razonamiento con etiquetas think. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version aqui descrita es una cuantizacion estatica generada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, convertida desde el formato Hugging Face (`convert_type: hf`). Se incluyen proyectores multimodales (mmproj) en Q8_0 y f16, lo que sugiere capacidades de vision en el modelo base, aunque no se detallan en la model card. No hay cuantizaciones ponderadas con imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en persa e ingles.
- Modo de razonamiento con etiquetas think (thinking mode).
- Soporte de tool calling / function calling, segun los tags del repositorio.
- Capacidades multimodales indicadas por la presencia de proyectores mmproj (vision), aunque no se detallan en la model card.
- Razonamiento multi-paso y uso en agentes, implicito por el soporte de tool calling y thinking.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Compatibilidad con vLLM y endpoints compatibles con la API de transformers.

## Casos de uso

- Atencion al cliente en persa: el modelo puede gestionar conversaciones multi-turno en persa e ingles gracias a su entrenamiento bilingue, siendo adecuado para empresas que atienden a usuarios iranies o de habla persa.
- Asistentes con llamada a herramientas: integracion en agentes que necesitan invocar APIs externas (calendarios, busquedas, bases de datos) mediante el soporte de tool calling.
- Razonamiento asistido con modo thinking: tareas que requieren descomposicion en pasos intermedios, como analisis de documentos o resolucion de problemas estructurados, aprovechando las etiquetas think.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (2,7 GB) y Q4_K_M (2,9 GB) permiten ejecutar el modelo en GPUs de consumo como RTX 3060 o superiores mediante llama.cpp u Ollama.
- Traduccion y generacion bilingue persa-ingles: generacion de contenido, resumenes o traducciones entre ambos idiomas.
- Procesamiento de imagenes con el proyector multimodal: tareas de descripcion o analisis de imagenes combinadas con texto, usando los archivos mmproj incluidos.
- Prototipado de investigacion en NLP persa: al ser un research-preview con licencia Apache 2.0, es util para experimentacion academica en modelos de tamano medio para persa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 4,7 GB (Q8_0) para los pesos; el f16 ocupa 8,8 GB. Anadir aproximadamente 0,5-0,8 GB si se usa el proyector multimodal.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad. En entornos de servidor, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 4 GB o mas de VRAM usando cuantizaciones Q4_K_S o Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (segun tags), y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con transformers o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ferdowsi-4b-v1 (este) | 4,33B | No disponible | fa, en | Apache 2.0 | GGUF, safetensors |
| Qwen 3.5 (familia base) | Variable (segun variante) | No disponible | Multiples | Apache 2.0 (segun variante) | Safetensors, GGUF |
| Modelos persa open source de ~4B | No disponible | No disponible | fa, en | Variable | Variable |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa detallada con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Modelo etiquetado como "research-preview": puede no estar maduro para produccion sin evaluacion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en persa e ingles, puede tener sesgos culturales y linguisticos derivados de esos datos.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de idioma: solo persa e ingles; otros idiomas pueden degradar el rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento.
- Cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso general.
- No hay cuantizaciones imatrix/ponderadas disponibles, lo que puede afectar la calidad en cuantizaciones bajas.
- El modo thinking con etiquetas think puede aumentar la latencia y el consumo de tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ferdowsi-4b-v1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ferdowsi-4b-v1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

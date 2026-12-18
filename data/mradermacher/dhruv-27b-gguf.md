# mradermacher/Dhruv-27B-GGUF

## Resumen

Dhruv-27B-GGUF es la version cuantizada en formato GGUF del modelo Dhruv-27B, desarrollado originalmente por vicharai y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 27.009.002.240 parametros (aproximadamente 27 mil millones) orientado a tareas conversacionales y etiquetado para el idioma ingles. La ficha corresponde exclusivamente al repositorio de cuantizaciones, no al modelo original.

La relevancia de esta publicacion radica en que facilita la ejecucion local del modelo mediante llama.cpp y herramientas compatibles con GGUF, ofreciendo un abanico de cuantizaciones desde Q2_K (10,6 GB) hasta Q8_0 (28,8 GB), ademas de suplementos multimodales mmproj en Q8_0 y f16. El modelo base esta sujeto a la licencia Gemma de Google, lo que implica un proceso de aceptacion de licencia en Hugging Face.

El repositorio acumula 306 descargas y 0 likes en el momento de la consulta, con un tamano total de 188,1 GB repartido entre todas las variantes de cuantizacion publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido por el formato de pesos y la libreria transformers) |
| Parametros totales | 27.009.002.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (con suplementos multimodales mmproj) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base vicharai/Dhruv-27B en la informacion proporcionada. Los metadatos del Hub indican que el modelo original se distribuye con la libreria transformers y que la cuantizacion se ha realizado con el formato GGUF, lo que sugiere una arquitectura transformer estandar compatible con llama.cpp. El numero total de parametros (27.009.002.240) es consistente con un modelo denso de aproximadamente 27B, sin indicios de arquitectura MoE.

Tampoco se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La presencia de archivos mmproj (multi-modal supplement) sugiere que el modelo base incorpora capacidades multimodales, probablemente vision, aunque no se detalla el tipo de modalidad ni el codificador visual empleado. La cuantizacion se ha realizado en dos variantes: cuantizaciones estaticas (este repositorio) y cuantizaciones ponderadas/imatrix en el repositorio hermano Dhruv-27B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Capacidades multimodales inferidas por la presencia de archivos mmproj (suplemento multimodal en Q8_0 y f16), aunque no se especifica que modalidades cubre.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue mediante APIs compatibles con el formato de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_S (15,8 GB) y Q4_K_M (16,6 GB), el modelo puede ejecutarse en GPUs consumer de gama alta con 16-24 GB de VRAM mediante llama.cpp, permitiendo prototipado y pruebas sin depender de la nube.
- Asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y soporta el idioma ingles, por lo que es adecuado para chatbots de atencion al usuario en ese idioma desplegados en infraestructura propia.
- Despliegue en servidores con GPU de datacenter: la variante Q8_0 (28,8 GB) o Q6_K (22,3 GB) permite servir el modelo con mayor fidelidad en GPUs como A100 40GB, H100 o RTX 4090 (con Q4/Q5), usando servidores compatibles con GGUF como llama.cpp server o vLLM con soporte GGUF.
- Procesamiento multimodal en local: los archivos mmproj-Q8_0 (0,7 GB) y mmproj-f16 (1,0 GB) permiten habilitar las capacidades multimodales del modelo base en entornos llama.cpp, utiles para tareas de descripcion de imagenes o analisis visual si el modelo base las soporta.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite a investigadores medir el impacto de la cuantizacion en perplejidad y calidad de generacion sobre un mismo modelo de 27B.
- Integracion en pipelines de inferencia con endpoints compatibles: la etiqueta "endpoints_compatible" facilita exponer el modelo a traves de APIs estandarizadas para integrarlo en aplicaciones existentes.
- Fine-tuning posterior sobre el modelo cuantizado: aunque no es el flujo habitual, las cuantizaciones Q8_0 y Q6_K sirven como referencia para validar el comportamiento del modelo original antes de invertir en el modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (el tamano del archivo es una cota inferior; hay que anadir KV cache y overhead):
  - Q2_K: 10,6 GB de pesos; ~12-14 GB de VRAM totales.
  - Q3_K_S / Q3_K_M / Q3_K_L: 12,3 / 13,5 / 14,6 GB de pesos; ~14-18 GB de VRAM.
  - IQ4_XS: 15,0 GB de pesos; ~17-19 GB de VRAM.
  - Q4_K_S / Q4_K_M: 15,8 / 16,6 GB de pesos; ~18-21 GB de VRAM.
  - Q5_K_S / Q5_K_M: 18,9 / 19,4 GB de pesos; ~21-24 GB de VRAM.
  - Q6_K: 22,3 GB de pesos; ~24-27 GB de VRAM.
  - Q8_0: 28,8 GB de pesos; ~31-34 GB de VRAM.
- GPU recomendadas: A100 40GB o H100 para Q6_K y Q8_0 con contexto amplio; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y, con margen ajustado, Q6_K; RTX 3090 (24 GB) en el mismo rango; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) para Q3_K_L o IQ4_XS con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB con Q3 o IQ4_XS; en GPUs de 12 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), llama-cpp-python, servidores compatibles con GGUF como llama.cpp server; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Dhruv-27B-GGUF (este) | 27,0B | no disponible | gemma | GGUF | Hugging Face (mradermacher) |
| Gemma 2 27B | 27B | 8K tokens | gemma | safetensors, GGUF (terceros) | Hugging Face (Google) |
| Mistral Small 3 / 24B | ~24B | 32K tokens | Apache 2.0 | safetensors, GGUF | Hugging Face (Mistral) |
| Qwen2.5 32B | 32,5B | 128K tokens | Apache 2.0 (variantes) | safetensors, GGUF | Hugging Face (Alibaba) |

La comparativa se basa en el tamano y la categoria del modelo; no se dispone de datos de rendimiento del modelo Dhruv-27B para establecer comparaciones cuantitativas. La licencia gemma del modelo base es mas restrictiva que Apache 2.0 en terminos de condiciones de uso comercial.

## Limitaciones y advertencias

- La licencia gemma de Google impone condiciones de uso especificas y requiere aceptar la licencia en Hugging Face (proceso de gating); es necesario revisar los terminos antes de un uso comercial.
- El modelo esta etiquetado unicamente para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Al tratarse de una cuantizacion, las variantes de baja precision (Q2_K, Q3_K_S) degradan la calidad de generacion respecto al modelo original; la propia model card advierte que Q3_K_M es de "lower quality".
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar despliegues con conversaciones largas.
- El repositorio tiene un uso muy bajo (306 descargas, 0 likes) y no cuenta con validacion de la comunidad, por lo que conviene evaluar el modelo antes de llevarlo a produccion.
- El tamano total del repositorio (188,1 GB) implica descargar solo la variante necesaria; descargar el repositorio completo es inviable en la mayoria de entornos.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su soporte sin verificacion empirica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dhruv-27B-GGUF
- Modelo base: https://huggingface.co/vicharai/Dhruv-27B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Dhruv-27B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Dhruv-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor: https://www.nethype.de/

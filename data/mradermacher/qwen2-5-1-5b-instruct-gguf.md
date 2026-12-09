# mradermacher/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Qwen2.5-1.5B-Instruct-GGUF es la versión cuantizada en formato GGUF del modelo Qwen2.5-1.5B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de tipo transformer decoder-only con 1.543.714.304 parámetros, disenado para tareas conversacionales y de instrucciones, y empaquetado en múltiples niveles de cuantización para facilitar su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Qwen2.5 en equipos modestos: las cuantizaciones de 4 bits ocupan alrededor de 1 GB, lo que lo hace viable en GPUs de gama baja, CPUs modernas e incluso dispositivos con poca memoria. El modelo base emplea una licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

El repositorio incluye 23 variantes de cuantización (desde Q2_K hasta f16), con tamaños que van de 0,8 GB a 3,2 GB. La model card original no documenta detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha se limita a los datos verificables del repositorio y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_0_4_4, Q4_0_4_8, Q4_0_8_8, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_0, Q5_K_S, Q5_K_M, Q5_1, Q6_K, Q8_0, SOURCE, f16 |
| Idiomas soportados | Ingles (segun la model card); el modelo base Qwen2.5 declara soporte multilingue, pero esta ficha solo confirma ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-1.5B-Instruct original, que emplea una arquitectura transformer decoder-only con 1,5 mil millones de parametros. La model card del repositorio GGUF no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal.

La contribucion de mradermacher consiste en generar cuantizaciones estaticas del modelo base mediante llama.cpp, con una version marcada como `quantize_version: 2` y `output_tensor_quantised: 1`. Ademas, se ofrece un repositorio separado con cuantizaciones ponderadas/imatrix (https://huggingface.co/mradermacher/Qwen2.5-1.5B-Instruct-i1-GGUF), que suelen ofrecer mejor calidad que las cuantizaciones estaticas de tamano similar. Las cuantizaciones IQ (IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL) incorporan mejoras de calidad respecto a sus equivalentes Q, segun las notas incluidas en la model card.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a instrucciones y dialogos multi-turno.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 1,5 mil millones de parametros.
- Generacion de codigo y matematicas a nivel basico, sin datos de benchmarks que lo confirmen en esta ficha.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles; el modelo base Qwen2.5 declara soporte multilingue, pero no se detalla en esta ficha.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: con cuantizaciones Q4_K_M de 1,1 GB, el modelo puede ejecutarse en un portatil con 8 GB de RAM para validar flujos de chat antes de migrar a modelos mayores.
- Despliegue en dispositivos de borde: las variantes Q2_K e IQ3_XS (0,8 GB) permiten inferencia en Raspberry Pi o mini-PCs con poca memoria, utiles para asistentes locales sin conexion.
- Clasificacion y extraccion de informacion en ingles: el modelo puede procesar lotes de textos cortos para tareas de etiquetado o resumen simple, aprovechando su bajo coste de inferencia en CPU.
- Generacion de respuestas en aplicaciones de chat integradas: mediante llama.cpp u Ollama, se puede incrustar en aplicaciones de escritorio o moviles que requieran un modelo local sin dependencia de la nube.
- Educacion y experimentacion: sirve como modelo de referencia para estudiar el efecto de distintas cuantizaciones (Q2_K frente a Q8_0) en la calidad de salida, con diferencias de tamano de 0,8 GB a 1,7 GB.
- Filtrado y moderacion de contenido basica: con la cuantizacion Q5_K_M (1,2 GB) se puede desplegar en un servidor modesto para preclasificar textos antes de enviarlos a un modelo mayor.
- Evaluacion comparativa de pipelines GGUF: el repositorio ofrece 23 variantes, lo que permite medir latencia y throughput en distintos backends (llama.cpp, Ollama) y hardware sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB (Q2_K, IQ3_XS), 1,0-1,1 GB (Q4_K_S, Q4_K_M), 1,2 GB (Q5_K_M), 1,4 GB (Q6_K), 1,7 GB (Q8_0) y 3,2 GB (f16).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones de 4 bits; RTX 3060, RTX 4060, GTX 1660 o superiores para un rendimiento holgado; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM, e incluso en iGPUs y CPUs modernas con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-GGUF (este) | 1.543.714.304 | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | No disponible | Apache 2.0 | safetensors | Hugging Face |
| Qwen2.5-1.5B-Instruct-i1-GGUF (imatrix) | 1.543.714.304 | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Alternativas de ~1,5B en GGUF | No disponible | No disponible | No disponible | GGUF | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles, puede reflejar sesgos culturales y linguisticos de ese dominio.
- Riesgo de alucinacion: presente, como en todos los modelos de lenguaje de este tamano; la capacidad limitada de 1,5 mil millones de parametros aumenta la probabilidad de respuestas incorrectas en tareas complejas.
- Limitaciones de contexto o idioma: la model card solo declara ingles; el contexto maximo no esta documentado en esta ficha. El rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indique si se han realizado cambios.
- Caveats para produccion: las cuantizaciones de 2 y 3 bits (Q2_K, IQ3_XS, Q3_K_S) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior. La model card advierte que Q4_0 es "rapido pero de baja calidad" y que f16 es "excesivo" para este tamano.
- El repositorio ocupa 27,5 GB en total por incluir todas las variantes; descargar solo el archivo GGUF necesario.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen2.5-1.5B-Instruct-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-1.5B-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests

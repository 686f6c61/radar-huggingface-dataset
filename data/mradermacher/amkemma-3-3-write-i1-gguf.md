# mradermacher/AMKemma-3.3-Write-i1-GGUF

## Resumen

AMKemma-3.3-Write-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo AMKemma-3.3-Write, un modelo de lenguaje de aproximadamente 4.647 millones de parametros orientado a tareas de escritura y reescritura de texto. El modelo original (amkkk/AMKemma-3.3-Write) ha sido generado mediante weight-space programming (WSP), una tecnica de ajuste sin gradientes (gradient-free) que modifica los pesos de un modelo base sin necesidad de entrenamiento supervisado tradicional. La cuantizacion corre a cargo de mradermacher, un autor habitual en el ecosistema GGUF.

El modelo se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles. Su relevancia practica radica en que ofrece una amplia gama de cuantizaciones (desde IQ1_S de 2,4 GB hasta Q6_K de 3,9 GB) que permiten ejecutarlo en hardware de consumo, desde portatiles con poca VRAM hasta GPU de gama alta, manteniendo un enfoque especializado en generacion y reescritura de texto.

La ficha se centra en la version cuantizada i1 (imatrix) publicada por mradermacher, que incorpora cuantizaciones ponderadas con matriz de importancia (imatrix) para mejorar la calidad en niveles bajos de bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia del modelo base Gemma; no se detalla la configuracion exacta) |
| Parametros totales | 4.647.450.147 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en formato i1/imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (principal); el modelo base en safetensors/transformers |
| Tamano del repositorio | 73,6 GB (incluye todas las cuantizaciones) |
| Tamano por cuantizacion | Desde 2,4 GB (IQ1_S) hasta 3,9 GB (Q6_K) |

## Arquitectura y entrenamiento

El modelo base AMKemma-3.3-Write se ha obtenido mediante weight-space programming (WSP), una tecnica de ajuste sin gradientes que modifica directamente los pesos de un modelo preentrenado para especializarlo en una tarea concreta (en este caso, escritura y reescritura). Las etiquetas del repositorio indican una herencia de "gemma-4" y del modelo Gemma, lo que sugiere que la arquitectura subyacente es un transformer de la familia Gemma con aproximadamente 4.600 millones de parametros.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion i1 de mradermacher utiliza una matriz de importancia (imatrix) para ponderar la cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes en niveles bajos de bits. El modelo se distribuye tambien en una variante estatica (AMKemma-3.3-Write-GGUF), que incluye los ficheros mmproj para capacidades de vision si el modelo base las soporta.

## Capacidades

- Generacion de texto en ingles con enfoque en tareas de escritura y reescritura.
- Reescritura y mejora de textos: reformulacion, correccion de estilo y adaptacion de tono.
- Conversacion multi-turno (etiqueta "conversational" en el repositorio).
- Capacidad de vision: la model card indica que es un "vision model" y que los ficheros mmproj se encuentran en el repositorio estatico, aunque no se detallan las capacidades visuales concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Reescritura de textos tecnicos y de marketing: el modelo puede tomar un borrador y reformularlo con un tono o estilo especifico, gracias a su especializacion en tareas de writing/rewriting.
- Correccion de estilo en pipelines editoriales: integrado como paso intermedio en un flujo de publicacion para homogeneizar el tono de articulos o documentacion.
- Generacion de borradores de contenido en ingles: produccion de primeros borradores de articulos, correos o descripciones de producto que luego revisa un editor humano.
- Asistente conversacional en ingles para tareas de redaccion: interaccion multi-turno para iterar sobre un texto (pedir cambios, acortar, expandir, cambiar registro).
- Fine-tuning o experimentacion con WSP: al estar bajo Apache 2.0 y en formato GGUF, sirve como base para experimentos de weight-space programming o para cuantizaciones propias usando el fichero imatrix incluido.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (2,5-3,4 GB) permiten ejecutar el modelo en portatiles o equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Procesamiento de documentos con componente visual (si se usa la variante con mmproj): extraccion o descripcion de contenido de imagenes combinado con reescritura de texto asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para cuantizaciones IQ2/IQ3, 4-5 GB para Q4_K_M, y 5-6 GB para Q6_K (el modelo tiene ~4.650 millones de parametros; el peso en disco de cada cuantizacion es un limite inferior de la VRAM necesaria).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM para cuantizaciones Q4/Q5/Q6; las cuantizaciones IQ2/IQ3 pueden ejecutarse incluso en GPUs de 4 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son compatibles directamente con GGUF (requeririan el modelo base en safetensors).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AMKemma-3.3-Write-i1-GGUF | ~4,65 B | No disponible | Apache 2.0 | GGUF | Especializado en writing/rewriting, solo ingles |
| AMKemma-3.3-Write (base) | ~4,65 B | No disponible | Apache 2.0 | safetensors/transformers | Version sin cuantizar del mismo modelo |
| AMKemma-3.3-Write-GGUF (estatico) | ~4,65 B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, incluye mmproj |
| Gemma 2 4B (referencia de familia) | ~4 B | 8K tokens (segun documentacion publica de Gemma 2) | Gemma Terms of Use | safetensors/GGUF | Modelo base de la familia; contexto y licencia distintos |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de un modelo de la familia Gemma y entrenarse solo en ingles, es probable que herede sesgos del modelo base y del corpus en ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como modelo de ~4,6 B especializado en escritura, el riesgo de alucinacion en tareas factuales es relevante.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base Gemma si se combina con componentes de esa familia.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 son de calidad baja (la propia model card las etiqueta como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. El repositorio ocupa 73,6 GB por incluir todas las variantes, por lo que conviene descargar solo el fichero deseado. No hay informacion sobre tool calling ni capacidades de agente, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/AMKemma-3.3-Write-i1-GGUF
- Modelo base: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/AMKemma-3.3-Write-GGUF
- Pagina de resumen del modelo (mradermacher): https://hf.tst.eu/model#AMKemma-3.3-Write-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests

# mradermacher/Literotica-Writer-26B-A4B-SOMPOA-GGUF

## Resumen

Literotica-Writer-26B-A4B-SOMPOA es un modelo de lenguaje de gran tamano especializado en escritura creativa y narrativa conversacional, publicado por el colectivo 26B-Suite. La version aqui documentada es una cuantizacion GGUF estatica realizada por mradermacher sobre los pesos originales del modelo. El identificador "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4 mil millones de parametros activos sobre un total de 25,2 mil millones, si bien la model card no confirma explicitamente este extremo.

El modelo parte de un total de 25.233.142.046 parametros (dato real de los safetensors) y esta orientado a generacion de ficcion y contenido narrativo en ingles. Su nombre indica un ajuste fino sobre una base de 26B destinado a escritura de ficcion adulta o erotica, aunque la informacion disponible no detalla el proceso de entrenamiento ni los datos utilizados.

La relevancia de esta ficha radica en que se trata de una cuantizacion practica de un modelo grande en una familia de cuantizaciones ampliamente utilizada (GGUF) que permite su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. No obstante, la ausencia de model card detallada, benchmarks y licencia explicita limita seriamente su evaluacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador "A4B" sugiere MoE con ~4B activos, no confirmado) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | no disponible (presuntamente ~4B por el sufijo A4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base original) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base 26B-Suite/Literotica-Writer-26B-A4B-SOMPOA. El sufijo "A4B" en el nombre es consistente con una arquitectura de mezcla de expertos (MoE) en la que se activarian aproximadamente 4 mil millones de parametros por token sobre un total de 25,2 mil millones, patron habitual en modelos como Qwen3-30B-A3B o similares, pero la model card no lo confirma. Tampoco se especifica si se trata de un transformer denso, hibrido o de otra familia.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El nombre del modelo indica un ajuste orientado a escritura de ficcion (presumiblemente erotica o adulta, dado el termino "Literotica"), pero no se aporta ninguna descripcion del corpus ni del proceso. La cuantizacion GGUF realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), e incluye un fichero mmproj que sugiere capacidad multimodal en el modelo base, aunque no se detalla su naturaleza.

## Capacidades

- Generacion de texto narrativo y conversacional en ingles, con especializacion presumible en ficcion y escritura creativa.
- Conversacion multi-turno (tag conversational en Hugging Face).
- Posible soporte multimodal: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16, lo que indica que el modelo base incorpora un proyector multimodal (vision u otro), aunque la model card no describe la capacidad.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructuras tipo Inference Endpoints.
- No se confirma soporte de tool calling, function calling, agentes, modo thinking ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Generacion de ficcion por entregas: el modelo puede emplearse para redactar capitulos de narrativa larga en ingles, manteniendo tono y personajes a lo largo de conversaciones multi-turno, si bien la longitud de contexto no esta documentada y debe validarse empiricamente.
- Asistencia a escritores creativos: borradores, reescrituras y continuaciones de escenas con un estilo especializado en ficcion adulta, aprovechando el ajuste fino tematico del modelo base.
- Prototipado de chatbots narrativos: integracion en aplicaciones de rol o storytelling interactivo mediante llama.cpp u Ollama, usando cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y consumo de VRAM.
- Experimentacion en local con hardware de consumo: las cuantizaciones Q2_K a Q4_K_S (10,7-15,6 GB) permiten ejecutar el modelo en GPUs de 16-24 GB, lo que facilita pruebas de investigacion sobre modelos MoE grandes sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un espectro amplio (Q2_K a Q8_0) que permite estudiar la degradacion de calidad en tareas de generacion creativa segun el nivel de cuantizacion.
- Despliegue en endpoints compatibles: gracias al tag endpoints_compatible, puede servirse via APIs compatibles con OpenAI para integrarse en pipelines de generacion de contenido, siempre que se respete la licencia (no disponible) y se filtren los contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero):
  - Q2_K: ~10,7 GB
  - Q3_K_S: ~12,3 GB
  - Q3_K_M: ~13,4 GB
  - Q3_K_L: ~13,9 GB
  - IQ4_XS: ~14,2 GB
  - Q4_K_S: ~15,6 GB
  - Q4_K_M: ~16,9 GB
  - Q5_K_S: ~18,1 GB
  - Q5_K_M: ~19,2 GB
  - Q6_K: ~22,7 GB
  - Q8_0: ~27,0 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K y Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para cuantizaciones Q3-Q4.
- Cabe en GPU de consumo: si, en RTX 3090, 4080, 4090 y equivalentes con cuantizaciones Q2_K a Q5_K_M; Q6_K y Q8_0 requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el tag endpoints_compatible sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles. Al tratarse presumiblemente de un MoE con ~4B activos, el throughput podria ser superior al de un denso de 25B, pero este extremo no esta confirmado ni medido en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion rigurosa. Como referencia estructural, podria compararse con otros MoE de tamano similar (por ejemplo, familias tipo Qwen3-30B-A3B), pero no se dispone de datos verificados de este modelo para sostener la comparacion.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse el modelo base 26B-Suite/Literotica-Writer-26B-A4B-SOMPOA antes de cualquier despliegue productivo.
- Contenido potencialmente adulto: el nombre y la especializacion sugieren generacion de ficcion erotica; requiere moderacion y filtrado en aplicaciones de cara al publico.
- Solo ingles: no se confirma soporte multilingue; el rendimiento en castellano es previsiblemente bajo.
- Longitud de contexto desconocida: no se puede garantizar el manejo de documentos largos ni conversaciones extensas sin validacion empirica.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Sesgos: no documentados; al ser un ajuste tematico sobre datos presumiblemente de ficcion, pueden aparecer sesgos de genero, orientacion o estereotipos propios del corpus.
- Model card minima: la ausencia de documentacion sobre entrenamiento, datos y evaluaciones dificulta la reproducibilidad y la evaluacion de riesgos.
- Cuantizaciones de baja calidad (Q2_K, Q3_K_M): pueden degradar notablemente la coherencia narrativa; se recomienda Q4_K_M o superior para uso real.
- Fecha de creacion futura (2026-12-05): el repositorio presenta metadatos anomalos que conviene verificar antes de confiar en ellos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Literotica-Writer-26B-A4B-SOMPOA-GGUF
- Modelo base: https://huggingface.co/26B-Suite/Literotica-Writer-26B-A4B-SOMPOA
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Literotica-Writer-26B-A4B-SOMPOA-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Literotica-Writer-26B-A4B-SOMPOA-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

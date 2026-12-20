# mradermacher/Affine-I-9B-GGUF

## Resumen

Affine-I-9B-GGUF es la version cuantizada en formato GGUF del modelo Affine-I-9B, desarrollado por affine-sn120 dentro del ecosistema de Bittensor (subnet 120). El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 8,95 mil millones) y esta orientado a tareas de agentes, generacion de codigo, razonamiento y contexto largo. Esta ficha se centra en la version GGUF publicada por mradermacher, que facilita su despliegue en entornos locales y con motores de inferencia compatibles con llama.cpp.

La relevancia de esta publicacion radica en que ofrece una amplia gama de cuantizaciones (desde Q2_K hasta f16, pasando por IQ4_XS y Q8_0) que permiten ejecutar un modelo de casi 9.000 millones de parametros en hardware de consumo, reduciendo el peso de 18 GB en f16 hasta aproximadamente 4 GB en Q2_K. El modelo esta publicado bajo licencia MIT, lo que facilita su uso comercial y su integracion en pipelines de desarrollo.

La informacion disponible no detalla la arquitectura interna, los datos de entrenamiento ni los resultados de benchmarks del modelo base, por lo que varios apartados de esta ficha se limitan a lo que puede inferirse de los metadatos y de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como transformer en los metadatos de la libreria) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiquetada como long-context) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base affine-sn120/Affine-I-9B) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Affine-I-9B. Los metadatos de Hugging Face lo etiquetan con la libreria transformers y el cuantizador indica que se trata de una conversion a GGUF de un modelo original en formato Hugging Face. Los tags del modelo (agent, coding, long-context, reasoning) sugieren que fue entrenado o ajustado para tareas de agentes, programacion, razonamiento y manejo de contextos extensos, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en la informacion disponible es el proceso de cuantizacion estatica realizado por mradermacher, que incluye cuantizaciones de tipo K-quant e IQ-quant, ademas de archivos mmproj (multi-modal supplement) en Q8_0 y f16, lo que sugiere soporte para componentes multimodales en el modelo base, aunque no se detalla su naturaleza. Tambien se menciona la disponibilidad de cuantizaciones ponderadas/imatrix en un repositorio separado (Affine-I-9B-i1-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags conversational y en.
- Razonamiento (tag reasoning), aunque no se detallan modos especificos como thinking mode.
- Generacion de codigo (tag coding).
- Soporte para agentes y flujos multi-paso (tag agent).
- Manejo de contexto largo (tag long-context), sin especificar la longitud exacta.
- Posible soporte multimodal, inferido de la presencia de archivos mmproj en el repositorio GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta explicitamente soporte de tool calling o function calling, aunque el tag agent sugiere capacidades relacionadas.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en entornos de desarrollo (IDE, CLI) para autocompletar codigo, explicar fragmentos o generar tests, aprovechando su orientacion a coding y su despliegue en GGUF con llama.cpp u Ollama en estaciones de trabajo con GPU de consumo.
- Agentes autonomos en pipelines de automatizacion: gracias al tag agent, puede emplearse como nucleo de agentes que ejecutan tareas multi-paso, como consultar APIs o manipular archivos, en entornos donde se requiera control local de los datos.
- Procesamiento de documentos largos: el tag long-context indica que el modelo esta pensado para tareas que requieren ventanas de contexto extensas, como resumen de informes tecnicos o analisis de repositorios de codigo completos.
- Razonamiento asistido en entornos educativos o de investigacion: puede utilizarse para explicar conceptos tecnicos o resolver problemas de logica en ingles, con la ventaja de ejecutarse en hardware modesto gracias a las cuantizaciones Q4_K_S o Q4_K_M (5,5-5,8 GB).
- Prototipado rapido de aplicaciones conversacionales: al estar disponible en GGUF y ser compatible con endpoints, permite montar un chatbot local en cuestion de minutos con Ollama o llama.cpp, sin depender de servicios en la nube.
- Evaluacion de modelos en el ecosistema Bittensor: al pertenecer a la subnet 120, puede servir para probar y comparar el rendimiento de modelos incentivados en dicha red, integrandose en scripts de evaluacion locales.
- Despliegue en entornos con restricciones de conectividad: las cuantizaciones de menor tamano (Q2_K, Q3_K_S) permiten ejecutar el modelo en equipos sin GPU dedicada o con VRAM limitada, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo como referencia aproximada, mas overhead de contexto y KV cache):
  - Q2_K: aproximadamente 4,0 GB.
  - Q3_K_S: aproximadamente 4,4 GB.
  - Q3_K_M: aproximadamente 4,8 GB.
  - Q3_K_L: aproximadamente 5,1 GB.
  - IQ4_XS: aproximadamente 5,4 GB.
  - Q4_K_S: aproximadamente 5,5 GB (recomendado por el autor como rapido).
  - Q4_K_M: aproximadamente 5,8 GB (recomendado por el autor como rapido).
  - Q5_K_S: aproximadamente 6,4 GB.
  - Q5_K_M: aproximadamente 6,6 GB.
  - Q6_K: aproximadamente 7,5 GB (calidad muy buena segun el autor).
  - Q8_0: aproximadamente 9,6 GB (rapido, mejor calidad).
  - f16: aproximadamente 18,0 GB (16 bpw, considerado excesivo por el autor).
  - Archivos mmproj: 0,7 GB (Q8_0) y 1,0 GB (f16), si se usa el componente multimodal.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, las cuantizaciones Q4_K_S y Q4_K_M (5,5-5,8 GB) caben en GPUs de consumo con 8 GB de VRAM o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070); las cuantizaciones Q8_0 y f16 requieren GPUs de 12 GB o mas, o GPUs de datacenter como A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M con GPUs de 6-8 GB de VRAM, y en Q6_K/Q8_0 con GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; el modelo base tambien es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas genericas de tamano similar en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Affine-I-9B-GGUF | aproximadamente 8,95 B | no disponible (tag long-context) | MIT | GGUF | Orientado a agentes, coding y razonamiento; cuantizaciones de 4 a 18 GB |
| Alternativa generica 8B (por ejemplo, Llama 3.1 8B) | 8 B | 128K (segun documentacion publica del modelo) | Licencia propia del modelo | GGUF, safetensors | No disponible en la informacion proporcionada para comparar rendimiento |
| Alternativa generica 9B (por ejemplo, Gemma 2 9B) | 9 B | 8K (segun documentacion publica del modelo) | Licencia propia del modelo | GGUF, safetensors | No disponible en la informacion proporcionada para comparar rendimiento |

No se han proporcionado datos de benchmarks que permitan una comparacion cuantitativa con estos modelos; la tabla solo refleja caracteristicas estructurales conocidas y debe interpretarse con cautela.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta informacion sobre sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de lenguaje de 9B, existe riesgo de generar contenido incorrecto, especialmente en tareas de razonamiento o codigo.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para ingles (tag en); no se garantiza un buen rendimiento en castellano u otros idiomas. La longitud de contexto no esta especificada, aunque el tag long-context sugiere ventanas amplias.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia. Debe verificarse la licencia del modelo base affine-sn120/Affine-I-9B, ya que la model card del cuantizador indica MIT pero no se detalla la del modelo original.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio rapido y de calidad, y Q6_K o Q8_0 para mayor fidelidad. El modelo no ha sido evaluado en benchmarks publicos en la informacion disponible, por lo que su rendimiento real en produccion es incierto. La presencia de archivos mmproj sugiere capacidades multimodales, pero no se documenta su funcionamiento ni requisitos.
- El repositorio ocupa 83,5 GB en total debido a la multitud de cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Affine-I-9B-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Affine-I-9B-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests

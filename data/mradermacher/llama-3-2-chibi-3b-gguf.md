# mradermacher/Llama-3.2-Chibi-3B-GGUF

## Resumen

Llama-3.2-Chibi-3B-GGUF es la distribucion en formato GGUF del modelo AELLM/Llama-3.2-Chibi-3B, un ajuste fino de 3.212.749.888 parametros derivado de Llama 3.2 que AELLM entreno sobre varios conjuntos de datos en japones e ingles (izumi-lab-dpo-45k, Magpie-Tanuki-8B-97k, databricks-dolly-15k-ja y oasst1-89k-ja). mradermacher se encarga de generar las cuantizaciones estaticas para su uso con llama.cpp y derivados.

El modelo esta pensado para inferencia local en equipos modestos: las cuantizaciones van desde 1,5 GB (Q2_K) hasta 6,5 GB (f16), lo que permite ejecutarlo en GPU de consumo e incluso en CPU. Su relevancia practica radica en disponer de un LLM multilingue (en, ja, de, fr, it, pt, hi, es y th) con licencia Llama 3.2, optimizado especialmente para japones mediante conjuntos de datos DPO y conversacionales.

No se dispone de informacion publicada sobre arquitectura interna, ventana de contexto ni resultados de benchmarks en la documentacion disponible; los datos tecnicos de esta ficha proceden principalmente de los metadatos del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.2; detalles internos no disponibles) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (tambien i1 en el repo hermano) |
| Idiomas soportados | en, ja, de, fr, it, pt, hi, es, th |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (repo base en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo deriva de Llama 3.2 y fue ajustado por AELLM. No se dan detalles sobre el numero de capas, dimensiones de atencion ni innovaciones concretas en la documentacion disponible; se trata presumiblemente de un transformer denso estandar de 3.2B parametros, aunque no se confirma de forma explicita. La cuantizacion la realiza mradermacher generando ficheros GGUF estaticos directamente desde el checkpoint de Hugging Face del modelo base (AELLM/Llama-3.2-Chibi-3B).

El ajuste utiliza cuatro datasets: ryota39/izumi-lab-dpo-45k (preferencias en japones), Aratako/Magpie-Tanuki-8B-97k (instrucciones), kunishou/databricks-dolly-15k-ja y kunishou/oasst1-89k-ja. La presencia de un dataset DPO indica que se aplico optimizacion directa por preferencias junto con datos de instruccion supervisada, lo que orienta el modelo hacia respuestas conversacionales alineadas, especialmente en japones. No se han publicado datos de token de entrenamiento, composicion completa ni detalles de RLHF/DPO.

## Capacidades

- Generacion de texto y conversacion multilingue (incluido espanol).
- Ajuste conversacional orientado a japones gracias al datasets DPO y oasst1-ja.
- Instrucciones de proposito general mediante datos Magpie y Dolly.
- Capacidad para ejecutarse en entornos locales con llama.cpp, Ollama y similares.
- Tool calling y function calling: no disponible en la informacion.
- Modo thinking, vision o audio: no disponibles en la informacion.
- Uso como agente o razonamiento multi-paso: no documentado explicitamente.

## Casos de uso

- Asistentes conversacionales locales en japones: el modelo se ha ajustado con datasets DPO y conversacionales en japones, lo que lo hace adecuado para chatbots que atiendan usuarios japoneses en entornos sin acceso a la nube.
- Generacion de texto en espanol en equipos de escritorio: al estar cuantizado en Q4_K_M (2,1 GB) puede ejecutarse en GPU consumer o CPU para tareas de redaccion y resumen de documentos.
- Prototipado rapido de aplicaciones LLM: los multiples niveles de cuantizacion permiten equilibrar calidad y memoria en entornos de desarrollo y CI.
- Chat multilingue embebido en aplicaciones de escritorio o moviles: la ventana de contexto, si bien no esta confirmada, es suficiente para conversaciones cortas en el tamano de modelo dado.
- Aplicaciones de educacion o practica de idiomas: soporte para nueve idiomas con ajuste instructivo de proposito general.
- Evaluacion comparativa de cuantizaciones: util para investigadores que miden degradacion de calidad entre distintos tipos de cuantizacion GGUF (Q2_K frente a Q8_0 y f16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia segun cuantizacion: ~1,5 GB (Q2_K), ~2,0-2,1 GB (Q4_K_S/Q4_K_M, recomendadas), ~2,7 GB (Q6_K), ~3,5 GB (Q8_0), ~6,5 GB (f16).
- Cabe en cualquier GPU consumer actual, desde RTX 3060 hasta RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier servidor compatible con GGUF (vLLM con soporte GGUF experimental). El repo base en transformers permite tambien su uso con la libreria transformers.
- Throughput y latencia estimados: no disponibles en la informacion proporcionada; al ser un modelo de 3.2B cuantizado, la experiencia con llama.cpp en GPU consumer suele superar decenas de tokens por segundo, pero no hay cifras confirmadas aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-Chibi-3B-GGUF | 3.212.749.888 | no disponible | llama3.2 | GGUF | Ajuste en japones e ingles; multilingue (9 idiomas) |
| AELLM/Llama-3.2-Chibi-3B (base) | 3.212.749.888 | no disponible | llama3.2 | safetensors | Version original sin cuantizar |
| Llama 3.2 3B Instruct | 3.21B (aproximado) | 128K (segun datos publicos de Meta, no incluidos en la informacion) | llama3.2 | safetensors | Modelo oficial; esta ficha no dispone de datos de comparativa directa |

No se dispone de comparativas de rendimiento cuantitativas con modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- No hay datos publicados de ventana de contexto, arquitectura detallada ni evaluaciones de calidad.
- Es un ajuste fino muy orientado a japones; la calidad en espanol u otros idiomas declarados no esta evaluada.
- Riesgo de alucinacion habitual en modelos de 3B parametros, especialmente bajo cuantizaciones agresivas (Q2_K, Q3_K_S).
- La licencia llama3.2 impone condiciones de uso comercial: es necesario revisar y aceptar los terminos de la Llama 3.2 Community License antes de desplegar en produccion.
- Las cuantizaciones pequenas (Q2_K, Q3_K_S) reducen notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 29,3 GB por incluir todas las variantes de cuantizacion simultaneamente; hay que descargar solo la variante deseada.
- Riesgo de sesgos heredados de los datasets japoneses e ingleses utilizados en el ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3.2-Chibi-3B-GGUF
- Modelo base: https://huggingface.co/AELLM/Llama-3.2-Chibi-3B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Llama-3.2-Chibi-3B-i1-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#Llama-3.2-Chibi-3B-GGUF
- Peticiones y FAQ de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

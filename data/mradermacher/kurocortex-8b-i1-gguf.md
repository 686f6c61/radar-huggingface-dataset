# mradermacher/KuroCortex-8B-i1-GGUF

## Resumen

KuroCortex-8B-i1-GGUF es la version cuantizada en formato GGUF del modelo KuroCortex-8B, desarrollado por engenho-ai y empaquetada por mradermacher. Se trata de un modelo de lenguaje de 8.190.735.360 parametros (aproximadamente 8,19 mil millones) orientado a tareas de razonamiento y orquestacion, con soporte para portugues (incluido pt-br), ingles y espanol. La licencia es Apache 2.0.

El modelo base pertenece a la linea "Kuro" de engenho-ai y esta etiquetado como un modelo conversacional con capacidades de razonamiento y orquestacion. Esta version concreta del repositorio ofrece un conjunto amplio de cuantizaciones con imatrix (desde IQ1_S de 2,2 GB hasta Q6_K de 6,8 GB), lo que permite desplegarlo en un espectro muy amplio de hardware, desde equipos de gama baja hasta estaciones de trabajo con GPU de consumo.

La relevancia de esta ficha radica en que el repositorio de mradermacher es la via practica para ejecutar KuroCortex-8B en local mediante llama.cpp u Ollama, dado que el modelo original se distribuye en formato transformers. La informacion publica disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 8,19 mil millones de parametros; detalles internos no publicados en la informacion disponible) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | pt (incluido pt-br), en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el numero de parametros y la libreria declarada (transformers), se trata de un transformer decoder-only de aproximadamente 8,19 mil millones de parametros. Las etiquetas del repositorio indican que el modelo esta orientado a razonamiento y orquestacion, lo que sugiere un entrenamiento orientado a tareas de planificacion y descomposicion de problemas, aunque no se especifican los detalles del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La aportacion tecnica de este repositorio concreto es la cuantizacion: mradermacher ha generado cuantizaciones i1 (con fichero imatrix) que mejoran la calidad respecto a las cuantizaciones estaticas equivalentes, especialmente en rangos bajos (IQ1, IQ2, IQ3). El repositorio incluye tambien el fichero imatrix original (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. Existe una version con cuantizaciones estaticas en el repositorio hermano KuroCortex-8B-GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y descomposicion de tareas (segun las etiquetas "reasoning" y "orchestration" del repositorio).
- Soporte multilingue en portugues (incluido brasileno), ingles y espanol.
- Orquestacion de tareas, presumiblemente orientada a encadenar pasos o coordinar subtareas dentro de un flujo mayor.
- No se documenta explicitamente soporte de tool calling, function calling, vision, audio ni modo de pensamiento extendido en la informacion disponible.
- No se documenta explicitamente capacidad de codigo o matematicas mas alla de lo implicito en un modelo de razonamiento.

## Casos de uso

- Asistentes conversacionales en portugues y espanol: el modelo declara soporte nativo de pt, pt-br y es, lo que lo hace adecuado para atencion al cliente o asistentes en esos idiomas sin necesidad de traduccion intermedia.
- Orquestacion de agentes y pipelines: la etiqueta "orchestration" sugiere su uso como planificador que descompone una tarea en subtareas y coordina llamadas a otras herramientas o modelos, aunque el soporte de tool calling no esta documentado explicitamente.
- Razonamiento multi-paso en local: con cuantizaciones de 4,9-6,0 GB (Q4_K_S, Q4_K_M, Q5_K_M) puede ejecutarse en GPU de consumo de 8-12 GB de VRAM, lo que permite desplegar razonamiento en entornos sin conexion.
- Prototipado rapido en entornos con recursos limitados: las cuantizaciones IQ1/IQ2 (2,2-3,2 GB) permiten probar el modelo en portatiles o equipos sin GPU dedicada, a costa de calidad.
- Investigacion sobre cuantizacion: el repositorio incluye el fichero imatrix y multiples variantes, lo que lo convierte en un banco de pruebas para comparar calidad entre tipos de cuantizacion en un modelo de 8B.
- Despliegue en llama.cpp u Ollama: al estar en GGUF, se integra directamente en servidores de inferencia locales y en herramientas de escritorio sin necesidad de convertir pesos.
- Generacion de texto en espanol para tareas generales: con licencia Apache 2.0, puede incorporarse a productos comerciales sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos, sin margen para contexto): IQ1_S ~2,2 GB; IQ2_M ~3,2 GB; IQ3_M ~4,0 GB; IQ4_XS ~4,7 GB; Q4_K_M ~5,1 GB; Q5_K_M ~6,0 GB; Q6_K ~6,8 GB. Anadir margen para KV cache y contexto segun la longitud de contexto configurada.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070 de 12 GB son suficientes; para Q6_K, una RTX 4080/4090 o una GPU de 16 GB o mas. Para despliegues en servidor, A100 o H100 permiten cargar el modelo en FP16/BF16 (aproximadamente 16,4 GB) con amplio margen de contexto.
- Cabe en GPU de consumo: si, en todas las cuantizaciones indicadas, desde tarjetas de 4 GB (IQ1) hasta 8-12 GB (Q4-Q5).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto del modelo base, por lo que la comparativa cuantitativa no puede establecerse con rigor. A continuacion se ofrece una comparacion estructural con alternativas de tamano similar:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KuroCortex-8B-i1-GGUF | 8,19B | no disponible | Apache 2.0 | GGUF (i1/imatrix) | Enfoque en razonamiento y orquestacion; pt/en/es |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community | safetensors, GGUF | Amplia adopcion, ecosistema maduro |
| Qwen2.5 7B | 7,62B | 128K | Apache 2.0 | safetensors, GGUF | Multilingue amplio, buen rendimiento en codigo y matematicas |
| Mistral 7B | 7,24B | 32K | Apache 2.0 | safetensors, GGUF | Referencia de 7B con licencia permisiva |

La comparacion de rendimiento real con estos modelos no puede realizarse sin datos de benchmarks publicados para KuroCortex-8B.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que el rendimiento real del modelo no esta verificado de forma independiente.
- No se documenta la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- No se especifican los datos de entrenamiento, lo que impide evaluar sesgos conocidos; cabe asumir los sesgos habituales de los corpus web multilingues.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en cuantizaciones muy bajas (IQ1, IQ2), donde la calidad se degrada de forma notable.
- El soporte de tool calling y de agentes no esta documentado explicitamente; la etiqueta "orchestration" no garantiza una API de function calling compatible con OpenAI.
- La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero conviene verificar la licencia del modelo base en su repositorio original por si hubiera terminos adicionales.
- Las cuantizaciones i1 con imatrix mejoran la calidad respecto a las estaticas, pero siguen siendo perdidas; para produccion se recomienda Q4_K_M o superior.
- El modelo esta orientado principalmente a portugues, ingles y espanol; su rendimiento en otros idiomas no esta documentado.
- El repositorio ocupa 96,4 GB en total por incluir todas las variantes; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/KuroCortex-8B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/KuroCortex-8B-GGUF
- Modelo base: https://huggingface.co/engenho-ai/KuroCortex-8B
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#KuroCortex-8B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

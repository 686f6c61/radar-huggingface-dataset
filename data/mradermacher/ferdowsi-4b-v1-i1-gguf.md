# mradermacher/ferdowsi-4b-v1-i1-GGUF

## Resumen

ferdowsi-4b-v1-i1-GGUF es la version cuantizada en formato GGUF del modelo ferdowsi-4b-v1, desarrollado por ClueyLabs y distribuida por el usuario mradermacher. Se trata de un modelo bilingue persa-ingles de aproximadamente 4.326 millones de parametros (4,3B) orientado a conversacion, razonamiento con modo thinking y tool calling, publicado como research preview bajo licencia Apache 2.0.

El modelo esta etiquetado como derivado de la familia Qwen3.5 y esta disenado especificamente para cubrir el hueco de modelos open source con buen rendimiento en farsi (persa) sin sacrificar capacidades en ingles. La version que nos ocupa es una cuantizacion con imatrix (pesos ponderados por importancia) que ofrece un abanico muy amplio de niveles de compresion, desde 1,6 GB (IQ1_S) hasta 3,7 GB (Q6_K), lo que permite desplegarlo en hardware muy modesto.

Su relevancia actual radica en combinar tres factores poco frecuentes en modelos de este tamano: soporte nativo de persa, capacidad de tool calling y modo de razonamiento explicito, todo con una licencia permisiva (Apache 2.0) que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun tags del modelo) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (tambien existe repositorio de quants estaticos) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que ferdowsi-4b-v1 deriva de la familia Qwen3.5, lo que sugiere una arquitectura transformer densa de aproximadamente 4,3B de parametros. El modelo esta etiquetado como "research-preview" y "bilingual", con soporte explicito de tool calling y modo thinking (etiquetas think en la model card).

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detalla si emplea innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion distribuida por mradermacher emplea imatrix (matriz de importancia) para mejorar la calidad de los quants de baja precision, lo que es especialmente relevante en niveles IQ1 e IQ2.

## Capacidades

- Generacion de texto conversacional en persa (farsi) e ingles.
- Razonamiento con modo thinking explicito (etiquetas think), segun los tags del modelo.
- Tool calling / function calling, segun los tags "tool-calling" y "endpoints_compatible".
- Capacidades de agente y razonamiento multi-paso, implicitamente soportadas por el modo thinking y el tool calling.
- Capacidades bilingues persa-ingles, con enfasis en farsi.
- El repositorio de quants estaticos menciona que es un "vision model" y que los archivos mmproj (si existen) se encuentran en el repositorio estatico; no obstante, la informacion disponible no detalla capacidades de vision.
- Compatibilidad con vLLM y transformers (segun tags).

## Casos de uso

- Atencion al cliente en persa: el modelo puede gestionar conversaciones multi-turno en farsi con tool calling para consultar sistemas internos (pedidos, estado de cuentas), siendo uno de los pocos modelos open source de 4B con soporte nativo de persa.
- Asistentes de codigo bilingues para desarrolladores iranies: generacion y explicacion de codigo con respuestas en farsi, aprovechando el soporte de tool calling para integrarse en editores o pipelines.
- Agentes de automatizacion de tareas: uso del modo thinking y function calling para descomponer tareas en pasos y ejecutar llamadas a APIs, con la ventaja de un modelo ligero desplegable en local.
- Traduccion y localizacion persa-ingles: traduccion de documentacion tecnica, correos o contenido web entre ambos idiomas, con la ventaja de un modelo de 4B que cabe en GPUs de consumo.
- Procesamiento de documentos en farsi: resumen y extraccion de informacion de textos en persa, con contexto conversacional para refinar resultados.
- Despliegue en entornos con recursos limitados: al disponer de quants desde 1,6 GB, puede ejecutarse en portatiles o servidores sin GPU dedicada mediante llama.cpp u Ollama, por ejemplo para prototipos de chatbots en persa.
- Investigacion en NLP persa: modelo de referencia para experimentos academicos sobre razonamiento y tool calling en lenguas de bajos recursos, gracias a su licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 2-3 GB para quants IQ2/IQ3, 3-4 GB para Q4_K_M (2,9 GB de archivo), y 4-5 GB para Q6_K (3,7 GB de archivo), anadiendo margen para el contexto KV cache.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4070); en GPUs de datacenter (A100, H100) el modelo quedaria muy sobredimensionado en cuanto a memoria, aunque puede servir para servir muchas instancias concurrentes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (via GGUF), vLLM (segun tags del modelo, aunque vLLM suele requerir safetensors o soporte GGUF experimental), y transformers usando el modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ferdowsi-4b-v1 (ClueyLabs) | 4,3B | no disponible | Persa, ingles | Apache 2.0 | safetensors, GGUF |
| Qwen3.5 (familia base) | variable (segun variante) | no disponible | Multilingue | variable segun variante | safetensors, GGUF |
| Gemma 2 2B / 9B | 2B / 9B | no disponible | Multilingue | Gemma license | safetensors, GGUF |
| Llama 3.2 3B | 3B | no disponible | Multilingue | Llama license | safetensors, GGUF |

Nota: no se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia e idiomas. La principal ventaja diferencial de ferdowsi-4b-v1 es su especializacion en persa y su licencia Apache 2.0, mas permisiva que las licencias de Gemma o Llama.

## Limitaciones y advertencias

- Modelo etiquetado como "research-preview": puede presentar comportamientos inestables o menor calidad que versiones estables.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificar en el modelo base.
- Soporte limitado a persa e ingles; el rendimiento en otros idiomas (incluido el castellano) no esta garantizado.
- Los quants de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Aunque la licencia es Apache 2.0, el modelo base es un research preview de ClueyLabs; conviene revisar la model card del modelo base para condiciones adicionales.
- La mencion de "vision model" en la model card de mradermacher no esta confirmada por la informacion disponible; verificar antes de asumir capacidades multimodales.
- No hay datos publicados de benchmarks que permitan validar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio Hugging Face (quants imatrix): https://huggingface.co/mradermacher/ferdowsi-4b-v1-i1-GGUF
- Repositorio de quants estaticos: https://huggingface.co/mradermacher/ferdowsi-4b-v1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Pagina de overview del modelo cuantizado: https://hf.tst.eu/model#ferdowsi-4b-v1-i1-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

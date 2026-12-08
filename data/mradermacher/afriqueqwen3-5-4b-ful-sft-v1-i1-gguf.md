# mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-i1-GGUF

## Resumen

AfriqueQwen3.5-4B-ful-sft-v1-i1-GGUF es la version cuantizada en formato GGUF del modelo SaarAI/AfriqueQwen3.5-4B-ful-sft-v1, un ajuste fino supervisado (SFT) del modelo base Qwen3.5-4B orientado al idioma fula (tambien llamado pulaar o fulfulde, codigo ISO `ff`). El trabajo de cuantizacion lo realiza mradermacher, un perfil habitual en Hugging Face especializado en generar versiones GGUF con y sin imatrix para facilitar el despliegue en llama.cpp y herramientas compatibles.

El modelo resuelve un problema concreto: la escasez de modelos conversacionales con calidad aceptable en una lengua africana de mas de 25 millones de hablantes pero con recursos digitales limitados. El ajuste se ha realizado con el dataset SaarAI/ful-post-training y conserva el soporte para ingles y frances, lo que permite escenarios de traduccion y atencion bilingue o trilingue.

Con 4.205.751.296 parametros totales, el modelo es lo bastante compacto para ejecutarse en GPUs de consumo y en CPU mediante cuantizaciones de 4 bits. Esta ficha describe la version i1 (imatrix) del repositorio GGUF, que incluye 25 variantes de cuantizacion desde IQ1_S hasta Q6_K, con tamanos desde 1,6 GB hasta 3,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B); detalles exactos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en repositorio aparte |
| Idiomas soportados | fula (pulaar/fulfulde, `ff`), ingles (`en`), frances (`fr`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base SaarAI/AfriqueQwen3.5-4B-ful-sft-v1 parte de Qwen3.5-4B, un transformer decoder-only de la familia Qwen. Sobre esa base se aplico un ajuste fino supervisado completo (full fine-tune, no LoRA) mediante llama-factory, segun indican las etiquetas del repositorio. El dataset de entrenamiento es SaarAI/ful-post-training, un corpus de post-entrenamiento orientado al fula. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO posteriores al SFT.

La model card del cuantizador menciona que se trata de un modelo de vision, con posibles ficheros mmproj alojados en el repositorio estatico (mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-GGUF). Esta afirmacion procede del texto del cuantizador y no se ha verificado de forma independiente; conviene contrastarla con la model card del modelo base antes de asumir capacidades multimodales. La cuantizacion i1 emplea ficheros imatrix (proporcionados en el propio repositorio) para mejorar la calidad de las variantes de baja precision, una practica habitual de mradermacher.

## Capacidades

- Generacion de texto conversacional en fula, con soporte secundario de ingles y frances.
- Traduccion y mediacion linguistica entre fula y las lenguas coloniales presentes en el dataset.
- Conversacion multi-turno segun el formato de chat heredado del modelo base (etiquetas de plantilla no verificadas en esta ficha).
- Razonamiento y generacion de codigo heredados de la base Qwen3.5-4B, aunque no se han validado especificamente tras el ajuste en fula.
- Posible soporte de vision segun la nota del cuantizador, pendiente de confirmar en el modelo base.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.

## Casos de uso

- Atencion al cliente en fula: el modelo puede gestionar conversaciones multi-turno en pulaar para servicios publicos o telco en Africa occidental, alli donde los modelos multilingues genericos rinden mal en esta lengua.
- Traduccion fula-frances e ingles-fula: util para ONGs, medios de comunicacion y administraciones que necesitan versiones en fula de comunicados y documentacion.
- Moderacion y clasificacion de contenido en fula: al estar afinado sobre el idioma, puede emplearse para etiquetar textos y comentarios en redes sociales en esta lengua.
- Asistentes educativos: generacion de explicaciones y ejercicios en fula para programas de alfabetizacion o ensenanza bilingue.
- Despliegue en hardware modesto: las cuantizaciones Q4_K_M (2,8 GB) e IQ4_XS (2,7 GB) permiten ejecutar el modelo en portatiles con 8 GB de RAM o GPUs de gama media, algo relevante en entornos con conectividad y presupuesto limitados.
- Investigacion linguistica: generacion de corpus sinteticos y evaluacion de modelos en fula, con la ventaja de una licencia CC-BY-4.0 permisiva para publicacion de resultados.
- Prototipado de chatbots locales: integracion en llama.cpp u Ollama para asistentes sin conexion en zonas con infraestructura de red intermitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 3 GB de pesos mas overhead de contexto; en la practica, 4-5 GB de VRAM o RAM.
- Variantes de 2 bits (IQ2_M, Q2_K): alrededor de 2 GB, aptas para dispositivos con 4 GB de memoria.
- Variante Q6_K: 3,6 GB de pesos, recomendable con al menos 6 GB de VRAM para contexto moderado.
- GPU recomendadas: cualquier GPU con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); en A100/H100 el modelo es sobredimensionado para su tamano y no aprovecha la GPU.
- Cabe en GPUs de consumo: si, practicamente en todas las tarjetas modernas con 6 GB o mas, y en CPU con cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI solo si se convierte el modelo a safetensors o se usa el repositorio base.
- Latencia y throughput: no disponibles; en una RTX 4090 con Q4_K_M cabe esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AfriqueQwen3.5-4B-ful-sft-v1-i1-GGUF | 4,2 B | no disponible | ff, en, fr | cc-by-4.0 | GGUF |
| SaarAI/AfriqueQwen3.5-4B-ful-sft-v1 (base) | 4,2 B | no disponible | ff, en, fr | cc-by-4.0 | safetensors |
| Qwen3.5-4B (modelo original) | ~4 B | no disponible | multilingue amplio | no disponible en esta ficha | safetensors |
| mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-GGUF (estatico) | 4,2 B | no disponible | ff, en, fr | cc-by-4.0 | GGUF estatico |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se ha realizado exclusivamente sobre fula, ingles y frances; el rendimiento en otras lenguas puede degradarse respecto al modelo base.
- No hay benchmarks publicados que permitan estimar la calidad real del ajuste en fula; conviene evaluar antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de 4 B, especialmente en tareas de conocimiento factual.
- La afirmacion de que es un modelo de vision procede del cuantizador y no esta confirmada; verificar en el modelo base antes de asumir esa capacidad.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene revisar tambien la licencia del modelo base Qwen3.5-4B, que puede imponer condiciones adicionales.
- Las cuantizaciones por debajo de Q3 pierden calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 54,3 GB porque incluye todas las variantes; descargar solo el fichero GGUF necesario.
- El modelo no registra likes ni pipeline declarado, lo que sugiere poca validacion comunitaria; tratar con cautela.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-GGUF
- Modelo base: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-ful-sft-v1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#AfriqueQwen3.5-4B-ful-sft-v1-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/SaarAI/ful-post-training
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

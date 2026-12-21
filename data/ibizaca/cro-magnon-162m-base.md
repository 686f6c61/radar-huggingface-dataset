# ibizaca/cro-magnon-162m-base

## Resumen

cro-magnon-162m-base es un modelo de lenguaje de 162,4 millones de parametros, tipo decoder-only transformer con arquitectura Qwen3, desarrollado por Ivan Bizaca (usuario `ibizaca` en Hugging Face). Esta entrenado desde cero exclusivamente con texto en croata y se distribuye como modelo base, es decir, sin ajuste por instrucciones: su funcion es continuar texto, no seguir ordenes.

El modelo se entrena sobre 24,7 mil millones de tokens de diez corpus croatas de licencia abierta (crawls web, Wikipedia, actas parlamentarias y legislacion de la UE) tras eliminar duplicados exactos y casi duplicados. Utiliza el tokenizador `cro-bpe-64k`, con un vocabulario de 64.000 tokens, y una ventana de contexto de 4.096 tokens. Un detalle relevante para desarrolladores es que todo el entrenamiento se realizo en una unica GPU de consumo, una AMD Radeon RX 7900 XTX, en aproximadamente 6,5 dias, lo que lo convierte en un caso practico de preentrenamiento de un modelo linguistico pequeno para un idioma de recursos medios.

Su relevancia actual radica en que cubre un hueco poco poblado: modelos pequenos y abiertos especificamente entrenados en croata, con licencia Apache 2.0, que superan en metricas dependientes del tokenizador (bits per byte) a modelos mas grandes como Qwen3-0.6B-Base o Gemma-3-270m en su conjunto de validacion croata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen3) |
| Parametros totales | 162.428.928 (162,4 M; embedding atado a la capa de salida) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (2.048 durante la mayor parte del entrenamiento, 4.096 durante el decaimiento de la tasa de aprendizaje) |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Croata (`hr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

Datos adicionales de arquitectura: 18 capas, tamano oculto 768, atencion con 12 cabezas de consulta y 4 cabezas de clave/valor (GQA), tamano de cabeza 64, QK-norm, MLP SwiGLU de 2.048 y vocabulario de 64.000 tokens (`cro-bpe-64k`). Tamano del repositorio: 0,7 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion densa de 18 capas con atencion agrupada por consultas (12 cabezas Q y 4 cabezas KV), normalizacion QK y MLP SwiGLU. El embedding de entrada esta atado a la capa de salida, lo que reduce el numero de parametros efectivos. El tokenizador es propio (`cro-bpe-64k`) y anade el token `<|endoftext|>` al inicio de cada documento, comportamiento que conviene replicar en inferencia.

El entrenamiento consumio 24,7 mil millones de tokens en una sola pasada sobre diez corpus croatas de licencia abierta (CC0, CC-BY, CC-BY-SA, ODC-By y dominio publico), incluidos `HuggingFaceFW/fineweb-2`, `classla/ParlaSpeech-HR` y `coastalcph/multi_eurlex`, tras un proceso de limpieza, filtrado y deduplicacion exacta y casi exacta. La ventana de contexto se amplio de 2.048 a 4.096 tokens durante la fase de decaimiento de la tasa de aprendizaje. No se documenta en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata, por tanto, de un modelo estrictamente base.

## Capacidades

- Generacion y continuacion de texto en croata.
- Modelado de lenguaje y puntuacion por verosimilitud, util para evaluar o filtrar texto croata.
- Razonamiento linguistico basico y conocimiento gramatical del croata, medido en BLiMP-HR con un 83,8 % de acierto.
- Capacidad de responder preguntas de opcion multiple en croata por puntuacion de verosimilitud (HellaSwag-HR, COPA-HR, Belebele, ARC-Easy-HR).
- No dispone de ajuste por instrucciones: no sigue ordenes ni mantiene formatos de chat de forma fiable.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada al croata; no hay datos de transferencia a otros idiomas.

## Casos de uso

- Generacion de texto en croata para aplicaciones editoriales o de contenido: el modelo puede completar parrafos y frases con fluidez linguistica en croata, aunque requiere revision humana por su tendencia a errores factuales.
- Puntuacion y filtrado de corpus croatas: al ser un modelo base, permite calcular la verosimilitud de documentos y detectar texto de baja calidad o fuera de dominio en pipelines de datos.
- Investigacion en preentrenamiento de modelos pequenos: sirve como referencia reproducible de entrenamiento de 162 M de parametros en una sola GPU de consumo, con receta y datos documentados.
- Evaluacion de tecnicas de tokenizacion para croata: el tokenizador `cro-bpe-64k` y las metricas en bits per byte permiten comparar decisiones de tokenizacion frente a modelos multilingues mas grandes.
- Base para ajuste posterior (fine-tuning) en tareas croatas concretas: al ser un modelo base con licencia Apache 2.0, puede adaptarse con SFT o LoRA a clasificacion, resumen o generacion de dominio en croata.
- Experimentos academicos de linguistica computacional en croata: benchmarks como BLiMP-HR o COPA-HR pueden ejecutarse localmente con un modelo de 0,7 GB en reposo.
- Prototipado de asistentes de texto en croata en entornos con recursos limitados: su tamano permite desplegarlo en hardware modesto para pruebas de concepto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Metricas en bits per byte (menor es mejor; independientes del tokenizador). El conjunto de validacion son 18.131 documentos croatas (40 MB) de todas las fuentes de entrenamiento, nunca vistos durante el entrenamiento. WikiText-2-HR es el conjunto de test de WikiText-2 traducido automaticamente al croata.

| Modelo | Parametros | Holdout | WikiText-2-HR |
|---|---|---|---|
| **cro-magnon-162m-base** | 162 M | **0.941** | 1.020 |
| Qwen3-0.6B-Base | 596 M | 1.598 | 1.523 |
| Gemma-3-270m | 268 M | 1.585 | 1.622 |
| EuroLLM-1.7B | 1.66 B | 1.128 | **0.982** |
| concept-memory-140m (solo ingles) | 141.5 M | 2.890 | 2.826 |

Benchmarks de opcion multiple, precision en porcentaje, puntuados por verosimilitud de cada opcion (`acc_norm` por byte de la opcion, salvo `acc` en COPA-HR y BLiMP-HR). El suelo trivial es la mejor puntuacion de una estrategia ciega a la pregunta.

| Modelo | HellaSwag-HR | COPA-HR | Belebele | ARC-Easy-HR | BLiMP-HR |
|---|---|---|---|---|---|
| **cro-magnon-162m-base** | 32.5 | **61.6** | 30.7 | 37.1 | **83.8** |
| Qwen3-0.6B-Base | 31.9 | 52.0 | 34.9 | 32.0 | 66.6 |
| Gemma-3-270m | 29.3 | 48.4 | 30.6 | 30.2 | 67.2 |
| EuroLLM-1.7B | **40.0** | 58.0 | **36.8** | **40.4** | 74.8 |
| concept-memory-140m (solo ingles) | 29.4 | 51.6 | 33.3 | 28.5 | 51.8 |
| azar (chance) | 25.0 | 50.0 | 25.0 | 25.0 | 50.0 |
| suelo trivial | 25.7 | 52.0 | 27.9 | 26.7 | 50.2 |

Los errores estandar son de aproximadamente 0,5 puntos en HellaSwag-HR y BLiMP-HR, 1,0 en ARC-Easy-HR, 1,5 en Belebele y 2,2 en COPA-HR. Los items de benchmark que comparten una secuencia de 13 tokens con los datos de entrenamiento se puntuaron por separado; excluirlos no cambia ninguna puntuacion en mas de 0,3 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 0,65 GB (162,4 M de parametros). Con cuantizacion a 8 bits o 4 bits (no oficial, generada por el usuario) el consumo baja de forma proporcional; en la practica cabe en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: no requiere GPU de datacenter. Una AMD Radeon RX 7900 XTX fue la GPU usada para el entrenamiento completo; para inferencia basta una GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o equivalentes AMD, e incluso CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y en CPU con suficiente RAM.
- Opciones de despliegue: transformers (libreria oficial), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y conversion a GGUF para llama.cpp u Ollama si el usuario la genera (no se publica GGUF oficial).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Holdout (BPB) | WikiText-2-HR (BPB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cro-magnon-162m-base | 162 M | 4.096 | 0.941 | 1.020 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base | 596 M | no disponible en la informacion proporcionada | 1.598 | 1.523 | no disponible en la informacion proporcionada | Hugging Face |
| Gemma-3-270m | 268 M | no disponible en la informacion proporcionada | 1.585 | 1.622 | no disponible en la informacion proporcionada | Hugging Face |
| EuroLLM-1.7B | 1.66 B | no disponible en la informacion proporcionada | 1.128 | 0.982 | no disponible en la informacion proporcionada | Hugging Face |
| concept-memory-140m | 141.5 M | no disponible en la informacion proporcionada | 2.890 | 2.826 | no disponible en la informacion proporcionada | Hugging Face |

En bits per byte sobre el conjunto de validacion croata, cro-magnon-162m-base obtiene el mejor resultado (0.941) pese a ser el segundo modelo mas pequeno de la comparativa. En WikiText-2-HR solo lo supera EuroLLM-1.7B, con diez veces mas parametros. En benchmarks de opcion multiple destaca en COPA-HR (61,6) y BLiMP-HR (83,8), mientras que EuroLLM-1.7B lidera en HellaSwag-HR, Belebele y ARC-Easy-HR.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a ordenes ni mantiene conversaciones; su uso requiere prompts de continuacion o ajuste posterior.
- Riesgo alto de alucinacion: el propio autor advierte que, como cualquier modelo pequeno, genera texto fluido pero a menudo factualmente incorrecto.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con crawls web y actas parlamentarias, es esperable la presencia de sesgos de esas fuentes.
- Limitacion idiomatica: entrenado solo en croata; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera pobre.
- Contexto limitado a 4.096 tokens, insuficiente para tareas de documentos largos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene verificar las licencias de los corpus de entrenamiento (CC0, CC-BY, CC-BY-SA, ODC-By y dominio publico) si se redistribuyen derivados.
- En produccion, requiere un pipeline de validacion humana o filtros posteriores por el riesgo de errores factuales y de repeticion propios de modelos de este tamano.
- El tokenizador exige el prefijo `<|endoftext|>` al inicio de cada entrada; omitirlo puede degradar la calidad de la generacion.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ); cualquier cuantizacion debe generarla el usuario y validar su impacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibizaca/cro-magnon-162m-base
- Tokenizador cro-bpe-64k: https://huggingface.co/ibizaca/cro-bpe-64k
- Repositorio del proyecto: https://github.com/ibizaca/cro-magnon
- Documentacion de datos de entrenamiento: https://github.com/ibizaca/cro-magnon/blob/main/docs/data.md
- Dataset WikiText-2-HR: https://huggingface.co/datasets/ibizaca/wikitext-2-hr
- Dataset ARC-Easy-HR: https://huggingface.co/datasets/ibizaca/arc-easy-hr
- Dataset BLiMP-HR: https://huggingface.co/datasets/ibizaca/blimp-hr
- Dataset HellaSwag-HR (m_hellaswag): https://huggingface.co/datasets/alexandrainst/m_hellaswag
- Dataset COPA-HR: https://huggingface.co/datasets/classla/copa_hr
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset ParlaSpeech-HR: https://huggingface.co/datasets/classla/ParlaSpeech-HR
- Dataset Multi-EurLex: https://huggingface.co/datasets/coastalcph/multi_eurlex

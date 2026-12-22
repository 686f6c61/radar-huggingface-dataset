# mradermacher/EuroLLM1.5-9B-Base-i1-GGUF

## Resumen

EuroLLM1.5-9B-Base-i1-GGUF es la version cuantizada en formato GGUF del modelo base EuroLLM1.5-9B-Base, desarrollado por el proyecto utter-project (consorcio europeo de investigacion en IA). Se trata de un modelo de lenguaje de 9.152.319.488 parametros (aproximadamente 9,15 mil millones) disenado especificamente para cubrir las 24 lenguas oficiales de la Union Europea, ademas de otras lenguas comunitarias y un conjunto amplio de idiomas adicionales que incluye chino, ruso, coreano, japones, arabe e hindi.

La relevancia de este modelo radica en su enfoque en la cobertura linguistica europea: frente a modelos anglocentricos, EuroLLM prioriza el rendimiento en lenguas como espanol, aleman, frances, italiano, portugues, polaco, neerlandes, sueco, checo, griego, hungaro, rumano, fines, ucraniano, esloveno, eslovaco, danes, lituano, leton, estonio, bulgaro, noruego, catalan, croata, irlandes, maltes y gallego. La version aqui presentada es una cuantizacion con imatrix realizada por mradermacher, publicada bajo licencia Apache 2.0, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF.

Al tratarse de un modelo base (no instruct), su uso principal es la continuacion de texto, el fine-tuning y el ajuste posterior para tareas especificas. La cuantizacion i1 (imatrix) ofrece un rango amplio de variantes desde 2,4 GB (IQ1_S) hasta 7,6 GB (Q6_K), lo que facilita su despliegue en GPU de consumo y en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible el detalle exacto de atencion ni capas) |
| Parametros totales | 9.152.319.488 (aproximadamente 9,15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi (35 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base EuroLLM1.5-9B-Base es un transformer decoder-only de aproximadamente 9,15 mil millones de parametros. La informacion disponible no detalla el numero de capas, dimensiones de atencion, tipo de atencion (completa, GQA, sliding window) ni la composicion exacta del dataset de entrenamiento. Tampoco se especifica si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones, aunque el sufijo "Base" indica que se trata de un modelo preentrenado sin ajuste instructivo.

La cuantizacion aqui descrita es una cuantizacion i1 con imatrix (importance matrix) generada por mradermacher a partir del modelo original en Hugging Face (utter-project/EuroLLM1.5-9B-Base). El uso de imatrix permite asignar bits de forma adaptativa segun la importancia de cada tensor, mejorando la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye tambien el fichero imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, sin ajuste instructivo).
- Cobertura multilingue amplia: 24 lenguas oficiales de la UE mas otras lenguas europeas y un conjunto de idiomas internacionales (zh, ru, ko, ja, ar, hi).
- Capacidad de fine-tuning y ajuste posterior para tareas especificas (clasificacion, extraccion, resumen, generacion aumentada).
- No se documenta soporte nativo de tool calling, function calling, agentes o razonamiento multi-paso (al ser un modelo base, estas capacidades dependen del ajuste posterior).
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta vision, audio ni multimodalidad.
- Compatible con endpoints de inferencia (tag endpoints_compatible) y con el ecosistema transformers/llama.cpp.

## Casos de uso

- Fine-tuning para atencion al cliente en lenguas europeas: al ser un modelo base con cobertura de 35 idiomas, se puede ajustar con datos propios para construir un asistente multilingue que responda en la lengua del usuario sin depender de traduccion intermedia.
- Generacion de texto en catalan, gallego, irlandes o maltes: estos idiomas suelen estar infrarrepresentados en modelos generalistas; EuroLLM1.5-9B-Base ofrece una base solida para tareas de redaccion, resumen o clasificacion en lenguas minoritarias europeas.
- Investigacion academica en PLN multilingue: el modelo sirve como base para experimentos de evaluacion comparativa entre lenguas, analisis de sesgos linguisticos o estudio de transferencia entre idiomas europeos.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_XS (5,1 GB) o Q4_K_S (5,4 GB) permiten ejecutar el modelo en GPU de consumo (RTX 3060 12 GB, RTX 4070, etc.) o incluso en CPU con llama.cpp, manteniendo calidad razonable.
- Generacion de codigo y documentacion tecnica multilingue: aunque no es un modelo especializado en codigo, su base de 9B parametros permite tareas de autocompletado y generacion de documentacion en varios idiomas tras un ajuste ligero.
- Prototipado rapido de pipelines de NLP: la disponibilidad de GGUF con llama.cpp y Ollama permite integrar el modelo en prototipos locales sin necesidad de infraestructura GPU dedicada, ideal para pruebas de concepto en entornos de desarrollo.
- Traduccion automatica y parafraseo entre lenguas europeas: el modelo base puede usarse para experimentos de traduccion few-shot o como componente en pipelines de traduccion aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - IQ1_S (2,4 GB): aproximadamente 3-4 GB de VRAM.
  - IQ2_M (3,4 GB): aproximadamente 4-5 GB de VRAM.
  - Q3_K_M (4,7 GB): aproximadamente 5-6 GB de VRAM.
  - IQ4_XS (5,1 GB): aproximadamente 6-7 GB de VRAM.
  - Q4_K_M (5,7 GB): aproximadamente 7-8 GB de VRAM.
  - Q5_K_M (6,6 GB): aproximadamente 8-9 GB de VRAM.
  - Q6_K (7,6 GB): aproximadamente 9-10 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Para cuantizaciones Q4_K_M o superiores se recomienda al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y GPUs con 8 GB o mas para cuantizaciones bajas (IQ3 o inferiores). En GPUs de 6 GB solo caben cuantizaciones IQ1/IQ2 con calidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base original en safetensors puede desplegarse con vLLM, TGI o transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del hardware, la cuantizacion y el backend; en una RTX 4090 con Q4_K_M se espera un throughput del orden de decenas de tokens por segundo, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EuroLLM1.5-9B-Base (este) | 9,15B | no disponible | 35 | Apache 2.0 | GGUF, safetensors |
| Llama 3.1 8B | 8B | 128K | principalmente en, con soporte multilingue limitado | Llama 3.1 Community License | GGUF, safetensors |
| Mistral 7B | 7,3B | 32K | en, fr, es, de, it, pt (principalmente europeos) | Apache 2.0 | GGUF, safetensors |
| Qwen2.5 7B | 7,6B | 128K | 29 idiomas (incluye zh, en, europeos) | Apache 2.0 (mayoria de variantes) | GGUF, safetensors |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. La principal ventaja diferencial de EuroLLM1.5-9B-Base es su cobertura explicita de las 24 lenguas oficiales de la UE, incluyendo lenguas minoritarias como irlandes, maltes, gallego o catalan, que no suelen estar cubiertas en modelos generalistas del mismo tamano.

## Limitaciones y advertencias

- Al ser un modelo base (no instruct), no esta alineado para seguir instrucciones ni para conversar; requiere fine-tuning o ajuste instructivo para tareas de asistente.
- No se documenta la longitud de contexto; se desconoce si soporta ventanas largas (32K, 128K) o solo 4K/8K, lo que limita su uso en tareas que requieran contexto extenso.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 9B parametros, especialmente en tareas de hechos verificables.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse con datos web multilingues es probable que herede sesgos de genero, nacionalidad y estereotipos presentes en las fuentes.
- Las cuantizaciones IQ1 e IQ2 tienen calidad muy reducida (el propio autor las etiqueta como "for the desperate" o "very low quality"); no se recomiendan para produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base original tiene un gate de acceso en Hugging Face (extra_gated_fields) que solicita datos de contacto para feedback; esto no afecta a la licencia de la cuantizacion, pero conviene revisar los terminos del modelo original.
- El repositorio ocupa 106,3 GB en total por incluir todas las variantes de cuantizacion; descargar solo la variante necesaria.
- No se documenta soporte de tool calling ni de agentes; estas capacidades no estan garantizadas sin ajuste posterior.

## Enlaces

- Hugging Face (cuantizacion i1 GGUF): https://huggingface.co/mradermacher/EuroLLM1.5-9B-Base-i1-GGUF
- Modelo base original: https://huggingface.co/utter-project/EuroLLM1.5-9B-Base
- Cuantizaciones estaticas (sin imatrix): https://huggingface.co/mradermacher/EuroLLM1.5-9B-Base-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#EuroLLM1.5-9B-Base-i1-GGUF
- Referencia sobre uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist. (enlace incompleto en la informacion disponible)

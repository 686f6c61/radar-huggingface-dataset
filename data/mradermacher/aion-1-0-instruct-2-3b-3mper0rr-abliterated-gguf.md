# mradermacher/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated, un modelo de lenguaje de 2.288.831.488 parametros (aproximadamente 2,3B) de tipo instruct y conversacional, derivado de una variante "abliterated" (sin censura) del modelo base. El repositorio ha sido generado por mradermacher, un conocido cuantizador de la comunidad, a partir del modelo original publicado por el usuario 3MPER0RR.

El modelo esta orientado a generacion de texto y conversacion multilingue (ingles, aleman, espanol, portugues, italiano, frances, chino y japones segun los metadatos de la model card), con licencia MIT, lo que facilita su uso comercial y su integracion en pipelines de inferencia locales. Su relevancia actual radica en que ofrece una alternativa ligera (2,3B parametros) ejecutable en hardware de consumo, con cuantizaciones que van desde 1,1 GB (Q2_K) hasta 4,7 GB (f16), y con la particularidad de ser una variante "abliterated" que elimina los mecanismos de rechazo del modelo original.

La ficha se centra en el repositorio GGUF, pero conviene senalar que la informacion disponible sobre arquitectura, entrenamiento y benchmarks del modelo base es muy limitada: la model card del repositorio GGUF solo documenta el proceso de cuantizacion y las variantes disponibles, sin detalles tecnicos del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje tipo transformer, inferido por el formato y la libreria transformers) |
| Parametros totales | 2.288.831.488 (aproximadamente 2,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1/imatrix en repositorio separado) |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja (segun metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Por el tamano (2,3B parametros), el formato de pesos (safetensors en el modelo original, GGUF en este repositorio) y la libreria declarada (transformers), se trata de un modelo de lenguaje autoregresivo de tipo transformer, pero no se especifican numero de capas, dimensiones de atencion, mecanismo de atencion (estandar, GQA, etc.) ni funcion de activacion.

Tampoco se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La unica innovacion tecnica destacable que si aparece en los metadatos es la naturaleza "abliterated" del modelo: se trata de una variante obtenida mediante tecnicas de abliteracion, que consisten en identificar y modificar las direcciones de activacion responsables de los comportamientos de rechazo en el modelo original, con el objetivo de eliminar la censura y los filtros de seguridad aprendidos. El repositorio GGUF en si no introduce innovaciones arquitectonicas: es una conversion y cuantizacion estandar realizada por mradermacher con su herramienta de cuantizacion, y se ofrece tambien un repositorio separado con cuantizaciones ponderadas/imatrix (i1-GGUF).

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat/instruct (etiquetas de chat segun el modelo base, no detalladas).
- Capacidades multilingues declaradas para ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Modelo "abliterated": ausencia de los mecanismos de rechazo tipicos del modelo original, lo que permite respuestas sin filtros de seguridad aprendidos.
- Razonamiento y generacion de codigo: no disponible (no se documentan capacidades especificas ni benchmarks).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible (el modelo es text-only segun los tags).
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Asistentes conversacionales locales en espanol: con 2,3B parametros y cuantizaciones Q4_K_M de 1,6 GB, el modelo puede ejecutarse en portatiles o equipos de sobremesa sin GPU dedicada, gestionando conversaciones multi-turno en espanol para tareas de soporte interno o prototipado.
- Generacion de texto creativo sin filtros: la naturaleza abliterated lo hace adecuado para proyectos de escritura creativa, guiones o ficcion donde los filtros de seguridad del modelo original resultan restrictivos, siempre que el usuario asuma la responsabilidad del contenido generado.
- Traduccion y procesamiento multilingue ligero: los ocho idiomas declarados permiten usarlo en tareas de traduccion basica o reescritura entre pares de idiomas (por ejemplo, espanol-portugues o aleman-frances) en entornos con recursos limitados.
- Prototipado rapido de aplicaciones de chat: al estar disponible en GGUF, se integra facilmente con llama.cpp, Ollama o servidores compatibles con la API de OpenAI, lo que permite montar un endpoint de chat en minutos para pruebas de concepto.
- Clasificacion y etiquetado de texto: modelos instruct de 2-3B suelen emplearse para tareas de clasificacion zero-shot o few-shot mediante prompts, como categorizacion de tickets o moderacion de contenido en un entorno controlado.
- Educacion e investigacion sobre abliteracion: el repositorio es util para investigadores que estudian el efecto de la abliteracion en el comportamiento del modelo, comparando las respuestas del modelo abliterated frente al original.
- Inferencia en dispositivos de borde: las cuantizaciones Q2_K (1,1 GB) y Q3_K_S (1,3 GB) permiten desplegar el modelo en Raspberry Pi o mini-PC con 4-8 GB de RAM para tareas de generacion de texto de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF solo documenta las variantes de cuantizacion y su tamano, sin incluir metricas como MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 1,1 GB (Q2_K) y 4,7 GB (f16) solo para los pesos; hay que anadir el espacio para el contexto KV cache, que depende de la longitud de contexto (no disponible). En la practica, Q4_K_M (1,6 GB) requiere aproximadamente 2-3 GB de memoria total con contexto moderado.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4-Q8 con holgura; en GPUs profesionales (A100, H100) el modelo es muy pequeno y quedaria infrautilizado, aunque funciona.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI), servidores compatibles con la API de OpenAI (por ejemplo, llama-cpp-python con servidor), y transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponible (no se publican datos). Por el tamano, en una RTX 4090 con Q4_K_M se espera una generacion muy rapida (decenas de tokens por segundo), pero es una estimacion no verificada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas objetivas frente a alternativas de tamano similar en la categoria de modelos instruct ligeros.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated (este) | 2,3B | no disponible | MIT | Si (Q2_K a f16) | Variante abliterated, 8 idiomas declarados |
| Qwen2.5-3B-Instruct | 3,1B | 32K (segun documentacion publica del modelo) | Apache 2.0 | Si | Modelo de referencia de la comunidad, ampliamente evaluado |
| Llama-3.2-3B-Instruct | 3,2B | 128K (segun documentacion publica del modelo) | Llama 3.2 Community License | Si | Requiere aceptar licencia de Meta |
| Gemma-2-2B-it | 2,6B | 8K (segun documentacion publica del modelo) | Gemma Terms of Use | Si | Restricciones de uso comercial en la licencia |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen solo como referencia orientativa. No hay benchmarks que permitan comparar el rendimiento real del modelo Aion frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un modelo abliterated, es previsible que los sesgos del modelo original se mantengan o incluso se amplifiquen al eliminar los mecanismos de rechazo.
- Riesgo de alucinacion: no cuantificado; en modelos de 2-3B el riesgo de alucinacion es generalmente elevado, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas declarados son ocho, pero no hay evaluaciones de calidad por idioma, y es probable que el rendimiento en espanol, portugues, italiano, frances, chino y japones sea inferior al de ingles.
- Restricciones de licencia: la licencia MIT es permisiva y permite uso comercial, pero el modelo es una variante abliterated de un modelo base cuyo origen y licencia original no se detallan en la informacion disponible; conviene verificar la licencia del modelo base (3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated) antes de usarlo en produccion.
- Caveat importante para produccion: la abliteracion elimina los filtros de seguridad, por lo que el modelo puede generar contenido danino, ilegal o inapropiado; no es adecuado para aplicaciones orientadas al publico sin una capa adicional de moderacion. Ademas, la ausencia de benchmarks y de documentacion tecnica del modelo base dificulta evaluar su calidad frente a alternativas.
- El repositorio tiene 0 likes y 1605 descargas, lo que sugiere una adopcion limitada y poca validacion por parte de la comunidad.
- El tag "microsoft" aparece en los metadatos sin explicacion en la model card; no se puede confirmar la relacion con Microsoft ni el origen real del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated
- Cuantizaciones ponderadas/imatrix (i1-GGUF): https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/

# mradermacher/Percival_01Yamshadow-7B-GGUF

## Resumen

`mradermacher/Percival_01Yamshadow-7B-GGUF` es la distribucion en formato GGUF del modelo fusionado `automerger/Percival_01Yamshadow-7B`, generada por el cuantizador habitual de la comunidad, mradermacher. No se trata de un modelo entrenado desde cero, sino de un merge creado con herramientas de la familia mergekit (en concreto lazymergekit) a partir de modelos preexistentes, y posteriormente convertido a cuantizaciones estaticas GGUF para su uso en inferencia local.

El modelo cuenta con 7.241.732.096 parametros (aproximadamente 7,2 mil millones) y esta etiquetado unicamente para el idioma ingles. Su relevancia practica no esta en innovaciones arquitectonicas —no las documenta la model card— sino en ofrecer una via sencilla de desplegar un merge de 7B en hardware de consumo mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF. La licencia Apache 2.0 y la disponibilidad de cuantizaciones desde Q2_K (2,8 GB) hasta f16 (14,6 GB) facilitan ese despliegue.

El repositorio acumula 387 descargas y 0 likes en el momento de la consulta, y el modelo base es de autoria de `automerger`, un perfil orientado a la generacion automatica de merges comunitarios. La informacion disponible sobre arquitectura interna, datos de entrenamiento y evaluaciones es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del modelo base; no detallada en la model card) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo es un merge generado con mergekit (lazymergekit) y publicado bajo el perfil `automerger`. La model card no documenta los modelos fuente del merge, la tecnica concreta (SLERP, TIES, DARE, etc.) ni los hiperparametros utilizados. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La contribucion de este repositorio concreto es la cuantizacion: mradermacher convierte el modelo base a GGUF con cuantizaciones estaticas (sin imatrix ni weighted quants en el momento de la publicacion, segun su propia nota). El autor menciona en la model card que los quants ponderados o con imatrix podrian no estar disponibles y que pueden solicitarse mediante una discusion comunitaria.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado exclusivamente para el idioma ingles, por lo que su uso fiable se limita a ese idioma.
- Inferencia local en formatos GGUF: compatible con runtimes como llama.cpp, Ollama, LM Studio o servidores basados en llama-cpp-python.
- Conversacion multi-turno: al ser un modelo de 7B con plantilla de chat no documentada, el comportamiento conversacional depende de la plantilla heredada del modelo base (no disponible).
- Razonamiento, codigo, matematicas y otras capacidades especificas: no disponible, no hay documentacion al respecto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo ingles).
- Vision, audio o modo de pensamiento: no disponible.

## Casos de uso

- Inferencia local en portatil o sobremesa con GPU de consumo: la cuantizacion Q4_K_M (4,5 GB) permite ejecutar el modelo en una GPU con 6-8 GB de VRAM mediante llama.cpp u Ollama, util para prototipos personales de generacion de texto en ingles.
- Experimentacion con merges comunitarios: investigadores que estudian el efecto de tecnicas de model merging pueden usar esta distribucion GGUF para comparar rapidamente el comportamiento del merge frente a sus modelos fuente sin depender de GPU de gran tamano.
- Despliegue en entornos con memoria muy limitada: la variante Q2_K (2,8 GB) o Q3_K_S (3,3 GB) permite ejecutar el modelo en CPU o en GPUs antiguas, a costa de degradar la calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce niveles de cuantizacion, lo que permite medir el impacto de la compresion en perplejidad o calidad generativa sobre un mismo modelo base.
- Generacion de texto en ingles para tareas generales de bajo riesgo (borradores, resumenes, reescritura) siempre que se valide la calidad frente a modelos de referencia, dado que no hay benchmarks publicados.
- Base para ajuste fino posterior: el modelo original en formato Hugging Face (`automerger/Percival_01Yamshadow-7B`) puede servir como punto de partida para LoRA o QLoRA en tareas especificas en ingles; esta distribucion GGUF es la adecuada para inferencia, no para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, y no hay datos en la busqueda web proporcionada que permitan comparar su rendimiento con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia, segun cuantizacion (valores aproximados al tamano del fichero mas margen para contexto y KV cache):
  - Q2_K (2,8 GB): en torno a 3-3,5 GB de VRAM.
  - Q3_K_M (3,6 GB): en torno a 4-4,5 GB.
  - Q4_K_M (4,5 GB): en torno a 5-5,5 GB.
  - Q5_K_M (5,2 GB): en torno a 6 GB.
  - Q6_K (6,0 GB): en torno a 7 GB.
  - Q8_0 (7,8 GB): en torno a 9 GB.
  - f16 (14,6 GB): en torno a 15-16 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, tarjetas con 8-16 GB de VRAM como RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070/4080 o RTX 4090 funcionan sin problemas; GPU de datacenter como A100 o H100 no aportan ventaja significativa para un modelo de 7B cuantizado.
- Cabe en GPU de consumo: si, en la mayoria de GPU modernas con 8 GB o mas usando Q4_K_M o Q5_K_M; con Q2_K/Q3_K_S tambien en GPU de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. El propio autor enlaza guias de uso de TheBloke para concatenar ficheros multiparte.
- Latencia y throughput estimados: no disponible, no hay mediciones publicadas.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Como referencia general de categoria, este modelo compite con otros modelos de 7B cuantizados en GGUF de la comunidad (por ejemplo, distribuciones de Mistral 7B o Llama 2 7B de mradermacher o TheBloke), pero no se dispone de datos de rendimiento de `Percival_01Yamshadow-7B` que permitan afirmar comparaciones cuantitativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| mradermacher/Percival_01Yamshadow-7B-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF |
| automerger/Percival_01Yamshadow-7B (base) | 7,24 B | no disponible | Apache 2.0 | Hugging Face |
| Otras distribuciones GGUF de 7B de la comunidad | ~7 B | variable | variable | GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no hay documentacion sobre sesgos; al ser un merge de modelos comunitarios hereda los posibles sesgos y datos de entrenamiento de sus fuentes, que se desconocen.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones de fidelidad, no puede descartarse un nivel alto de alucinacion en tareas factuales.
- Limitacion idiomatica: el modelo esta etiquetado solo para ingles; su uso en castellano no esta soportado oficialmente y la calidad sera previsiblemente baja.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, al ser un merge cuyos modelos fuente no se detallan, conviene verificar la compatibilidad de licencias de dichos modelos antes de un uso comercial serio.
- Plantilla de chat no documentada: no se indica el formato de prompt recomendado, lo que puede provocar respuestas pobres si se usa la plantilla equivocada.
- Cuantizaciones estaticas: el autor indica que no hay quants ponderados ni con imatrix en el momento de la publicacion; las variantes Q2_K y Q3_K_M tienen calidad reducida segun sus propias notas.
- Calidad global incierta: al no existir evaluaciones ni likes ni comentarios, no hay evidencia de la calidad real del merge; no se recomienda su uso en produccion sin evaluacion previa.
- Repositorio grande (63,9 GB en total): descargar todas las cuantizaciones no es necesario; basta con descargar la variante deseada.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Percival_01Yamshadow-7B-GGUF
- Modelo base: https://huggingface.co/automerger/Percival_01Yamshadow-7B
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#Percival_01Yamshadow-7B-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF de TheBloke (referenciada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss

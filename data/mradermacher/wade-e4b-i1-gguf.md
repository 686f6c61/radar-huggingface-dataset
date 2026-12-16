# mradermacher/Wade-E4B-i1-GGUF

## Resumen

Wade-E4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Wade-E4B, desarrollado por automation-bodensee y cuantizado por mradermacher. Se trata de un modelo afinado mediante LoRA sobre una base de la familia Gemma 4 (identificada en las etiquetas como "gemma4"), orientado a tareas de asistente de oficina, gestion de correo electronico y clasificacion de mensajes (mailsort). El modelo esta disenado para un contexto conversacional y multilingue, con soporte declarado para aleman, ingles, frances, espanol, italiano, polaco y neerlandes.

La relevancia de esta publicacion radica en que ofrece una amplia bateria de cuantizaciones con imatrix (desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores. El modelo base se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en flujos de automatizacion empresarial.

El repositorio ocupa 111,0 GB en total debido a la gran cantidad de variantes de cuantizacion incluidas, aunque cada archivo individual es manejable. El modelo cuenta con 6784 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (etiqueta "gemma4"), afinado con LoRA |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | de, en, fr, es, it, pl, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); existe tambien un repositorio de cuantizaciones estaticas |
| Tamano del repo | 111,0 GB (todas las variantes) |
| Tamano por cuantizacion | desde 3,4 GB (IQ1_S) hasta 6,3 GB (Q6_K) |
| Modelo base | automation-bodensee/Wade-E4B |
| Cuantizador | mradermacher |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La informacion disponible indica que Wade-E4B se construye sobre una arquitectura de la familia Gemma 4, segun la etiqueta "gemma4" presente en la model card. El modelo ha sido afinado mediante LoRA (Low-Rank Adaptation) sobre el modelo base automation-bodensee/Wade-E4B, lo que sugiere un proceso de especializacion sobre una base preentrenada en lugar de un entrenamiento desde cero. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las cuantizaciones i1 de mradermacher emplean ficheros imatrix (matrices de importancia) para preservar la calidad de los pesos mas relevantes durante la cuantizacion, lo que permite obtener variantes de baja precision (como IQ2 o IQ3) con una degradacion menor que las cuantizaciones estaticas equivalentes. La model card indica que el modelo es de vision ("This is a vision model"), aunque los ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estaticas (Wade-E4B-GGUF) y no en este repositorio i1.

## Capacidades

- Generacion de texto conversacional y asistencia en tareas de oficina.
- Clasificacion y ordenacion de correo electronico (etiqueta "mailsort") y procesamiento de mensajes.
- Soporte multilingue declarado para aleman, ingles, frances, espanol, italiano, polaco y neerlandes.
- Capacidad de vision, segun la model card (requiere ficheros mmproj del repositorio estatico).
- Uso como asistente de oficina ("office-assistant") en flujos de automatizacion.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Clasificacion automatica de correo entrante: el modelo puede etiquetar y enrutar mensajes por categoria, remitente o prioridad, aprovechando su especializacion en "mailsort" y su soporte multilingue para bandejas con correos en varios idiomas europeos.
- Asistente de oficina en entornos empresariales: redaccion de respuestas, resumenes de hilos de correo y generacion de borradores, desplegado en local mediante llama.cpp u Ollama para mantener la confidencialidad de los datos.
- Automatizacion documental multilingue: extraccion y clasificacion de informacion de documentos en aleman, ingles, frances, espanol, italiano, polaco y neerlandes, usando la variante Q4_K_M (5,4 GB) como equilibrio entre calidad y recursos.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ2/IQ3 (3,6-4,8 GB) permiten ejecutar el modelo en CPU con llama.cpp para tareas de clasificacion de correo en pequenas oficinas.
- Procesamiento de imagenes adjuntas en correo: si se incorporan los ficheros mmproj del repositorio estatico, el modelo puede analizar capturas o documentos escaneados adjuntos en mensajes.
- Integracion en pipelines de automatizacion via API compatible con endpoints: el modelo puede exponerse con servidores compatibles con la API de OpenAI para conectarlo a sistemas de gestion documental o CRM.
- Filtrado y priorizacion de bandejas de entrada en soporte al cliente: clasificacion de tickets y correos por urgencia y tema, con la ventaja de ejecucion local y licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en IQ1_S hasta 6,3 GB en Q6_K, mas el overhead de contexto y del runtime (el modelo completo en Q4_K_M ocupa 5,4 GB).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones validas segun el tamano de cuantizacion elegido.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM usando cuantizaciones IQ3/Q4; las variantes IQ1/IQ2 (3,4-3,9 GB) pueden ejecutarse en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints; el formato GGUF es compatible con estas herramientas. No se indica soporte explicito de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponible.
- Nota: la model card advierte que es un modelo de vision; para usar esa capacidad se necesitan los ficheros mmproj del repositorio estatico Wade-E4B-GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wade-E4B-i1-GGUF | no disponible (base Gemma 4) | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF con 24 cuantizaciones i1 |
| Wade-E4B-GGUF (estaticas) | no disponible (base Gemma 4) | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF estatico, incluye mmproj |
| Wade-E4B (original) | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | transformers, LoRA sobre Gemma 4 |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas concretas no esta verificado.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los ficheros de pesos.
- La longitud de contexto no esta documentada; no se debe asumir una ventana concreta en produccion.
- El modelo esta especializado en tareas de correo y oficina; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: no cuantificado; al ser un modelo afinado con LoRA sobre una base, puede heredar sesgos y errores de la base Gemma 4.
- La capacidad de vision requiere ficheros mmproj adicionales del repositorio estatico; sin ellos, el modelo funciona solo como modelo de texto.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan la calidad; la model card recomienda Q4_K_M como opcion rapida y recomendada, y Q4_K_S como optima en relacion tamano/velocidad/calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base Gemma 4 subyacente, que no se detallan en la informacion disponible.
- El repositorio completo ocupa 111,0 GB; descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Wade-E4B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Wade-E4B-GGUF
- Modelo base: https://huggingface.co/automation-bodensee/Wade-E4B
- Pagina de resumen y descargas: https://hf.tst.eu/model#Wade-E4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests

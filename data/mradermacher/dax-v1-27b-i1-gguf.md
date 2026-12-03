# mradermacher/DAX-v1-27B-i1-GGUF

## Resumen

DAX-v1-27B es un modelo de lenguaje de 27.320.697.856 par\u00e1metros (aproximadamente 27,3 mil millones) desarrollado por DAXZEIT y etiquetado por sus autores como un modelo orientado a edici\u00f3n de pesos (weight-editing) e interpretabilidad. La ficha que nos ocupa no es el modelo original, sino la colecci\u00f3n de cuantizaciones GGUF con imatrix generadas por mradermacher a partir de los pesos originales publicados en DAXZEIT/DAX-v1-27B. Esta versi\u00f3n cuantizada est\u00e1 pensada para su uso con llama.cpp y herramientas compatibles, y su prop\u00f3sito principal es facilitar la ejecuci\u00f3n local del modelo en hardware de consumo.

El modelo base se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y declara \u00fanicamente el idioma ingl\u00e9s en su model card. La model card del repositorio cuantizado es pr\u00e1cticamente un README de cuantizaci\u00f3n: no aporta detalles sobre la arquitectura interna, los datos de entrenamiento ni las capacidades del modelo original, m\u00e1s all\u00e1 de la etiqueta "conversational" y la menci\u00f3n de que se trata de un modelo de visi\u00f3n (vision model) con posibles archivos mmproj en el repositorio est\u00e1tico.

La relevancia de esta ficha es doble: por un lado, permite a desarrolladores e investigadores descargar y ejecutar un modelo de 27B en local con cuantizaciones que van desde 11,3 GB (i1-Q2_K) hasta 22,5 GB (i1-Q6_K); por otro, conviene se\u00f1alar que la informaci\u00f3n p\u00fablica disponible sobre el modelo base es muy limitada, por lo que muchas de las especificaciones t\u00e9cnicas habituales (contexto, arquitectura, benchmarks) no est\u00e1n confirmadas en la documentaci\u00f3n proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 27,3B; probable transformer, sin confirmar) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); versiones est\u00e1ticas en repositorio aparte |
| Idiomas soportados | ingl\u00e9s (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

No se dispone de informaci\u00f3n p\u00fablica en la documentaci\u00f3n proporcionada sobre la arquitectura interna del modelo base DAX-v1-27B. El n\u00famero de par\u00e1metros (27,3B) es compatible con un transformer denso de escala 27B, pero no se confirma si emplea atenci\u00f3n est\u00e1ndar, atenci\u00f3n lineal, arquitectura h\u00edbrida o mezcla de expertos. Tampoco se detallan el n\u00famero de tokens de entrenamiento, la composici\u00f3n del dataset ni si se aplicaron t\u00e9cnicas de RLHF, DPO o ajuste por instrucciones.

La model card del repositorio cuantizado s\u00f3lo a\u00f1ade dos etiquetas relevantes: "weight-editing" e "interpretability", lo que sugiere que el modelo base est\u00e1 dise\u00f1ado o ha sido modificado mediante t\u00e9cnicas de edici\u00f3n de pesos orientadas a estudios de interpretabilidad. Tambi\u00e9n se indica que es un "vision model", lo que implica que el modelo base podr\u00eda incorporar un codificador visual y que los archivos mmproj (proyecci\u00f3n multimodal) se encuentran en el repositorio est\u00e1tico DAX-v1-27B-GGUF. No hay informaci\u00f3n sobre innovaciones t\u00e9cnicas como decodificaci\u00f3n especulativa o atenci\u00f3n lineal.

## Capacidades

- Generaci\u00f3n de texto conversacional: la etiqueta "conversational" en Hugging Face indica que el modelo est\u00e1 orientado a di\u00e1logo multi-turno.
- Capacidades de visi\u00f3n: la model card lo describe expl\u00edcitamente como "vision model", con archivos mmproj disponibles en el repositorio est\u00e1tico, lo que permitir\u00eda entrada de im\u00e1genes en llama.cpp.
- Edici\u00f3n de pesos e interpretabilidad: etiquetas "weight-editing" e "interpretability" sugieren que el modelo base est\u00e1 pensado para experimentos de an\u00e1lisis interno y modificaci\u00f3n de pesos.
- Soporte de tool calling / function calling: no disponible en la informaci\u00f3n proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informaci\u00f3n proporcionada.
- Capacidades multiling\u00fces: limitadas al ingl\u00e9s seg\u00fan la model card.
- Modo thinking o razonamiento expl\u00edcito: no disponible en la informaci\u00f3n proporcionada.

## Casos de uso

- Ejecuci\u00f3n local de un modelo de 27B en hardware de consumo: con la cuantizaci\u00f3n i1-Q4_K_M (17,1 GB) el modelo puede cargarse en una GPU con 24 GB de VRAM o en configuraciones CPU+GPU con llama.cpp, lo que permite experimentar con un modelo de escala 27B sin depender de la nube.
- Investigaci\u00f3n en interpretabilidad y edici\u00f3n de pesos: las etiquetas del modelo base lo se\u00f1alan como candidato para estudiar c\u00f3mo las modificaciones de pesos afectan al comportamiento, usando las cuantizaciones GGUF para comparar variantes con bajo coste computacional.
- Prototipado de asistentes conversacionales en ingl\u00e9s: la etiqueta "conversational" y la licencia Apache 2.0 permiten integrar el modelo en prototipos de chatbot sin restricciones de uso comercial.
- Experimentaci\u00f3n multimodal con entrada de im\u00e1genes: si se descargan los archivos mmproj del repositorio est\u00e1tico, el modelo puede emplearse en tareas de descripci\u00f3n de im\u00e1genes o VQA en local mediante llama.cpp.
- Evaluaci\u00f3n comparativa de cuantizaciones: el repositorio ofrece 14 variantes con imatrix, lo que permite medir el impacto de la cuantizaci\u00f3n en perplejidad y calidad para un modelo de 27B en tareas concretas.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse \u00edntegramente en local, el modelo es adecuado para procesar datos sensibles sin enviarlos a servicios externos, siempre que se acepte la limitaci\u00f3n al idioma ingl\u00e9s.
- Fine-tuning o experimentos de investigaci\u00f3n sobre el modelo base: los pesos originales en safetensors del repositorio DAXZEIT/DAX-v1-27B pueden usarse como punto de partida, mientras que las cuantizaciones GGUF sirven para inferencia r\u00e1pida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia seg\u00fan cuantizaci\u00f3n: i1-Q2_K ~11,3 GB; i1-IQ3_S ~12,9 GB; i1-Q4_K_S ~15,9 GB; i1-Q4_K_M ~17,1 GB; i1-Q5_K_M ~19,7 GB; i1-Q6_K ~22,5 GB.
- GPU recomendadas: para las cuantizaciones Q4 y superiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite cargar el modelo completo en VRAM. Para Q6_K (22,5 GB) conviene una GPU de 24 GB o superior. Para cuantizaciones Q2/Q3, una GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) podr\u00eda ser suficiente.
- \u00bfCabe en GPU de consumo? S\u00ed: las cuantizaciones i1-Q2_K a i1-Q4_K_M caben en GPUs de 16-24 GB; las de mayor tama\u00f1o requieren 24 GB o m\u00e1s.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y servidores compatibles con la API de OpenAI mediante llama.cpp server. No se indica compatibilidad con vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informaci\u00f3n proporcionada.

## Comparativa con modelos similares

No disponible. La informaci\u00f3n proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparaci\u00f3n rigurosa con alternativas de la misma categor\u00eda.

## Limitaciones y advertencias

- Informaci\u00f3n p\u00fablica muy limitada: la model card del repositorio cuantizado no detalla arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Idioma: s\u00f3lo se declara ingl\u00e9s, por lo que el rendimiento en castellano u otros idiomas no est\u00e1 garantizado.
- Riesgo de alucinaci\u00f3n: no cuantificado en la documentaci\u00f3n; como en cualquier LLM, debe asumirse y mitigarse con verificaci\u00f3n.
- Sesgos: no documentados en la informaci\u00f3n disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original para confirmar que no haya restricciones adicionales no reflejadas en el repositorio cuantizado.
- Modelo orientado a investigaci\u00f3n: las etiquetas "weight-editing" e "interpretability" sugieren que puede tratarse de un modelo experimental m\u00e1s que de un asistente listo para producci\u00f3n.
- Cuantizaciones de baja calidad: i1-Q2_K e i1-Q3_K_S pueden degradar notablemente la calidad; el propio autor recomienda alternativas IQ en varios casos.
- Compatibilidad multimodal: los archivos mmproj est\u00e1n en el repositorio est\u00e1tico, no en este, por lo que hay que descargarlos aparte para usar la visi\u00f3n.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/DAX-v1-27B-i1-GGUF
- Repositorio de cuantizaciones est\u00e1ticas: https://huggingface.co/mradermacher/DAX-v1-27B-GGUF
- Modelo base original: https://huggingface.co/DAXZEIT/DAX-v1-27B
- P\u00e1gina de descargas del cuantizador: https://hf.tst.eu/model#DAX-v1-27B-i1-GGUF
- Solicitudes de cuantizaci\u00f3n y FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gu\u00eda de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- An\u00e1lisis de tipos de cuantizaci\u00f3n de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

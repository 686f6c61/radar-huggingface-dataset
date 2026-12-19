# Aleph-Alpha/Kolibri-1-BF16

## Resumen

Bienenelfe 1 es un modelo de razonamiento de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH y publicado bajo el identificador Aleph-Alpha/Kolibri-1-BF16 en Hugging Face. Cuenta con 78.103.074.560 parametros totales y 3.457.573.120 parametros activos por token, lo que le permite mantener la capacidad de un modelo de gran tamano con un coste computacional por token reducido. Esta orientado especificamente al aleman y al ingles, con una ventana de contexto nativa de 262.144 tokens que se ha validado hasta 1.048.576 tokens.

El modelo incorpora un modo de razonamiento explicito y soporte de tool calling, y esta disenado para despliegues sensibles a la eficiencia de inferencia en contextos largos. Su relevancia actual radica en dos factores: por un lado, cubre la demanda de modelos abiertos con buen rendimiento en aleman, un idioma tradicionalmente infrarrepresentado en el ecosistema open weight; por otro, su licencia Apache 2.0 y su condicion de firmante del codigo de practica GPAI de la UE lo posicionan como una alternativa soberana para organizaciones europeas.

La arquitectura es un transformer MoE de 50 capas con atencion SWA:GQA en proporcion 4:1, 384 expertos por capa (1 compartido y 6 enrutados), y un tokenizador adaptado a la estructura morfologica del aleman. El modelo se publica en bfloat16 con un tamano de repositorio de 156,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 50 capas, atencion SWA:GQA 4:1, 384 expertos por capa (1 compartido, 6 enrutados) |
| Parametros totales | 78.103.074.560 (78B) |
| Parametros activos | 3.457.573.120 (3,46B) por token |
| Longitud de contexto | 1.048.576 tokens validados; 262.144 nativos (recomendado <=262.144) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |
| Precision de publicacion | bfloat16 |
| Fecha de lanzamiento | 3 de octubre de 2026 |
| Corte de conocimiento | 18 de junio de 2026 (EN y DE) |
| Modo de razonamiento | Si |
| Tool calling | Si |
| Tamano del repositorio | 156,2 GB |
| Descargas / likes en el Hub | 3.235 / 71 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 50 capas que combina atencion de ventana deslizante (SWA) y atencion con query agrupada (GQA) en una proporcion 4:1: la mayoria de las capas atienden solo al texto cercano y una minoria atiende a todo el contexto, lo que reduce el coste de atencion en secuencias largas. Cada capa dispone de 384 expertos, con 1 experto compartido y 6 enrutados por token. El entrenamiento empleo Muon y Exact Quantile Balancing. Un detalle tecnico relevante es que la codificacion posicional se aplica unicamente en las capas de ventana deslizante, de modo que el contexto puede extenderse mas alla de la longitud nativa sin escalado de posiciones, en principio a longitudes arbitrarias.

El preentrenamiento uso 20 billones (20T) de tokens de un corpus bilingue filtrado compuesto aproximadamente por un 62,5% de ingles, un 23,9% de aleman y un 13,6% de codigo, combinando datos web curados, reescrituras y traducciones sinteticas y fuentes de alta calidad. A esto se sumaron 3,44T de tokens en mid-training y 201B en la fase de extension de contexto largo. Las secuencias de entrenamiento fueron de 16.384 tokens en preentrenamiento, 65.536 en mid-training y 262.144 en la fase final de contexto largo. El postentrenamiento incluyo SFT con datos bilingues filtrados (open source y sinteticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones.

En cuanto a recursos de computo, el preentrenamiento se realizo sobre 768 NVIDIA B200 (96 nodos HGX 8xB200) con paralelismo EP8 FSDP16 DP6 durante 21 dias (511 horas, 392k GPUh), con un total de 6,4e23 FLOPs. El mid-training requirio 5 dias y 90k GPUh, y la fase de contexto largo 13 horas y 10k GPUh con FSDP128 DP6. El consumo energetico estimado, incluyendo PUE, es de 9,5x10^2 MWh para todas las fases de entrenamiento previo.

## Capacidades

- Generacion de texto en aleman e ingles con calidad nativa en ambos idiomas.
- Modo de razonamiento explicito, activable para tareas que requieren cadenas de pensamiento.
- Razonamiento multi-paso, orientado a tareas complejas de analisis y decision.
- Generacion de codigo, con aproximadamente un 13,6% del corpus de preentrenamiento dedicado a codigo.
- Tool calling y function calling para integracion en orquestadores de APIs.
- Flujos agenticos con multiples pasos y llamadas a herramientas.
- Extraccion estructurada de informacion a partir de documentos.
- Retrieval-augmented generation (RAG) sobre material propio de una organizacion.
- Procesamiento de documentos largos gracias a su ventana de contexto extensible.
- Tokenizador especifico para la estructura de palabras del aleman, sin penalizar el rendimiento en ingles.
- Capacidad de usar informacion posterior a su corte de conocimiento (junio de 2026) a traves de tool use.

## Casos de uso

- Asistentes conversacionales en aleman e ingles: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens (y validado hasta 1.048.576), lo que permite mantener historiales extensos y documentos de referencia en la misma ventana sin truncar informacion.
- Procesamiento de documentos largos en entornos corporativos: contratos, expedientes, informes tecnicos o documentacion normativa pueden procesarse en una sola pasada gracias a la ventana de contexto extendida, con extraccion estructurada de campos y resumenes.
- RAG sobre conocimiento interno: el modelo esta disenado para responder preguntas sobre material propio de una organizacion, combinando recuperacion de fragmentos con generacion y citando evidencia dentro de la ventana de contexto.
- Orquestacion agentica de APIs: el soporte de tool calling y de razonamiento multi-paso permite integrarlo en capas de orquestacion que ejecutan busquedas, llamadas a APIs o codigo, siempre que el sistema llamante valide los resultados.
- Generacion y revision de codigo en pipelines de desarrollo: con un 13,6% de codigo en el corpus de preentrenamiento y soporte de tool calling, puede integrarse en flujos de CI/CD para generar tests, revisar cambios o documentar modulos.
- Soporte a la decision con revision humana: el modelo esta pensado para el lado consultivo, presentando evidencia y borradores de opciones que una persona evalua antes de actuar, no como componente decisor autonomo.
- Herramientas internas de investigacion y conocimiento: busqueda y sintesis sobre repositorios documentales de la organizacion, con salidas estructuradas y trazabilidad de fuentes.
- Atencion al cliente en mercados DACH: su especializacion en aleman, con tokenizador adaptado y entrenamiento bilingue equilibrado, lo hace adecuado para asistencia en aleman con escalado a ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 156 GB en pesos bfloat16.
- Minimo indicado por el autor: 4x A100 80 GB, 4x H100 SXM5, 2x H200, 1x B200 o 1x B300.
- Configuracion recomendada: 4x H100 SXM5, 2x H200, 2x B200 o 1x B300.
- No cabe en GPU de consumo: la huella de 156 GB en BF16 excede la VRAM de cualquier tarjeta consumer actual (RTX 4090 con 24 GB, por ejemplo). No se proporcionan pesos cuantizados en la informacion disponible.
- Opciones de despliegue: la model card indica compatibilidad con transformers y endpoints_compatible; no se detallan otros motores de servicio en la informacion proporcionada.
- Latencia y throughput: no disponibles. El autor recomienda contextos de hasta 262.144 tokens para despliegues sensibles a latencia o throughput y para tareas complejas.
- Nota de eficiencia: al ser MoE con 3,46B parametros activos por token, el coste computacional por token es bajo en relacion con los 78B totales, pero la memoria necesaria es la del modelo completo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se situa en la categoria de MoE abiertos de gran tamano con foco en un par de idiomas y contexto muy largo, pero cualquier comparacion de rendimiento requeriria datos que no estan disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre datos web curados y datos sinteticos, son previsibles los sesgos habituales de ese tipo de corpus.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el autor enfatiza que el modelo debe integrarse con revision humana y que el sistema llamante debe validar los resultados de las herramientas.
- Limitacion de idiomas: solo aleman e ingles. No hay soporte declarado para espanol ni para otros idiomas, lo que limita su uso en entornos multilingues.
- Corte de conocimiento: 18 de junio de 2026 para ambos idiomas; la informacion posterior solo puede obtenerse mediante tool use.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a su politica de uso responsable y es firmante del codigo de practica GPAI de la UE.
- Uso previsto restringido: el modelo no esta pensado para operacion autonoma sin revision; se desaconseja como componente decisor en sistemas de apoyo a la decision.
- Contexto: aunque se valida hasta 1.048.576 tokens, el propio autor recomienda no superar 262.144 tokens en despliegues sensibles a latencia o throughput y en tareas complejas.
- Coste de memoria: los 156 GB en BF16 obligan a infraestructura de multiples GPU de datacenter; no hay en la informacion proporcionada variantes cuantizadas que reduzcan este requisito.
- Sustitucion: la model card marca Aleph-Alpha/Bienenelfe-1.1 como nueva version, por lo que esta version puede quedar obsoleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Kolibri-1-BF16
- Tech report: https://arxiv.org/pdf/2610.31945
- Tech blog: https://aleph-alpha.com/en/blog/bienenelfe-has-landed-a-sovereign-open-weight-model/
- Referencias arXiv adicionales citadas en los tags: arxiv:2512.11614, arxiv:2601.17858
- Codigo de practica GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Nueva version: Aleph-Alpha/Bienenelfe-1.1

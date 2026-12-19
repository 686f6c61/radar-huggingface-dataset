# Aleph-Alpha/Kolibri-1

## Resumen

Kolibri-1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, orientado a razonamiento, generacion de codigo y uso conversacional en aleman e ingles. Con 78.103.074.560 parametros totales y 3.457.573.120 parametros activos por token, activa solo una fraccion pequena de su capacidad en cada paso, lo que reduce el coste de computo por token manteniendo la capacidad de un modelo mucho mayor. Su ventana de contexto nativa es de 262.144 tokens, extensible hasta 1.048.576 tokens sin escalado posicional.

El modelo parte de la base Aleph-Alpha/Bienenelfe-1-BF16 y se distribuye en pesos float8_e4m3fn en bloques de 128x128 con activaciones cuantizadas dinamicamente y cache KV en FP8, mientras que embeddings, LM head, normas y router MoE permanecen en bfloat16. La licencia es Apache 2.0, lo que facilita su integracion en productos comerciales.

Su relevancia actual radica en tres factores: soporte explicito de modo de razonamiento y tool calling, una arquitectura optimizada para contextos largos y eficiencia de inferencia, y un enfoque deliberado en profundidad sobre dos idiomas (aleman e ingles) en lugar de cobertura superficial de muchos. El modelo se publico el 3 de octubre de 2026 y acumula 12.584 descargas y 980 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer de 50 capas, atencion 4:1 SWA:GQA, 384 expertos por capa con 1 compartido y 6 enrutados) |
| Parametros totales | 78.103.074.560 (78B) |
| Parametros activos | 3.457.573.120 por token (3,46B) |
| Longitud de contexto | 1.048.576 tokens validados; 262.144 tokens nativos recomendados |
| Tipos de cuantizacion | FP8 (float8_e4m3fn en bloques 128x128, activaciones cuantizadas dinamicamente, cache KV FP8); embeddings, LM head, normas y router en bfloat16 |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 78,9 GB) |

## Arquitectura y entrenamiento

Kolibri-1 emplea un transformer MoE de 50 capas con atencion 4:1 SWA:GQA (sliding-window attention combinada con grouped-query attention). Cada capa contiene 384 expertos, de los cuales 1 es compartido y 6 son enrutados por token. El entrenamiento utilizo Muon y Exact Quantile Balancing. La codificacion posicional se aplica unicamente en las capas de ventana deslizante, lo que permite extender el contexto mas alla de la longitud nativa sin escalado posicional, en principio de forma arbitraria.

El preentrenamiento se realizo sobre 20T tokens de un corpus bilingue filtrado (aproximadamente 62,5% ingles, 23,9% aleman y 13,6% codigo), combinando datos web curados, reformulaciones y traducciones sinteticas y fuentes de alta calidad. A esto se suman 3,44T tokens en mid-training y 201B tokens en la fase de extension de contexto largo. El postentrenamiento incluyo SFT con datos bilingues filtrados (open source y sinteticos) y RL con un mix amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El cutoff de conocimiento es el 18 de junio de 2026 tanto en ingles como en aleman.

El computo total fue de 6,4e23 FLOPs. El preentrenamiento se ejecuto en 768 NVIDIA B200 (96 nodos HGX 8xB200) con paralelismo EP8 FSDP16 DP6 durante 21 dias (392k GPUh); el mid-training requirio 5 dias y 90k GPUh, y la extension de contexto largo 13 horas y 10k GPUh. El modelo incluye un tokenizador disenado especificamente para la estructura morfologica del aleman.

## Capacidades

- Generacion de texto en aleman e ingles con calidad nativa en ambos idiomas.
- Modo de razonamiento explicito (etiquetas think) para tareas de razonamiento multi-paso.
- Generacion de codigo y procesamiento de codigo estructurado.
- Tool calling y function calling para integracion con APIs y orquestacion de herramientas.
- Razonamiento agentico multi-paso con validacion de resultados por el sistema llamante.
- Procesamiento de documentos largos y recuperacion aumentada (RAG) gracias a la ventana de hasta 1.048.576 tokens.
- Extraccion estructurada de informacion y salidas estructuradas.
- Capacidades conversacionales multi-turno.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en aleman e ingles: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens recomendados, adecuado para soporte interno y atencion al cliente donde se requiere coherencia a lo largo de sesiones largas.
- Procesamiento de documentos extensos: con 1.048.576 tokens validados, puede analizar contratos, expedientes o informes completos en una sola pasada, extrayendo informacion estructurada sin fragmentacion.
- RAG sobre material propio de una organizacion: su combinacion de contexto largo y tool calling permite construir sistemas de pregunta-respuesta sobre bases documentales internas, con el modelo citando y sintetizando evidencia.
- Orquestacion de agentes y APIs: el soporte de tool calling y razonamiento agentico lo hace apto para capas de orquestacion que ejecutan busquedas, llamadas a APIs o codigo, siempre que el sistema llamante valide los resultados.
- Generacion y revision de codigo: puede integrarse en pipelines de desarrollo para generar, explicar o revisar codigo, aprovechando el 13,6% de codigo en el corpus de entrenamiento.
- Sistemas de soporte a la decision: actua en el lado advisory, presentando evidencia y borradores de opciones para que un humano decida, sin operar de forma autonoma.
- Herramientas internas de conocimiento e investigacion: asistentes para equipos que necesitan consultar y resumir documentacion tecnica o normativa en aleman e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la etiqueta eval-results y enlaces a un tech report (arXiv:2610.31945) donde podrian encontrarse, pero los numeros concretos no estan recogidos en la informacion proporcionada.

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 78 GB con pesos FP8.
- Minimo: 2x A100 80 GB, 2x H100 SXM5, 1x H200, 1x B200 o 1x B300.
- Recomendado: 2x H100 SXM5, 2x H200, 1x B200 o 1x B300.
- No cabe en GPU de consumo (RTX 4090, etc.) por el requisito de memoria del modelo completo, ya que el MoE debe residir integramente en memoria aunque solo active 3,46B parametros por token.
- Opciones de despliegue: la model card no detalla frameworks concretos; la libreria indicada es transformers y el modelo es compatible con endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card recomienda contextos de hasta 262.144 tokens para despliegues sensibles a latencia o throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio autor indica que el modelo base es Aleph-Alpha/Bienenelfe-1-BF16 y que existe una version posterior Aleph-Alpha/Bienenelfe-1.1.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre datos web y sinteticos, cabe esperar sesgos propios de esas fuentes.
- Riesgo de alucinacion: no se cuantifica; el modelo esta pensado para uso con revision humana, no para operacion autonoma sin supervision.
- Limitaciones de idioma: solo aleman e ingles; no se garantiza rendimiento en otros idiomas.
- Contexto: aunque se valida hasta 1.048.576 tokens, se recomienda no superar 262.144 tokens para eficiencia de servicio y tareas complejas.
- Licencia: Apache 2.0, sin Acceptable Use Policy adicional (n/a, segun Responsible Use); permite uso comercial.
- Caveat de produccion: el modelo debe residir completo en memoria (aproximadamente 78 GB en FP8) aunque solo active 3,46B parametros por token, lo que encarece el despliegue frente a modelos densos de tamano similar en activos.
- Conocimiento limitado al 18 de junio de 2026; informacion posterior solo puede obtenerse mediante tool use.
- El modelo esta disenado para colaboracion humano-IA y no como componente decisor autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/Aleph-Alpha/Kolibri-1
- Tech report: https://arxiv.org/pdf/2610.31945
- Tech blog: https://aleph-alpha.com/en/blog/bienenelfe-has-landed-a-sovereign-open-weight-model/
- arXiv:2610.31945 (tech report)
- arXiv:2512.11614
- arXiv:2601.17858
- Codigo de practica GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1-BF16

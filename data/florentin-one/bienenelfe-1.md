# florentin-one/Bienenelfe-1

## Resumen

Bienenelfe-1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, orientado a razonamiento explicito y uso conversacional en aleman e ingles. Con 78.103.074.560 parametros totales y solo 3.457.573.120 activos por token, activa aproximadamente un 4,4% de sus pesos en cada paso, lo que reduce el coste computacional por token manteniendo la capacidad de un modelo mucho mayor. Se distribuye bajo licencia Apache 2.0 y se publica como pesos abiertos en formato safetensors y FP8.

El modelo esta disenado para contextos largos: su longitud nativa es de 262.144 tokens, validada hasta 1.048.576 tokens sin escalado posicional, gracias a que la codificacion posicional solo se aplica en las capas de ventana deslizante. Incorpora un modo de razonamiento explicito (etiquetas think) y soporte de tool calling, lo que lo hace adecuado para flujos agenticos y de recuperacion aumentada. Su enfoque bilingue deliberado (aleman e ingles) prioriza profundidad sobre amplitud linguistica.

La relevancia actual del modelo radica en su posicion como propuesta soberana europea de pesos abiertos, alineada con el Codigo de Practicas GPAI de la UE, con un equilibrio poco habitual entre tamano total, parametros activos y eficiencia de inferencia en FP8. Su huella de memoria de aproximadamente 78 GB en FP8 permite desplegarlo en configuraciones de una o dos GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 50 capas, atencion 4:1 SWA:GQA |
| Parametros totales | 78.103.074.560 (78B) |
| Parametros activos | 3.457.573.120 (3,46B) por token |
| Longitud de contexto | 1.048.576 tokens validados; nativa 262.144; recomendado <=262.144 |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) en bloques 128x128 con activaciones cuantizadas dinamicamente y KV cache FP8; embeddings, LM head, norms y router MoE en bfloat16 |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers y endpoints_compatible |

## Arquitectura y entrenamiento

Bienenelfe-1 es un transformer MoE de 50 capas con 384 expertos por capa, de los cuales 1 es compartido y 6 enrutados. Emplea una atencion hibrida 4:1 entre sliding-window attention (SWA) y grouped-query attention (GQA): la mayoria de capas atienden solo al contexto cercano, mientras una minoria atiende a todo el contexto, lo que abarata el coste de contextos largos. El entrenamiento uso Muon como optimizador y Exact Quantile Balancing para el enrutamiento de expertos. La codificacion posicional se aplica unicamente en las capas de ventana deslizante, lo que permite extender el contexto sin escalado posicional.

El preentrenamiento consumio 20T tokens de un corpus bilingue filtrado (aproximadamente 62,5% ingles, 23,9% aleman y 13,6% codigo), combinando web curada, reescrituras y traducciones sinteticas y fuentes de alta calidad. A esto se suman 3,44T tokens de mid-training y 201B tokens para la extension de contexto largo. Las secuencias de preentrenamiento fueron de 16.384 tokens, 65.536 en mid-training y 262.144 en la fase final. El post-entrenamiento incluyo SFT con datos bilingues abiertos y sinteticos, y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El computo total de preentrenamiento fue de 6,4e23 FLOPS sobre 768 NVIDIA B200 (96 nodos HGX 8xB200) durante 21 dias (392k GPUh), con paralelismo EP8 FSDP16 DP6. Incluye un tokenizer adaptado a la estructura morfologica del aleman.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento explicito (etiquetas think).
- Tool calling y function calling para integracion en pipelines y APIs.
- Flujos agenticos y razonamiento multi-paso con validacion externa de resultados.
- Generacion y asistencia de codigo (13,6% del corpus de preentrenamiento es codigo).
- Extraccion estructurada de informacion y salidas estructuradas.
- Procesamiento de documentos largos y RAG sobre contextos de hasta 1.048.576 tokens.
- Capacidades bilingues limitadas a aleman e ingles, con tokenizer optimizado para aleman.
- Inferencia eficiente en FP8 con KV cache cuantizada.

## Casos de uso

- Asistente conversacional bilingue (aleman/ingles): el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana nativa de 262.144 tokens y validada hasta 1.048.576, adecuado para atencion al cliente con historial extenso.
- Procesamiento de documentos largos: analisis y resumen de contratos, informes o expedientes de cientos de miles de tokens en una sola pasada, aprovechando la atencion hibrida SWA/GQA que abarata el coste en contextos largos.
- RAG sobre material propio de una organizacion: recuperacion y sintesis de evidencias con citas, con el modelo actuando como capa de generacion sobre indices documentales internos.
- Orquestacion agentica de APIs: el soporte de tool calling permite que el modelo llame a APIs, ejecute codigo o lance busquedas, siempre que el sistema llamante valide los resultados, segun la model card.
- Asistencia a programacion en produccion: generacion y revision de codigo integrada en pipelines de CI/CD, con salidas estructuradas y validacion posterior.
- Soporte a la decision (lado asesor): el modelo surfacea evidencias y redacta opciones para que un humano decida, sin actuar como componente decisor autonomo.
- Herramientas internas de conocimiento e investigacion: busqueda y sintesis sobre corpus tecnicos bilingues en aleman e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 78 GB en pesos FP8.
- Minimo: 2x A100 80 GB, 2x H100 SXM5, 1x H200, 1x B200 o 1x B300.
- Recomendado: 2x H100 SXM5, 2x H200, 1x B200 o 1x B300.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) por la huella de 78 GB en FP8; requeriria cuantizaciones adicionales no documentadas en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada) y endpoints_compatible; no se detallan otras integraciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles. La model card recomienda contextos <=262.144 tokens para despliegues sensibles a latencia o throughput.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo soporta aleman e ingles; no cubre otros idiomas.
- Riesgo de alucinacion inherente a modelos generativos; la model card exige revision humana antes de actuar sobre las salidas.
- El corte de conocimiento es el 18 de junio de 2026 (EN y DE); la informacion posterior solo puede obtenerse mediante uso de herramientas.
- No esta disenado para operacion autonoma sin supervision: se indica para colaboracion humano-IA y lado asesor en decisiones.
- El coste de memoria es elevado (78 GB en FP8) pese al bajo numero de parametros activos; el modelo completo debe residir en memoria.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la seccion de uso responsable de la model card.
- Existe una version posterior (Aleph-Alpha/Bienenelfe-1.1) indicada en la model card; esta ficha corresponde a la version 1.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de adopcion publica.

## Enlaces

- Hugging Face: https://huggingface.co/florentin-one/Bienenelfe-1
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1-BF16
- Version posterior: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Tech report: https://arxiv.org/pdf/2610.31945
- Tech blog: https://aleph-alpha.com/en/blog/bienenelfe-has-landed-a-sovereign-open-weight-model/
- Codigo de Practicas GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias arXiv adicionales citadas en los tags: arxiv:2512.11614, arxiv:2601.17858

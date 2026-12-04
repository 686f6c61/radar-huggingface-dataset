# nativ-community/granite-docling-v2-500m-bf16

## Resumen

Granite Docling V2 500M es un modelo vision-language especializado en conversion de documentos, desarrollado originalmente por IBM Research dentro de la familia Granite. Su funcion no es la conversacion general, sino transformar imagenes de paginas (PDF renderizado, escaneos) en DocLang, un formato estructurado que preserva texto, disposicion, tablas y formulas matematicas. Esta ficha concreta corresponde a una conversion a BF16 realizada por nativ-community para su ejecucion en Apple silicon mediante MLX.

El modelo parte de ibm-granite/granite-docling-v2-500m y cuenta con 543.529.218 parametros totales, una ventana de contexto de 32.768 tokens y un stack de vision que se mantiene en BF16. El repositorio ocupa 1,1 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que resuelve la digitalizacion estructurada de documentos con un modelo compacto que cabe en hardware de consumo, incluyendo Macs con Apple silicon, y cubre doce idiomas, entre ellos el castellano. No es un modelo de chat: su uso previsto son las tareas documentales definidas en la model card original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base: ibm-granite/granite-docling-v2-500m); pesos convertidos a MLX |
| Parametros totales | 543.529.218 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 (esta version); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en BF16 (libreria MLX); no incluye pesos GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la composicion interna del modelo base. Se sabe que es un modelo image-text-to-text de tipo vision-language, con un stack de vision que en esta exportacion se mantiene en BF16, y que su salida se emite en DocLang, un lenguaje de marcado disenado para representar la estructura documental (texto, layout, tablas y formulas). El checkpoint es de generacion estandar: no incluye los pesos del drafter MTP (multi-token prediction) que, segun la model card, se distribuyen por separado.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card indica que cada exportacion fue recargada y verificada con conversiones de pagina completa y de solo tablas, pero que se trata de comprobaciones funcionales y no de una evaluacion con benchmarks.

## Capacidades

- Conversion de imagenes de pagina a DocLang, preservando texto, disposicion, tablas y formulas.
- Reconocimiento de layout documental (layout-analysis).
- Reconocimiento de tablas, con prompt especifico `<doclang> [<table>]` para extraer solo tablas.
- Reconocimiento de formulas matematicas.
- OCR multilingue en doce idiomas, incluido el castellano.
- Generacion con temperatura 0.0 y hasta 16.384 tokens de salida en el ejemplo de uso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta pensado para tareas documentales concretas, no para conversacion.
- Capacidades especiales: no se documenta modo thinking, audio ni vision mas alla del procesamiento de imagenes de pagina.

## Casos de uso

- Digitalizacion de facturas y albaranes: se renderiza cada PDF a imagen y se solicita `<doclang> [<table>]` para extraer las lineas de detalle en formato estructurado, apropiado por su reconocimiento de tablas y su ventana de 32.768 tokens.
- Conversion de articulos cientificos: el modelo preserva formulas y estructura de secciones, lo que permite reconstruir el documento en DocLang para su posterior indexacion o publicacion.
- Archivado de contratos y documentacion legal: la conversion a DocLang mantiene el layout y los encabezados, util para sistemas de gestion documental que necesitan conservar la jerarquia original.
- Alimentacion de pipelines RAG: al convertir paginas escaneadas en texto estructurado con tablas y formulas intactas, el resultado se puede trocear e indexar con mayor fidelidad que un OCR plano.
- Procesamiento local en Mac: gracias a la exportacion MLX y a sus 543 millones de parametros en BF16 (1,09 GB), se puede ejecutar en Apple silicon sin enviar documentos sensibles a la nube.
- Extraccion de tablas de informes financieros: el prompt de solo tablas permite aislar las tablas de un balance o una cuenta de resultados sin arrastrar el resto del texto.
- Digitalizacion multilingue: al cubrir castellano, aleman, frances, italiano, portugues, neerlandes, polaco, arabe, chino, japones, coreano e ingles, sirve para lotes documentales heterogeneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas son funcionales y no una evaluacion con benchmarks.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB de pesos en BF16, mas el coste de activaciones y del procesador de vision; en la practica se recomienda reservar varios GB adicionales.
- GPU recomendadas: no se especifican; el formato MLX esta orientado a Apple silicon (chips M1 en adelante). Para CUDA habria que usar la version original de IBM en otro framework.
- Cabe en GPU de consumo: si, por tamano; en el ecosistema MLX el requisito es un Mac con Apple silicon con memoria unificada suficiente.
- Opciones de despliegue: MLX-VLM (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan para esta exportacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (esta exportacion MLX) | 543,5 M | 32.768 | Conversion documental a DocLang | Apache 2.0 | Hugging Face, MLX |
| ibm-granite/granite-docling-v2-500m (original) | 543,5 M | 32.768 | Conversion documental a DocLang | Apache 2.0 | Hugging Face |
| Otros modelos de conversion documental | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con alternativas, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- No es un modelo conversacional: la model card advierte de que deben usarse los prompts de tarea documentados en lugar de preguntas abiertas.
- Requiere renderizar las paginas de PDF a imagen antes de la inferencia; no procesa PDF directamente.
- No incluye los pesos del drafter MTP, por lo que no se puede aplicar decodificacion especulativa con esta exportacion.
- Riesgo de alucinacion en tablas y formulas: no se documenta ninguna evaluacion de fidelidad, y la model card solo menciona comprobaciones funcionales.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Limitaciones de idioma: aunque cubre doce idiomas, no se detalla el rendimiento por idioma; el castellano figura en la lista, pero sin metricas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; conviene conservar el aviso de licencia y atribucion.
- Entorno de ejecucion restringido: la exportacion es MLX, pensada para Apple silicon; para otros entornos debe usarse el modelo base original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Repositorio de esta exportacion: https://huggingface.co/nativ-community/granite-docling-v2-500m-bf16
- Modelo base original de IBM: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Tareas y formatos de salida del modelo original: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/

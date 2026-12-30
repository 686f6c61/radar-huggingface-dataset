# mradermacher/ThoxQwen2.5-0.5B-GGUF

## Resumen

ThoxQwen2.5-0.5B-GGUF es la version cuantizada en formato GGUF del modelo ThoxQwen2.5-0.5B, desarrollado por Thox-ai y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 494.032.768 parametros (aproximadamente 0.5B) derivado de la familia Qwen2.5, afinado mediante SFT sobre el dataset Thox-ai/thox-factory-sft-v5 y orientado a despliegue en dispositivo (on-device), entornos edge y flujos local-first.

La relevancia de esta publicacion radica en que ofrece 12 variantes de cuantizacion (desde Q2_K hasta f16) que reducen el peso del modelo a entre 0.4 GB y 1.1 GB, lo que permite ejecutarlo en hardware muy limitado mediante llama.cpp u Ollama. El modelo esta pensado para su integracion en el ecosistema Thox (tags thoxair, thoxos, meshstack) como componente ligero de inferencia local.

La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion. El idioma declarado en la model card es exclusivamente ingles (en), aunque los metadatos del Hub no listan idiomas disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5 (no se detalla configuracion interna) |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (16 bpw); ademas existen quants con imatrix en el repo i1-GGUF |
| Idiomas soportados | Ingles (declarado en la model card); metadatos del Hub: no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base ThoxQwen2.5-0.5B parte de la arquitectura Qwen2.5 con 494 millones de parametros. Segun la model card, ha sido objeto de un ajuste supervisado (SFT) sobre el dataset Thox-ai/thox-factory-sft-v5, y los tags indican que se trata de un modelo "merged" tras la fase de SFT (tag "wave-c2"). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La version publicada por mradermacher es una conversion estatica de los pesos transformers a GGUF mediante llama.cpp (quantize_version 2, convert_type hf, output_tensor_quantised 1). Se ofrecen cuantizaciones estaticas y, en un repositorio separado, cuantizaciones ponderadas con imatrix (formato i1). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Ajuste especifico mediante SFT para tareas de instruccion del dataset thox-factory-sft-v5.
- Ejecucion local en dispositivo (on-device) y en entornos edge.
- Integracion prevista en el stack Thox (thoxair, thoxos, meshstack), segun los tags del repositorio.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistentes conversacionales locales en dispositivos con poca memoria: con cuantizaciones Q4_K_S o Q4_K_M de 0.5 GB, el modelo cabe en moviles, Raspberry Pi o mini-PC y puede gestionar dialogos basicos sin conexion a la nube.
- Clasificacion y enrutado de texto en pipelines edge: por su tamano reducido y su naturaleza conversacional, puede usarse para etiquetar mensajes o decidir rutas en un flujo de datos local antes de enviar consultas complejas a un modelo mayor.
- Prototipado rapido con Ollama o llama.cpp: la disponibilidad de 12 variantes de cuantizacion permite ajustar el equilibrio calidad/tamano durante el desarrollo de aplicaciones sin depender de servicios externos.
- Generacion de respuestas en sistemas de mensajeria embebida (por ejemplo, el stack thoxair/thoxos): el modelo puede integrarse via la API compatible de llama.cpp en clientes ligeros.
- Filtrado y resumen de texto corto en entornos sin GPU: con Q3_K_S o Q2_K (0.4 GB) puede ejecutarse en CPU y realizar tareas de resumen o reescritura de mensajes.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de las cuantizaciones GGUF en un modelo SFT pequeno antes de escalar a modelos mayores.
- Uso educativo y de investigacion sobre modelos SFT de 0.5B: permite experimentar con ajuste fino y despliegue local sin requisitos de hardware elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica impresiones cualitativas genericas sobre las cuantizaciones ("fast, recommended", "very good quality"), sin metricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 0.4 GB (Q2_K/Q3_K_S) y 1.1 GB (f16); con Q4_K_M, aproximadamente 0.5 GB.
- VRAM adicional para contexto y overhead de runtime: no disponible de forma especifica; en la practica depende de la longitud de contexto configurada en llama.cpp.
- GPU recomendadas: no se especifican en la informacion; por tamano, cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) puede ejecutarlo, e incluso CPU sola.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, asi como en CPU y dispositivos ARM.
- Opciones de despliegue: llama.cpp, Ollama (tags incluidos en el repo) y servidores compatibles con GGUF; tambien es posible cargar el modelo base en transformers (formato original).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Idiomas |
|---|---|---|---|---|---|
| ThoxQwen2.5-0.5B-GGUF (este) | 494M | no disponible | Apache 2.0 | GGUF, 12 quants; repo i1 aparte | Ingles |
| Qwen2.5-0.5B (base de referencia) | ~494M | no disponible en la informacion proporcionada | Apache 2.0 | amplia, formatos originales y GGUF de terceros | multilingue segun su model card, no confirmado aqui |
| No se identifican otros modelos comparables en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy pequeno (0.5B): capacidad de razonamiento, conocimiento factual y calidad de codigo limitados en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion elevado para un modelo de esta escala, especialmente en preguntas factuales o tareas abiertas.
- Idioma soportado declarado: solo ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Longitud de contexto no disponible; no conviene asumir ventanas largas sin verificarlo en la configuracion original.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) degradan la calidad; la model card marca Q3_K_M como "lower quality".
- No se documentan capacidades de tool calling ni agentes; no asumirlas en produccion sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base Thox-ai/ThoxQwen2.5-0.5B y la trazabilidad del dataset SFT.
- La model card de esta publicacion es una plantilla generada por el cuantizador (mradermacher) y remite a la ficha del modelo original; la documentacion tecnica completa debe consultarse alli.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThoxQwen2.5-0.5B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B
- Quants con imatrix (i1-GGUF): https://huggingface.co/mradermacher/ThoxQwen2.5-0.5B-i1-GGUF
- Pagina de vista general del modelo (cuantizador): https://hf.tst.eu/model#ThoxQwen2.5-0.5B-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/

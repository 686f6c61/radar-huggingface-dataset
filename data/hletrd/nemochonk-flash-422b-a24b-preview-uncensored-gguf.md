# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo Mistral 5 Flash Preview (familia NemoChonk), publicado por el usuario hletrd. El modelo base, desarrollado por Mistral AI en pretraining conjunto con NVIDIA a traves de la Nemotron Coalition, es un transformer de mezcla de expertos (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, con una ventana de contexto de 1 millon de tokens.

Esta variante concreta aplica una modificacion "abliterated" (eliminacion de la direccion de rechazo) sobre el modelo base y la distribuye en cinco niveles de cuantizacion GGUF, desde MXFP4_MOE (233,34 GB) hasta IQ1_S (91,70 GB). El objetivo es permitir la ejecucion del modelo en hosts con memoria limitada mediante llama.cpp, manteniendo intactos los expertos enrutados en MXFP4.

Su relevancia radica en que ofrece una via practica de desplegar un modelo frontera de 422B con capacidades agenticas y de codigo en infraestructura local o privada, aunque el tamano del repositorio (1128,7 GB) y los requisitos de memoria lo sitúan fuera del alcance de GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) hibrida GDN + DSA, segun llama.cpp |
| Parametros totales | 422,1B (422.234.747.987 en metadatos del Hub) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens (modelo base); ejemplo de uso con -c 32768 |
| Tipos de cuantizacion | MXFP4_MOE (4,42 bpw), Q3_K_XL (3,73 bpw), IQ3_XXS (3,32 bpw), IQ2_XS (2,62 bpw), IQ1_S (1,74 bpw); Q8_0 en preparacion |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | GGUF (llama.cpp), dividido en ficheros por niveles de cuantizacion |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B de parametros totales y 24,1B activos, disenado para equilibrar inteligencia frontera, velocidad y coste en cargas de produccion. Segun la documentacion de Mistral, la arquitectura hibrida GDN + DSA requiere una build de llama.cpp con soporte especifico `nemochonk`. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262k tokens, y el modelo acepta entrada de texto e imagen con salida de texto.

El entrenamiento fue realizado por Mistral AI en pretraining conjunto con NVIDIA a traves de la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante Uncensored de hletrd modifica el modelo base ortogonalizando 106 tensores BF16 del flujo residual (bloques 8 a 49) contra el subespacio de rechazo, sin tocar los expertos enrutados en MXFP4. Las cuantizaciones GGUF emplean imatrix y se distribuyen en ficheros divididos con sumas SHA-256 en un MANIFEST.

## Capacidades

- Generacion de texto con razonamiento configurable en tres niveles de esfuerzo (low, high, max; por defecto high).
- Capacidades destacadas en cargas agenticas y de programacion, incluyendo uso de herramientas multi-paso y tareas de horizonte largo.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1 millon de tokens para documentos largos y sesiones agenticas extendidas.
- Soporte de tool calling y function calling orientado a flujos agenticos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- La variante Uncensored reduce la tendencia a rechazar peticiones mediante la modificacion abliterated descrita.

## Casos de uso

- Copilotos de programacion: el modelo puede integrarse en IDE o pipelines de CI/CD para generacion y revision de codigo, con tool calling para invocar compiladores, linters y ejecutores de tests en flujos multi-paso.
- Agentes autonomos de larga duracion: los 1M tokens de contexto permiten mantener sesiones agenticas extensas con historial completo de acciones y observaciones, util en automatizacion de tareas de terminal.
- Analisis de documentos extensos: informes tecnicos, contratos o bases de codigo completas pueden procesarse en una sola pasada gracias a la ventana de 1M tokens.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad de invocar herramientas internas (consultas a bases de datos, gestion de tickets) mediante function calling.
- Procesamiento de documentos con imagenes: la entrada multimodal permite extraer informacion de capturas, diagramas o PDF escaneados en flujos de extraccion estructurada.
- Despliegue en infraestructura privada: las cuantizaciones IQ3_XXS o IQ2_XS permiten ejecutar el modelo en servidores con memoria limitada sin salida a la nube, relevante para entornos con requisitos de soberania de datos.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve como objeto de estudio para analizar como la modificacion de tensores residuales afecta al comportamiento de rechazo.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Mistral 5 Flash Preview en configuracion Max, no a la variante cuantizada Uncensored. La model card indica que los benchmarks KL en GPU completa (BENCHMARKS.md) y la cuantizacion Q8_0 estan pendientes de publicacion.

### Artificial Analysis Intelligence Index v5.0.2

| Benchmark | Mistral 5 Flash Preview (Max) 422,1B total / 24,1B activos | DeepSeek V4.1 Flash 1214 (Max) 552B total / 8B prefill, 16B decode | GLM-5.3 744B total / 40B activos | Amazon Ergo 1,1T total / 55B activos |
|---|---|---|---|---|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF de esta variante en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: MXFP4_MOE 233,34 GB; Q3_K_XL 196,70 GB; IQ3_XXS 175,21 GB; IQ2_XS 138,22 GB; IQ1_S 91,70 GB.
- Hardware recomendado por Mistral para el modelo base: 8xH100, 4xH200, 2xB200 o 2xB300.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU de consumo; incluso la cuantizacion mas agresiva (IQ1_S, 91,70 GB) requiere memoria agregada de varios aceleradores o RAM del sistema.
- Opciones de despliegue: llama.cpp con soporte `nemochonk` (ejemplo con `llama-server -ngl 99 -fa on -c 32768`); la model card no menciona vLLM, TGI ni Ollama para esta variante GGUF.
- Latencia y throughput: no disponibles. La model card indica que los benchmarks KL en GPU completa estan pendientes.
- Los ficheros divididos de cada nivel deben mantenerse en el mismo directorio; el repositorio completo ocupa 1128,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index (AA v5.0.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview / NemoChonk-Flash-422B-A24B | 422,1B / 24,1B | 1M tokens | 40,4 | Mistral 5 Ecosystem Open-Weight License | Pesos abiertos en Hugging Face; GGUF en esta variante |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | No disponible | 40,6 | No disponible | No disponible |
| GLM-5.3 | 744B / 40B | No disponible | 31,3 | No disponible | No disponible |
| Amazon Ergo | 1,1T / 55B | No disponible | 38,0 | No disponible | No disponible |

## Limitaciones y advertencias

- La modificacion abliterated altera el comportamiento de rechazo del modelo; puede aumentar la probabilidad de generar contenido sensible o inapropiado y reduce las salvaguardas del modelo base.
- La model card del modelo base advierte que no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: el modelo base obtiene 54,9 en AA-Omniscience Non-hallucination, por debajo de GLM-5.3 (61,1) y Amazon Ergo (77,4); conviene verificar salidas factuales.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_XL, IQ3_XXS, IQ2_XS, IQ1_S) degradan la calidad respecto al modelo en BF16; la model card las presenta como destinadas a hosts con memoria limitada.
- Los benchmarks publicados corresponden al modelo base en configuracion Max y no garantizan el rendimiento de esta variante cuantizada y modificada.
- Requiere una build de llama.cpp con soporte `nemochonk` hibrido GDN + DSA; las builds estandar pueden no cargar el modelo.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; es necesario revisar LICENSE.md y NOTICE para condiciones de uso comercial.
- Idiomas soportados no documentados en la informacion disponible.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la evidencia comunitaria sobre su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Variante Uncensored base (BF16): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)
- Manifiesto de checksums: MANIFEST (en el repositorio)
- Benchmarks KL: BENCHMARKS.md (en el repositorio, pendiente de publicacion)

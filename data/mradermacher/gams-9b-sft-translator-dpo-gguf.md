# mradermacher/GaMS-9B-SFT-Translator-DPO-GGUF

## Resumen

GaMS-9B-SFT-Translator-DPO-GGUF es la version cuantizada en formato GGUF del modelo GaMS-9B-SFT-Translator-DPO, un modelo de traduccion automatica de 9.241.705.984 parametros desarrollado por GaMS-Beta y reconvertido a GGUF por mradermacher. El modelo base deriva de la familia Gemma y esta especializado en traduccion entre esloveno (sl), ingles (en), croata (hr), serbio (sr) y bosnio (bs), cinco idiomas de la familia eslava del sur junto con el ingles.

La relevancia de esta publicacion radica en que permite ejecutar un traductor neuronal de ~9.200 millones de parametros en hardware de consumo mediante cuantizacion GGUF, con 12 variantes disponibles desde Q2_K (3,9 GB) hasta f16 (18,6 GB). El modelo base ha sido afinado en dos etapas (SFT y posteriormente DPO), lo que sugiere un ajuste especifico para calidad de traduccion mediante aprendizaje por preferencias. El repositorio acumula 372 descargas y fue creado el 10 de octubre de 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma; detalles concretos no disponibles) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | sl (esloveno), en (ingles), hr (croata), sr (serbio), bs (bosnio) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base GaMS-9B-SFT-Translator-DPO sigue la arquitectura de la familia Gemma, con 9.241.705.984 parametros en pesos completos. El nombre del modelo indica un pipeline de entrenamiento en dos fases: primero un ajuste supervisado (SFT) y despues un ajuste con optimizacion por preferencias directas (DPO), orientado a mejorar la calidad de las traducciones generadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles tecnicos adicionales en la documentacion proporcionada.

La version publicada por mradermacher es una conversion estatica a GGUF con `convert_type: hf` y `quantize_version: 2`, sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion. Las cuantizaciones incluyen tecnicas K-quant y una variante IQ (IQ4_XS), todas generadas a partir del modelo original en transformers.

## Capacidades

- Traduccion automatica entre esloveno, ingles, croata, serbio y bosnio en cualquier direccion entre los cinco idiomas.
- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Funcionamiento mediante `transformers` o mediante motores compatibles con GGUF (llama.cpp, Ollama y similares).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Capacidades de razonamiento, codigo, matematicas, vision o tool calling: no disponible en la informacion proporcionada.
- Modo de thinking: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica entre ingles y las lenguas eslavas del sur: el modelo puede traducir manuales, guias y fichas de producto entre los cinco idiomas soportados, ejecutandose en local con cuantizaciones Q4_K_M (5,9 GB) para reducir costes de API.
- Localizacion de software para mercados de la antigua Yugoslavia: al cubrir simultaneamente esloveno, croata, serbio y bosnio, un mismo modelo permite generar cadenas de interfaz para los cuatro mercados sin mantener pipelines separados.
- Atencion al cliente multilingue en la region: despliegue con llama.cpp u Ollama en un servidor con GPU de consumo para traducir conversaciones en tiempo real entre clientes locales e ingles.
- Subtitulado y traduccion de contenido audiovisual: procesamiento por lotes con cuantizacion Q5_K_M o Q6_K para obtener mayor fidelidad en la traduccion de guiones y subtitulos.
- Traduccion de correspondencia juridica o administrativa dentro de la region: el ajuste con DPO puede ofrecer traducciones mas naturales que un modelo generico, util para despachos que manejan documentos entre estos paises.
- Investigacion en traduccion neuronal de bajo recurso: el modelo sirve como referencia cuantizada para comparar tecnicas de cuantizacion (Q2_K frente a Q8_0) en tareas de traduccion con idiomas poco representados.
- Integracion en pipelines de datos: traduccion de corpus para entrenamiento de otros modelos, con ejecucion en CPU o GPU segun la cuantizacion elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~3,9 GB; Q3_K_M ~4,9 GB; IQ4_XS ~5,3 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,7 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,6 GB. A estas cifras hay que sumar la memoria del contexto KV, no cuantificada en los datos disponibles.
- GPU recomendadas: con Q4_K_M (5,9 GB) cabe en GPU de consumo de 8 GB como la RTX 4060/3070; Q6_K y Q8_0 requieren 10-12 GB (RTX 3080 12 GB, RTX 4070 Ti); f16 requiere ~20 GB (RTX 4090 o A100/H100). Las cuantizaciones Q2_K a Q3_K_S pueden ejecutarse incluso en GPU de 6 GB o en CPU.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone del checkpoint original en safetensors.
- Latencia y throughput: no disponibles. El autor marca Q4_K_S, Q4_K_M y Q8_0 como "fast, recommended".

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GaMS-9B-SFT-Translator-DPO-GGUF | 9,24 B | sl, en, hr, sr, bs | no disponible | gemma | GGUF |
| GaMS-9B-SFT-Translator-DPO (base) | 9,24 B | sl, en, hr, sr, bs | no disponible | gemma | safetensors/HF |
| Modelos de traduccion genericos de ~9B (p. ej. variantes Gemma) | ~9 B | multilingue amplio | no disponible | gemma | GGUF/HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La principal diferencia del modelo GaMS frente a un Gemma generico es el ajuste especifico SFT+DPO para traduccion entre las cinco lenguas indicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma hereda los sesgos de su modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en traduccion puede manifestarse como omisiones o adiciones de contenido, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- Limitaciones de idioma: solo cubre esloveno, ingles, croata, serbio y bosnio; no hay garantia de comportamiento correcto en otros idiomas.
- La licencia es la licencia Gemma, que impone condiciones de uso (politica de uso prohibido y requisitos de distribucion); es necesario revisar sus terminos antes de un uso comercial.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad de traduccion; el propio autor desaconseja Q3_K_M ("lower quality") y recomienda Q4_K_S, Q4_K_M o Q8_0.
- No hay cuantizaciones imatrix/ponderadas disponibles, lo que puede reducir la calidad frente a otros repositorios GGUF con ese tipo de cuantizacion.
- La longitud de contexto no esta documentada en la ficha, por lo que no se puede garantizar el procesamiento de documentos largos.
- El repositorio tiene 0 likes y 372 descargas, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/GaMS-9B-SFT-Translator-DPO-GGUF
- Modelo base: https://huggingface.co/GaMS-Beta/GaMS-9B-SFT-Translator-DPO
- Pagina de descargas del autor: https://hf.tst.eu/model#GaMS-9B-SFT-Translator-DPO-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/

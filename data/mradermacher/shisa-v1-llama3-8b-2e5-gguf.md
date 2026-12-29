# mradermacher/shisa-v1-llama3-8b.2e5-GGUF

## Resumen

Shisa v1 Llama3 8B (checkpoint 2e5) es un modelo de lenguaje conversacional de 8.030.261.248 parametros derivado de Llama 3 8B, entrenado por shisa-ai para mejorar el rendimiento en japones manteniendo capacidades en ingles. Esta ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y entornos compatibles.

El modelo parte del dataset `augmxnt/ultra-orca-boros-en-ja-v1` y esta orientado a conversacion multilingue japones-ingles. Su relevancia practica radica en que ofrece una alternativa afinada para japones sobre una base Llama 3 8B ampliamente soportada, con cuantizaciones desde Q2_K (3,3 GB) hasta F16 (16,2 GB), lo que facilita el despliegue local en GPU de consumo.

La licencia es la Llama 3 Community License, por lo que su uso comercial esta sujeto a los terminos de dicha licencia, incluidos requisitos de atribucion y politicas de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste de Llama 3 8B, un transformer decoder-only con 8.030.261.248 parametros. La model card de esta version cuantizada no detalla la configuracion interna (numero de capas, dimensiones, cabezas de atencion), por lo que esos datos no estan disponibles en la informacion proporcionada. Se desconoce tambien si el ajuste empleo RLHF, DPO u otras tecnicas de alineacion, asi como el numero exacto de tokens de entrenamiento.

El unico dato de entrenamiento explicitado es el dataset `augmxnt/ultra-orca-boros-en-ja-v1`, orientado a instrucciones y conversacion en japones e ingles. Las cuantizaciones publicadas son estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf); el autor indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (`shisa-v1-llama3-8b.2e5-i1-GGUF`).

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Instrucciones y dialogo multiturno, segun el dataset de ajuste utilizado.
- Capacidades heredadas de Llama 3 8B en tareas generales de lenguaje, razonamiento y codigo (no se documentan resultados especificos para este checkpoint).
- Compatibilidad con endpoints (`endpoints_compatible`) y uso mediante `transformers`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en japones: el modelo esta afinado con datos en japones e ingles, por lo que es adecuado para chatbots de atencion al usuario en japones con respuestas en el mismo idioma.
- Despliegue local en portatiles o estaciones de trabajo: las cuantizaciones Q4_K_S (4,8 GB) y Q4_K_M (5,0 GB) permiten ejecutar el modelo en GPU de consumo con 8 GB de VRAM mediante llama.cpp.
- Prototipado rapido de aplicaciones multilingues japones-ingles: el formato GGUF facilita pruebas sin infraestructura de servidor dedicada.
- Traduccion y asistencia de redaccion japones-ingles en entornos de escritorio: el modelo puede integrarse en herramientas locales que requieran privacidad de datos.
- Educacion y experimentacion con modelos afinados: util para investigadores que quieran comparar el ajuste en japones frente a Llama 3 8B base con recursos limitados.
- Evaluacion de cuantizaciones: el repositorio ofrece desde Q2_K hasta F16, lo que permite medir el compromiso entre calidad y memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB, Q4_K_M ~5,0 GB, Q8_0 ~8,6 GB, F16 ~16,2 GB (mas overhead de contexto KV).
- GPU recomendadas: para cuantizaciones Q4, una RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB permiten inferencia comoda; para F16, se recomienda A100 40 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_S/Q4_K_M; Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros entornos compatibles con GGUF; el modelo base puede servirse con transformers y frameworks que soporten Llama 3 8B (vLLM, TGI) si se dispone de los pesos sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| shisa-v1-llama3-8b.2e5-GGUF (este) | 8.030.261.248 | no disponible | ja, en | llama3 | GGUF | Cuantizaciones estaticas Q2_K a F16 |
| shisa-ai/shisa-v1-llama3-8b.2e5 | 8.030.261.248 | no disponible | ja, en | llama3 | transformers | Modelo base sin cuantizar |
| Llama 3 8B (Meta) | ~8.000 millones | no disponible | multilingue | llama3 | safetensors, GGUF | Base original; sin ajuste especifico en japones |
| mradermacher/shisa-v1-llama3-8b.2e5-i1-GGUF | 8.030.261.248 | no disponible | ja, en | llama3 | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix del mismo modelo |

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada; al derivar de Llama 3 8B y de un dataset conversacional, puede heredar sesgos de la base y del dataset.
- Riesgo de alucinacion: presente como en cualquier modelo de 8B; no se han publicado evaluaciones de fidelidad factual.
- Contexto e idioma: solo se declaran japones e ingles; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada en la informacion disponible.
- Licencia: Llama 3 Community License, con requisitos de atribucion y politicas de uso aceptable; el uso comercial esta condicionado a dichos terminos.
- Cuantizacion: las versiones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No se documentan capacidades de tool calling, agentes ni funciones multimodales; no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/shisa-v1-llama3-8b.2e5-GGUF
- Modelo base: https://huggingface.co/shisa-ai/shisa-v1-llama3-8b.2e5
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/shisa-v1-llama3-8b.2e5-i1-GGUF
- Pagina de vista general del modelo: https://hf.tst.eu/model#shisa-v1-llama3-8b.2e5-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/augmxnt/ultra-orca-boros-en-ja-v1
- Guia de uso de GGUF (referencia citada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

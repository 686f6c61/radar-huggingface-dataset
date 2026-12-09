# geoffsym/TrevorJS_gemma-4-26B-A4B-it-uncensored-basalt

## Resumen

TrevorJS_gemma-4-26B-A4B-it-uncensored-basalt es un empaquetado en formato Basalt del modelo TrevorJS/gemma-4-26B-A4B-it-uncensored, un fine-tune sin censura del Gemma 4 26B A4B de Google. Lo publica el usuario geoffsym y sigue la misma receta de conversion que jesdga/Gemma-4-Basalt: expertos enrutados en NVFP4, atencion/MLP/cabeza en FP8, torre de vision en BF16 y un drafter de decodificacion especulativa basado en gemma-4-26B-A4B-it-assistant. El resultado es un unico fichero de 17,16 GiB optimizado para el motor de inferencia Basalt.

El modelo mantiene la arquitectura Mixture-of-Experts (MoE) del Gemma 4 original: 26B parametros totales con 4B activos por token, lo que permite un rendimiento alto con un coste computacional por token relativamente bajo. Soporta entrada de imagen y texto (pipeline image-text-to-text) y una ventana de contexto de hasta 262.144 tokens segun la configuracion de servicio de ejemplo.

Su relevancia actual radica en dos factores: por un lado, ofrece una variante "uncensored" que elimina parte de los filtros de alineamiento del modelo base, algo que interesa a investigadores que necesitan respuestas sin rechazos; por otro, el empaquetado NVFP4/FP8 y el drafter integrado lo hacen desplegable en hardware consumer Blackwell (RTX 5060 Ti 16 GB) con velocidades de decodificacion superiores a 100 tokens por segundo a contexto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivado de Gemma 4 26B A4B |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | 4B (4.000 millones) por token |
| Longitud de contexto | 262.144 tokens (segun configuracion de servicio de ejemplo) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 en atencion/MLP/cabeza, BF16 en torre de vision, KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (pack `.basalt`, 18.425.220.163 bytes / 17,16 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de google/gemma-4-26B-A4B-it, un transformer con capas Mixture-of-Experts donde solo se activan 4B de los 26B parametros por token. Incluye una torre de vision para entrada multimodal (imagen y texto). El fine-tune "uncensored" de TrevorJS modifica el alineamiento del modelo original; la model card no detalla el dataset ni el procedimiento exacto de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO), por lo que esos datos no estan disponibles.

La innovacion tecnica de este empaquetado concreto es la conversion a Basalt: expertos enrutados cuantizados a NVFP4, atencion/MLP/cabeza en FP8 y torre de vision en BF16. Ademas integra un drafter (google/gemma-4-26B-A4B-it-assistant) para decodificacion especulativa, con una tasa de aceptacion medida del 59,8% en el benchmark del autor. Requiere Basalt 0.6.0 o superior y GPU NVIDIA Blackwell (sm_120).

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes mediante torre de vision en BF16.
- Generacion de codigo y matematicas (heredadas del Gemma 4 base; sin datos especificos de este fine-tune).
- Decodificacion especulativa con drafter integrado para acelerar la generacion.
- Ventana de contexto larga de hasta 262.144 tokens.
- Modo "uncensored": respuestas sin los filtros de rechazo del modelo alineado original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y censura: el modelo permite estudiar como responde un LLM sin los filtros del Gemma 4 original, util para comparar comportamientos y analizar sesgos de alineamiento en entornos controlados.
- Procesamiento de documentos largos con imagenes: con 262.144 tokens de contexto y vision, se puede introducir un informe extenso con graficos y hacer preguntas sobre el contenido completo en una sola pasada.
- Despliegue en estacion de trabajo con GPU consumer: el pack NVFP4/FP8 cabe en una RTX 5060 Ti de 16 GB (11,42 GiB de VRAM medidos), lo que permite ejecutar un MoE de 26B en hardware asequible.
- Generacion asistida de codigo en local: la decodificacion a 113,7 t/s con contexto completo hace viable un asistente de codigo interactivo sin depender de la nube.
- Analisis de imagenes tecnicas: la torre de vision permite describir, extraer texto o interpretar capturas, diagramas y fotografias en pipelines de documentacion.
- Prototipado de aplicaciones multimodales: al ser un unico fichero con servidor `basalt-inference serve`, se puede levantar un endpoint compatible para pruebas de integracion rapidas.
- Experimentacion con decodificacion especulativa: el drafter integrado y la tasa de aceptacion publicada lo convierten en banco de pruebas para estudiar tecnicas de aceleracion.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327.g516d7ade4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1706,8 | 113,7 | 59,8% | 11,42 | 11,08 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,42 GiB medidos a contexto completo de 262.144 tokens con KV en FP16.
- RAM del sistema: 11,08 GiB medidos en el mismo escenario.
- GPU recomendadas: NVIDIA Blackwell (sm_120) obligatorio por el formato NVFP4; el autor valida en RTX 5060 Ti 16 GB.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB (y presumiblemente en otras Blackwell con al menos 12 GiB de VRAM).
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`), version 0.6.0 o superior. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI al usar un formato propietario.
- Latencia y throughput: prefill de 1706,8 t/s y decode de 113,7 t/s a 262.144 tokens de contexto en el hardware citado.
- Tamano del pack: 17,16 GiB en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Este modelo (Basalt) | 26B | 4B | 262.144 | Apache 2.0 | Basalt (NVFP4/FP8) |
| google/gemma-4-26B-A4B-it | 26B | 4B | no disponible | Gemma (terminos propios) | safetensors |
| TrevorJS/gemma-4-26B-A4B-it-uncensored | 26B | 4B | no disponible | Apache 2.0 | safetensors |
| jesdga/Gemma-4-Basalt | 26B | 4B | no disponible | no disponible | Basalt (NVFP4/FP8) |

La diferencia clave frente al Gemma 4 original es la licencia Apache 2.0 (mas permisiva que los terminos de Gemma) y la ausencia de censura. Frente al fine-tune de TrevorJS en safetensors, este pack anade la cuantizacion NVFP4/FP8 y el drafter, reduciendo el peso a 17,16 GiB y habilitando el despliegue en GPU consumer Blackwell. No se dispone de datos de benchmarks de calidad para comparar el rendimiento real entre estas variantes.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido que el Gemma 4 alineado rechazaria; no apto para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los LLM; el fine-tune sin censura puede aumentar la confianza en respuestas incorrectas.
- Dependencia de hardware: requiere NVIDIA Blackwell (sm_120) y el motor Basalt; no funciona en GPU anteriores ni en otros runtimes.
- Formato propietario: el pack `.basalt` no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Idiomas soportados no documentados: se desconoce la cobertura multilingue real de este fine-tune.
- Sin datos de entrenamiento publicados: no se puede evaluar la composicion del dataset ni el riesgo de sesgos introducidos en el fine-tune.
- Adopcion muy baja (61 descargas, 0 likes) y fecha de creacion reciente: poca validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar que el fine-tune cumple los terminos del Gemma 4 original de Google.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/TrevorJS_gemma-4-26B-A4B-it-uncensored-basalt
- Modelo base (fine-tune): https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Receta de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md

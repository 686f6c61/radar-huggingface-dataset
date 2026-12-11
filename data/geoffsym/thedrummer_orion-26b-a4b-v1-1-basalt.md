# geoffsym/TheDrummer_Orion-26B-A4B-v1.1-basalt

## Resumen

TheDrummer_Orion-26B-A4B-v1.1-basalt es un empaquetado (pack) del modelo TheDrummer/Orion-26B-A4B-v1.1, un fine-tune de google/gemma-4-26B-A4B-it, convertido al formato propietario Basalt por el usuario geoffsym. No se trata de un modelo entrenado desde cero, sino de una cuantizacion optimizada para el motor de inferencia Basalt, que combina expertos enrutados en NVFP4, atencion, MLP y cabeza en FP8, torre de vision en BF16 y un modelo drafter de decodificacion especulativa. El modelo base es un Mixture of Experts (MoE) de 26B parametros totales con aproximadamente 4B activos por token, de ahi la denominacion A4B.

La relevancia de este pack reside en que permite ejecutar un modelo multimodal de 26B parametros con una ventana de contexto de 262.144 tokens en una GPU consumer de gama media, concretamente una RTX 5060 Ti de 16 GB, segun las mediciones del autor. Esto es posible gracias a la combinacion de cuantizacion agresiva de los expertos, decodificacion especulativa con el drafter oficial de Gemma 4 y gestion dinamica de la memoria de vision.

El modelo resuelve el problema de desplegar modelos MoE multimodales de gran contexto en hardware limitado, a costa de requerir hardware NVIDIA Blackwell (sm_120) y el motor Basalt 0.6.0 o superior. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque las restricciones tecnicas del runtime limitan su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto), fine-tune de google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (segun denominacion del modelo base) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de serving) |
| Tipos de cuantizacion | Expertos enrutados NVFP4, atencion/MLP/cabeza en FP8, torre de vision en BF16, KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (pack propietario del motor Basalt), 17,16 GiB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Gemma 4 con capacidades multimodales (image-text-to-text). El pack Basalt no reentrena el modelo, sino que transforma los pesos: los expertos enrutados se cuantizan a NVFP4, mientras que las capas de atencion, MLP y la cabeza de salida se mantienen en FP8; la torre de vision conserva BF16 para preservar calidad en tareas visuales. Ademas, se integra el modelo google/gemma-4-26B-A4B-it-assistant como drafter para decodificacion especulativa, lo que eleva la tasa de aceptacion de tokens borrador hasta un 59,0% en la medicion publicada.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si el fine-tune de TheDrummer aplico RLHF o DPO. La innovacion tecnica destacable de este pack es la combinacion de cuantizacion mixta por componente (NVFP4 para expertos, FP8 para el resto, BF16 para vision) con decodificacion especulativa y gestion dinamica de memoria de vision, todo orquestado por el motor Basalt. El proceso de conversion se realiza con la herramienta `tools/convert/convert.py` del repositorio Basalt.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventanas de hasta 262.144 tokens.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con torre de vision en BF16.
- Decodificacion especulativa integrada mediante el drafter oficial de Gemma 4, con tasa de aceptacion del 59,0% medida.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o manuales de hasta 262.144 tokens junto con figuras y tablas escaneadas, gracias a la ventana de contexto completa y a la torre de vision en BF16.
- Asistencia sobre capturas de pantalla y UI: con `--vision dynamic` activado, el modelo gestiona imagenes de interfaz en conversaciones multi-turno, util para agentes de soporte tecnico que interpretan pantallas de usuario.
- Procesamiento de historiales de conversacion largos: la ventana de 262K tokens permite mantener contexto de sesiones extensas sin truncamiento, adecuado para atencion al cliente con memoria de interacciones previas.
- Despliegue en estaciones de trabajo con GPU consumer: la configuracion medida (11,41 GiB de VRAM en una RTX 5060 Ti de 16 GB) permite ejecutar el modelo en equipos de escritorio con 64 GB de RAM, sin necesidad de GPUs de datacenter.
- Prototipado de aplicaciones multimodales: el formato .basalt y el servidor `basalt-inference` facilitan levantar un endpoint compatible con alias personalizado para pruebas de concepto.
- Investigacion sobre cuantizacion NVFP4: el pack sirve como referencia reproducible para estudiar el impacto de NVFP4 en expertos enrutados frente a FP8 en atencion, con un script de conversion documentado.
- Evaluacion de decodificacion especulativa: el drafter integrado y las metricas de tasa de aceptacion publicadas permiten comparar estrategias de aceleracion en hardware Blackwell.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327.g516d7ade4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1735,3 | 112,4 | 59,0% | 11,41 | 11,08 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,41 GiB para contexto completo de 262.144 tokens con KV en FP16 y vision dinamica, segun la medicion del autor.
- RAM del sistema: 11,08 GiB adicionales en el escenario medido; se recomienda 64 GB DDR4 o superior para margen.
- GPU recomendadas: NVIDIA Blackwell con `sm_120`, como la RTX 5060 Ti de 16 GB usada en las pruebas; el motor requiere Basalt 0.6.0 o superior.
- Cabe en GPU consumer: si, en RTX 5060 Ti de 16 GB y previsiblemente en otras Blackwell con al menos 12 GB de VRAM.
- Opciones de despliegue: exclusivamente `basalt-inference serve` (motor Basalt); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1735,3 t/s y decode de 112,4 t/s a 2.048 tokens de profundidad de prompt en el hardware medido.
- Almacenamiento: el pack ocupa 17,16 GiB (18.425.226.856 bytes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| TheDrummer_Orion-26B-A4B-v1.1-basalt | 26B totales, ~4B activos | 262.144 | Apache 2.0 | .basalt / Basalt (Blackwell) | Hugging Face |
| TheDrummer/Orion-26B-A4B-v1.1 (base) | 26B totales, ~4B activos | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |

No se dispone de datos de rendimiento de calidad para comparar directamente con alternativas; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Dependencia de hardware: requiere NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0+; no funciona en GPUs Ampere, Ada ni en hardware no NVIDIA.
- Dependencia de runtime: el formato .basalt es propietario del motor Basalt; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Idiomas soportados no documentados: no se puede confirmar cobertura multilingue ni calidad por idioma.
- Sesgos y alucinaciones: no se han publicado analisis especificos para este fine-tune; hereda los del modelo base Gemma 4, no documentados en la informacion disponible.
- Calidad de cuantizacion: la cuantizacion NVFP4 de expertos y FP8 del resto de componentes puede degradar la precision respecto al modelo en BF16; no se han publicado evaluaciones de calidad comparativas.
- Vision dinamica: el rendimiento con imagenes depende de la flag `--vision dynamic`; su desactivacion altera el consumo de VRAM.
- Uso comercial: permitido bajo Apache 2.0, pero sujeto a las condiciones del motor Basalt y a las del modelo base.
- Madurez: 272 descargas y 2 likes en el momento de la consulta; ecosistema muy reducido y poca validacion comunitaria.
- Fecha de creacion (2026-12-05) y actualizacion (2026-12-08): el proyecto es reciente y puede cambiar sin aviso.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/TheDrummer_Orion-26B-A4B-v1.1-basalt
- Modelo base: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter de Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Pack de referencia Basalt para Gemma 4: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md

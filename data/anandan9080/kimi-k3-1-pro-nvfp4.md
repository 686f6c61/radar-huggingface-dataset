# anandan9080/Kimi-K3.1-Pro-NVFP4

## Resumen

Kimi-K3.1-Pro-NVFP4 es una version cuantizada a NVFP4 (formato de 4 bits de punto flotante con escala compartida) del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por el usuario anandan9080 y preparada con la libreria NVIDIA Model Optimizer (nvidia-modelopt v0.48.0). El modelo base es un transformer autoregresivo multimodal nativo de arquitectura Mixture-of-Experts, con 2,8 billones de parametros totales, 104.000 millones activos por token y una ventana de contexto de 1.048.576 tokens. El checkpoint cuantizado mantiene la entrada de texto e imagen (procesadas por el codificador visual MoonViT-V2) y produce salida de texto.

El modelo resuelve el problema de desplegar un MoE de escala de billones de parametros en sistemas de agentes IA, chatbots y sistemas RAG con requisitos estrictos de memoria y ancho de banda, reduciendo el peso de los pesos y activaciones a 4 bits. Es relevante ahora porque NVIDIA lo distribuye con integracion probada en vLLM y SGLang sobre Blackwell (test informado en GB300) y con licencia NVIDIA Open Model Agreement que permite uso comercial, ademas de ser adecuado para hardware NVIDIA de nueva generacion.

La ficha se basa en la model card publicada; el checkpoint es un trabajo de cuantizacion y no aporta datos nuevos de entrenamiento ni de benchmark especificos para la version NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo multimodal, Mixture-of-Experts (MoE) |
| Parametros totales | 2,8 T (2.800.000 millones) |
| Parametros activos | 104 B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones a 4 bits) con mezcla modelopt_mixed |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (modelo base sujeto a Kimi-K3.1-Pro License) |
| Formato de pesos | safetensors |
| Libreria / framework | Model Optimizer (nvidia-modelopt v0.48.0) |
| Encoder multimodal | MoonViT-V2 |
| Entradas | Texto (1D) e imagen RGB (2D) |
| Salida | Texto (secuencias 1D) |
| Motores de inferencia | vLLM, SGLang |
| Hardware soportado | NVIDIA Blackwell (test en GB300) |
| Sistema operativo | Linux |
| Tamano del repositorio | 1.605,2 GB |
| Version del modelo | NVFP4 1.0 |
| Fecha de publicacion (HF) | 29/12/2026 (repo de usuario); lanzamiento NVIDIA indicado 11/10/2026 |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro, de Moonshot AI, es un transformer autoregresivo multimodal nativo con arquitectura Mixture-of-Experts: 2,8 T de parametros totales y 104 B activos por token. Las imagenes se codifican con el modulo MoonViT-V2, lo que permite entrada conjunta de texto e imagen con hasta 1.048.576 tokens de contexto. Kimi-K3.1-Pro se post-entreno a partir de Kimi K3, segun la model card del modelo base.

Este checkpoint concreto no reentrena el modelo: aplica cuantizacion post-entrenamiento con NVIDIA Model Optimizer (v0.48.0) para llevar pesos y activaciones a NVFP4, un formato FP4 de NVIDIA. El conjunto de calibracion indicado es cnn_dailymail (mas de 300.000 articulos periodisticos en ingles) y Nemotron-Post-Training-Dataset-v2 (conversaciones multi-turno en temas diversos, curado por NVIDIA). La recoleccion y etiquetado de ambos datasets son automatizados. Los datos de entrenamiento originales del modelo base figuran como no divulgados (Undisclosed), y no se realizo una pasada separada sobre conjunto de test para el checkpoint cuantizado.

## Capacidades

- Generacion de texto y razonamiento de nivel universitario y profesional (evaluado en GPQA Diamond, 448 preguntas graduadas de biologia, fisica y quimica).
- Comprension y razonamiento multimodal de texto e imagen (evaluado en MMMU-Pro, razonamiento multimodal universitario con modo de entrada solo imagen).
- Resolucion de problemas de codigo, evaluado en SciCode y Terminal-Bench 2.1.
- Uso en agentes y tareas de multiples pasos, evaluado en Tau2-bench Telecom (agentes de conversacion con herramientas en dominio de telecomunicaciones).
- Razonamiento de contexto largo, con pruebas en AA-LCR y una ventana de hasta 1.048.576 tokens.
- Entrada de imagen codificada por MoonViT-V2 (formato RGB, 2D).
- Salida exclusivamente de texto.
- Integracion con motores de inferencia vLLM y SGLang.
- El soporte de tool calling, function calling o modo de razonamiento con etiquetas think no se documenta en la model card; no disponible.

## Casos de uso

- Atencion al cliente automatizada en telecomunicaciones: el modelo ha sido evaluado en Tau2-bench Telecom, por lo que puede gestionar conversaciones multi-turno con herramientas especificas de dominio utilizando la ventana de 1.048.576 tokens para mantener historial y documentacion de producto.
- Agentes IA en produccion: el checkpoint cuantizado a NVFP4 y listo para vLLM/SGLang esta pensado expresamente para sistemas de agentes, chatbots y RAG; se integraria como endpoint de inferencia detras de un orquestador que llame al modelo con herramientas externas.
- RAG sobre corpus extensos: con hasta 1.048.576 tokens de contexto, se pueden incluir documentos completos o grandes conjuntos de chunks en el prompt, reduciendo la necesidad de truncar o de reordenar el pipeline de recuperacion.
- Analisis de documentos con imagenes: tareas que combinan texto e imagenes (informes, capturas, diagramas) mediante la entrada multimodal con MoonViT-V2, por ejemplo extraccion de datos de fichas tecnicas o revision de documentacion escaneada.
- Asistencia a la investigacion cientifica y tecnica: evaluado en GPQA Diamond y SciCode, sirve para preguntas de nivel graduado, explicacion de conceptos tecnicos y generacion de fragmentos de codigo cientifico en un copiloto de investigacion.
- Automatizacion de tareas de terminal y desarrollo: evaluado en Terminal-Bench 2.1, se puede usar como base para agentes que operan sobre entornos de linea de comandos y tareas de ingenieria en pipelines de CI/CD.
- Chatbot multimodal sobre hardware NVIDIA de nueva generacion: dado que la model card lo marca como listo para uso comercial y recomienda vLLM/SGLang, encaja en despliegues de chatbot con entrada de imagen sobre Blackwell.

## Benchmarks y rendimiento

La model card del checkpoint NVFP4 lista los conjuntos de evaluacion empleados (GPQA Diamond, SciCode, Tau2-bench Telecom, MMMU-Pro, AA-LCR y Terminal-Bench 2.1), pero no publica resultados numericos por benchmark en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Tipo | Resultado |
|---|---|---|
| GPQA Diamond | Razonamiento cientifico, 448 preguntas graduadas | no disponible |
| SciCode | Codigo cientifico | no disponible |
| Tau2-bench Telecom | Agentes con herramientas, dominio telecom | no disponible |
| MMMU-Pro | Razonamiento multimodal | no disponible |
| AA-LCR | Razonamiento de contexto largo | no disponible |
| Terminal-Bench 2.1 | Tareas de terminal / agentes | no disponible |

## Requisitos de hardware

- El repositorio pesa 1.605,2 GB y el modelo tiene 2,8 T de parametros; la model card advierte de que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos.
- La model card no proporciona una estimacion de VRAM; no disponible. Con pesos en NVFP4 (4 bits) y escalas de mezcla, la huella en memoria seria del orden de cientos de GB, por lo que no cabe en GPU de consumo.
- No cabe en GPUs consumer (RTX 4090 u equivalentes) segun el tamano del checkpoint; no se documenta ningun requisito concreto de VRAM.
- GPU recomendadas: NVIDIA Blackwell, con pruebas reportadas en GB300. Requiere compatibilidad con NVFP4, por lo que no se indica soporte para arquitecturas anteriores.
- Motores de despliegue documentados: vLLM y SGLang. llama.cpp, Ollama y TGI no se mencionan en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / optimizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-NVFP4 (este) | 2,8 T totales, 104 B activos | 1.048.576 | NVFP4, safetensors, preparado con Model Optimizer | NVIDIA Open Model Agreement | HF (repo de usuario y nvidia/Kimi-K3.1-Pro-NVFP4) |
| moonshotai/Kimi-K3.1-Pro | 2,8 T totales, 104 B activos | 1.048.576 | Pesos sin cuantizar del modelo base | Kimi-K3.1-Pro License | Hugging Face |
| NVIDIA Kimi-K3.1-Pro-NVFP4 (nvidia) | 2,8 T totales, 104 B activos | 1.048.576 | NVFP4 | NVIDIA Open Model Agreement | nvidia/Kimi-K3.1-Pro-NVFP4 |
| Otros modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de rendimiento para comparar frente a otras alternativas; la unica comparativa posible es de identidad con el modelo base y con el repositorio de NVIDIA.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y no debe inferirse de el el tamano de los pesos ni la VRAM necesaria.
- La cuantizacion a NVFP4 introduce perdida de precision respecto al modelo base; no se publican datos de degradacion comparativa en esta ficha.
- No se han publicado resultados de benchmarks en la informacion disponible para esta version cuantizada.
- El checkpoint solo soporta salida de texto; la entrada es texto e imagen.
- El dataset de entrenamiento original del modelo base es no divulgado, por lo que no se conocen la composicion, el idioma ni el sesgo de los datos de entrenamiento.
- Los idiomas soportados figuran como no disponibles; no conviene asumir cobertura multilingue sin verificacion.
- Licencia: el uso se rige por NVIDIA Open Model Agreement, y ademas aplica la Kimi-K3.1-Pro License al modelo base; hay que revisar ambas para uso comercial y redistribucion.
- El modelo no es propiedad ni ha sido desarrollado por NVIDIA: fue construido por terceros según requisitos propios; NVIDIA solo realizo la cuantizacion.
- Solo se indica compatibilidad con NVIDIA Blackwell; no se documenta soporte para GPU no NVIDIA ni para hardware anterior.
- Antes de desplegar en produccion, NVIDIA recomienda pruebas iterativas de validacion a nivel de unidad y sistema con datos especificos del caso de uso.
- El repositorio tiene 0 descargas y 0 likes; no esta validado por la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/anandan9080/Kimi-K3.1-Pro-NVFP4
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio oficial NVIDIA del mismo checkpoint: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Dataset de calibracion cnn_dailymail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Dataset de calibracion Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2

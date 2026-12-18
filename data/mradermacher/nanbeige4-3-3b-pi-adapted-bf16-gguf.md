# mradermacher/Nanbeige4.3-3B-pi-adapted-bf16-GGUF

## Resumen

Nanbeige4.3-3B-pi-adapted-bf16-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo ajustado prithivMLmods/Nanbeige4.3-3B-pi-adapted-bf16, que a su vez deriva de la familia Nanbeige 4.3 de 3.000 millones de parametros. El ajuste se ha realizado con tecnicas de aprendizaje por refuerzo (GRPO y async-GRPO) sobre el dataset harness-hub/UltraTerminal, con el objetivo de especializar el modelo en tareas de agentes y uso de herramientas en entornos de terminal. El resultado es un modelo conversacional orientado a agentes, con adaptador de harness ("pi") y licencia Apache 2.0.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de 3B especializado en agentes en hardware de consumo mediante cuantizacion GGUF (desde 1,9 GB en Q2_K hasta 8,4 GB en f16), lo que facilita el despliegue local en flujos de automatizacion de terminal, agentes de codigo y pipelines de herramientas. El repositorio incluye doce variantes de cuantizacion estaticas, cubriendo desde Q2_K hasta f16, sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nanbeige 4.3; detalles de capas no disponibles) |
| Parametros totales | 3B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas de un modelo base en bf16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Nanbeige 4.3 con aproximadamente 3.000 millones de parametros. Sobre el se ha aplicado un ajuste fino con LoRA y aprendizaje por refuerzo mediante GRPO y async-GRPO, tecnicas de optimizacion de politicas que refuerzan comportamientos deseados en tareas de agente. El dataset de entrenamiento es harness-hub/UltraTerminal, orientado a interacciones en entornos de terminal y uso de herramientas.

El ajuste incorpora un adaptador de harness ("pi" / harness-adapter) que conecta el modelo con el framework de agentes Harbor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni la existencia de fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento orientado a agentes y ejecucion de tareas multi-paso.
- Uso de herramientas y entornos de terminal (especializacion principal del ajuste sobre UltraTerminal).
- Integracion con frameworks de agentes mediante el adaptador de harness (Harbor / pi).
- Ajuste por refuerzo (GRPO, async-GRPO) para mejorar la fiabilidad en tareas de agente.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Automatizacion de tareas en terminal: el modelo puede interpretar instrucciones en lenguaje natural y generar comandos de shell secuenciales, aprovechando su ajuste especifico sobre UltraTerminal para reducir errores de sintaxis en entornos Linux.
- Agentes de codigo en local: al caber en GPU de consumo (2,6-3,1 GB en Q4_K_S/Q4_K_M), permite ejecutar un agente de programacion en portatiles o estaciones de trabajo sin conexion a la nube.
- Orquestacion de herramientas en pipelines: su adaptador de harness facilita la integracion con frameworks de agentes tipo Harbor para encadenar llamadas a funciones y APIs en flujos automatizados.
- Asistentes de soporte tecnico en linea de comandos: el modelo puede guiar al usuario en diagnosticos y resolucion de incidencias mediante conversaciones multi-turno con contexto de comandos previos.
- Generacion de scripts de automatizacion: util para producir scripts de bash o Python a partir de descripciones, con la ventaja de ejecutarse en hardware modesto y con licencia permisiva para uso comercial.
- Prototipado de agentes en investigacion: su tamano de 3B y su entrenamiento con GRPO lo hacen adecuado para experimentar con politicas de refuerzo en entornos de terminal sin requerir infraestructura de gran escala.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en GGUF, permite procesar comandos y datos sensibles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,9 GB (Q2_K) y 8,4 GB (f16), segun la cuantizacion elegida. Las variantes recomendadas Q4_K_S y Q4_K_M ocupan 2,6 GB y 2,7 GB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4-8 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales en bf16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-pi-adapted (este) | 3B | no disponible | Apache 2.0 | GGUF en HF |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion publica del modelo) | Apache 2.0 | GGUF y safetensors en HF |
| Llama-3.2-3B-Instruct | 3B | 128K (segun documentacion publica del modelo) | Llama 3.2 Community License | GGUF y safetensors en HF |
| Phi-3.5-mini-instruct | 3,8B | 128K (segun documentacion publica del modelo) | MIT | GGUF y safetensors en HF |

La ventaja diferencial de este modelo frente a los anteriores es su especializacion en agentes de terminal mediante GRPO sobre UltraTerminal, mientras que los comparables son modelos generalistas. Como contrapartida, su soporte multilingue se limita al ingles y no hay benchmarks publicados que permitan comparar su rendimiento en tareas estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset de terminal (UltraTerminal) puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; en generacion de comandos de terminal puede producir sintaxis incorrecta o comandos peligrosos, por lo que se recomienda validacion humana o sandboxing.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base Nanbeige 4.3 original.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K degradan la calidad; se recomienda Q4_K_M o superior. Las cuantizaciones ponderadas por imatrix no estan disponibles, lo que puede afectar ligeramente la perplejidad frente a variantes IQ. El recuento de parametros no esta verificado y el tamano del repo (37,8 GB) refleja todas las variantes, no un unico archivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-pi-adapted-bf16-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-pi-adapted-bf16
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Nanbeige4.3-3B-pi-adapted-bf16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal

# allenai/molmoweb2_2B_stage1

## Resumen

MolmoWeb2-2B (Stage 1 SFT) es un checkpoint intermedio de la familia MolmoWeb2 de Ai2 (Allen Institute for AI), un conjunto de agentes web multimodales completamente abiertos en tamanos de 2B, 4B, 9B y 27B. El modelo parte de Qwen3.5-2B y se ha afinado con 26.000 pasos de supervised fine-tuning sobre trayectorias destiladas de navegacion web, mezcladas con datos de grounding y de pregunta-respuesta sobre capturas de pantalla.

La tarea del modelo es actuar como agente de navegador: recibe una instruccion en lenguaje natural, una captura de pantalla de la pagina actual y las 30 acciones previas mas recientes, y emite su traza de razonamiento junto con la siguiente accion del navegador (click, escribir, desplazar, visitar una URL, etc.) en forma de llamada a herramienta. Este repositorio contiene unicamente la etapa 1 de SFT; las etapas 2 de SFT y de RL (GRPO sobre sitios web en vivo) no se han aplicado, por lo que se distribuye para investigacion y reproducibilidad, y el modelo final recomendado para uso como agente es `allenai/molmoweb2_2B`.

Su relevancia radica en que Ai2 libera de forma abierta no solo los pesos, sino tambien los datos de entrenamiento (MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding), el pipeline de generacion de datos, el codigo de entrenamiento y un informe tecnico, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-2B) con entrada de imagen y texto |
| Parametros totales | 2.721.801.024 (aproximadamente 2,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune multimodal de Qwen3.5-2B con pipeline `image-text-to-text`. La entrada combina una instruccion en lenguaje natural, una unica captura de pantalla de la pagina actual y las 30 acciones pasadas mas recientes; la salida es la traza de pensamiento del modelo (etiquetas think) seguida de la siguiente accion del navegador expresada como llamada a herramienta. El entrenamiento de esta etapa consiste en 26.000 pasos de SFT sobre trayectorias destiladas de navegacion web mezcladas con datos de grounding y de VQA sobre capturas de pantalla, con secuencias de hasta 16.384 tokens.

La familia completa sigue un esquema de tres fases: Stage 1 SFT (este checkpoint), Stage 2 SFT y, finalmente, RL en linea con GRPO sobre sitios web reales. No se han aplicado Stage 2 SFT ni RL a este repositorio. Los datasets utilizados son MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, todos publicados por Ai2. No se dispone de informacion detallada sobre la composicion exacta del dataset ni sobre el uso de RLHF o DPO en esta etapa.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla de paginas web.
- Comprension de imagen y texto (VQA sobre screenshots) y grounding visual de elementos de la interfaz.
- Emision de acciones de navegador como llamadas a herramienta: click, escritura, desplazamiento, visita de URL, entre otras.
- Soporte de tool calling / function calling para interactuar con el navegador.
- Comportamiento de agente multi-paso: mantiene un historial de las 30 acciones previas mas recientes y repite el ciclo observar-actuar hasta completar la tarea.
- Modo de razonamiento explicito mediante traza de pensamiento (etiquetas think) antes de cada accion.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Automatizacion de tareas de navegador en investigacion: el modelo puede ejecutar instrucciones como "busca el precio de un producto y anadelo al carrito" emitiendo acciones sucesivas sobre capturas de pantalla, util para estudiar agentes web en entornos controlados.
- Evaluacion y reproduccion de experimentos: al ser un checkpoint intermedio de Stage 1 SFT, sirve como punto de partida reproducible para comparar tecnicas de Stage 2 SFT o de RL sobre el mismo modelo base.
- Generacion de datos sinteticos de navegacion: sus trayectorias de acciones pueden usarse para aumentar datasets de entrenamiento de agentes web, dado que el modelo ya ha sido expuesto a trayectorias destiladas.
- Pruebas de grounding visual en interfaces: el modelo puede localizar elementos de una pagina (botones, campos de texto, enlaces) a partir de una captura, util en pipelines de test de interfaz o de accesibilidad.
- Asistentes de automatizacion de tareas repetitivas en portales internos: con un entorno de navegador instrumentado, puede rellenar formularios o consultar informacion en paginas de back-office, siempre que el ingles sea suficiente para la tarea.
- Investigacion en seguridad de agentes: permite estudiar el comportamiento de un agente web abierto antes de aplicar RL, para analizar errores, alucinaciones de acciones o riesgos de ejecucion en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint intermedio. La model card indica que los modelos finales de la familia (tras RL) superan a los agentes web abiertos de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que estan a la par de GLM 5.3 Flash y GPT-5.4, pero no se proporcionan cifras concretas para el checkpoint Stage 1 SFT de 2B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,7B parametros en safetensors (repo de 5,5 GB), la inferencia en precision completa requiere del orden de 6-8 GB de VRAM, y en cuantizaciones de 8 o 4 bits cabe en GPUs consumer de 8-12 GB (estimacion orientativa, no confirmada por la model card).
- GPU recomendadas: no disponible; por tamano, cabria en RTX 3090/4090 o superiores, y en GPUs de datacenter como A100 o H100 para lotes mayores.
- Cabe en GPU consumer: si, previsiblemente en GPUs de 8-12 GB o mas segun cuantizacion (no confirmado).
- Opciones de despliegue: libreria transformers (soporte oficial indicado en los metadatos); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-2B Stage 1 SFT (este) | 2,7B | 16.384 tokens | Agente web multimodal | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-2B (final, RL) | 2B | no disponible | Agente web multimodal | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-4B/9B/27B (final, RL) | 4B / 9B / 27B | no disponible | Agente web multimodal | Apache 2.0 | Hugging Face (allenai) |
| Qwen3.5-2B (modelo base) | 2B | no disponible | Modelo multimodal general | no disponible | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativos para este checkpoint concreto; la model card solo afirma que los modelos finales de la familia superan a agentes web abiertos de tamano similar y estan a la par de GLM 5.3 Flash y GPT-5.4 en WebVoyager, Online-Mind2Web, DeepShop y Odysseys.

## Limitaciones y advertencias

- Es un checkpoint intermedio: no incluye Stage 2 SFT ni RL, por lo que su rendimiento como agente sera inferior al del modelo final `allenai/molmoweb2_2B`; la propia model card recomienda usar el modelo final para uso como agente.
- Solo soporta ingles; las tareas en otros idiomas no estan cubiertas.
- Entrada limitada a una unica captura de pantalla y a las 30 acciones previas mas recientes, lo que restringe tareas que requieran historial visual mas largo.
- Riesgo de alucinacion de acciones o de elementos de interfaz inexistentes, especialmente al no haber pasado por RL sobre sitios en vivo.
- Licencia Apache 2.0, pero Ai2 indica que el modelo esta destinado a investigacion y uso educativo conforme a sus Responsible Use Guidelines; conviene revisar dichas directrices antes de un despliegue comercial.
- No se han publicado datos de cuantizacion, latencia ni benchmarks para este checkpoint, por lo que las estimaciones de hardware son orientativas.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/allenai/molmoweb2_2B_stage1
- Modelo final RL 2B: https://huggingface.co/allenai/molmoweb2_2B
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use

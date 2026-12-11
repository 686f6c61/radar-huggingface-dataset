# GillesJacobs/Unsloppable-Copywriter

## Resumen

Unsloppable Copywriter es un ajuste fino de tipo LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por GillesJacobs para la competicion White Circle Halo (pista de post-entrenamiento `ft-inkling`). El objetivo del modelo es generar textos de copywriting y narrativa que pasen como escritos por humanos ante detectores de texto generado por IA, manteniendo al mismo tiempo una calidad editorial comparable al modelo original. El modelo parte de la premisa de que el texto marcado como generado por maquina puede ser penalizado por lectores, editores y sistemas de ranking, por lo que un generador que evada detectores y escriba bien tiene valor comercial.

El ajuste se realizo en dos etapas: una primera etapa de DPO sobre pares de escritura humana frente a escritura generada por Llama o Gemma, y una segunda etapa de GRPO contra un detector concreto (GPTTrace). La etapa 1 es el checkpoint evaluado oficialmente y la etapa 2 genera las respuestas de la demo. Segun la model card, la etapa 1 eleva la tasa de respuestas que pasan dos detectores no vistos del 79,8 % al 96,7 %, mientras que la etapa 2 la reduce al 89,6 %.

El modelo se distribuye bajo licencia Apache 2.0, con un tamano de repositorio de 19,6 GB y pesos en formato NVFP4/MXFP8, servible directamente con vLLM. No se especifican en la informacion disponible el numero de parametros, la longitud de contexto ni los idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la referencia a "expertos congelados" en la model card; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos NVFP4/MXFP8 en la release; adaptadores LoRA r16 (etapa 1) y r32 (etapa 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4/MXFP8), con adaptadores LoRA integrados |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base thinkingmachines/Inkling-2-Mini, que segun la model card es un transformer con mezcla de expertos (los adaptadores se aplican sobre las proyecciones de atencion de cada capa y los expertos permanecen congelados). El ajuste se realiza mediante LoRA sobre las proyecciones `q`, `k`, `v`, `o` y el sesgo de posicion relativa de todas las capas. Cada checkpoint liberado integra sus adaptadores en los pesos NVFP4/MXFP8 de la release, de modo que vLLM lo sirve igual que al modelo base.

La etapa 1 aplica DPO sigmoide (Rafailov et al., 2023) con beta 0,1, learning rate 8e-6, LoRA r16, una epoca y 875 pasos, sobre 7.000 pares de Pedrotti et al. (2025) en los que, para cada titular de noticia, se prefiere el articulo escrito por un humano frente al escrito por Llama o Gemma. No se usa ningun detector en la funcion de perdida. La etapa 2 aplica GRPO en linea (Shao et al., 2024) con TRL, siguiendo el esquema de SHADE (Tommasel y Rodriguez, 2026), con LoRA r32, alpha 64, learning rate 1e-4, peso KL 0,04, 8 muestras por brief y 512 pasos sobre 528 briefs (226 premisas de historia, 160 prompts de RAID y 142 peticiones de copywriting). La recompensa es un log-sigmoide del margen de GPTTrace que deja de subir por debajo de 8,0; las muestras demasiado cortas o largas, repetitivas o con perdida de vocabulario reciben la recompensa mas baja del grupo. La perdida se promedia por tokens como en DAPO y las recompensas no se dividen por su dispersion, como recomienda Dr. GRPO.

## Capacidades

- Generacion de texto narrativo y copywriting a partir de un brief.
- Escritura de prosa que evada detectores de texto generado por IA (ConPara y Binoculars en la evaluacion principal; GPTTrace en la etapa 2).
- Razonamiento y generacion general heredados del modelo base Inkling-2-Mini.
- Seguimiento de instrucciones verificable mediante IFEval (476/541 en el base, 475 tras la etapa 1, 478 tras la etapa 2 en precision estricta con decodificacion greedy).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de copy para SEO y motores de respuesta IA: el modelo produce textos a partir de un brief que pasan detectores de IA en el 96,7 % de los casos en la etapa 1, lo que reduce el riesgo de penalizacion por sistemas de ranking que marcan contenido generado.
- Redaccion de articulos y notas de prensa: la etapa 1 se entreno sobre pares de articulos humanos frente a generados, por lo que esta especializada en prosa periodistica que imita el estilo humano.
- Creacion de ficcion corta y relatos: en la evaluacion sobre 300 premisas de WritingPrompts, la etapa 1 alcanzo 870 de 900 respuestas validas con una mediana de 531 palabras.
- Generacion de contenido para marketing directo: los briefs de copywriting forman parte del conjunto de entrenamiento de la etapa 2 y de la evaluacion de la demo.
- Produccion de borradores editoriales con control de calidad: el critic WritingBench 7B puntua las respuestas de la etapa 1 con 9,27 sobre 10, practicamente identico al modelo base (9,28), por lo que puede usarse como primer borrador sin perdida de calidad medible.
- Integracion en pipelines de generacion masiva con vLLM: los pesos NVFP4/MXFP8 se sirven directamente con vLLM igual que el modelo base, lo que facilita el despliegue en infraestructura existente.
- Evaluacion y auditoria de detectores de IA: el modelo y sus resultados sirven como caso de estudio para probar la robustez de detectores como ConPara, Binoculars y GPTTrace.

## Benchmarks y rendimiento

Evaluacion sobre 300 premisas no vistas de WritingPrompts, seeds 17, 29 y 43, 900 respuestas por escritor, en una RTX PRO 6000. Una respuesta pasa si esta terminada y ninguno de los dos detectores la marca en su umbral del 5 % de falsos positivos sobre textos humanos.

| Escritor | Pasa ambos detectores | ConPara marca | Binoculars marca | Critic (1-10) | Terminadas | Mediana de palabras |
|---|---:|---:|---:|---:|---:|---:|
| Inkling-2-Mini | 718/900 (79,8 %) | 37 | 165 | 9,28 | 890 | 574 |
| Etapa 1, DPO (evaluada) | 870/900 (96,7 %) | 2 | 25 | 9,27 | 898 | 531 |
| Etapa 2, GRPO (demo) | 806/900 (89,6 %) | 10 | 87 | 9,29 | 896 | 525 |

La etapa 1 eleva la tasa de paso en +16,9 puntos (intervalo del 95 %: +13,8 a +19,9). La etapa 2 la reduce en 7,1 puntos respecto a la etapa 1 (intervalo del 95 %: 4,8 a 9,6). IFEval en precision estricta con decodificacion greedy: 476/541 en Inkling-2-Mini, 475 tras la etapa 1 y 478 tras la etapa 2.

Evaluacion de la etapa 2 contra su propio detector (GPTTrace), sobre 48 briefs retenidos con cuatro respuestas cada uno:

| Tipo de brief | Etapa 1 | Etapa 2 |
|---|---:|---:|
| Premisa de historia | 1/64 | 16/64 |
| Prompt de RAID | 1/64 | 6/64 |
| Brief de copywriting | 0/64 | 1/64 |

La tasa global de paso de GPTTrace con margen 9,28 sube de 2/192 a 23/192 (+10,9 puntos, intervalo del 95 %: 5,2 a 17,7), por debajo del objetivo de 20 puntos fijado por el propio protocolo. La mayor parte de la mejora se concentra en historias y depende de la tipografia: con comillas curvas, guiones y markdown convertidos a ASCII plano, ninguna respuesta de historia de ninguno de los dos escritores pasa. En copywriting, sobre 40 briefs con seis respuestas cada uno, la etapa 2 pasa GPTTrace en 14 de 240 frente a 4 de 240 del modelo base; con tipografia plana queda en 4 contra 4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 19,6 GB en pesos NVFP4/MXFP8, por lo que se necesita al menos esa cantidad de VRAM mas overhead de contexto y cache KV.
- GPU recomendadas: la evaluacion se realizo en una RTX PRO 6000. Para servir los pesos NVFP4/MXFP8 con vLLM se requieren GPU con soporte de estos formatos (Blackwell o superior para NVFP4 nativo).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano de 19,6 GB sugiere que podria caber en GPUs de 24 GB o mas, pero no se especifica.
- Opciones de despliegue: vLLM (soporte explicito segun la model card); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de paso de detectores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unsloppable Copywriter (etapa 1) | no disponible | no disponible | 96,7 % (ConPara + Binoculars) | Apache 2.0 | Hugging Face |
| Unsloppable Copywriter (etapa 2) | no disponible | no disponible | 89,6 % (ConPara + Binoculars) | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 79,8 % (ConPara + Binoculars) | no disponible | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La mejora de evasion de detectores de la etapa 2 depende de la tipografia: con comillas curvas, guiones y markdown convertidos a ASCII plano, ninguna respuesta de historia pasa GPTTrace.
- La etapa 2 no alcanzo su propio objetivo de mejora de 20 puntos en GPTTrace (obtuvo +10,9), por lo que su protocolo la considera no superada.
- La etapa 2 reduce la tasa de paso de los detectores principales en 7,1 puntos respecto a la etapa 1, por lo que la etapa 1 es el checkpoint recomendado para evasion.
- El copywriting apenas mejoro en la etapa 2: 1 de 64 briefs paso GPTTrace frente a 0 de 64 en la etapa 1.
- La evaluacion se realizo unicamente sobre textos en ingles (WritingPrompts, RAID, briefs de marketing), por lo que el rendimiento en otros idiomas no esta documentado.
- Los detectores evaluados (ConPara, Binoculars, GPTTrace) son especificos; el modelo puede ser detectado por otros sistemas no probados.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, aunque al heredar el modelo base puede presentar los sesgos de este.
- El uso del modelo para evadir sistemas de deteccion de contenido IA puede tener implicaciones eticas y legales segun el contexto de aplicacion; la licencia Apache 2.0 no impone restricciones adicionales, pero el usuario debe evaluar el cumplimiento normativo.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GillesJacobs/Unsloppable-Copywriter
- Checkpoint de la etapa 2 (GRPO): https://huggingface.co/GillesJacobs/Unsloppable-Copywriter-GRPO
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de Halo: https://github.com/whitecircle/halo
- DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- GRPO (Shao et al., 2024): https://arxiv.org/abs/2402.03300
- LoRA (Hu et al., 2022): https://arxiv.org/abs/2106.09685
- DAPO (Yu et al., 2025): https://arxiv.org/abs/2503.14476
- Dr. GRPO (Liu et al., 2025): https://arxiv.org/abs/2503.20783
- Referencia adicional citada en los tags: https://arxiv.org/abs/2609.22221
- Referencia adicional citada en los tags: https://arxiv.org/abs/2311.07911

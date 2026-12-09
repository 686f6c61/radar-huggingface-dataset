# ITLL/Llama-3.2-1B-Instruct

## Resumen

ITLL/Llama-3.2-1B-Instruct es una publicacion en Hugging Face que replica los pesos del modelo meta-llama/Llama-3.2-1B-Instruct de Meta, un modelo de lenguaje auto-regresivo de tipo transformer con 1.235.814.400 parametros (aproximadamente 1,24 mil millones). El repositorio lo publica el usuario ITLL y su model card es, en la practica, la de Unsloth para la familia Llama 3.2, sin aportar informacion adicional sobre un ajuste fino propio. Por tanto, debe interpretarse como una copia o espejo del modelo instruct original de Meta, no como un modelo nuevo.

El modelo original fue desarrollado por Meta y publicado el 25 de septiembre de 2024 como parte de la coleccion Llama 3.2, que incluye variantes de 1B y 3B en formato texto y variantes multimodales de 11B y 90B. La version de 1B esta pensada para inferencia en dispositivos con recursos limitados (edge, movil, portatil) y para tareas de dialogo multilingue, recuperacion agentica y resumen. Emplea Grouped-Query Attention (GQA) y fue afinado con SFT y RLHF.

Su relevancia actual radica en que es uno de los modelos abiertos mas pequenos de la familia Llama 3.2 con licencia comercial permisiva (Llama 3.2 Community License), lo que lo hace atractivo para prototipado rapido, despliegue en CPU y experimentacion con tecnicas de ajuste eficiente como las que promueve Unsloth. No obstante, al ser un espejo sin aportaciones propias, su interes tecnico es el del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-regresivo con Grouped-Query Attention (GQA) |
| Parametros totales | 1.235.814.400 (aprox. 1,24 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base de Meta soporta 128 000 tokens, segun la documentacion oficial de Llama 3.2) |
| Tipos de cuantizacion | no disponible en la model card; el ecosistema Unsloth ofrece versiones GGUF y 4-bit para la familia Llama 3.2 |
| Idiomas soportados | ingles (segun la model card de este repo); el modelo base de Meta declara soporte oficial para ingles, aleman, frances, italiano, portugues, hindi, espanol y thai |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only auto-regresivo con Grouped-Query Attention, disenado para mejorar la escalabilidad en inferencia reduciendo el numero de cabezas KV. El modelo de 1B forma parte de la familia Llama 3.2 y comparte el esquema de tokenizacion y plantilla de chat de dicha familia. Segun la model card, las versiones instruct se alinearon mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para mejorar utilidad y seguridad.

No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de preentrenamiento, la composicion del dataset ni hiperparametros de alineamiento para la variante de 1B. La model card de este repositorio es la de Unsloth y remite a la model card original de Meta para esos datos. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) mas alla de GQA. El repositorio ITLL no indica si ha realizado un ajuste fino propio; los tags y la model card sugieren que se trata de una copia de los pesos originales.

## Capacidades

- Generacion de texto y dialogo multi-turno en ingles (idioma declarado en este repo).
- Razonamiento basico y respuesta a instrucciones, gracias al ajuste SFT + RLHF del modelo base.
- Soporte de plantilla de chat conversacional (formato Llama 3.2 Instruct).
- Capacidad multilingue limitada en este repo (solo se declara ingles); el modelo base soporta ocho idiomas oficiales.
- No se documenta soporte nativo de tool calling o function calling en la informacion proporcionada.
- No se documenta soporte de agentes multi-paso ni modo thinking en la informacion proporcionada.
- No dispone de vision ni audio (es un modelo texto-a-texto).
- Compatible con pipelines de transformers y text-generation-inference (tag endpoints_compatible).

## Casos de uso

- Prototipado rapido de chatbots: al tener 1,24 B de parametros, se puede cargar en una GPU consumer o incluso en CPU para validar flujos conversacionales antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion: el modelo puede usarse para tareas de etiquetado zero-shot o few-shot en ingles, con bajo coste de inferencia.
- Generacion de texto asistida en local: ideal para entornos sin conectividad o con requisitos de privacidad, ejecutandose en portatiles con cuantizacion 4-bit.
- Educacion e investigacion: sirve como banco de pruebas para experimentos de ajuste fino eficiente (LoRA, QLoRA) con Unsloth, que promociona notebooks gratuitos en Colab T4.
- Resumen de documentos cortos: aunque su ventana efectiva es limitada en la practica, puede resumir parrafos o correos en ingles con calidad aceptable para un modelo de su tamano.
- Filtrado y moderacion de contenido: puede emplearse como clasificador ligero de toxicidad o relevancia en pipelines de preprocesado, dado su bajo coste por token.
- Generacion de respuestas en asistentes de voz o IVR: su baja latencia en hardware modesto permite integrarlo en sistemas de respuesta rapida en ingles.
- Base para ajuste fino domain-specific: al ser un espejo de Llama 3.2 1B Instruct, es un punto de partida barato para especializar en un dominio concreto (legal, sanitario, etc.) mediante LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas para esta variante de 1B.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion 4-bit (GGUF Q4_K_M): alrededor de 0,8-1,2 GB de pesos, por lo que cabe en GPUs con 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) funciona sobradamente; tambien cabe en Tesla T4 (16 GB) y en GPUs integradas con suficiente RAM compartida.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, text-generation-inference (TGI), ademas de los formatos GGUF y 4-bit que Unsloth distribuye para la familia Llama 3.2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, se espera un throughput alto en una sola GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ITLL/Llama-3.2-1B-Instruct | 1,24 B | no disponible en este repo (128k en el base de Meta) | Llama 3.2 Community License | Hugging Face (espejo) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128k | Llama 3.2 Community License | Hugging Face (oficial) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B aprox. | 128k | Llama 3.2 Community License | Hugging Face (oficial) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32k | Apache 2.0 | Hugging Face |

La comparativa se limita a datos de parametros, contexto y licencia; no se dispone de resultados de benchmarks en la informacion proporcionada para establecer comparaciones de rendimiento. Frente al modelo oficial de Meta, este repositorio no aporta mejoras ni ajustes documentados, por lo que la eleccion del oficial es preferible salvo que se busque una copia concreta por motivos de disponibilidad o integracion.

## Limitaciones y advertencias

- Es un espejo del modelo de Meta sin ajuste fino documentado; no debe asumirse ninguna mejora sobre el original.
- Riesgo de alucinacion inherente a modelos de 1B: la precision factografica es limitada y puede inventar datos con facilidad.
- Sesgos conocidos: al entrenarse con datos web a gran escala, puede reproducir sesgos de genero, raza, religion y nacionalidad; la model card no documenta mitigaciones especificas para esta variante.
- Limitacion idiomatica: este repo declara solo ingles; el rendimiento en espanol u otros idiomas no esta garantizado aunque el base los soporte oficialmente.
- Ventana de contexto: no documentada en este repo; conviene verificar en la model card oficial de Meta antes de usarla en produccion con textos largos.
- Restricciones de licencia: la Llama 3.2 Community License es comercial pero impone condiciones (politica de uso aceptable, atribucion, umbral de 700 millones de usuarios mensuales para licencia adicional). Revisar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; no hay garantia de integridad de los pesos.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines agenticos complejos sin ingenieria adicional.
- Fecha de creacion futura (2026-12-09) en los metadatos, lo que resulta anomalo y conviene tratar con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ITLL/Llama-3.2-1B-Instruct
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Coleccion Llama 3.2 de Unsloth: https://huggingface.co/collections/unsloth/llama-32-66f46afde4ca573864321a22
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
- Notebook Colab de Unsloth para Llama 3.2 (3B): https://colab.research.google.com/drive/1T5-zKWM_5OD21QHwXHiV9ixTRR7k3iB9?usp=sharing
- Notebook Colab de Unsloth para Llama 3.1 (8B): https://colab.research.google.com/drive/1Ys44kVvmeZtnICzWz0xgpRnrIOjZAuxp?usp=sharing
- Notebook conversacional de Unsloth: https://colab.research.google.com/drive/1Aau3lgPzeZKQ-98h69CCu1UJcvIBLmy2?usp=sharing
- Notebook de completado de texto de Unsloth: https://colab.research.google.com/drive/1ef-tab5bhkvWmBOObepl1WgJvfvSzn5Q?usp=sharing
- Notebook DPO de Unsloth: https://colab.research.google.com/drive/15vttTpzzVXv_tJwEk-hIcQ0S9FcEWvwP?usp=sharing
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio llama3 de Meta: https://github.com/meta-llama/llama3
- Llama recipes: https://github.com/meta-llama/llama-recipes

# GeneroGral/gemma2-9b_task2_canonical_v1_lora

## Resumen

`GeneroGral/gemma2-9b_task2_canonical_v1_lora` es un adaptador LoRA publicado por el usuario GeneroGral sobre el modelo base `unsloth/gemma-2-9b-it`, la variante instruct de Gemma 2 de 9.000 millones de parametros de Google. El repositorio contiene exclusivamente los pesos del adaptador (0,1 GB), no el modelo completo, y esta etiquetado como un ajuste supervisado (SFT) realizado con las librerias TRL y Unsloth sobre el modelo base.

El interes practico de esta ficha es limitado pero claro: se trata de un adaptador de ajuste fino ligero que debe cargarse junto al modelo base para su uso. La model card no documenta datos de entrenamiento, hiperparametros, evaluacion ni licencia, por lo que la mayor parte de las especificaciones tecnicas se heredan del modelo base Gemma 2 9B IT y no del adaptador en si.

Al estar construido sobre Gemma 2 9B IT, el sistema resultante hereda la arquitectura transformer con atencion por ventanas alterna y atencion global, una ventana de contexto de 8.192 tokens y las capacidades conversacionales del modelo original, incluidas las etiquetas think propias del modo de razonamiento de Gemma 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 2 (atencion alterna local/global + atencion global) |
| Parametros totales | No disponible para el adaptador (0,1 GB en disco); el modelo base Gemma 2 9B IT tiene 9.240 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base Gemma 2 9B IT) |
| Tipos de cuantizacion | No documentados en el adaptador; el modelo base admite cuantizacion a 8 y 4 bits (int8, int4) segun la documentacion de Gemma 2 |
| Idiomas soportados | No disponibles en la ficha del adaptador; el modelo base Gemma 2 esta entrenado principalmente en ingles y soporta varios idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), requiere cargar el modelo base `unsloth/gemma-2-9b-it` |
| Libreria | peft (PEFT 0.17.1), transformers, trl, unsloth |
| Pipeline | text-generation |
| Tipo de ajuste | SFT (supervised fine-tuning) con LoRA |

## Arquitectura y entrenamiento

El adaptador se ha generado mediante ajuste fino supervisado (SFT) con LoRA sobre el checkpoint `unsloth/gemma-2-9b-it`, utilizando el ecosistema TRL y Unsloth. El modelo base Gemma 2 9B IT emplea una arquitectura transformer con atencion local por ventanas de 4.096 tokens intercalada con capas de atencion global, lo que reduce el coste computacional de la atencion y permite extender el contexto hasta 8.192 tokens. El modelo base fue preentrenado con datos mayoritariamente en ingles, ajustado con tecnicas de RLHF para alineacion conversacional y dispone de un modo de razonamiento activable mediante etiquetas think.

No hay informacion publicada sobre el dataset utilizado para el ajuste, el numero de tokens de entrenamiento, la composicion del corpus, los hiperparametros (rango de LoRA, alpha, tasa de aprendizaje, epocas) ni si se aplicaron tecnicas adicionales como DPO o RLHF en esta etapa. La model card del repositorio mantiene las plantillas por defecto sin rellenar, por lo que no se puede verificar el proposito concreto del ajuste, mas alla de la etiqueta generica `task2_canonical_v1` presente en el nombre del repositorio.

## Capacidades

- Generacion de texto conversacional y multi-turno, heredada del modelo base Gemma 2 9B IT.
- Razonamiento y matematicas basicas, con soporte para el modo de razonamiento activable mediante etiquetas think del modelo base.
- Generacion de codigo y comprension de lenguajes de programacion, segun las capacidades del modelo base.
- Capacidad multilingue limitada: Gemma 2 esta entrenado principalmente en ingles y ofrece soporte parcial de otros idiomas.
- Soporte de tool calling y function calling, heredado del modelo base instruct.
- Capacidad de agentes y razonamiento multi-paso, sujeta a la ventana de contexto de 8.192 tokens.
- No se han documentado capacidades adicionales especificas del adaptador (vision, audio, etc.), y Gemma 2 9B IT es un modelo exclusivamente de texto.

## Casos de uso

- Ajuste de dominio especifico: el adaptador permite especializar Gemma 2 9B IT en una tarea concreta (por ejemplo, clasificacion de texto o generacion con un estilo determinado) manteniendo el modelo base congelado y cargando un unico adaptador de 0,1 GB, lo que reduce drasticamente los requisitos de almacenamiento y permite intercambiar adaptadores segun la tarea.
- Despliegue multi-tenant con adaptadores intercambiables: en un servidor con vLLM o TGI, se puede servir el modelo base Gemma 2 9B IT junto con varios adaptadores LoRA cargados dinamicamente, de modo que distintos clientes o tareas compartan la misma GPU y solo se cambie el adaptador en cada peticion.
- Prototipado rapido de ajustes finos: al ser un adaptador LoRA de 0,1 GB entrenado con Unsloth, sirve como ejemplo reproducible de un pipeline SFT sobre Gemma 2, util para equipos que quieran replicar el flujo de entrenamiento en una unica GPU de consumo.
- Evaluacion de tecnicas de ajuste ligero: investigadores pueden comparar el comportamiento del modelo base frente al modelo con adaptador en tareas de generacion de texto, midiendo deriva, alucinacion y regresion de capacidades tras el SFT.
- Integracion en pipelines de generacion de texto: el modelo resultante puede usarse como generador de texto en aplicaciones de resumen, redaccion asistida o respuesta a preguntas, siempre que se cargue el modelo base y el adaptador en el mismo entorno de inferencia.
- Base para ajustes incrementales: al ser un adaptador pequeno, puede servir como punto de partida para merges o para continuar el ajuste con nuevos datos sin partir del modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del adaptador no incluye seccion de evaluacion rellenada, y no se dispone de datos de rendimiento del modelo ajustado ni de comparaciones con el modelo base. Los benchmarks del modelo base Gemma 2 9B IT (MMLU, HumanEval, GSM8K, etc.) estan documentados en la ficha oficial de Google, pero no se pueden atribuir al adaptador sin una evaluacion especifica.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa aproximadamente 0,1 GB, pero requiere cargar el modelo base Gemma 2 9B IT. En precision bf16, el modelo base necesita en torno a 18-20 GB de VRAM; en cuantizacion int8, aproximadamente 10-12 GB; en int4, alrededor de 6-8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 o GPUs con 12-16 GB para cuantizacion int8; GPUs de 8 GB o superiores para int4.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16, y en GPUs de 8-12 GB con cuantizacion int4/int8, siempre que se use una implementacion que soporte Gemma 2 (llama.cpp, Ollama, vLLM con cuantizacion).
- Opciones de despliegue: vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp y Ollama (mediante conversion del modelo base y aplicacion del adaptador), transformers con PEFT para cargar el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del hardware, la cuantizacion y el backend de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GeneroGral/gemma2-9b_task2_canonical_v1_lora | Adaptador LoRA sobre 9,24B | 8.192 tokens | No disponible | Hugging Face (0 descargas, 0 likes) | Requiere modelo base unsloth/gemma-2-9b-it |
| unsloth/gemma-2-9b-it | 9,24B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Modelo base instruct de referencia |
| google/gemma-2-9b-it | 9,24B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Version oficial de Google |
| Mistral 7B Instruct | 7,24B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamano similar con contexto mayor |

El adaptador no aporta mejoras verificables frente al modelo base en terminos de parametros, contexto o licencia; su unica diferencia es el ajuste SFT especifico, cuyos datos y resultados no estan documentados. Frente a Mistral 7B Instruct, Gemma 2 9B IT ofrece mayor tamano y un modo de razonamiento, pero menor ventana de contexto (8.192 frente a 32.768 tokens).

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el objetivo del ajuste, por lo que no se puede garantizar el comportamiento del adaptador en produccion.
- No se ha publicado evaluacion: existe riesgo de regresion de capacidades respecto al modelo base Gemma 2 9B IT tras el SFT.
- La licencia no esta indicada en el repositorio; el uso comercial queda sujeto a los terminos del modelo base Gemma 2 (Gemma Terms of Use) y a la licencia del adaptador, que no se especifica.
- El adaptador no es autonomo: sin el modelo base `unsloth/gemma-2-9b-it` no se puede cargar ni ejecutar.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, no mitigado por el ajuste documentado.
- Sesgos conocidos del modelo base Gemma 2 (datos de entrenamiento mayoritariamente en ingles, sesgos de genero y culturales) que el adaptador no corrige y podria amplificar.
- Ventana de contexto limitada a 8.192 tokens, insuficiente para tareas de documentos largos.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, sin senales de mantenimiento ni soporte.
- No se dispone de informacion sobre el hardware ni el coste de entrenamiento, lo que impide evaluar su reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GeneroGral/gemma2-9b_task2_canonical_v1_lora
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it
- Modelo base oficial: https://huggingface.co/google/gemma-2-9b-it
- Documentacion de Gemma 2: https://ai.google.dev/gemma/docs/gemma-2
- PEFT: https://huggingface.co/docs/peft
- TRL: https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700

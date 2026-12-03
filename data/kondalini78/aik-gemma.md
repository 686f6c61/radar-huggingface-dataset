# Kondalini78/aik-gemma

## Resumen

aik-gemma es un adaptador LoRA de pequeño tamaño (34,9 millones de parámetros en safetensors) desarrollado por el usuario Kondalini78 para el modelo base google/gemma-4-E4B-it. Su propósito es especializar el modelo en la selección e invocación de herramientas de la plataforma AIK (ficheros, correo, documentos, agentes, flujos de trabajo, programaciones y conexiones), mejorando la precisión del tool calling en inglés y búlgaro.

El adaptador se ha entrenado con QLoRA mediante Unsloth sobre 244 lecciones sintéticas de uso de herramientas durante 2 épocas, sin datos personales ni de clientes. El autor reporta una mejora en su prueba interna de AIK (12 peticiones redactadas de forma distinta a las lecciones): 11/12 aciertos con el adaptador frente a 8/12 sin él.

Es relevante porque demuestra un patrón habitual en el ecosistema open source: adaptadores LoRA pequeños y de bajo coste que especializan modelos base generalistas en dominios concretos de agentes y tool calling, distribuyéndose en formato GGUF para su uso directo con llama.cpp. La información pública disponible es escasa y procede casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre google/gemma-4-E4B-it; arquitectura del modelo base no disponible |
| Parametros totales | 34.881.536 (adaptador); parametros del modelo base no disponibles |
| Parametros activos | no disponible (el modelo base no se documenta como MoE en la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada) |
| Tipos de cuantizacion | GGUF (adaptador empaquetado como GGUF para llama.cpp); cuantizaciones del base no especificadas |
| Idiomas soportados | en, bg |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); safetensors para el recuento de parametros |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. Se aplica sobre google/gemma-4-E4B-it y se distribuye empaquetado como GGUF para cargarse con llama.cpp mediante el flag `--lora` junto a un GGUF del modelo base (por ejemplo, `gemma-4-E4B-it-Q4_K_M.gguf`). La arquitectura interna del modelo base (transformer, atención, etc.) no se detalla en la información disponible.

El entrenamiento se realizó con QLoRA usando Unsloth sobre 244 lecciones sintéticas de invocación de herramientas, durante 2 épocas, sin datos personales ni de clientes. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. La innovación principal es la especialización en un conjunto concreto de herramientas de AIK y el soporte bilingüe inglés-búlgaro.

## Capacidades

- Selección e invocación de herramientas de AIK: ficheros, correo, documentos, agentes, flujos de trabajo, programaciones y conexiones.
- Tool calling / function calling especializado en el esquema de AIK.
- Soporte bilingüe inglés y búlgaro para las tareas de invocación.
- Razonamiento multi-paso orientado a la elección de la herramienta correcta (implícito en el caso de uso de agentes).
- Capacidades generales del modelo base (generación de texto, etc.) no documentadas en la información disponible para este adaptador.

## Casos de uso

- Automatización de correo: el adaptador permite mapear peticiones en lenguaje natural a llamadas de la herramienta de correo de AIK, seleccionando destinatario, asunto y cuerpo a partir de la instrucción del usuario.
- Gestión documental: invocación de la herramienta de documentos para crear, recuperar o modificar ficheros dentro de flujos de AIK, con instrucciones en inglés o búlgaro.
- Orquestación de agentes: el adaptador elige qué agente de AIK activar según la tarea solicitada, lo que encaja en pipelines de agentes multi-paso.
- Programación de tareas: selección de la herramienta de programaciones para crear recordatorios o ejecuciones periódicas a partir de una petición conversacional.
- Integración de conexiones: invocación de la herramienta de conexiones para enlazar servicios externos dentro de AIK.
- Despliegue ligero en local: al ser un LoRA GGUF de ~0,1 GB, puede cargarse sobre un Gemma 4 E4B-it cuantizado en llama.cpp para prototipos de asistentes con tool calling sin infraestructura pesada.
- Asistente bilingüe para equipos búlgaros: uso del adaptador en entornos donde se requiere tool calling en búlgaro además de inglés.

## Benchmarks y rendimiento

| Prueba | Con adaptador | Sin adaptador |
|---|---|---|
| AIK test (12 peticiones redactadas de forma distinta a las lecciones) | 11/12 aciertos | 8/12 aciertos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del GGUF del modelo base google/gemma-4-E4B-it que se cargue (el adaptador ocupa ~0,1 GB adicionales).
- GPU recomendadas: no disponible; al usar llama.cpp puede ejecutarse en CPU o en GPU consumer, pero no se especifican modelos concretos.
- Cabe en GPU consumer: probablemente sí con cuantizaciones GGUF del base, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`); otras opciones no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aik-gemma | 34,9 M (adaptador) | no disponible | 11/12 en AIK test (interno) | apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | 8/12 en AIK test (interno) | apache-2.0 | Hugging Face |
| Otros adaptadores LoRA para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base google/gemma-4-E4B-it.
- Entrenado sobre solo 244 lecciones sintéticas: riesgo de sobreajuste al esquema de herramientas de AIK y baja generalización fuera de él.
- La evaluación reportada (11/12) es interna, con solo 12 peticiones y sin validación externa; no debe tomarse como benchmark robusto.
- Idiomas limitados a inglés y búlgaro; no se documenta soporte para castellano.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgos.
- El autor indica que es "software hecho por IA"; conviene revisar su comportamiento en producción.
- Licencia apache-2.0, que permite uso comercial, pero el adaptador es una modificación de Gemma 4 (Apache 2.0 de Google) y hereda sus condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/Kondalini78/aik-gemma
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- AIK: https://aikautomation.com
- Unsloth (herramienta de entrenamiento): no disponible en la información proporcionada
- llama.cpp (runtime): no disponible en la información proporcionada

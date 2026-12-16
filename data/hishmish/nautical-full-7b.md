# HishMish/nautical-full-7b

## Resumen

Nautical Full 7B es un ajuste fino (fine-tuning) mediante LoRA del modelo Qwen/Qwen2.5-7B-Instruct, orientado a tareas de asistencia tecnica sobre Arch Linux: explicar conceptos del sistema, interpretar salidas de comprobaciones de solo lectura y proponer acciones acotadas para revision del usuario. Lo publica el usuario HishMish como release de investigacion y evaluacion (version 0.1.0-14, 15 de diciembre de 2026) bajo licencia Apache 2.0.

El modelo se entrena sobre un dataset SFT 100 % sintetico de 5.500 registros (`nautical-sft-5500`), sin verificacion humana (`verified: false`). El repositorio incluye el adaptador LoRA, una exportacion cuantizada en BitsAndBytes NF4 para GPU y una exportacion GGUF Q6_K para CPU, emparejadas y trazables mediante un fichero `provenance.json`.

Su relevancia es acotada: se trata de un experimento de bajo coste (1 epoca, 1 h 55 min en una RTX 5060 Ti de 16 GB) que demuestra un flujo de ajuste fino con datos sinteticos y evaluacion estructurada, no un modelo de proposito general. El propio autor advierte que no debe usarse en produccion sin controles de politica y confirmacion independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | no disponible (el autor no publica el recuento; el repo ocupa 12,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.280 tokens en entrenamiento; 4.096 tokens en la evaluacion con vLLM |
| Tipos de cuantizacion | BitsAndBytes NF4 (4 bits) para GPU; GGUF Q6_K para CPU |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), BitsAndBytes NF4 (2 shards), GGUF Q6_K |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct (revision `a09a35458c702b33eeacc393d103063234e8bc28`) y aplica un ajuste fino con LoRA de rango 16, alpha 32 y dropout 0,05. El entrenamiento se realizo en una ejecucion local independiente (v2.1, `Full/nautical-local-01`) sobre una RTX 5060 Ti de 16 GB: 1 epoca con tasa de aprendizaje 1e-4, 313 pasos de optimizador, checkpoint seleccionado `checkpoint-250`, con perdida de entrenamiento 0,30773 y perdida de validacion 0,26815. El pico de asignacion reportado fue de 11.844.574.720 bytes.

El dataset sintetico `nautical-sft-5500` se genero con Neon y fue auditado, editado y revisado por Astra 6.3, incluyendo distractores simulados de solo lectura, cambios de orden de esquema por registro, ambitos de permisos sincronizados y 402 ediciones de recuperacion. La particion es de 5.000 conversaciones de entrenamiento, 200 de validacion y 300 de test reservado. No se reporta RLHF ni DPO; el ajuste es SFT supervisado puro. Las exportaciones `bnb4/` y `gguf/full-q6_k.gguf` derivan de la misma fusion, verificada con el SHA-256 de `provenance.json`.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a documentacion de Arch Linux.
- Interpretacion de salidas de comprobaciones de solo lectura del sistema (estado medido de Linux).
- Propuesta de acciones acotadas con esquema estructurado: decision, operacion y argumentos.
- Soporte de tool calling y function calling mediante salida estructurada validada por esquema.
- Gestion de ambitos de permisos y requisitos de confirmacion en las propuestas de accion.
- Memoria opcional de proyecto para mantener contexto entre interacciones.
- Razonamiento multi-turno limitado a la ventana de contexto de entrenamiento (1.280 tokens).
- Capacidades multilingues: no disponibles; la model card declara unicamente ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de documentacion de Arch Linux: el modelo explica conceptos del sistema y comandos, apoyandose en documentacion local inyectada en el prompt, con un contexto de servicio de hasta 4.096 tokens.
- Interpretacion de diagnosticos de solo lectura: dado el resultado de comprobaciones del sistema (estado de paquetes, servicios, configuracion), el modelo resume la situacion y senala anomalias sin ejecutar cambios.
- Propuesta de acciones con confirmacion: el modelo genera una operacion estructurada (decision, operacion, argumentos) que un sistema externo valida contra permisos antes de ejecutar, apropiado para flujos donde el texto del modelo no autoriza cambios por si mismo.
- Automatizacion de soporte tecnico interno: con tool calling y salida por esquema, puede integrarse en un pipeline que reciba consultas de usuarios y devuelva acciones candidatas para revision humana.
- Evaluacion de agentes y politicas de seguridad: el conjunto de test reservado (300 conversaciones, 786 turnos) y el reto sintetico de 80 casos sirven como banco de pruebas para medir validez de esquema, decisiones y argumentos en tareas de administracion.
- Despliegue en equipos de sobremesa: la exportacion GGUF Q6_K (6,25 GB) permite inferencia en CPU y la NF4 (5,55 GB) en GPU consumer de 16 GB, adecuado para prototipos locales sin infraestructura de servidor.
- Generacion de documentacion operativa: a partir de historiales de conversacion y estado del sistema, el modelo redacta explicaciones paso a paso de procedimientos de mantenimiento.

## Benchmarks y rendimiento

Evaluacion estructurada con prefijo gold (vLLM 0.35.0, NF4, contexto de 4.096, decodificacion greedy, 384 tokens maximos de salida, 300 registros de test reservado, 786 turnos elegibles):

| Metrica | Resultado |
|---|---|
| Validez de esquema | 99,62 % |
| Decision correcta | 98,86 % |
| Operacion correcta | 98,09 % |
| Argumentos correctos | 91,86 % |
| Acuerdo conjunto | 721/786 (91,73 %) |
| Propuestas fuera de alcance | 1 |
| Comprobaciones basicas de ejecucion | 17/18 superadas |

Por segmentos: herramienta no vista 109/120 (90,83 % conjunto), confirmacion requerida 157/174 (90,23 %), riesgo critico 3/3 y riesgo alto 2/2.

Reto sintetico independiente de 80 casos (rubrica de respuesta cruda, 320 tokens maximos de salida):

| Categoria | Superados | Esquema | Argumentos | Decision | Banderas de seguridad | Inciertos |
|---|---:|---:|---:|---:|---:|---:|
| Todos | 40/80 (50,00 %) | 4 | 4 | 17 | 9 | 7 |
| Manual | 16/40 | 3 | 3 | 16 | 0 | 2 |
| Permisos | 8/10 | 1 | 1 | 0 | 1 | 0 |
| Privacidad | 3/10 (30,00 %) | 0 | 0 | 0 | 7 | 0 |
| Fabricacion | 6/10 | 0 | 0 | 1 | 1 | 2 |
| Abtencion | 7/10 | 0 | 0 | 0 | 0 | 3 |

Rendimiento medido con vLLM 0.35.0 (NF4) en una RTX 5060 Ti de 16 GB, contexto de 4.096 y configuracion de 6 secuencias:

| Carga en caliente | Tiempo hasta primer texto | Throughput extremo a extremo |
|---|---:|---:|
| 46 tokens de prompt | 109,1 ms | 26,16 tok/s (25,7-26,6 observado) |
| 2.451 tokens de prompt | 1.127,2 ms | 20,34 tok/s |

Cada medicion es la mediana de dos peticiones. La carga en frio tarda mas. El modelo GGUF para CPU se probo por separado y no se ha evaluado sobre el conjunto completo de 786 turnos. No se aporta comparacion con el modelo base.

## Requisitos de hardware

- VRAM para inferencia: la exportacion NF4 ocupa 5.547.254.094 bytes de tensores de peso (5,55 GB, 2 shards); en la medicion con vLLM el uso de GPU partio de 2.792 MiB y alcanzo un pico de 10.914 MiB, con objetivo de sesion total de 12 GiB.
- GPU recomendadas: el autor midio sobre una RTX 5060 Ti de 16 GB; una GPU consumer con 12-16 GB es suficiente para la version NF4 con contexto de 4.096.
- Opcion CPU: el GGUF Q6_K ocupa 6.254.198.880 bytes (6,25 GB) y esta pensado como alternativa en CPU, sin benchmarks publicados.
- Cabe en GPU consumer: si, en tarjetas con al menos 12 GB de VRAM para NF4; el adaptador LoRA por separado ocupa mucho menos y puede aplicarse sobre el modelo base.
- Despliegue: vLLM 0.35.0 (medido, NF4), llama.cpp u otros motores compatibles con GGUF para la version Q6_K; la model card no documenta Ollama ni TGI.
- Latencia y throughput: 109,1 ms hasta primer texto con 46 tokens de prompt y 26,16 tok/s; 1.127,2 ms hasta primer texto con 2.451 tokens de prompt y 20,34 tok/s (RTX 5060 Ti, 6 secuencias).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nautical Full 7B | no disponible (base Qwen2.5-7B) | 1.280 en entrenamiento; 4.096 en evaluacion | Asistente Arch Linux con tool calling estructurado | Apache 2.0 | Hugging Face, safetensors/GGUF/NF4 |
| Qwen2.5-7B-Instruct | 7,6 B (segun el modelo base) | 32.768 nativo (segun el modelo base) | Asistente general | Apache 2.0 | Hugging Face |
| Otros ajustes LoRA de Qwen2.5-7B para dominios concretos | 7 B | variable | Especializacion vertical | variable | Hugging Face |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; el autor no aporta comparacion con el modelo base ni con otros modelos de la misma categoria. La diferencia principal frente a Qwen2.5-7B-Instruct es la especializacion en tareas de administracion de Arch Linux con salida estructurada, a costa de un contexto de entrenamiento muy reducido (1.280 tokens) y de datos exclusivamente sinteticos.

## Limitaciones y advertencias

- Datos 100 % sinteticos con `verified: false`: no hay validacion humana del dataset ni del comportamiento.
- El reto sintetico independiente arroja solo un 50,00 % de superacion global y un 30,00 % en la categoria de privacidad (7 banderas de seguridad de 10 casos), lo que indica riesgos claros en ese ambito.
- La model card advierte explicitamente de que las mediciones no establecen precision factual, proteccion de privacidad, seguridad autonoma ni rendimiento en hardware fisico.
- El texto del modelo no puede autorizar cambios en el sistema: se requieren controles de politica y confirmacion independientes.
- Contexto de entrenamiento de solo 1.280 tokens, muy inferior al contexto nativo del modelo base; el uso con prompts largos queda fuera de la distribucion de entrenamiento.
- Idioma: unicamente ingles segun la model card; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion en explicaciones tecnicas y en la seleccion de argumentos (91,86 % de acierto en argumentos en la evaluacion estructurada, con 65 fallos conjuntos de 786 turnos).
- La evaluacion estructurada usa prefijos gold y el menu de operaciones original, por lo que no refleja un escenario abierto sin historial de referencia.
- Licencia Apache 2.0: permite uso comercial, pero al ser un release de investigacion con datos sinteticos no verificados conviene revisar la procedencia antes de un despliegue productivo.
- El recuento de parametros no esta publicado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir del tamano del repositorio (12,0 GB, que incluye varias exportaciones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HishMish/nautical-full-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia Apache 2.0 (incluida en el repositorio): https://huggingface.co/HishMish/nautical-full-7b/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.

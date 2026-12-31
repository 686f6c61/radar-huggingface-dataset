# DALabCommunity/Haidass-Chat-2.0-146M-zh

## Resumen
Haidass-Chat-2.0-146M-zh es un modelo de lenguaje pequeno (SLM) de 146.420.938 parametros desarrollado por DALabCommunity, afinado especificamente para conversacion multi-turno natural y coloquial en chino, con soporte secundario de ingles. Deriva de DALabCommunity/Haidass-2.0-146M-Base y se presenta como un modelo de ~282 MiB en BF16, pensado para ejecucion en dispositivo (on-device) y despliegue ligero, con una ventana de contexto y una longitud de respuesta muy contenidas (el autor declara ~34 tokens por respuesta).

El modelo se ha entrenado con un pipeline en varias fases: preentrenamiento/continuacion en chino de 71,5B tokens, SFT multi-turno en dos etapas sobre un corpus de 3,40M dialogos (1,14B tokens), tres rondas de GRPO on-policy con un esquema de jueces "Conservative Dual-Clean-Judge" y, en la revision del 27 de diciembre de 2026, un parche de vector de tarea especifico de aritmetica con signo (lambda = 0,80) orientado a operaciones basicas con negativos y a evitar rechazos falsos.

Su relevancia actual no radica en capacidades generalistas, sino en la especializacion: el propio autor lo posiciona para chat cotidiano chino conciso, con trazas de personaje y aritmetica de enteros de 1 a 100 (incluyendo restas con resultado negativo, temperaturas bajo cero y saldos), reconocimiento honesto de falta de contexto, finalizacion limpia con EOS y baja tasa de repeticion. No esta pensado para matematica competitiva, generacion de codigo, QA enciclopedico ni ensayos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 146.420.938 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (BF16, ~282 MiB) y GGUF (disponible en el repositorio) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF; requiere cargador custom_code |

## Arquitectura y entrenamiento
La informacion publicada describe un modelo generativo de texto autoregresivo de 146M parametros que parte de DalabCommunity/Haidass-2.0-146M-Base. La base inglesa se sometio a una "transferencia de tabla de N-gramas" entre idiomas que, segun el autor, reactiva aproximadamente 15M parametros en la adaptacion a chino. Sobre esa base se realizo un mid-training en chino de 71,5B tokens y despues un SFT multi-turno en dos etapas sobre 3,40M dialogos (1,14B tokens) de procedencia limpia y verificada, documentados en el dataset DALabCommunity/Haidass-Chat-2.0-146M-Data.

El ajuste de preferencias se hizo con tres rondas de GRPO (Group Relative Policy Optimization) on-policy, supervisado por dos jueces denominados "Conservative Dual-Clean-Judge". En la revision Rev.2 (27-12-2026) se anadio un parche de vector de tarea aplicado sobre el checkpoint previo (3640c17886), con un coeficiente lambda = 0,80, entrenado sobre aritmetica con signo sin fuga de datos (3.600 ejemplos con signo, 1.000 positivos, 240 de rechazo y 6.000 de replay de chat frente a un control apareado de 6.000 chats). Segun el autor, el parche conserva bit a bit la tabla de N-gramas congelada y los cuatro buffers de lookup int64. El entrenamiento se llevo a cabo en un cluster Huawei Atlas 800T A3 de 16 dies, orientado a Ascend, aunque no se detallan la composicion exacta del dataset, el esquema de atencion ni si se empleo decodificacion especulativa.

## Capacidades
- Generacion de texto conversacional multi-turno en chino, con estilo coloquial, respuesta breve (media declarada de ~34 tokens) y sin plantillas de "conferencia" tipo asistente.
- Transferencia y seguimiento de entidades y detalles a lo largo de varios turnos (p. ej. quien recibio un premio y quien lo recogio).
- Aritmetica basica de enteros entre 1 y 100, incluyendo restas con resultado negativo, temperaturas bajo cero, saldos netos y calculos sencillos de cambio o cuentas compartidas.
- Reconocimiento honesto de falta de contexto: el modelo puede responder con una pregunta aclaratoria cuando falta informacion necesaria en lugar de inventar.
- Reformulacion de mensajes (p. ej. reescribir un SMS con un tono determinado y ajustarlo en turnos posteriores).
- Capacidad conversacional en ingles limitada (el modelo dispone de variante hermana en ingles, DALabCommunity/Haidass-Chat-2.0-146M).
- No se documentan soporte de tool calling, function calling, razonamiento de multiples pasos, vision, audio ni modo "thinking".

## Casos de uso
- Chat cotidiano en chino en dispositivo: para asistentes locales en movil, altavoz inteligente o app de escritorio, el modelo cabe en BF16 en ~282 MiB y produce respuestas cortas con cierre limpio de EOS, lo que encaja en interfaces conversacionales de baja latencia.
- Atencion al cliente con tono natural en chino: util para respuestas breves, cercanas y no burocraticas en dominios acotados, con la advertencia de que no esta afinado para consultas enciclopedicas ni procedimientos complejos.
- Acompanamiento emocional o "small talk" en aplicaciones sociales: el ajuste con GRPO y el estilo coloquial permiten generar respuestas empaticas y humoristicas en conversaciones informales.
- Calculos rapidos del dia a dia integrados en chat: temperatura ambiente con valores negativos, saldo tras compras, cuentas divididas o cambios sencillos, evitando que el asistente derive a un rechazo automatico.
- Reescritura de mensajes en varios pasos: redactar un SMS o nota y ajustar el tono, eliminar el saludo o acortar la longitud en turnos sucesivos, util para asistentes de teclado o de mensajeria.
- Seguimiento de detalles multi-turno en tareas de registro y notas: mantener quien hizo que, cuando y donde en conversaciones cortas, como en un diario personal o en un asistente de recordatorios.
- Filtro de seguridad conversacional: su comportamiento de preguntar en lugar de inventar sirve como capa para detectar entradas incompletas antes de erigir una respuesta.

## Benchmarks y rendimiento
Los datos publicados se refieren a evaluaciones internas del autor, sin comparacion con benchmarks estandar publicos.

| Evaluacion | Resultado |
|---|---|
| Aritmetica china con signo y negativos, 60 preguntas sin fuga (Rev.2) | 46/60 (76,7%); antes del parche: 3/60 (5,0%) |
| Restas con minuendo menor que sustraendo | 14/15 |
| Restas negativas | 11/15 |
| Multiplicaciones, divisiones y dobles negaciones | 13/15 |
| Sumas con negativos | 8/15 |
| Rechazos falsos en aritmetica | 0 |
| Aritmetica positiva 1-100, 100 preguntas (Rev.2) | 99/100 (99,0%); antes: 96/100 |
| Repeticion de frases alternativas, 100 preguntas positivas | 99/100 |
| Chat multi-turno (200 dialogos, 3 semillas) frente a Qwen3-0.6B | 67,59% media dual-judge; 69,75% greedy |
| Cierre EOS limpio | 100,00% (antes 99,94%) |
| Tasa de repeticion en chat | 1,18% (antes 1,30%) |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~282 MiB en BF16 (365 MB en FP32, 73 MB en INT8, 37 MB en INT4 con GGUF).
- Cabe holgadamente en cualquier GPU de consumo, incluso en tarjetas integradas, CPU y dispositivos moviles; no requiere GPU dedicada.
- GPU recomendadas: para inferencia trivial sirve CPU con llama.cpp; para lotes o despliegue en servidor, cualquier RTX serie 30 o 40, A10, L4, T4 o Ascend (el proyecto tiene un motor especifico para Ascend).
- Opciones de despliegue: llama.cpp y formatos GGUF para entornos locales; vLLM y TGI si se desea servir por HTTP; Ollama mediante importacion de GGUF; tambien existe un motor C para Ascend (Haidass2.0-Ascend) y una demo en ZeroGPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haidass-Chat-2.0-146M-zh | 146M | no disponible | Chat cotidiano chino, aritmetica simple | Apache 2.0 | HF (733 descargas) |
| Qwen3-0.6B | 0,6B | no disponible | Asistente generalista y multilingue | Apache 2.0 | HF |
| Haidass-Chat-2.0-146M (ingles) | 146M | no disponible | Chat cotidiano ingles | Apache 2.0 | HF |

Frente a Qwen3-0.6B, el modelo de DALabCommunity tiene cuatro veces menos parametros y un rendimiento comparativo declarado de 67,59% media dual-judge en una evaluacion interna de chat multi-turno en chino (69,75% greedy); esa cifra procede del propio autor, por lo que debe considerarse orientativa. La ventaja principal del Haidass frente al Qwen3-0.6B es el tamano (seis veces menor huella), lo que permite ejecutarlo en dispositivos muy restringidos y con menores requisitos de memoria; la desventaja es que renuncia a capacidades generales (codigo, matematicas complejas, QA enciclopedico, razonamiento de multiples pasos). El modelo hermano en ingles ofrece el mismo tamano y una especializacion paralela para conversacion cotidiana en ingles.

## Limitaciones y advertencias
- Alcance deliberadamente restringido: el propio autor declara que no es un asistente generalista; no debe usarse para matematica competitiva, programacion, QA enciclopedico ni textos largos.
- Sesgos: no se han documentado evaluaciones de sesgo; el corpus de entrenamiento es mayoritariamente chino, con una transferencia desde el base ingles.
- Riesgo de alucinacion: el modelo puede inventar hechos en dominios fuera de su especialidad; la unica salvaguarda declarada es que pregunta cuando falta contexto en aritmetica, no en conocimiento general.
- Longitud de contexto y tiempos de respuesta: no se han publicado, aunque el diseno es de respuestas breves (~34 tokens), por lo que conversaciones largas o documentos extensos quedan fuera de su ambito.
- Licencia: Apache 2.0, lo que permite uso comercial con atribucion y aviso de licencia; no obstante, el comportamiento en dominios no entrenados debe validarse antes de produccion.
- Requiere custom_code en el cargador, lo que obliga a confiar en el codigo remoto del repositorio o a ejecutarlo con revisiones y aislamiento.
- Los resultados publicados son evaluaciones internas del autor (incluyendo "zero-leakage"), sin validacion externa ni benchmarks estandar publicos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M-zh
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Dataset de dialogos: https://huggingface.co/datasets/DALabCommunity/Haidass-Chat-2.0-146M-Data
- Version hermana en ingles: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M
- Demo interactiva: https://huggingface.co/spaces/umeiko/Haidass-Chat-2.0-146M-demo
- Pipeline de datos: https://github.com/Haidass/Haidass-Chat-Factory
- Motor Ascend: https://github.com/Haidass/Haidass2.0-Ascend
- Archivo de reproducibilidad (dentro del repo): `repro/zh450_neg_20261227/` y `repro/zh450_20261227/`

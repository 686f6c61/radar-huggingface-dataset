# anmxlr/wisprbroke_lfm2.5-1.2b

## Resumen

`anmxlr/wisprbroke_lfm2.5-1.2b` es un modelo de generacion de texto derivado del checkpoint base `LiquidAI/LFM2.5-1.2B-Base-GGUF`, publicado por el usuario anmxlr en formato GGUF y con licencia Apache 2.0. Su proposito es muy concreto: limpiar y corregir texto transcrito por voz (puntuacion, mayusculas, muletillas, errores de dictado) sin necesidad de inyectar un system prompt, lo que reduce el coste de preprocesado y la latencia frente a usar un LLM generalista con instrucciones.

El modelo tiene 1.170.340.608 parametros (aproximadamente 1,2 mil millones) y un repositorio de 1,2 GB, lo que lo situa en la categoria de modelos pequenos aptos para ejecucion local en CPU o GPU de consumo. Esta especializado en ingles (`language: en`) y se distribuye como un ajuste del modelo base de LiquidAI orientado a la tarea de "cleanup" de transcripciones.

Su relevancia practica radica en el nicho: aplicaciones de dictado por voz que necesitan corregir texto en el dispositivo, con baja latencia y sin depender de APIs en la nube. El autor lo asocia a la aplicacion WisprBroke, que lo utiliza como componente de postprocesado de transcripciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de LiquidAI/LFM2.5-1.2B-Base-GGUF; arquitectura LFM2 no detallada en la informacion proporcionada) |
| Parametros totales | 1.170.340.608 (~1,2 B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo se distribuye en formato GGUF; no se detallan los niveles de cuantizacion incluidos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,2 GB |
| Modelo base | LiquidAI/LFM2.5-1.2B-Base-GGUF |
| Pipeline | text-generation |
| Descargas / likes | 403 descargas, 1 like (en el momento de la consulta) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El modelo es un ajuste (fine-tuning) del checkpoint `LiquidAI/LFM2.5-1.2B-Base-GGUF`, de la familia LFM2 de LiquidAI, con aproximadamente 1,17 mil millones de parametros. La model card no describe el tipo de transformer, el numero de capas, la dimension de atencion ni si emplea mecanismos alternativos como atencion lineal o arquitecturas hibridas.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. La unica informacion sobre el entrenamiento es funcional: el modelo fue construido especificamente para la aplicacion WisprBroke con el objetivo de limpiar y corregir texto transcrito sin depender de system prompts. El autor afirma que este enfoque es "significativamente mas rapido" que usar LLMs de proposito general con system prompts y que el modelo se ejecuta enteramente en el dispositivo local.

## Capacidades

- Generacion de texto orientada a la limpieza y correccion de transcripciones de voz.
- Correccion de puntuacion, mayusculas y errores tipicos de dictado sin necesidad de system prompt.
- Ejecucion local en el dispositivo, sin dependencia de APIs externas.
- Conversacional (tag `conversational` en los metadatos del Hub).
- Compatible con endpoints (`endpoints_compatible` en los metadatos).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Limpieza de dictado por voz en aplicaciones de escritorio: el modelo recibe la transcripcion cruda de un motor ASR y devuelve el texto con puntuacion y mayusculas corregidas, sin system prompt, lo que simplifica la integracion y reduce la latencia en comparacion con un LLM generalista.
- Postprocesado en pipelines de notas de reunion: transcripciones de reuniones en ingles se pasan por el modelo para eliminar muletillas y fragmentos repetidos antes de almacenarlas o resumirlas.
- Asistentes de escritura local-first: integracion en editores o herramientas de toma de notas que corrigen texto dictado sin enviar datos a la nube, aprovechando su tamano de 1,2 B y formato GGUF.
- Subtitulado y transcripcion de contenido audiovisual: limpieza de subtitulos generados automaticamente en ingles antes de su publicacion.
- Aplicaciones de accesibilidad: correccion en tiempo real de texto dictado para usuarios con movilidad reducida, donde la baja latencia y la ejecucion local son criticas.
- Prototipado de pipelines de ASR + LLM: como componente intermedio entre un motor de reconocimiento de voz y un modulo de resumen o extraccion de informacion, al no requerir prompts de sistema complejos.
- Uso en entornos con requisitos de privacidad: procesamiento de transcripciones confidenciales en equipos locales sin salida de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,17 B de parametros, una cuantizacion de 4 bits ocuparia del orden de 0,7-0,8 GB de pesos, y 8 bits alrededor de 1,2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM en cuantizaciones bajas (estimacion no confirmada).
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; los metadatos indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles. El autor afirma que es "significativamente mas rapido" que LLMs generalistas con system prompts, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| anmxlr/wisprbroke_lfm2.5-1.2b | ~1,17 B | No disponible | Apache 2.0 | GGUF | Especializado en limpieza de transcripciones, sin system prompt |
| LiquidAI/LFM2.5-1.2B-Base-GGUF | ~1,2 B | No disponible | No disponible en la informacion proporcionada | GGUF | Modelo base del que deriva; proposito general |
| LLM generalista con system prompt (p. ej. modelos de 1-3 B) | Variable | Variable | Variable | Variable | Requiere prompt de sistema para la tarea de limpieza; el autor lo presenta como alternativa mas lenta |

No se dispone de datos de rendimiento comparativos publicados para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidad multilingue.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un modelo base pequeno y con un dataset de limpieza no descrito, el riesgo de sesgos heredados del base no puede descartarse.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de reescritura de texto, un modelo pequeno puede introducir cambios no deseados en el contenido.
- No se especifica la longitud de contexto, lo que limita el diseno de integraciones con transcripciones largas.
- No se detallan los niveles de cuantizacion incluidos en el repositorio GGUF, lo que dificulta estimar requisitos de memoria con precision.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base es de LiquidAI y no se detallan en la informacion proporcionada las condiciones de la licencia del base; conviene verificarlas antes de un uso comercial.
- El modelo esta orientado a una unica tarea (cleanup de transcripciones); no debe asumirse su utilidad para generacion abierta, codigo o razonamiento.
- El numero de descargas (403) y likes (1) es bajo; no hay evidencia de comunidad ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anmxlr/wisprbroke_lfm2.5-1.2b
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base-GGUF
- Aplicacion WisprBroke: https://www.anmxlr.dev/wisprbroke

# Jaydonpalmer/Bit-2B-GGUF

## Resumen

Bit 2B es un ajuste fino del modelo Qwen3.5-2B (desarrollado por el equipo Qwen de Alibaba bajo licencia Apache 2.0) realizado por Larpbase con Nyx para la aplicacion Offline AI. El modelo esta disenado especificamente para uso sin conexion en dispositivos moviles, empaquetado en formato GGUF para su ejecucion con llama.cpp. Resuelve un problema concreto: los modelos base de 2B tienden a entrar en bucles de repeticion o a no terminar sus respuestas, y Bit 2B ha sido entrenado para responder de forma directa, detenerse al terminar y manejar seguimientos conversacionales.

El modelo cuenta con 1.942.653.248 parametros (aproximadamente 1.88 mil millones segun su propia model card) y se distribuye en dos cuantizaciones: Q8_0 (2.08 GB) y Q4_K_M (1.31 GB). Soporta ingles y espanol, y esta optimizado para respuestas concisas con un limite practico de 700 tokens en las pruebas realizadas. Su relevancia radica en que ofrece un modelo conversacional ligero, con citas de resultados web estilo [1] y capacidad de admitir desconocimiento ante palabras inventadas, todo ello ejecutable en hardware movil.

La arquitectura subyacente es la de Qwen3.5-2B, un transformer denso (no MoE) con 2B parametros. El ajuste se realizo mediante LoRA de rango 64 con 62.5M parametros entrenables, fusionados posteriormente en los pesos finales. La plantilla de chat es la de Qwen, con la particularidad de que cada respuesta comienza con un bloque think vacio, lo que fuerza al modelo a no iniciar razonamiento encadenado y responder de inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3.5-2B) |
| Parametros totales | 1.942.653.248 (aprox. 1.88B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (2.08 GB), Q4_K_M (1.31 GB) |
| Idiomas soportados | Ingles (en), Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Bit 2B parte de Qwen3.5-2B, un transformer denso de aproximadamente 1.88B parametros. El ajuste fino se realizo mediante LoRA de rango 64 con 62.5M parametros entrenables, fusionados en los pesos finales, manteniendo los pesos congelados en fp16. El entrenamiento se llevo a cabo en dos GPUs Kaggle T4 y utilizo 43.323 ejemplos (9.7M tokens), compuestos por: 15.178 respuestas generadas por Qwen3.6-35B-A3B (preguntas generales, temas de Wikipedia, chat, codigo y problemas matematicos), 14.000 ejemplos de resultados web construidos a partir de SQuAD v2 y SQuAD-es v2, 6.252 seguimientos conversacionales (de OpenAssistant oasst2 y el propio conjunto de preguntas de Bit) y 6.356 preguntas propias de Bit (significados de palabras de WordNet y Wiktionary en espanol, traduccion ingles-espanol de MUSE, matematicas, nombre y charla informal).

Una innovacion tecnica destacable es la eliminacion de respuestas que se repetian en los datos de entrenamiento, lo que redujo drasticamente los bucles de repeticion. Ademas, la plantilla de chat fuerza un bloque think vacio al inicio de cada respuesta, lo que impide que el modelo inicie razonamiento encadenado y garantiza respuestas inmediatas. Las respuestas de Wikipedia cuyos nombres y numeros no aparecian en el articulo fueron descartadas, y los temas en los que el modelo profesor fallaba se convirtieron en ejemplos de "prefiero no adivinar". La perdida en tokens de respuesta retenidos mejoro de forma consistente: chat 1.47 a 1.10 (ingles) y 1.61 a 1.10 (espanol); codigo 0.66 a 0.44; matematicas 0.61 a 0.18; Wikipedia 1.50 a 1.07; resultados web 1.17 a 0.13.

## Capacidades

- Generacion de texto conversacional con respuestas directas y concisas (mediana de 62 tokens en Q8_0, 59 en Q4_K_M).
- Razonamiento basico y respuesta a preguntas generales, incluyendo temas de Wikipedia y cultura general.
- Generacion de codigo y resolucion de problemas matematicos (entrenado con ejemplos de codigo y problemas matematicos).
- Manejo de seguimientos conversacionales multi-turno (entrenado con 6.252 ejemplos de follow-ups).
- Respuesta basada en resultados web con citas estilo [1] (entrenado con 14.000 ejemplos de SQuAD v2 y SQuAD-es v2).
- Capacidad multilingue en ingles y espanol, incluyendo traduccion entre ambos idiomas (entrenado con datos de MUSE).
- Habilidad para admitir desconocimiento ante palabras inventadas ("I don't know that word.").
- Autoconocimiento: sabe su nombre (Bit 2B), su creador (Larpbase) y su tamano (aproximadamente 1.88 mil millones de parametros), y solo nombra su modelo base cuando se le pregunta explicitamente.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No soporta vision ni audio.
- No inicia razonamiento encadenado (thinking mode desactivado por diseno mediante bloque think vacio).

## Casos de uso

- Asistente conversacional offline en dispositivos moviles: el modelo esta disenado para ejecutarse en la aplicacion Offline AI con llama.cpp, ocupando entre 1.31 GB (Q4_K_M) y 2.08 GB (Q8_0), lo que lo hace viable en telefonos de gama media-alta sin conexion a internet.
- Atencion al cliente automatizada en entornos sin conectividad: puede gestionar conversaciones multi-turno con seguimientos gracias a su entrenamiento en 6.252 ejemplos de follow-ups, respondiendo de forma directa y deteniendose al terminar.
- Respuesta aumentada con resultados web: el modelo puede citar fuentes estilo [1] a partir de resultados de busqueda inyectados en el contexto, util para asistentes que combinan busqueda web con generacion local.
- Traduccion ingles-espanol y espanol-ingles: entrenado con datos de MUSE, adecuado para traducciones simples en entornos offline o de baja latencia.
- Generacion de codigo asistida en entornos sin conexion: aunque limitado por su tamano, puede generar fragmentos de codigo y resolver problemas matematicos basicos, util para editores o IDE con asistencia local.
- Educacion y consulta de definiciones: entrenado con significados de WordNet y Wiktionary en espanol, puede responder preguntas sobre vocabulario y definiciones, ademas de admitir desconocimiento ante terminos inventados.
- Prototipado rapido y pruebas de concepto: al ser un GGUF ligero con licencia Apache 2.0, es adecuado para experimentar con pipelines de generacion de texto en hardware modesto sin coste de API.

## Benchmarks y rendimiento

| Metrica | Bit 2B Q8_0 | Bit 2B Q4_K_M | Qwen3.5-2B (base) |
|---|---|---|---|
| Se repite o no termina (40 preguntas abiertas, limite 700 tokens) | 0 / 40 | 0 / 40 | 15 / 20 (test propio del entrenamiento) |
| Longitud mediana de respuesta | 62 tokens | 59 tokens | No disponible |
| Respuestas correctas desde resultados web (120 preguntas retenidas) | 85 | No disponible | 66 |
| Menciona Qwen en preguntas sobre si mismo (55 respuestas) | 3 / 55 | 2 / 55 | No disponible |

Perdida en tokens de respuesta retenidos (Qwen3.5-2B a Bit 2B): chat 1.47 a 1.10 (ingles), 1.61 a 1.10 (espanol); codigo 0.66 a 0.44; matematicas 0.61 a 0.18; Wikipedia 1.50 a 1.07; resultados web 1.17 a 0.13.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.5-3 GB para Q8_0 (2.08 GB de pesos mas overhead de contexto y KV cache); aproximadamente 1.5-2 GB para Q4_K_M (1.31 GB de pesos mas overhead).
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM para Q8_0; GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 pueden ejecutarlo con holgura. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (probado con la version b11700 en el motor de la app Offline AI), y por extension compatible con Ollama y otros runners basados en llama.cpp. No se menciona soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma numerica. La model card indica que en un telefono es aproximadamente el doble de lento que Bit 1B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bit 2B | 1.88B | No disponible | Apache 2.0 | GGUF | Ajuste de Qwen3.5-2B para offline; sin bucles de repeticion; EN/ES |
| Bit 1B | No disponible | No disponible | No disponible | GGUF | Version menor del mismo proyecto; aproximadamente 2x mas rapido en telefono |
| Qwen3.5-2B | 2B (aprox.) | No disponible | Apache 2.0 | Safetensors (base) | Modelo base; segun la model card, se repite o no termina en 15 de 20 preguntas en el test del entrenamiento |

## Limitaciones y advertencias

- Es un modelo de 2B: sin busqueda web puede inventar hechos sobre personas poco conocidas y no conoce noticias recientes (su conocimiento termina donde termina el de Qwen3.5-2B).
- Riesgo de alucinacion en temas especializados o poco representados en los datos de entrenamiento; la model card recomienda verificar cualquier dato importante.
- En telefono es aproximadamente el doble de lento que Bit 1B, lo que puede afectar a la experiencia en dispositivos de gama baja.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible, lo que limita su uso en pipelines agenticos complejos.
- No inicia razonamiento encadenado (thinking mode desactivado por diseno), por lo que no es adecuado para tareas que requieran razonamiento multi-paso profundo.
- Soporte limitado a ingles y espanol; no se garantiza calidad en otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide evaluar su idoneidad para tareas con documentos largos.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base Qwen3.5-2B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, se recomienda revisar los terminos del modelo base.
- El modelo afirma llamarse Bit 2B y ser creado por Larpbase; en 3 de 55 respuestas (Q8_0) y 2 de 55 (Q4_K_M) menciona Qwen al preguntarle sobre si mismo, lo que puede generar confusion en aplicaciones de marca blanca.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaydonpalmer/Bit-2B-GGUF
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo hermano Bit 1B: https://huggingface.co/Jaydonpalmer/Bit-1B-GGUF
- Aplicacion Offline AI: no disponible
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Paper o blog de Larpbase: no disponible

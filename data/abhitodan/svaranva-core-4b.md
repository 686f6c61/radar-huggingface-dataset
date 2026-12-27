# Abhitodan/svaranva-core-4b

## Resumen
SVARANVA Core 4B es un ajuste fino (fine-tune) orientado a dialogo hablado del modelo Qwen3-4B de Qwen (Alibaba Cloud), publicado por el usuario Abhitodan en Hugging Face. Se distribuye como GGUF cuantizado en Q4_K_M (2,38 GiB) y esta pensado para asistentes de voz offline que se ejecutan sobre CPU mediante llama.cpp y con baja latencia.

El modelo parte de Qwen3-4B, un transformer de 4.022.468.096 parametros con licencia Apache-2.0, y lo adapta para que las respuestas habladas sean concisas (una o dos frases) y carezcan de markdown, listas o bloques de codigo, elementos que no se leen bien cuando el texto se convierte en voz. Ademas incorpora continuaciones conscientes de interrupciones (marcadores con guion largo) y un tono que reconoce los limites de una voz sintetica.

Es relevante ahora porque cubre un nicho concreto: asistentes por voz privados y sin conexion, con soporte para ingles, hindi y espanol, y con el modelo base disponible bajo licencia permisiva Apache-2.0. El contexto maximo no aparece indicado en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B; detalles de atencion no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en), hindi (hi) y espanol (es), segun metadatos; la model card menciona tambien Hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

Otros datos: tamano del repositorio en el Hub de 2,5 GB; etiquetas gguf, llama.cpp, voice-assistant, spoken-dialogue, multilingual, svaranva, text-generation, conversational, endpoints_compatible. Descargas registradas: 0; likes: 0.

## Arquitectura y entrenamiento
El modelo es un ajuste fino supervisado del modelo base Qwen/Qwen3-4B, sin cambio de arquitectura declarado. La model card no detalla el proceso de entrenamiento (numero de tokens, composicion del dataset ni uso de RLHF o DPO), por lo que esos datos figuran como no disponibles.

Las innovaciones que documenta el autor son de comportamiento en inferencia: logra una compliance hablada del 100% frente al 87,5% del base (cero markdown, listas o bloques de codigo), una longitud media de 21,5 palabras frente a 23,5 del base, un 100% de respuestas que no simulan sentimientos ni conciencia, y continuaciones conscientes de interrupciones marcadas con guion largo en ingles, hindi, Hinglish y espanol. El autor evaluo tambien una combinacion con Qwen3-0.6B como modelo borrador para decodificacion especulativa, que reduce ligeramente el tiempo total mediano.

## Capacidades
- Generacion de texto conversacional para respuestas habladas, con formato limpio sin markdown ni listas.
- Respuestas concisas de una o dos frases (media de 21,5 palabras en el benchmark del autor).
- Dialogo multilingue en ingles, hindi y espanol, con soporte adicional para Hinglish.
- Continuaciones conscientes de interrupciones mediante marcadores con guion largo.
- Reconocimiento explicito de los limites de una voz sintetica: no simula sentimientos ni conciencia.
- Despliegue en CPU via llama.cpp en formato GGUF Q4_K_M.
- Tool calling / function calling: no documentado.
- Capacidades de vision o audio nativo: no disponibles (es un modelo de texto que se usa como cerebro de asistentes de voz).
- Modo de razonamiento del Qwen3 base: no documentado para este fine-tune.

## Casos de uso
- Asistente de voz offline en Raspberry Pi o mini-PC: el GGUF Q4_K_M de 2,38 GiB se ejecuta por CPU con llama.cpp y genera respuestas de una o dos frases listas para text-to-speech, sin conexion a internet.
- Atencion al cliente automatizada por telefono: las respuestas sin markdown y de longitud corta se adaptan a sintesis de voz, con soporte para conversaciones en ingles, hindi y espanol.
- Integracion en sistemas de altavoces inteligentes locales: permite procesar las peticiones en dispositivo, evitando enviar audio a servicios en la nube.
- Aplicaciones de accesibilidad: dictado y lectura de respuestas breves para usuarios con discapacidad visual, con baja latencia (TTFT mediano de 314,1 ms en el benchmark del autor).
- Educacion y aprendizaje de idiomas: practica de conversacion en ingles, hindi o espanol con respuestas concisas y controladas en longitud.
- Prototipos de agentes conversacionales embebidos: como base para asistentes de bajo coste en dispositivos IoT que no dispongan de GPU.
- Sistemas con turnos interrumpidos: la gestion de interrupciones mediante marcadores permite reanudar el discurso cuando el usuario interrumpe al asistente.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre 24 prompts hablados retenidos en EN/HI/ES, con 8 hilos de CPU:

| Metrica | Qwen3-4B Base | svaranva-core-4b | svaranva-core-4b + Qwen3-0.6B Draft |
|---|---:|---:|---:|
| Cumplimiento hablado | 87,5% | 100,0% | 100,0% |
| Palabras medias | 23,5 | 21,5 | 21,6 |
| TTFT mediano | no disponible | 314,1 ms | 313,3 ms |
| Tiempo total mediano | no disponible | 2567,8 ms | 2387,7 ms (-7%) |

La model card tambien cita mejoras en las metricas de formato: cero markdown en el 100% de las respuestas (frente al 91,7% del base) y un 100% de respuestas sin sentimientos o conciencia simulados (frente al 95,8% del base). No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM para inferencia: aproximadamente 2,4-3 GiB con la cuantizacion Q4_K_M (fichero de 2,38 GiB) mas el overhead de contexto de llama.cpp.
- Cabe en CPU sin GPU: el autor lo diseno para asistentes offline sobre CPU con 8 hilos; no se indica un minimo de RAM, aunque 4 GB de RAM es un requisito razonable para el modelo y su contexto.
- GPU recomendadas: no disponibles; no se documentan pruebas en GPU. Con 4.022 millones de parametros y cuantizacion Q4_K_M, cualquier GPU consumer de 8 GB o mas podria alojarlo, pero ese dato no aparece verificado en la informacion.
- Opciones de despliegue: llama.cpp (formato nativo GGUF). No se menciona compatibilidad explicita con vLLM, Ollama ni TGI, aunque la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: TTFT mediano de 314,1 ms y tiempo total mediano de 2567,8 ms sobre 8 hilos de CPU (benchmark del autor); con Qwen3-0.6B como borrador para decodificacion especulativa, el tiempo total baja a 2387,7 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| svaranva-core-4b | 4.022 M | no disponible | 100% compliance hablada en su benchmark (24 prompts) | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen3-4B (base) | 4.022 M | no disponible | 87,5% compliance hablada en el mismo benchmark | Apache-2.0 | Hub publico de Qwen |
| Qwen3-0.6B | no disponible | no disponible | usado como borrador especulativo | no disponible | Hub publico de Qwen |

La comparativa con otros modelos ajustados para voz (por ejemplo, variantes de Llama 3 o Gemma cuantizadas en GGUF) no es posible con los datos proporcionados.

## Limitaciones y advertencias
- Modelo sin descargas ni likes publicados; no hay validacion externa independiente del autor.
- El benchmark es muy reducido (24 prompts retenidos en 3 idiomas) y no cubre tareas generales de razonamiento, codigo o matematicas.
- No se documenta la longitud de contexto, ni como se comporta con conversaciones muy largas.
- Al estar limitado a respuestas cortas (una o dos frases), no es adecuado para tareas que requieran explicaciones extensas o codigo.
- El soporte de hartware, cuantizaciones alternativas y tool calling no esta documentado.
- Licencia Apache-2.0 permisiva para uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE por la atribucion heredada de Qwen y llama.cpp.
- Riesgo de alucinacion inherente a un modelo de 4B sin datos de evaluacion de fiabilidad publicados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Abhitodan/svaranva-core-4b
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio llama.cpp (mencionado en la model card): https://github.com/ggml-org/llama.cpp
- No se encontraron otros enlaces (papers, blogs, demos) en la informacion disponible.

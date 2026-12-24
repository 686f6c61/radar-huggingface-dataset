# akalira/akalira-0.1-spark

## Resumen

Akalira-0.1-Spark es un adaptador LoRA de rango bajo publicado por el autor akalira (proyecto Akalira AI) sobre el modelo base Qwen3-8B. No es un modelo completo: el repositorio contiene únicamente los adaptadores PEFT (en safetensors) y conversiones GGUF de 3 y 4 bits del adaptador, con 1.032.192 parámetros entrenables sobre los 8.191.767.552 totales del modelo base. Su objetivo es asistir en indonesio para preguntas generales, programación, aritmética y redes informáticas, además de inglés.

El entrenamiento es un experimento pequeño y reproducible: 64 actualizaciones del optimizador NF4 en CPU (40,3 minutos, 5,62 GiB de RSS pico), rango 8 sobre las seis últimas capas de atención y 64 ejemplos sintéticos muestreados de 172 disponibles. La relevancia de esta ficha es metodológica más que de rendimiento: documenta un flujo completo de ajuste fino LoRA en CPU y su empaquetado en GGUF, con evaluaciones honestas que muestran que el adaptador no mejora de forma consistente al base.

El contexto nativo de Qwen3-8B es de 32.768 tokens, con extensión YaRN evaluada por el upstream hasta 131.072; el autor solo ha probado asignación de 8K y respuestas cortas, no recuperación completa a 8K. La licencia es Apache-2.0 y el despliegue recomendado es llama.cpp con cuantización Q4_K_M, 2 hilos de CPU, contexto de 8.192 y caché KV en q8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-8B) con adaptadores LoRA de rango 8 en las seis ultimas capas de atencion |
| Parametros totales | 8.191.767.552 (incluye 1.032.192 parametros entrenables LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 nativo; extension YaRN evaluada por el upstream a 131.072; probado por el autor hasta 8.192 |
| Tipos de cuantizacion | GGUF 3 bits (Q3_K_M) y 4 bits (Q4_K_M); base NF4 para entrenamiento y carga PEFT |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT/safetensors (adaptador) y GGUF (adaptadores cuantizados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B de Qwen (Alibaba Cloud), cargado a traves de la base de entrenamiento NF4 de Unsloth. Sobre el se entrenaron adaptadores LoRA de rango 8 aplicados a las seis ultimas capas de atencion, con 1.032.192 parametros entrenables. El procedimiento consistio en 64 actualizaciones del optimizador NF4 ejecutadas en CPU, tardando 40,3 minutos con un pico de memoria RSS de 5,62 GiB.

Los datos de entrenamiento son 64 ejemplos sinteticos muestreados de un conjunto de 172 disponibles, orientados a conversacion general en indonesio, programacion, aritmetica y redes. No se menciona RLHF, DPO ni datos humanos en la informacion disponible. El autor describe explicitamente el experimento como pequeno y sintetico, no como una referencia de proposito general. Las dependencias exactas de la base y los digests SHA-256 estan en `model-info.json` del repositorio.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con prioridad declarada para el indonesio.
- Asistencia en programacion: el autor reporta codigo `is_prime` que supero 14 casos funcionales con enteros pequenos.
- Aritmetica: el autor reporta un calculo correcto de Rp279.500 en una de las pruebas.
- Redes informaticas: respuesta VLSM sin limite de tokens que termino de forma natural a los 1.029 tokens generados y supero las 10 comprobaciones de hechos sobre red, prefijo y direcciones.
- Generacion de codigo y de respuestas con terminacion por EOS y por agotamiento de contexto, sin limite artificial de tokens generados.
- Carga mediante PEFT junto a la base NF4 fijada, o mediante runtime GGUF de llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de atencion en indonesio: el modelo puede gestionar conversaciones de soporte multi-turno en indonesio aprovechando el contexto nativo de 32.768 tokens del base Qwen3-8B, apropiado para consultas frecuentes en idioma local.
- Ayuda a la programacion en entornos sin GPU: con Q4_K_M y 2 hilos de CPU se puede desplegar un asistente de codigo basico en portatiles o servidores modestos con 5-6 GiB de RAM, como muestra el perfil de 1,48-2,16 tok/s a 8K de contexto.
- Calculo de subredes y VLSM en herramientas de administracion de red: las pruebas del autor muestran respuestas completas con verificacion de prefijos y direcciones, util para un asistente de configuracion de red que explique asignaciones de direcciones.
- Educcion y ejercicios de aritmetica en indonesio: el modelo responde a calculos sencillos con formato local (rupiah), adecuado para demos educativas o prototipos de tutoria.
- Prototipo de investigacion sobre LoRA en CPU: el repositorio incluye codigo de entrenamiento, datasets sinteticos y detalles de reproduccion, lo que lo convierte en una plantilla para probar flujos de ajuste fino NF4 de bajo coste.
- Integracion en pipelines de llama.cpp: el autor proporciona `DEPLOY.md` con integracion API, Windows, GPU y Vercel, util para desplegar un chatbot de demostracion con llama-server sin infraestructura de GPU.
- Evaluacion comparativa de adaptadores: los ficheros `bench-8b-final.json` y las tablas del model card permiten reproducir protocolos de evaluacion de respuesta multiple para medir el efecto real del adaptador frente al base.

## Benchmarks y rendimiento

Evaluacion de opcion multiple en el runtime GGUF seleccionado (respuesta generada como letra, sin garantia de capacidades amplias):

| Test set | Base | Adapter |
|---|---:|---:|
| new-holdout | 10/12 | 9/12 |
| coding-benchmark | 11/12 | 11/12 |
| final-benchmark | 8/12 | 9/12 |
| spark8-holdout | 5/12 | 5/12 |

Ambos, base y adaptador, obtuvieron 34/48 en el holdout independiente. La version previa Spark 4B obtuvo 8/12 en spark8-holdout frente a 5/12 de la version 8B con el mismo protocolo de generacion de letra. El autor indica que la validacion NF4 se detuvo tras el entrenamiento por lentitud de la evaluacion en CPU y que no se reclama puntuacion NF4.

Rendimiento y memoria en CPU con dos prompts de longitud fija:

| Configuracion | Generacion tok/s | RSS pico (GiB) | Contexto | Hilos |
|---|---:|---:|---:|---:|
| 8b-Q4_K_M-t2 | 1,41-1,59 | 5,08 | 4.096 | 2 |
| 8b-Q3_K_M-t2 | 1,31-1,66 | 4,24 | 4.096 | 2 |
| 8b-Q4-context8k | 1,48-2,16 | 5,38 | 8.192 | 2 |
| 8b-Q4-draft | 1,11-1,44 | 5,97 | 4.096 | 2 |
| 8b-Q4-ngram | 1,39-1,56 | 5,08 | 4.096 | 2 |
| 4b-baseline | 2,81-3,21 | 2,72 | 4.096 | 2 |

La prueba completa de 8K alcanzo 6,06 GiB de RSS pico.

## Requisitos de hardware

- VRAM/RAM para inferencia con GGUF Q4_K_M: pico de RSS de 5,08 GiB a 4.096 de contexto y 5,38 GiB a 8.192 con 2 hilos de CPU; la prueba completa de 8K llego a 6,06 GiB.
- Con Q3_K_M el pico baja a 4,24 GiB a 4.096 de contexto.
- Cabe en GPU de consumo con al menos 8 GB de VRAM en Q4_K_M, aunque el autor no ha publicado mediciones en GPU; los perfiles de GPU y contexto largo se proporcionan pero no estan verificados en este hardware.
- CPU: el perfil recomendado es 2 hilos con Q4_K_M, contexto 8.192 y cache KV en q8. No se requieren GPUs para el despliegue de referencia.
- Opciones de despliegue: llama.cpp (version b13683), llama-server con el script `spark_chat.py` y descarga mediante `fetch_weights.py`; PEFT para cargar el adaptador sobre la base NF4 fijada. No se menciona soporte de vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput en CPU: 1,41-1,59 tok/s en Q4_K_M a 4.096 y 1,48-2,16 tok/s a 8.192; la variante 4B de referencia alcanza 2,81-3,21 tok/s. El autor indica que el 8B es mas lento que Spark 4B y no es uniformemente mejor.
- No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en holdout del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akalira-0.1-Spark (adaptador sobre Qwen3-8B) | 8.191.767.552 totales, 1.032.192 LoRA | 32.768 nativo; 8.192 probado | 34/48 junto al base | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen3-8B (base) | 8B | 32.768 nativo; YaRN a 131.072 | 34/48 | Apache-2.0 | Hugging Face |
| Spark 4B (release previo de Akalira) | No detallado en la informacion | 4.096 en las pruebas | 8/12 en spark8-holdout frente a 5/12 del 8B | No disponible en la informacion | GitHub del proyecto |

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora de forma consistente al base: iguala o empeora en tres de los cuatro conjuntos y empata en el holdout agregado de 34/48.
- El entrenamiento usa 64 ejemplos sinteticos de 172 disponibles; el autor advierte que un experimento tan reducido no demuestra inteligencia ni seguridad generales.
- Riesgo de respuestas inexactas o incompletas: el autor pide verificar respuestas y codigo en usos importantes.
- El codigo `is_prime` generado tiene limites con flotantes en enteros de tamano extremo, segun la propia model card.
- Los perfiles de GPU y de contexto largo no estan verificados en el hardware del autor; la recuperacion completa a 8K no se ha probado, solo asignacion de 8K y respuestas cortas.
- No cargar el adaptador aislado: requiere la base NF4 fijada o el runtime GGUF correspondiente, cuyas dependencias y digests estan en `model-info.json`.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no deberia asumirse su disponibilidad en produccion.
- Cobertura linguistica limitada a indonesio e ingles; el resto de idiomas no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y 0,0 GB de tamano de repo, lo que sugiere un experimento muy reciente sin validacion externa.
- Licencia Apache-2.0 permite uso comercial, pero hereda las condiciones y limitaciones del modelo base Qwen3-8B; consultar `LICENSE` y `NOTICE`.

## Enlaces

- [Hugging Face: akalira/akalira-0.1-spark](https://huggingface.co/akalira/akalira-0.1-spark)
- [Repositorio GitHub del proyecto](https://github.com/Maulidan45/akalira-0.1-spark)
- [Modelo base Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)

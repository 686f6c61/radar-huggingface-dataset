# jchalrey/Qwen4-35B-A3B-LES-IQ3_XXS

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado a partir de la familia Qwen4. Esta ficha cubre el repositorio `jchalrey/Qwen4-35B-A3B-LES-IQ3_XXS`, un reempaquetado en formato GGUF de la cuantizacion IQ3_XXS (3 bits) publicada por ISTA-DASLab, sin cambios en los bytes de los tensores.

Su relevancia principal es de despliegue: el reempaquetado separa la parte densa del modelo (atencion, router, experto compartido, embeddings, cabeza de salida y capa MTP 40) de los expertos enrutados por capa, y se disena para funcionar junto con Poentje, un fork de llama.cpp con streaming desde SSD. Segun el autor, permite ejecutar un modelo MoE de 35B en un Mac mini M4 con 16 GB de memoria a 24-26 tokens/s, con unos 8,3 GB de memoria propiedad del proceso y 10,5 GB de pico del sistema.

El repositorio ocupa 15,5 GB y requiere ademas una tabla n-gram de 22 GB de ISTA-DASLab, por lo que la huella total en disco ronda los 36 GB. Se distribuye bajo licencia Apache-2.0 y esta etiquetado para llama.cpp, Apple Silicon, macOS y modelos locales de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con capa MTP/n-grama next-quality (layer 40) y tabla de n-gramas de decodificacion especulativa |
| Parametros totales | 35B (segun nombre del modelo y model card; el repo no detalla el desglose) |
| Parametros activos | 3B (segun nombre del modelo, sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_XXS (3 bits, esquema GSQ-RCO de ISTA-DASLab); tabla n-gram en Q8_0 |
| Idiomas soportados | No disponible en la informacion proporcionada; las pruebas del autor usan preguntas en neerlandes e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (parte densa `Qwen4-35B-A3B-kern-00001-of-00002.gguf`; expertos en `experts/layer_000.bin` a `layer_040.bin` y `manifest.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros con 3B activos por token. El empaquetado de jchalrey no modifica ni la arquitectura ni los pesos: cada tensor contiene exactamente los mismos bytes que el GGUF de origen de ISTA-DASLab. Lo que cambia es la organizacion de ficheros: la parte densa (atencion, router, experto compartido, embeddings, cabeza de salida y la capa 40 de MTP/next-n) va en un unico GGUF que conserva la informacion de tensores, mientras que los expertos enrutados de cada capa se distribuyen en ficheros binarios independientes con layout `layer_major_expert` y un manifiesto que da offsets y tamanos por experto.

Ese layout es una precondicion para el streaming desde SSD: el runtime mantiene en memoria la parte densa y una ventana de slots de expertos por capa (78 slots por capa en las mediciones del 31 de diciembre, 102 el 24 de diciembre) y lee del disco los expertos restantes. Ademas, el runtime incorpora decodificacion especulativa mediante MTP-1 y una tabla de n-gramas Q8_0 (21.760.487.616 bytes, sha256 `537fac733dd303202d4d13e517fd27eb0726b4e6452a45ae6540fa5db067ba0e`) que acelera las tareas de copia literal desde el prompt. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO del modelo base. La unica cifra de calidad publicada es de ISTA-DASLab: el 100,2 % de la puntuacion bf16, promedio de cinco benchmarks (76,08 frente a 75,91), medida por ellos y no por el autor del reempaquetado.

## Capacidades

- Generacion de texto autoregresiva en modelos locales de arquitectura MoE, orientada a uso en escritorio.
- Decodificacion especulativa integrada: MTP-1 y tabla n-gram opcional activable por peticion.
- Aceleracion de tareas de copia o reescritura literal del prompt (correccion de correos, plantillas, extraccion), con subidas de 26,1 a 28,5 tokens/s o de 30,4 a 49,7 tokens/s segun la medicion.
- Servidor compatible con la API de OpenAI en `http://localhost:8099/v1`, uso directo desde clientes de chat y agentes que permitan endpoint propio.
- Soporte de streaming de expertos MoE desde SSD mediante Poentje (fork de llama.cpp con backend Metal).
- Capacidad multilingue: no documentada en la informacion proporcionada; las mediciones del autor usan neerlandes e ingles.
- Tool calling, function calling, agentes multi-paso, vision, audio y modo de razonamiento: no documentados en la informacion disponible.

## Casos de uso

- Inferencia local en Mac mini M4 con 16 GB: es el escenario objetivo declarado. El modelo cabe con unos 8,3 GB de memoria del proceso y 10,5 GB de pico del sistema, a 24-26 tokens/s, sin crecimiento de swap en las ejecuciones medidas.
- Asistente de escritura y correccion de texto en local: el runtime mide entre 30 y 49,7 tokens/s en tareas de correccion de correo con la tabla n-gram activada, lo que resulta adecuado para reescritura y ajuste de borradores con baja latencia.
- Sustitucion de API remota por endpoint local compatible con OpenAI: al exponerse en `http://localhost:8099/v1`, cualquier aplicacion que acepte endpoint propio puede apuntar al servidor y evitar enviar datos fuera del equipo.
- Extraccion y transformacion de textos largos con copia literal: tareas donde la salida repite fragmentos del prompt (formularios a JSON, resumenes con citas literales) se benefician de la tabla n-gram, que elevó el rendimiento de 26,1 a 28,5 tokens/s en las 11 tareas de copia medidas.
- Prototipado y evaluacion de modelos MoE en portatiles Apple Silicon: el reempaquetado permite experimentar con un MoE de 35B en hardware de 16 GB, algo que sin streaming de expertos no seria viable, para comparar configuraciones de ventana de expertos (78 frente a 102 slots por capa).
- Pruebas de agentes y clientes de chat en local: el servidor expone la interfaz OpenAI estandar, de modo que frameworks de agentes pueden validarse en una maquina personal antes de pasar a produccion, con la salvedad de que la velocidad depende del espacio libre de memoria.

## Benchmarks y rendimiento

El autor no ha medido perplejidad. La calidad reportada es la de ISTA-DASLab, no verificada por el reempaquetador.

| Metrica | Valor | Fuente / condiciones |
|---|---|---|
| Calidad frente a bf16 (5 benchmarks) | 100,2 % (76,08 frente a 75,91) | ISTA-DASLab, model card del modelo base |
| Escritura, defecto MTP-1, 23 preguntas, 2 pasadas | 24,4 tokens/s | Mac mini M4, 16 GB, temperatura 0, 31 dic |
| Escritura, clon limpio con los pasos del README | 24,4 a 25,5 tokens/s | Mac mini M4, 16 GB, 31 dic |
| Sin drafting -> MTP-1 (41 preguntas) | 23,1 -> 26,0 tokens/s | Mac mini M4, 16 GB, 24 dic |
| Correccion de correo, n-gram off -> on (2 correos) | 30,4 -> 49,7 y 30,0 -> 44,0 tokens/s | Mac mini M4, 16 GB, 31 dic |
| 11 tareas de copia del prompt, n-gram off -> on | 26,1 -> 28,5 tokens/s | Mac mini M4, 16 GB, 31 dic |
| Lista corta de drafting y emparejamiento de 24 tokens, off -> on | 23,0 -> 23,9 tokens/s | Mac mini M4, 16 GB, 31 dic |
| La misma prueba en 11 tareas de copia | 24,0 -> 26,8 tokens/s | Mac mini M4, 16 GB, 31 dic |
| Lectura de un prompt de 3.362 tokens | unos 21 s | Mac mini M4, 16 GB, 24 dic |
| Memoria propiedad del proceso Poentje | 8,3 GB | 31 dic |
| Pico de memoria wired de todo el Mac (incluido macOS) | 10,5 GB | 31 dic |
| Ventana de expertos | 78 slots por capa (66 en las dos ultimas filas, 102 el 24 dic) | 31 dic / 24 dic |

La velocidad depende directamente de la ventana de expertos, es decir, de la memoria libre disponible. La mayoria de configuraciones se ejecuto una sola vez, por lo que el autor estima un ruido del 1-2 %.

## Requisitos de hardware

- Memoria: unos 8,3 GB para el proceso Poentje y 10,5 GB de pico de memoria wired del sistema completo; encaja en Macs con 16 GB.
- Disco: 15,5 GB para el repositorio, mas 22 GB de la tabla n-gram de ISTA-DASLab (21.760.487.616 bytes); el autor indica unos 36 GB totales con la tabla incluida.
- GPU recomendada: Mac mini M4 con 16 GB, unico hardware con mediciones publicadas. No hay datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el runtime Poentje y el streaming estan pensados para Apple Silicon con Metal.
- Capacidad de ejecucion en GPU de consumo: si, en Apple Silicon de 16 GB; no hay datos de tarjetas graficas dedicadas.
- Opciones de despliegue: Poentje (fork de llama.cpp con streaming SSD para MoE, compilado con `-DGGML_METAL=ON`, objetivo `llama-server`) exponiendo un endpoint OpenAI-compatible en `http://localhost:8099/v1`; llama.cpp aparece en las etiquetas. vLLM, TGI, Ollama y decodificacion especulativa estandar no estan soportados ni documentados para este reempaquetado.
- Latencia y throughput: 24-26 tokens/s en generacion, hasta 49,7 tokens/s en tareas de correccion de correo con n-gram activo, y unos 21 s para procesar un prompt de 3.362 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LES-IQ3_XXS (este) | 35B totales / 3B activos | No disponible | 24,4 tokens/s en Mac mini M4 16 GB; calidad 100,2 % de bf16 segun ISTA-DASLab | Apache-2.0 | GGUF reempaquetado para Poentje; requiere tabla n-gram de 22 GB |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Punto de partida de la cuantizacion; mismo 100,2 % de bf16 en cinco benchmarks | Apache-2.0 | GGUF de origen; incluye la tabla n-gram Q8_0 |
| Modelos MoE de ~30-35B con 3B activos en llama.cpp estandar | No disponible | No disponible | No disponible | No disponible | GGUF; en hardware de 16 GB requieren cuantizaciones mas agresivas y no admiten expertos fuera de memoria |

Las dos primeras filas son el mismo modelo en dos empaquetados distintos: la diferencia no esta en la calidad sino en la organizacion de los ficheros y en el runtime capaz de explotarla. No se han encontrado en la informacion proporcionada terceros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Es un reempaquetado, no una cuantizacion nueva: los pesos son identicos a los de ISTA-DASLab. Cualquier problema de calidad del cuantizado IQ3_XXS se hereda intacto.
- La tabla n-gram Q8_0 (22 GB) no esta incluida en el repositorio y es necesaria; sin ella el modelo no funciona tal como se describe en el arranque.
- Solo esta probado en un Mac mini M4 con 16 GB y está marcado como trabajo en curso. No hay validacion en otras maquinas, versiones de macOS ni GPUs dedicadas.
- El rendimiento depende del espacio libre de memoria a traves de la ventana de expertos (78 frente a 102 slots por capa), por lo que puede degradarse de forma apreciable con el uso de otras aplicaciones.
- La lectura de prompts es lenta en relacion con la generacion: unos 21 s para 3.362 tokens, lo que limita casos de uso con contextos largos o iterativos.
- La calidad solo esta respaldada por la medicion de ISTA-DASLab sobre cinco benchmarks, no por una evaluacion independiente del reempaquetado, y no se ha medido perplejidad.
- La mayoria de mediciones de velocidad son de una sola pasada, con ruido estimado del 1-2 %; el propio autor advierte de los cambios de configuracion entre el 24 y el 31 de diciembre.
- Los datos de contexto, idiomas soportados y capacidades de agente, tool calling o vision no se detallan en la informacion proporcionada; no deben asumirse.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos, pero no hay una evaluacion de conformidad ni garantias de calidad para produccion.
- Riesgo de alucinacion y sesgos no documentados en la informacion proporcionada; al tratarse de un modelo de 3 bits, el autor no informa de analisis especifico de degradacion por cuantizacion mas alla de la cifra agregada de ISTA-DASLab.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jchalrey/Qwen4-35B-A3B-LES-IQ3_XXS
- Modelo base (GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Model card del cuantizado de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tabla n-gram (fichero dentro del repo base): `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`
- Runtime Poentje (fork de llama.cpp con streaming SSD para MoE): https://github.com/9rada/POENTJE-MoE-streaming
- Instrucciones de arranque de Poentje: https://github.com/9rada/POENTJE-MoE-streaming#start
- Endpoint local compatible con OpenAI: http://localhost:8099/v1

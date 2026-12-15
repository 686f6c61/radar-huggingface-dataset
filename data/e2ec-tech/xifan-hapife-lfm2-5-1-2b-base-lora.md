# e2ec-tech/XiFan-Hapife-lfm2.5-1.2b-base-lora

## Resumen

XiFan-Hapife-lfm2.5-1.2b-base-lora es un paquete de artefactos derivados de LiquidAI/LFM2.5-1.2B-Instruct publicado por e2ec-tech para las funciones on-device de la aplicacion Android XiFan Family Assistant (XiFan-Hapife). No es un modelo nuevo entrenado desde cero: contiene una reexportacion del modelo base al formato LiteRT-LM (con cuantizacion de rango dinamico y pesos de 4 bits en los bloques transformer) parcheada para aceptar pesos LoRA en tiempo de ejecucion, junto con un adaptador LoRA independiente de rango 16 sobre las proyecciones de atencion.

La relevancia del repositorio es de caracter aplicado: demuestra un flujo completo de despliegue de un LLM de 1.2B en un telefono Android mediante LiteRT-LM, con un adaptador LoRA especializado en una tarea muy acotada (seleccionar una plantilla de pagina de solo lectura y sus parametros a partir de una frase, devolviendo un JSON de cuatro campos enumerados). El modelo base no fue reentrenado; el adaptador se entrena con PEFT sobre frases sinteticas generadas a partir de plantillas en chino, japones e ingles.

El repositorio tiene 0.7 GB, 73 descargas y 0 likes, y se distribuye bajo la licencia LFM Open License v1.0, con el umbral de uso comercial de la seccion 5 aplicable a estas obras derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2.5-1.2B-Instruct de Liquid AI), reexportado a LiteRT-LM con entradas adicionales para LoRA en tiempo de ejecucion |
| Parametros totales | 1.2B (modelo base); el adaptador LoRA es de rango 16 sobre proyecciones de atencion (5,177,344 bytes en disco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion de rango dinamico con pesos de 4 bits para los bloques transformer en el export LiteRT-LM |
| Idiomas soportados | zh, ja, en |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0; license: other) |
| Formato de pesos | `.litertlm` (662,274,048 bytes) y `.tflite` para el LoRA (5,177,344 bytes); no hay safetensors ni GGUF en el repositorio |

## Arquitectura y entrenamiento

El componente principal es el modelo base LiquidAI/LFM2.5-1.2B-Instruct sin reentrenar, reexportado a `.litertlm` con un exportador parcheado para que las capas de atencion acepten pesos LoRA en tiempo de ejecucion. Sin archivo LoRA, el artefacto se comporta como el modelo de chat base. El export no es byte-identico a ningun export oficial.

El adaptador `genapp-select-lfm.tflite` se entreno con PEFT sobre el modelo original: rango 8 durante el entrenamiento, ampliado a rango 16 para el runtime, solo en proyecciones de atencion y durante 300 pasos. Los datos de entrenamiento son exclusivamente frases sinteticas generadas a partir de plantillas de frase escritas para el proyecto, en chino, japones e ingles; no se usaron datos de usuario, registros de chat ni informacion personal. Los pesos LoRA se almacenan por separado y no se fusionan en el archivo base. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto en modo chat cuando se usa `lfm-base.litertlm` solo, como respaldo offline dentro de la aplicacion.
- Seleccion de plantilla y parametros: con el LoRA activo, el modelo emite un objeto JSON pequeno con cuatro campos enumerados (`template`, `period`, `category`, `cuisine`).
- Multilinguee en chino, japones e ingles para la tarea de seleccion.
- Ejecucion on-device en Android sobre CPU mediante LiteRT-LM 0.19.x.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento segun la informacion disponible.
- El LoRA no es util fuera del esquema de cuatro campos; el modelo no esta pensado para otros usos.

## Casos de uso

- Respaldo de chat offline en la app XiFan-Hapife: `lfm-base.litertlm` sin LoRA actua como modelo de conversacion local cuando no hay conectividad, con el modelo cargado en memoria en unos 3.5 s en un Xiaomi 11T.
- Seleccion de plantilla de pagina de solo lectura: a partir de una frase del usuario, el modelo combinado con el LoRA devuelve el identificador de plantilla y sus parametros (`period`, `category`, `cuisine`), que la app valida y repara antes de usar.
- Clasificacion de intencion acotada en tres idiomas: la tarea de seleccion cubre zh, ja y en, lo que permite atender usuarios de esas tres comunidades con un unico adaptador de 5 MB.
- Prototipado de adaptadores LoRA para Android: el repositorio sirve como referencia de un flujo PEFT -> export LiteRT-LM con entradas LoRA en runtime, incluido el parcheo del exportador.
- Evaluacion de latencia y memoria en dispositivos moviles: los datos publicados (7.7 s de media por peticion, 1217 MB de PSS tras la ejecucion) permiten dimensionar requisitos en telefonos de 8 GB de RAM.
- Distribucion verificable de artefactos en una app: el repositorio publica tamano y SHA-256 de cada archivo, y la app descarga una revision fijada y verifica integridad antes de usar, un patron reutilizable para otros despliegues on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, GSM8K, ARC y similares) en la informacion disponible; el autor indica explicitamente que no aplican a la combinacion base mas LoRA. Si se publican metricas de la tarea especifica de seleccion, medidas en un Xiaomi 11T (8 GB de RAM) con LiteRT-LM 0.19.1 en CPU:

| Conjunto de test | Peticiones | JSON valido | Utilizable |
|---|---|---|---|
| Conjunto original | 27 | 27 | 26 |
| Conjunto hold-out | 12 | 12 | 9 |
| Segundo conjunto nuevo | 92 | 92 | 83 |
| Tercer conjunto nuevo (sin frases compartidas con entrenamiento) | 90 | 90 | 78 |
| Total | 221 | 221 | 196 |

En escritorio con LiteRT-LM 0.19.2, el tercer conjunto dio 79/90. Metricas de velocidad y memoria en el mismo telefono:

| Metrica | Resultado |
|---|---|
| Tiempo de carga | 3.5 s |
| Tiempo por peticion | media 7.7 s, mediana 8.3 s, percentil 90 9.0 s, minimo 5.1 s, maximo 9.8 s |
| Memoria del proceso (PSS) antes de cargar, tras cargar, tras la ejecucion | 138, 1037, 1217 MB |
| Temperatura de bateria al inicio, pico, final | 26.2, 40.1, 40.0 °C |

Las peticiones se ralentizan al calentarse el telefono: unos 5 s al principio (26 °C) y unos 9 s despues (40 °C).

## Requisitos de hardware

- VRAM/RAM: el archivo base ocupa 662 MB en disco y el proceso alcanza 1217 MB de PSS tras la ejecucion en un telefono de 8 GB de RAM; el LoRA anade 5 MB.
- GPU recomendadas: no disponible; la evaluacion publicada es solo en CPU de telefono Android. En escritorio se menciona LiteRT-LM 0.19.2 sin detallar hardware.
- Cabe en hardware consumer: si, en telefonos Android de 8 GB de RAM; no hay datos de GPU consumer (RTX 4090, etc.).
- Opciones de despliegue: LiteRT-LM 0.19.x sobre Android (CPU) es el runtime previsto; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y los formatos `.litertlm` y `.tflite` no son directamente compatibles con ellos.
- Latencia y throughput: media de 7.7 s por peticion en Xiaomi 11T con el LoRA activo; carga de 3.5 s. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XiFan-Hapife-lfm2.5-1.2b-base-lora | 1.2B + LoRA rango 16 | no disponible | 196/221 utiles en tarea de seleccion (telefono) | LFM Open License v1.0 | Hugging Face, formato LiteRT-LM/TFLite |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible | no disponible en esta ficha | LFM Open License v1.0 | Hugging Face, modelo base oficial |
| Otros modelos on-device de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable en la informacion proporcionada es el modelo base oficial de Liquid AI, del que este repositorio es una obra derivada reexportada y con un adaptador LoRA. No se dispone de datos para comparar con otras familias de modelos on-device.

## Limitaciones y advertencias

- La seleccion de plantilla falla aproximadamente una vez de cada ocho en el conjunto de test; la app permite al usuario cambiar a una plantilla similar.
- La calidad de chat del base reexportado solo se ha comprobado superficialmente, no se ha evaluado en profundidad.
- No se ha probado el comportamiento con un archivo LoRA danado ni con un LoRA emparejado con un base distinto; la app rechaza esas combinaciones mediante checksum.
- Evaluado en un unico modelo de telefono (Xiaomi 11T); los numeros describen solo esos conjuntos de test.
- El LoRA solo produce el JSON de cuatro campos; fuera de ese esquema no es util y no debe usarse para generacion libre.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; en la tarea prevista el riesgo se mitiga porque la app valida y repara la salida y nunca ejecuta ni muestra texto libre del modelo.
- Restricciones de licencia: LFM Open License v1.0, con umbral de uso comercial de la seccion 5 (entidades con ingresos anuales de 10 millones de USD o mas) aplicable a estas obras derivadas; se deben conservar los avisos de copyright y atribucion de Liquid AI, Inc. El resumen del autor no constituye asesoramiento legal.
- El export `.litertlm` no es byte-identico a ningun export oficial y esta parcheado; no es una release oficial de Liquid AI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/e2ec-tech/XiFan-Hapife-lfm2.5-1.2b-base-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia: archivo `LICENSE` dentro del repositorio (LFM Open License v1.0)

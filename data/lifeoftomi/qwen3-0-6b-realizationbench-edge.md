# lifeoftomi/qwen3-0.6b-realizationbench-edge

## Resumen

Qwen3-0.6B RealizationBench edge es un adaptador LoRA de caracter exploratorio desarrollado por el usuario lifeoftomi para la competicion White Circle Halo (pista `ft-hf`). Se construye sobre el modelo base Qwen/Qwen3-0.6B (revision `c1899de2`, licencia Apache-2.0) y resuelve una tarea muy concreta de extraccion estructurada: dado un input corto compuesto por un enlace con su titulo, descripcion y texto de pagina, una nota opcional y una fecha de referencia, el modelo devuelve un unico objeto JSON compacto con tipo de contenido, intencion explicita, accion sugerida, bandera de ambiguedad, hasta tres temas y cinco entidades (fecha limite, fecha, lugar, importe y elegibilidad).

El modelo no es el envio oficial de la competicion (que es un LoRA sobre Qwen3-8B descrito en el writeup de RealizationBench), sino la evidencia que respalda la seccion on-device de dicho writeup: el checkpoint de 0,6B, sus exportaciones GGUF, los resultados por fila medidos en un iPhone fisico, el informe del dispositivo y el codigo de la app de investigacion que los genero.

Con 596.049.920 parametros y un repositorio de 1,1 GB, el interes practico esta en demostrar que un modelo por debajo de los 600 millones de parametros puede ejecutar extraccion estructurada con validacion determinista en un telefono de consumo, alcanzando un 83,7 % de strict score en el split de desarrollo con cuantizacion de 8 bits y sin acceso a red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r 16, alpha 32, dropout 0,05) sobre q/k/v/o y proyecciones MLP |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (8 bits, 609,8 MiB) y Q4_K_M (4 bits, 378,3 MiB); el checkpoint base en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05 aplicado sobre las proyecciones de atencion (q/k/v/o) y las proyecciones del MLP. El entrenamiento se realizo con supervised fine-tuning segun el metodo Halo, en una unica GPU H100 sobre Modal, con una duracion total de 11 minutos. El checkpoint seleccionado fue `checkpoint-1126`, elegido mediante una regla fijada antes de las ejecuciones: la mejor media entre strict en dev y semantica en challenge_dev.

El dataset de entrenamiento consta de 6.418 filas: las filas sinteticas de entrenamiento de la version 1.4 del benchmark mas nuevas entradas sinteticas escritas y etiquetadas por Qwen3-235B-A22B-2507 (Apache-2.0) a partir de briefs construidos sobre las familias del esquema. Todas las etiquetas pasaron el validador y se eliminaron los casi duplicados de las entradas de train, dev, final_eval y challenge_dev. No se emplearon datos reales de usuarios. El adaptador resultante tiene sha256 `a41b6fc0dc1dc24237cb983e5a01f3c2770378de4b0461bbfc3965f7353fe72e`. La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de validacion y en la exportacion a GGUF con llama.cpp (commit 1579b0254) para ejecucion on-device.

## Capacidades

- Extraccion estructurada a JSON: produce un unico objeto con tipo de contenido, intencion, accion sugerida, bandera de ambiguedad, hasta tres temas y cinco entidades (deadline, date, place, amount, eligibility).
- Cita literal de entidades: cada entidad se copia textualmente del campo del que procede, lo que permite validacion de grounding.
- Salida en formato entrenado exclusivamente: no genera texto de chat ni de razonamiento, solo el JSON esperado.
- Validacion determinista: el output esta disenado para pasar un validador que comprueba formato, esquema y reglas de grounding.
- Ejecucion on-device: funciona con llama.cpp sobre Metal en iOS, sin conexion de red.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agentico: no disponible; el modelo esta especializado en una tarea de un solo paso.
- Vision o audio: no disponible.

## Casos de uso

- Extraccion de entidades en aplicaciones moviles sin conexion: el modelo cabe en 378,3 MiB con Q4_K_M y procesa un registro completo en 1,26 s de mediana en un iPhone 16 Pro, por lo que puede integrarse en apps de notas o lectores que estructuren enlaces localmente sin enviar datos a la nube.
- Procesamiento de enlaces guardados (bookmarks o read-later): dado un enlace con titulo, descripcion y texto, el modelo devuelve temas, intencion y accion sugerida, util para clasificar y priorizar contenido automaticamente.
- Deteccion de fechas limite e importes en textos breves: la extraccion verbatim de deadline y amount permite construir recordatorios o alertas de pago a partir de correos o paginas guardadas.
- Clasificacion de ambiguedad en pipelines de triaje: la bandera de ambiguedad del esquema permite derivar entradas dudosas a revision humana, lo que resulta adecuado para entornos con validacion determinista.
- Prototipado rapido de tareas de structured extraction: al ser un adaptador PEFT sobre un modelo de 0,6B, sirve como base para evaluar el pipeline Halo y el validador antes de escalar al modelo de 8B.
- Demostracion de inferencia privada en dispositivos: con Wi-Fi y Bluetooth desactivados y sin ruta de red registrada por la app, el modelo ejemplifica un caso de procesamiento local de datos sensibles en movilidad.
- Evaluacion comparativa servidor frente a dispositivo: los resultados por fila permiten medir la degradacion de calidad al cuantizar (83,7 % strict en Q8_0 frente a 84,6 % en bf16 sobre H100), util para decidir el nivel de cuantizacion en produccion.

## Benchmarks y rendimiento

Resultados medidos en un iPhone 16 Pro fisico (iOS 27.2.1, llama.cpp b12977, Metal), split de desarrollo (104 filas, decodificacion greedy), comparados con el mismo checkpoint en bf16 sobre una H100:

| Metrica | Q8_0 | Q4_K_M | bf16 en H100 |
|---|---:|---:|---:|
| Strict, dev split (104 filas, greedy) | 83,7 % | 74,0 % | 84,6 % |
| Validator pass | 95,2 % | 85,6 % | no disponible |
| Output identico al de H100, caracter a caracter | 91 / 104 | 34 / 104 | referencia |
| Primer token, mediana (Airplane Mode, 20 filas) | 0,12 s | 0,16 s | no disponible |
| Registro completo, mediana | 1,79 s | 1,26 s | no disponible |
| Decodificacion | 65,8 tok/s | 88,3 tok/s | no disponible |
| Memoria cargada a la app (pico) | 372 MiB | 380 MiB | no disponible |

Bajo carga continua el telefono alcanzo el estado termico "serious" de iOS en unos tres minutos; el informe del dispositivo recoge tambien las cifras con throttling. No se produjo terminacion por memoria en ninguna ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 610 MiB para Q8_0 y 378 MiB para Q4_K_M en pesos; la app registro un pico de 372-380 MiB de memoria cargada al proceso en el iPhone.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se ha validado en una H100 (bf16) y en la GPU integrada de un iPhone 16 Pro via Metal. Cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Cabe en GPU consumer: si, con amplio margen; tambien en dispositivos moviles de gama alta.
- Opciones de despliegue: llama.cpp (`llama-server` en escritorio, xcframework `llama-b12977` en iOS), Ollama y cualquier runtime compatible con GGUF; el adaptador PEFT puede cargarse sobre el modelo base con la libreria `peft`.
- Latencia y throughput estimados: en iPhone 16 Pro, primer token de 0,12 s (Q8_0) y 0,16 s (Q4_K_M); registro completo de 1,79 s y 1,26 s respectivamente; decodificacion de 65,8 y 88,3 tok/s. No se han publicado cifras para escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B RealizationBench edge | 596 M (LoRA sobre Qwen3-0.6B) | no disponible | Extraccion estructurada JSON on-device | Apache-2.0 | Hugging Face |
| Qwen3-0.6B (base) | 596 M | no disponible | Modelo generalista de texto | Apache-2.0 | Hugging Face |
| Qwen3-8B LoRA (envio oficial de la competicion) | 8 B (aproximado) | no disponible | Extraccion estructurada JSON | no disponible | No publicado en este repositorio |
| Hermano 1.7B (run D6a) | 1,7 B (aproximado) | no disponible | Extraccion estructurada JSON | no disponible | Pesos no incluidos en este repositorio |

La comparacion relevante que aporta el autor es la del mismo checkpoint entre dispositivo y servidor: el strict en dev pasa de 84,6 % en bf16 sobre H100 a 83,7 % con Q8_0 en el telefono, con una coincidencia caracter a caracter del 87,5 % (91 de 104 filas). No se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Caracter exploratorio: no es el modelo enviado a la competicion (el LoRA de 8B) y no fue puntuado en el challenge set para este informe.
- Medicion estrecha: solo split de desarrollo, que ademas se uso para elegir el checkpoint, por lo que sus puntuaciones no son puntuaciones de test. La comparacion valida es telefono frente a servidor sobre las mismas filas.
- Una sola unidad de medida: un unico telefono, con cable USB conectado para control y transferencia de logs (sin internet). No se midio el arranque en frio tras reinicio.
- Las cifras de velocidad del hermano 1.7B se tomaron con throttling termico.
- Un "pass" del validador solo garantiza formato, esquema y reglas de grounding; no implica que las etiquetas sean correctas. La correccion se mide con strict scoring contra las etiquetas de dev.
- Alcance limitado: entradas sinteticas, en ingles y cortas.
- Riesgo de alucinacion: aunque el esquema exige citas verbatim y el validador penaliza el grounding, el modelo puede producir entidades no presentes en el texto fuente.
- Idioma: solo ingles declarado; no hay evidencia de comportamiento en castellano.
- Licencia Apache-2.0 para adaptador, exportaciones, resultados, codigo y footage; conviene verificar los terminos del modelo base Qwen3-0.6B para uso comercial en produccion.
- No dispone de tool calling, modo agentico ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lifeoftomi/qwen3-0.6b-realizationbench-edge
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de la competicion (rama `work`, carpeta `realizationbench/`): https://github.com/ToJen/halo
- Informe del dispositivo: `results/DEVICE-REPORT.md` dentro del repositorio del modelo
- Instrucciones de compilacion de la app iOS: `BUILD.md` dentro del repositorio del modelo
- xcframework de llama.cpp: `llama-b12977-xcframework.zip` (referenciado en `BUILD.md`)

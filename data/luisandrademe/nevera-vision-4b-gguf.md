# luisandrademe/nevera-vision-4b-GGUF

## Resumen

Nevera vision 4B GGUF es la distribucion cuantizada en formato GGUF del ajuste fino LoRA `luisandrademe/nevera-vision-4b-lora`, un adaptador entrenado sobre el modelo vision-lenguaje Qwen3-VL-4B-Instruct de Alibaba. El modelo resuelve una tarea muy concreta: dada una fotografia de una nevera o de alimentos, devuelve en JSON la lista de ingredientes identificados con nombres en castellano, junto con una estimacion de cantidad y un nivel de confianza. Es la version que el autor sirve en produccion a traves de Ollama en la aplicacion Nevera AI.

La relevancia practica del modelo esta en su especializacion y en su formato de despliegue: al publicarse como dos ficheros GGUF separados (pesos de texto en Q4_K_M y proyector visual en f16), puede ejecutarse en hardware de consumo sin GPU dedicada, con una huella en disco de aproximadamente 3,3 GB. El modelo base aporta una ventana de contexto amplia y capacidades vision-lenguaje generales, mientras que el ajuste fino orienta la salida hacia un esquema JSON estable y un vocabulario de ingredientes en espanol.

El modelo se publica bajo licencia Apache 2.0, heredada del modelo base, y esta etiquetado exclusivamente para el idioma espanol. Cuenta con 4.022.468.096 parametros totales y esta pensado para el pipeline `image-text-to-text` dentro del ecosistema llama.cpp y Ollama, no para uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), con codificador visual y proyector multimodal separados del modelo de lenguaje |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-VL-4B-Instruct base) |
| Tipos de cuantizacion | Q4_K_M para los pesos de texto; f16 para el proyector visual (mmproj) |
| Idiomas soportados | espanol (etiqueta `es`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: `text-Q4_K_M.gguf` y `mmproj-f16.gguf`) mas `Modelfile` de Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, una arquitectura transformer multimodal que combina un codificador visual con un modelo de lenguaje y un proyector que alinea ambos espacios. Sobre esa base se entreno un adaptador LoRA (publicado como `nevera-vision-4b-lora`) orientado a la extraccion estructurada de ingredientes. El adaptador se fusiono en bf16 con los pesos base antes de la conversion a GGUF, realizada con llama.cpp en el commit `08dc1ce`. La distribucion replica el esquema del modelo oficial `qwen3-vl:4b-instruct` de Ollama: pesos de texto y proyector visual en ficheros GGUF independientes, acompanados de un `Modelfile` que declara `RENDERER` y `PARSER qwen3-vl-instruct`.

El conjunto de datos de entrenamiento es `luisandrademe/nevera-ingredients`. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion se remite a la ficha del adaptador. La innovacion tecnica destacable no esta en la arquitectura, sino en el empaquetado: la separacion entre proyector visual en f16 y pesos de texto en Q4_K_M permite mantener la calidad de la codificacion visual mientras se reduce el coste de memoria del modelo de lenguaje.

## Capacidades

- Generacion de texto multimodal: recibe una imagen y un prompt textual y produce una descripcion estructurada del contenido.
- Extraccion de ingredientes en imagenes de nevera o alimentos, con nombres en castellano.
- Salida en JSON conforme a un esquema, incluyendo nombre del ingrediente, cantidad estimada y nivel de confianza.
- Capacidad de seguir instrucciones de formato mediante el parametro `format` de Ollama con un JSON schema.
- Razonamiento visual basico heredado de Qwen3-VL-4B-Instruct (descripcion de escenas, reconocimiento de objetos).
- Soporte de conversacion multi-turno segun la etiqueta `conversational`.
- Compatibilidad con endpoints (`endpoints_compatible`) para su despliegue como servicio.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Gestion de inventario domestico: el usuario fotografia su nevera y el modelo devuelve un JSON de ingredientes que una aplicacion movil puede almacenar y comparar con la lista de la compra. La salida estructurada con nombres y cantidades facilita el procesamiento posterior sin post-procesado complejo.
- Recomendacion de recetas: a partir de la lista de ingredientes detectados, un sistema puede filtrar recetas que encajen con lo disponible. El modelo actua como primer eslabon del pipeline, aportando la materia prima en formato consumible por maquina.
- Reduccion de desperdicio alimentario: el inventario extraido permite alertar sobre productos proximos a caducar o sugerir usos alternativos. La estimacion de cantidades, aunque aproximada, es suficiente para priorizar avisos.
- Aplicaciones de accesibilidad: convertir una fotografia de la nevera en una lista legible en voz alta o en texto para personas con discapacidad visual, aprovechando la salida en castellano.
- Control de stock en pequenos comercios o cocinas: fotografiar estanterias o camaras frigorificas para generar inventarios parciales. El despliegue ligero en Ollama permite ejecutarlo en un equipo local sin infraestructura cloud.
- Prototipado rapido de asistentes culinarios: al ser un GGUF compatible con llama.cpp y Ollama, un desarrollador puede integrarlo en un backend en minutos y validar la viabilidad de un producto antes de invertir en un modelo mayor.
- Educacion y demostraciones: ejemplo reproducible de ajuste fino LoRA sobre un modelo vision-lenguaje con cuantizacion y despliegue local, util como referencia en talleres o cursos.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con Ollama en Q4_K_M sobre un Mac M4 con 16 GB de RAM. El conjunto `openimages` consta de 85 fotografias reales; `synthetic`, de 6 imagenes de nevera generadas.

| Modelo | Dataset | Precision | Recall | F1 | Fallos | Fuera de vocabulario / foto | p50 |
|---|---|---:|---:|---:|---:|---:|---:|
| base | openimages | 0.958 | 0.653 | 0.777 | 0 | 1.09 | 8.7 s |
| ajustado | openimages | 0.969 | 0.723 | 0.828 | 0 | 0.82 | 6.7 s |
| base | synthetic | 0.852 | 0.793 | 0.821 | 0 | no disponible | 9.8 s |
| ajustado | synthetic | 0.815 | 0.759 | 0.786 | 0 | no disponible | 8.3 s |

El ajuste fino mejora el F1 en el conjunto real (0.828 frente a 0.777) y reduce la latencia mediana (6,7 s frente a 8,7 s), pero empeora ligeramente en el conjunto sintetico (0.786 frente a 0.821). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 3,4 GB para los pesos (2,50 GB de texto Q4_K_M mas 0,84 GB de proyector f16), mas el overhead del runtime y del contexto.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070). Tambien funciona en modo CPU o en Apple Silicon con memoria unificada.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 si se necesita servir multiples peticiones concurrentes; para uso individual, cualquier GPU moderna con 8 GB es suficiente.
- Despliegue: Ollama es la via documentada por el autor mediante el `Modelfile` incluido; llama.cpp es compatible directamente con los ficheros GGUF. No se documenta soporte de vLLM ni TGI para esta distribucion.
- Latencia: p50 de 6,7 s en el conjunto real y 8,3 s en el sintetico, medidos en un Mac M4 de 16 GB con Ollama. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nevera-vision-4b-GGUF | 4,02 B | no disponible | Ingredientes de nevera en JSON (espanol) | Apache 2.0 | GGUF en HF, Ollama |
| Qwen/Qwen3-VL-4B-Instruct | 4 B aprox. | no disponible | Vision-lenguaje generalista | Apache 2.0 | HF, Ollama oficial |
| luisandrademe/nevera-vision-4b-lora | 4 B aprox. | no disponible | Adaptador LoRA para la misma tarea | Apache 2.0 | HF (adaptador) |

La comparacion mas directa es con el modelo base Qwen3-VL-4B-Instruct: comparten arquitectura y licencia, pero el ajuste fino mejora el recall en imagenes reales (0,723 frente a 0,653) a costa de perder algo de rendimiento en el conjunto sintetico. Frente al adaptador original, esta distribucion GGUF anade la conversion y el empaquetado para Ollama, con la perdida de precision asociada a Q4_K_M. No se dispone de datos para comparar con otros modelos especializados en reconocimiento de alimentos.

## Limitaciones y advertencias

- El vocabulario de salida esta orientado al espanol; los nombres de ingredientes se devuelven en castellano y el modelo no esta pensado para otros idiomas.
- El recall se midio sobre 34 clases de Open Images, por lo que el rendimiento en ingredientes fuera de ese conjunto puede ser inferior.
- Las cantidades son aproximadas y no deben usarse para calculos de inventario precisos o facturacion.
- Un modelo de 4 B sigue confundiendo alimentos visualmente similares, segun reconoce el autor.
- Riesgo de alucinacion: puede inventar ingredientes no presentes en la imagen o asignar cantidades incorrectas, especialmente en fotografias con poca luz, oclusiones o envases cerrados.
- La cuantizacion Q4_K_M introduce una perdida de precision respecto al adaptador en bf16; para tareas que requieran maxima fidelidad conviene evaluar la version sin cuantizar.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-VL; conviene revisar la ficha de Qwen por si hubiera terminos adicionales.
- No se documenta el comportamiento del modelo ante prompts adversariales ni su robustez fuera del dominio de fotografias de alimentos.
- La fecha de creacion del repositorio (2026-12-02) y el reducido numero de descargas (517) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luisandrademe/nevera-vision-4b-GGUF
- Adaptador LoRA base: https://huggingface.co/luisandrademe/nevera-vision-4b-lora
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/luisandrademe/nevera-ingredients
- Codigo y notebook: https://github.com/Drakezair/nevera-ai
- Prompts de referencia: https://github.com/Drakezair/nevera-ai/blob/main/backend/app/services/prompts.py
- Aplicacion Nevera AI: https://neveraai.ownlab.cloud

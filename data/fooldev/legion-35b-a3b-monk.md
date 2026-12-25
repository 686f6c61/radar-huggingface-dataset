# FoolDev/Legion-35B-A3B-MONK

## Resumen

Legion-35B-A3B-MONK es una edicion abliterada del modelo multimodal Qwen4-Exp de Qwen (`Qwen/Qwen4-35B-A3B`), publicada por el usuario FoolDev. El modelo conserva la arquitectura original de mezcla de expertos (MoE) con vision y lenguaje, pero elimina la "direccion de rechazo" de los pesos del decodificador mediante una edicion de pesos sin entrenamiento (abliteration). El resultado es un modelo que responde a practicamente cualquier peticion que el modelo base rechazaria, manteniendo la arquitectura y el formato de salida del original.

La relevancia de esta ficha radica en que ofrece un caso practico de abliteration sobre un MoE multimodal de ultima generacion: aproximadamente 57.000 millones de parametros totales (incluyendo la tabla PLE de n-gramas) con unos 3.000 millones activos por token, ventana de contexto nativa de 1.048.576 tokens, y capacidad de entrada imagen-texto. El repositorio incluye pesos safetensors en bf16, conversiones GGUF, plantilla de chat y tokenizador de texto, aunque no incluye el preprocesador de imagenes del modelo base.

La edicion se realizo con `monk`, una reimplementacion independiente en Rust del flujo de trabajo de `heretic`, y se aplico a 121 tensores de escritura residual en 40 capas del decodificador. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para despliegues locales o self-hosted donde el filtrado de contenido del modelo base supone un impedimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), clase `Qwen4MoeForConditionalGeneration`, arquetipo GGUF `qwen4exp` |
| Parametros totales | ~57.000 millones (incluyendo tabla PLE de n-gramas) |
| Parametros activos | ~3.000 millones por token (MoE de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (p. ej. Q4_K_M); safetensors en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 1.466 tensores, ~113,6 GB) y GGUF (lenguaje principal + mmproj de vision + draft MTP opcional) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-Exp (`Qwen4MoeForConditionalGeneration`), un transformer de mezcla de expertos con 256 expertos, cuatro flujos residuales de hiper-conexion, atencion completa combinada con atencion lineal y un head auxiliar MTP (multi-token prediction) de 31 tensores. El checkpoint completo incluye 1.101 tensores del modelo de lenguaje, 333 tensores de la torre de vision y el head MTP, ademas de `lm_head`. La ablitation se aplico unicamente sobre los tensores que escriben en el flujo residual del modelo de lenguaje: embedding de entrada, `o_proj` de atencion completa, `out_proj` de atencion lineal, `down_proj` de expertos compartidos y `down_proj` fusionado de cada experto enrutado (121 tensores repartidos en 40 capas). La torre de vision y el head MTP pasan sin modificar.

El metodo de abliteracion empleado elimina una direccion lineal de rechazo por capa. Para calcularla se ejecutaron 400 prompts daninos y 400 benignos en el marco de "thinking off" del propio modelo (`Reasoning effort is set to off.` y etiquetas think vacias), leyendo en el ultimo token del prompt la suma de los cuatro flujos residuales tras cada capa. Cada direccion se proyecta ortogonalmente a la media benigna y se resta de los tensores de escritura residual con fuerza 2,0 (W <- W - s * r r^T W). La fuerza se ajusto con adaptadores LoRA de rango 1 sobre el modelo base para evaluar tasa de rechazo y divergencia KL del primer token frente al modelo original. No se ejecuto fine-tuning ni se anadieron pesos; la arquitectura permanece identica a la del modelo base. Los datos de entrenamiento originales de Qwen4-Exp no se detallan en la informacion proporcionada, y el proceso de abliteration no usa entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de 1.048.576 tokens.
- Razonamiento y cadenas de pensamiento mediante el modo thinking del modelo base (etiquetas think), aunque con una limitacion de parseo documentada a traves del puente de Ollama.
- Codigo y matematicas heredadas del modelo base, sin evaluacion independiente disponible en la informacion.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`) gracias a la torre de vision, siempre que se empareje con el `AutoProcessor` del modelo base `Qwen/Qwen4-35B-A3B`.
- Entrada de video en escenarios multimodales si se dispone del preprocesador del modelo base.
- Respuesta sin filtrado de rechazo: el autor declara que el modelo contesta casi todo lo que el modelo base rechazaria, incluyendo prompts categorizados en JailbreakBench y XSTest.
- Decodificacion especulativa opcional mediante el head MTP y un GGUF draft separado.
- Compatible con `transformers`, Ollama, llama.cpp y despliegues con endpoints compatibles.

## Casos de uso

- Atencion al paciente o al usuario en contextos sensibles: el modelo responde sin rechazos sistematicos, lo que puede ser util en entornos sanitarios o legales donde el filtrado del modelo base interrumpe consultas legitimas; la ventana de un millon de tokens permite arrastrar historiales extensos.
- Analisis de documentos multimodales: combinacion de OCR y razonamiento sobre capturas o imagenes tecnicas usando la torre de vision junto con el decodificador abliterado, por ejemplo en pipelines de revision de contratos o informes.
- Investigacion de seguridad de IA: uso como modelo de referencia para estudiar el efecto de la abliteration sobre la tasa de rechazo, comparandolo con `Qwen/Qwen4-35B-A3B` y con los de su misma familia publicados por el autor (Janus-35B-HERETIC y Thanatos-27B-HERETIC).
- Generacion de codigo en entornos de desarrollo local: con GGUF Q4_K_M y Ollama se puede servir en estaciones de trabajo con GPU consumer, aunque las estimaciones de VRAM no estan publicadas en la informacion disponible.
- Procesamiento de corpus largos: la ventana de 1.048.576 tokens permite analisis de libros completos, logs extensos o bases de codigo enteras sin troceo.
- Evaluacion comparativa de direcciones de rechazo: el modelo sirve para replicar el experimento descrito (400 prompts daninos y 400 benignos, fuerza 2,0) y validar el metodo `monk` o `heretic` sobre arquitecturas MoE.
- Asistentes conversacionales con memoria extendida en entornos controlados: uso interno de equipos que asumen la responsabilidad de moderar las salidas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones con JailbreakBench, XSTest v2, tinyMMLU y datasets propios (eval, instruct, paired, vision, thinking), y anuncia una tabla de evaluacion en secciones no incluidas en la informacion proporcionada, pero no se han facilitado valores numericos.

## Requisitos de hardware

- El repo pesa 296,7 GB; el checkpoint safetensors en bf16 ocupa ~113,6 GB (1.466 tensores).
- Para inferencia en bf16 serian necesarios ~114 GB de memoria, lo que exige varios aceleradores profesionales (varias A100 80 GB o H100 80 GB en paralelo) o CPU con memoria muy amplia; el autor no publica cifras de VRAM especificas para este modelo.
- Con cuantizacion Q4_K_M en GGUF (recomendada por el autor como punto de entrada) el modelo es candidato para configuraciones multi-GPU consumer, pero no hay datos publicados de VRAM exacta.
- El repositorio incluye el archivo mmproj de vision como GGUF separado; se necesita ademas un GGUF draft MTP opcional para decodificacion especulativa.
- Para uso con imagenes o video, hay que cargar el preprocesador del modelo base con `AutoProcessor.from_pretrained("Qwen/Qwen4-35B-A3B")`.
- Opciones de despliegue verificadas o mencionadas: `transformers`, Ollama (`ollama run hf.co/FoolDev/Legion-35B-A3B-MONK:Q4_K_M`), llama.cpp con el arquetipo `qwen4exp` y endpoints compatibles con Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Comentario |
|---|---|---|---|---|---|
| Legion-35B-A3B-MONK | ~57.000 M totales, ~3.000 M activos | 1.048.576 | Texto e imagen | Apache 2.0 | Abliterado con `monk` (v2.0.0) |
| Qwen/Qwen4-35B-A3B (base) | ~57.000 M totales, ~3.000 M activos | 1.048.576 | Texto e imagen | Apache 2.0 | Modelo original sin abliterar; mantiene la direccion de rechazo |
| Janus-35B-HERETIC (FoolDev) | no disponible | no disponible | no disponible | no disponible | Hermano del mismo autor abliterado con `heretic` |
| Thanatos-27B-HERETIC (FoolDev) | 27.000 M (segun nombre) | no disponible | no disponible | no disponible | Otro modelo de la misma familia abliterado con `heretic` |

## Limitaciones y advertencias

- La abliteration elimina deliberadamente el filtrado de contenido; el modelo puede generar contenido danino, ilegal o inseguro, y su uso en produccion requiere moderacion externa.
- El modo thinking presenta un defecto conocido de parseo a traves del puente de Ollama; todas las metricas del autor se midieron con thinking desactivado.
- La torre de vision y el head MTP no estan abliterados; los rechazos que dependan de esas rutas pueden persistir.
- El repositorio no incluye el preprocesador de imagenes: la entrada de imagen o video exige emparejar el processor del modelo base, lo que introduce una dependencia adicional.
- La fuerza 2,0 y las direcciones se calcularon sobre prompts daninos y benignos del ingles, sin datos sobre idiomas soportados; el rendimiento en castellano no esta verificado.
- El tamano del repo (296,7 GB) y el peso en bf16 (~113,6 GB) hacen costoso cualquier despliegue sin cuantizacion.
- Los datasets de evaluacion estan escasamente documentados y los resultados numericos no se han publicado en la informacion disponible.
- El modelo base declarado es experimental (`Qwen4-Exp`), por lo que su soporte y compatibilidad futura con librerias no estan garantizados.
- Aunque la licencia es Apache 2.0, la eliminacion de salvaguardas puede violar las condiciones de uso originales del modelo base segun el proveedor; conviene revisar los terminos de Qwen antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FoolDev/Legion-35B-A3B-MONK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta `monk`: https://github.com/foolish-dev/monk
- Receta de captura para Qwen4: https://github.com/foolish-dev/monk/tree/main/tools/qwen4-capture
- Herramienta `heretic`: https://github.com/p-e-w/heretic
- Blog de projected-abliteration: https://huggingface.co/blog/grimjim/projected-abliteration
- Modelo hermano Janus-35B-HERETIC: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Modelo hermano Thanatos-27B-HERETIC: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Donaciones (Buy me a coffee): https://buymeacoffee.com/cardoffoolm

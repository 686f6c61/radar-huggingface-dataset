# kamalaitbrahim/nassem-fihria-asr-1.7b

## Resumen

Nassem fihrIA-ASR 1.7B es un paquete de inferencia en dispositivo (on-device) para la transcripcion automatica del habla (ASR) en dariya marroqui con mezcla de palabras en frances e ingles. No es un modelo entrenado desde cero por su autor: kamalaitbrahim reempaqueta el modelo original fihriaLab/fihrIA-ASR-1.7B (derivado de Qwen3-ASR) en formatos ejecutables en movil y ordenador, concretamente MLX para dispositivos Apple y GGUF para Android mediante llama.cpp.

La relevancia de este repositorio radica en que demuestra un flujo de cuantizacion y empaquetado reproducible para una lengua de bajos recursos como el arabe marroqui (codigo ISO `ary`), con un objetivo practico: que las aplicaciones de la suite Nassem puedan transcribir audio sin conexion y sin GPU dedicada. El peso total del punto de control base ronda los 1.591 millones de parametros y el repositorio ocupa 3,5 GB repartidos entre los ficheros MLX y la carpeta `android/`.

El modelo soporta cuatro codigos de idioma en sus metadatos (`ary`, `ar`, `fr`, `en`) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de redistribucion, siempre que se respete el aviso de atribucion del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR: codificador de audio mas modelo de lenguaje tipo transformer, empaquetado para MLX y llama.cpp |
| Parametros totales | 1.591.682.048 (aprox. 1,7 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (valor de `-c` empleado en el ejemplo de llama.cpp; no se especifica ventana oficial del modelo) |
| Tipos de cuantizacion | MLX de 4 bits (group size 32) con capas a 8 bits; GGUF Q4_K_M (LM) y F16 (proyector de audio) |
| Idiomas soportados | `ary` (dariya marroqui), `ar`, `fr`, `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (raiz del repositorio), GGUF (`android/fihria-asr-1.7b-Q4_K_M.gguf`, `android/mmproj-fihria-asr-1.7b-F16.gguf`, `android/nassem-model-package.json`) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un Qwen3-ASR, es decir, una arquitectura de reconocimiento del habla compuesta por un codificador de audio y un modelo de lenguaje que genera la transcripcion como texto. En el empaquetado para Apple, los pesos del modelo de lenguaje proceden del GGUF `Q4_K_M` publicado por fihriaLab: las capas cuantizadas a 4 bits se almacenan como pesos MLX de 4 bits con `group size` 32, mientras que las capas que el build original mantiene a 6 bits se guardan a 8 bits. El codificador de audio se conserva integro en bfloat16 y el `config.json` original se amplia con los ajustes de cuantizacion.

En el empaquetado para Android se reutilizan directamente los ficheros de fihriaLab: el modelo de lenguaje Q4_K_M (1000 MB) sin modificar y el proyector de audio convertido de BF16 a F16 (642 MB) para acelerar la lectura en procesadores sin soporte nativo de bfloat16. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus, ni si el modelo base recibio alineamiento mediante RLHF o DPO. Tampoco se detalla ninguna innovacion adicional mas alla del propio pipeline de cuantizacion y de las precauciones de inferencia que se enumeran mas abajo.

## Capacidades

- Transcripcion de voz a texto en dariya marroqui con mezcla de codigo (codigo-switching) con frances e ingles dentro de la misma frase.
- Transcripcion de audio en arabe estandar, frances e ingles, segun los codigos de idioma declarados en los metadatos.
- Procesamiento de audio en formato mel con 128 bandas y escala Slaney, compatible con las caracteristicas de Whisper.
- Decodificacion greedy con `temperature` 0, pensada para transcripcion determinista.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible; es un modelo ASR, no un asistente conversacional.
- Capacidad especial: paquete listo para ejecucion local en Apple (MLX) y Android (llama.cpp b11669 en Nassem).

## Casos de uso

- Dictado por voz sin conexion en aplicaciones moviles: integrando los ficheros MLX o el GGUF en la app, se transcribe audio de hasta 30 segundos por fragmento en el propio dispositivo, sin enviar datos a un servidor, algo critico en entornos con mala conectividad o requisitos de privacidad.
- Notas de voz en ambitos sanitarios marroquies: el modelo puede pasar consultas o comentarios dictados a texto escrito, con la advertencia de que los nombres de medicamentos y dosis deben revisarse por un facultativo antes de cualquier uso clinico.
- Subtitulado y transcripcion de contenido audiovisual en dariya: con las precauciones de recorte en trozos de 30 segundos, sirve para generar subtitulos automaticos de videos o podcasts donde los hablantes alternan dariya, frances e ingles.
- Atencion al cliente por voz en dialecto marroqui: permite construir canales telefonicos o de mensajeria que convierten mensajes de voz de usuarios en texto para un posterior procesamiento por un LLM, sin depender de APIs de ASR en la nube.
- Analisis de encuestas y entrevistas: equipos de investigacion o de mercado pueden transcribir grabaciones de campo en dariya para analizar contenido cualitativo, reduciendo el coste de transcripcion manual.
- Accesibilidad y transcripcion en directo: aplicaciones de accesibilidad que muestren en pantalla lo que dice una persona en dariya, con latencia controlada por la ejecucion local y sin envio de audio a terceros.
- Evaluacion y desarrollo de ASR para lenguas de bajos recursos: este repositorio sirve como referencia reproducible de empaquetado y cuantizacion para quien quiera adaptar modelos ASR de Qwen3 a otras lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada en la model card es una prueba interna de Nassem sobre 13 clips ficticios (12 con voces sinteticas), en la que el paquete MLX acerto 78 de 129 terminos clave y 22 de 30 numeros. No se aportan datos comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ni cifras de WER/CER del modelo original.

## Requisitos de hardware

- Tamano de descarga Apple (MLX): aproximadamente 1,83 GB; pensado para Macs con 8 GB de memoria o mas y telefonos con memoria suficiente.
- Tamano de descarga Android: 1000 MB (modelo de lenguaje Q4_K_M) mas 642 MB (proyector de audio F16), es decir, del orden de 1,64 GB en disco.
- VRAM estimada para inferencia: no indicada explicitamente; en funcion de los ficheros, deberia situarse en un rango de 2 a 3 GB con margen para el contexto de 8192 tokens, aunque la informacion disponible no lo confirma.
- Cabe en GPU de consumo: no se especifican modelos concretos (RTX 4090, A100, H100, etc.); los requisitos documentados son de memoria de dispositivo (8 GB en Apple y "memoria suficiente" en telefonos Android), no de GPU de escritorio.
- Opciones de despliegue: MLX en Apple; llama.cpp (version b11669 en Nassem) mediante `llama-mtmd-cli` en Android y escritorio; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Restriccion de segmentacion: los audios deben dividirse en fragmentos de como maximo 30 segundos para evitar repeticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Libreria | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kamalaitbrahim/nassem-fihria-asr-1.7b (este) | 1.591.682.048 | 8192 en el ejemplo de llama.cpp | MLX, llamadamente GGUF | ary, ar, fr, en | Apache 2.0 | Repo Hugging Face, 0 descargas |
| kamalaitbrahim/nassem-fihria-asr-0.6b | no disponible | no disponible | MLX y GGUF (variante ligera) | no disponible | no disponible (repositorio hermano) | Repo Hugging Face |
| fihriaLab/fihrIA-ASR-1.7B | 1,7B (base del anterior) | no disponible | originales del proyecto (incluye GGUF) | dariya, ar, fr, en segun model card | Apache 2.0 | Repo Hugging Face |

La comparativa con otras familias ASR (por ejemplo Whisper u otros modelos multilingues) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en audio: la model card advierte de que el modelo repite texto en grabaciones largas y de que inventa texto con restos de audio de uno o dos segundos; hay que recortar en fragmentos de 30 segundos o menos.
- Los nombres de medicamentos y las dosis pueden ser incorrectos; cualquier resultado debe revisarse por un medico antes de usarse.
- Prueba interna limitada: solo 13 clips ficticios, 12 con voces sinteticas, y aciertos de 78/129 terminos clave y 22/30 numeros; no hay evaluacion sobre audio real a gran escala.
- Inferencia: end tokens son `2` y `0`; hay codigo de Qwen3-ASR que usa `151645` y `151643` y nunca detendra la generacion con este modelo. Hay que usar caracteristicas mel de Whisper con 128 bandas en escala Slaney, prompt de sistema vacio y decodificacion greedy.
- Cobertura de idiomas acotada a dariya marroqui con mezcla de frances e ingles; el soporte de arabe estandar, frances e ingles se declara en metadatos pero no hay evaluacion publicada.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial; debe conservarse la atribucion al proyecto original fihriaLab (archivos `LICENSE` y `NOTICE`) y tener en cuenta que esto no es una publicacion oficial de fihriaLab.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; conviene validar su mantenimiento y compatibilidad antes de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kamalaitbrahim/nassem-fihria-asr-1.7b
- Modelo base: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Repositorio del proyecto fihriaLab: https://huggingface.co/fihriaLab
- Variante ligera: https://huggingface.co/kamalaitbrahim/nassem-fihria-asr-0.6b
- llama.cpp: https://github.com/ggml-org/llama.cpp

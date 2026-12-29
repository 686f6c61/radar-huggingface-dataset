# 1bit-MONSTER/Zamba2-VL-1.2B-GGUF

## Resumen

Zamba2-VL-1.2B-GGUF es la conversion a formato GGUF del modelo multimodal Zamba2-VL-1.2B de Zyphra, realizada por 1bit-MONSTER. Combina un modelo de lenguaje Zamba2 de 1,2 mil millones de parametros con una torre de vision Qwen2.5-VL, lo que permite procesar imagenes y texto de forma conjunta. Su proposito es ofrecer una alternativa ligera y cuantizada para despliegue local de capacidades vision-language en hardware modesto.

El paquete incluye dos archivos: el modelo de lenguaje en cuantizacion Q8_0 y la torre de vision en F16. La conversion fue validada frente a la implementacion original en transformers, con una similitud coseno por token de 0,99989 en CPU y 0,99944 en Vulkan, y una divergencia KL media de 0,001006 respecto a la referencia BF16 en wikitext-2.

Es relevante porque permite ejecutar un modelo multimodal en CPU con un rendimiento medido de 27,5 tokens por segundo en decodificacion, y porque su licencia Apache 2.0 facilita el uso comercial. La arquitectura hibrida de Zamba2 (bloques de estado recurrente combinados con atencion) reduce el coste de memoria frente a transformers puros de tamano similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zamba2 hibrida (language model) + torre de vision Qwen2.5-VL |
| Parametros totales | 1.727.455.872 (~1,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje); F16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (+ mmproj GGUF para vision) |

## Arquitectura y entrenamiento

Zamba2-VL-1.2B es un modelo multimodal que empareja el bloque de lenguaje Zamba2 de Zyphra con una torre de vision basada en Qwen2.5-VL. La arquitectura Zamba2 es hibrida: combina capas de estado recurrente con atencion, lo que reduce la complejidad de memoria respecto a un transformer denso convencional. La torre de vision procesa las imagenes y genera embeddings que se inyectan en el flujo del modelo de lenguaje mediante una plantilla de chat que respeta la disposicion original de imagenes de Zyphra.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que la model card de esta conversion no las detalla y solo referencia al modelo base. La conversion GGUF fue realizada por 1bit-MONSTER con su propio convertidor (llama.cpp #16 y #17), que adapta el parseo de pesos y la plantilla de chat del modelo original.

## Capacidades

- Generacion de texto multimodal: procesa texto e imagenes conjuntamente.
- Comprension de imagenes: identifica formas, colores y disposicion espacial; en una prueba sintetica con un cuadrado rojo, un circulo azul y el texto "HELLO 42", detecto correctamente formas, colores y layout, y leyo el texto como "HElo 42".
- Conversacion: soporte de chat con plantilla integrada.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Soporte de tool calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades especiales: la torre de vision funciona en la ruta CPU; en la GPU HRX de 1bit OS v2026.49-rc1 las peticiones de imagen abortan en la torre de vision (engine#3549).

## Casos de uso

- Analisis de imagenes en dispositivos locales: el modelo puede describir, clasificar o responder preguntas sobre imagenes sin conexion, gracias a su tamano reducido (1,7B) y a la version cuantizada Q8_0 que cabe en RAM de consumo.
- Asistencia en tareas de accesibilidad: descripcion de escenas o lectura de texto en imagenes para usuarios con discapacidad visual, ejecutandose en CPU con 27,5 tok/s de decodificacion.
- Clasificacion visual en pipelines de datos: extraccion de informacion estructurada (formas, colores, texto) de capturas o fotos para alimentar bases de datos o procesos ETL.
- Prototipado de aplicaciones multimodal en investigacion: evaluacion rapida de modelos vision-language en entornos sin GPU dedicada, usando la ruta CPU con embebidos validados frente a transformers (coseno 0,99989).
- Verificacion de documentacion tecnica: lectura y comprobacion de diagramas o capturas de pantalla en pipelines de revision, aunque con las limitaciones de precision del modelo.
- Demostraciones educativas de arquitecturas hibridas: estudio de un modelo Zamba2 hibrido con torre Qwen2.5-VL en formato GGUF, con benchmarks de KLD y velocidad publicados.
- Aplicaciones de bajo consumo en hardware embebido: procesamiento de imagenes en entornos con CPU y poca memoria, donde modelos de 7B o mas no caben.

## Benchmarks y rendimiento

Los unicos datos publicados son de calidad de cuantizacion y velocidad en CPU, no de tareas estandar. La model card no incluye resultados de MMLU, HumanEval, GSM8K ni benchmarks multimodales reconocidos.

| Metrica | Valor | Contexto |
|---|---:|---|
| KLD media (Q8_0 vs BF16) | 0,001006 ± 0,000019 | wikitext-2, 16 ventanas de 512 tokens |
| KLD maxima | 0,030306 | wikitext-2 |
| Same top-1 | 97,990 ± 0,220 % | wikitext-2 |
| Coseno embeddings vision (CPU) | 0,99989 | vs transformers |
| Coseno embeddings vision (Vulkan) | 0,99944 | vs transformers |
| Prefill (pp512) | 113,1 ± 15,4 tok/s | CPU, Q8_0, -t 4 |
| Decode (tg128) | 27,5 ± 0,2 tok/s | CPU, Q8_0, -t 4 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 3,2 GB; el archivo Q8_0 del modelo de lenguaje y la torre F16 requieren aproximadamente 2,5-3 GB de memoria combinada (estimacion basada en el tamano del repo).
- GPU recomendadas: no se publican pruebas en GPU consumer; la ruta probada es CPU con 4 hilos. La model card menciona la GPU HRX (Radeon 8060S / Ryzen AI MAX+ 395) pero reporta fallos en vision y un error de estado no soportado en Zamba2.
- Cabe en GPU consumer: no verificado; el tamano del repo (3,2 GB) sugiere que cabria en GPUs con 4-8 GB de VRAM si el soporte de de objeto lo permite, pero no hay mediciones publicadas.
- Opciones de despliegue: 1bit engine (`1bit serve -m ... --mmproj ...`), llama.cpp (fork de 1bit-MONSTER, con `--jinja`), y en teoria cualquier runtime GGUF que soporte mmproj.
- Latencia y throughput: 113,1 tok/s de prefill y 27,5 tok/s de decode en CPU con 4 hilos; no hay datos de GPU ni latencias especificas de peticiones de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Zamba2-VL-1.2B-GGUF (este) | ~1,7B | no disponible | Apache 2.0 | GGUF (Q8_0 + mmproj F16) | Conversion por 1bit-MONSTER; validacion KLD y coseno publicada |
| Zyphra/Zamba2-VL-1.2B (base) | ~1,7B | no disponible | Apache 2.0 | pesos originales | Modelo base del que deriva esta conversion |
| Otros VLM ligeros (p. ej. Qwen2.5-VL-3B) | ~3B | no disponible | no disponible en esta ficha | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de benchmarks comparativos frente a otras alternativas en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de 1,2B, es propenso a errores en lectura de texto (en la prueba sintetica leyo "HElo 42" en lugar de "HELLO 42") y en tareas de razonamiento complejo.
- Sesgos conocidos: no disponibles (no se documenta la composicion del dataset de entrenamiento).
- Limitacion de contexto: no se especifica la longitud de contexto; las pruebas usan ventanas de 512 tokens en wikitext-2.
- Idioma: no se especifican idiomas soportados; la plantilla de chat es la del modelo base.
- Restricciones de licencia: Apache 2.0, permitida para uso comercial con atribucion a Zyphra y 1bit-MONSTER.
- Caveats de produccion: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir Zamba2 (error "Compute error" por nodo de copia de estado no soportado, engine#3491); las peticiones de imagen abortan en la torre de vision en HRX (engine#3549) y solo funcionan en CPU. La conversion no registra la receta exacta (comando cuantizador y sha256 de origen) y solo publica una cuantizacion (Q8_0), sin escalera de vecinos. No hay ruta Loom para el bloque hibrido Zamba2 (engine#3741). La torre de vision es F16, no cuantizada, lo que aumenta el uso de memoria frente al modelo de lenguaje.
- Solo se ha validado la ruta CPU y Vulkan para vision; no hay validacion completa en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-VL-1.2B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-1.2B
- Repositorio del engine 1bit (Apache-2.0): https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp de 1bit-MONSTER: https://github.com/1bit-MONSTER/llama.cpp
- Converter PRs: https://github.com/1bit-MONSTER/llama.cpp/pull/16, https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Fix de nodo de estado (post rc1): https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Incidente Zamba2 en HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Incidente de vision en HRX: https://github.com/1bit-MONSTER/engine/issues/3549
- Auditoria de publicacion: https://github.com/1bit-MONSTER/engine/issues/3723
- Port Loom de Zamba2: https://github.com/1bit-MONSTER/engine/issues/3741
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html y metodologia: https://1bit.gg/bench.html
- Notas semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families

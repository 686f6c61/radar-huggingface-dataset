# anik-jha/Qwen4-35B-A3B-10GB-GGUF

## Resumen

Qwen4-35B-A3B-10GB-GGUF es una redistribución podada y cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario anik-jha. El modelo base es un mixture-of-experts (MoE) con 256 expertos por capa y 8 activos por token; esta versión aplica la técnica REAP (expert pruning) para conservar únicamente 66 expertos por capa (64 seleccionados por relevancia en texto de código más 2 restaurados y reentrenados), reduciendo el archivo de pesos de 23,0 GB a 7,6 GB. El objetivo declarado es ejecutar un MoE de 35B parámetros totales en una GPU de 10 GB con contexto de 32K.

La build incorpora un adaptador LoRA de recuperación (0,6 GB) que corrige las capas podadas acercándolas al modelo sin podar, además de una tabla n-gram externa (10,7 GB) que permanece en disco y se lee bajo demanda mediante mmap. Según la model card, el conjunto (modelo + adaptador) ocupa 8,8 GB de VRAM con contexto de 32K y 10,4 GB con 128K.

Es relevante porque demuestra que el pruning agresivo de expertos combinado con adaptadores de recuperación puede mantener capacidades de código competitivas: el autor reporta 87/130 en LiveCodeBench frente a 65/130 de un recorte plano del 25% sin adaptador. La licencia es Apache 2.0. No se especifican los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 256 expertos por capa, 8 activos por token en el modelo original; 66 expertos por capa en esta build podada |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); no se especifica el recuento tras el pruning |
| Parametros activos | 3B (modelo base, nomenclatura A3B); no se especifica tras el pruning |
| Longitud de contexto | 32K verificado con 8,8 GB de VRAM; 128K con 10,4 GB |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (modelo), adaptador GGUF, tabla n-gram en IQ4_NL; caché KV en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF; tabla n-gram en archivo GGUF separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 sub-redes (expertos) por capa, de las cuales se activan 8 por token. Esta build aplica REAP (expert pruning): se ejecutaron 3,10 millones de tokens de texto con carga de código para puntuar la relevancia de cada experto, se conservaron los 64 mejores por capa y se restauraron los 2 siguientes del ranking, que se reentrenaron junto con un adaptador LoRA de recuperación. Los expertos representan el 89% del tamaño del archivo original, por lo que su eliminación es lo que permite la reducción de 23,0 GB a 7,6 GB.

El adaptador LoRA se entrena para acercar las capas podadas a las del modelo sin podar y se carga en llama.cpp con `--lora-scaled` a escala 1. La receta contra el bucle repetitivo incluye tres componentes: el adaptador, dos flags de muestreo (`--presence-penalty 1.5 --repeat-last-n 20480`) y un mecanismo de stop-and-redraw implementado en `redraw.py`, que detiene una respuesta cuando el texto termina con el mismo fragmento repetido seis veces seguidas (fragmento de hasta 6.000 caracteres, repeticiones de al menos 200 caracteres) y la vuelve a generar con nueva semilla, hasta tres intentos. El modelo base razona antes de responder por defecto (etiquetas think).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento previo a la respuesta.
- Generación de código: entrenado y evaluado específicamente en tareas de programación de concurso (LiveCodeBench, HumanEval+, MBPP+).
- Razonamiento sobre problemas algorítmicos y matemáticos implícitos en tareas de código.
- Conversación multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`) y con el servidor `llama-server` de llama.cpp.
- Soporte de plantilla de chat vía `--jinja`.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión o audio: no disponible; el modelo base se describe como text-generation.

## Casos de uso

- Asistencia de código en GPU de consumo: un desarrollador con una GPU de 10 GB puede ejecutar un MoE de 35B en local con contexto de 32K, útil para autocompletado, refactorización y explicación de código sin depender de la nube.
- Resolución de problemas de programación de concurso: el modelo está evaluado en LiveCodeBench y HumanEval+, por lo que encaja en entornos de práctica algorítmica y generación de soluciones en Python y otros lenguajes.
- Generación de tests unitarios: con contexto de 32K puede recibir un módulo completo y producir casos de prueba; el adaptador y el redraw mitigan las repeticiones en salidas largas.
- Integración en pipelines de CI/CD como revisor de parches: el servidor llama.cpp expone una API compatible con endpoints, lo que permite invocarlo desde scripts de revisión automática.
- Prototipado de agentes de código en local: la ventana de 128K (10,4 GB de VRAM) permite mantener historiales largos de conversación y ficheros de proyecto en contexto.
- Educación y experimentación con MoE podados: el repositorio incluye `selections/` con los expertos conservados y `eval/provenance.json` con hashes y registros de entrenamiento, lo que facilita reproducir y estudiar el pruning.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al leer la tabla n-gram desde disco con mmap, el proceso del servidor usa 0,8 GB de RAM además de la caché de fichero del sistema.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (misma configuración de muestreo en ambas columnas):

| Benchmark | Recorte plano 25% | Esta build |
|---|---|---|
| LiveCodeBench (130 problemas) | 65 | 87 |
| HumanEval+ (164 problemas) | 126 | 135 |
| MBPP+ (378 problemas) | 233 | 233 |

El autor indica que la mejora en LiveCodeBench es de +17 puntos (intervalo del 95%: +8 a +25), con 29 problemas resueltos que el recorte plano falló y 7 fallados que este resolvió. No se han publicado resultados frente al modelo sin podar en la información disponible.

## Requisitos de hardware

- VRAM: 8,8 GB con contexto de 32K (modelo 7,6 GB + adaptador 0,6 GB, caché KV en q8_0); 10,4 GB con contexto de 128K; 9,1 GB a 32K si la caché KV se deja en 16 bits.
- RAM del proceso servidor: 0,8 GB, más la caché de fichero del sistema para las filas de la tabla n-gram leídas desde disco.
- Almacenamiento: el archivo de modelo figura como 8,19 GB en el listado de Hugging Face (7,6 GB en la convención del autor), más 0,6 GB de adaptador y 10,7 GB de tabla n-gram que permanece en disco.
- GPU: cualquier GPU con al menos ~9-10 GB de VRAM; el autor menciona explícitamente una GPU de 10 GB. No se especifican modelos concretos (RTX 4090, A100, etc.).
- Cabe en GPU de consumo de gama alta con 10 GB o más; existe una variante de 16 GB que conserva la mitad de los expertos.
- Despliegue: llama.cpp (`llama-server`) con soporte de Qwen4 (PR #33626, commit verificado `a274a3948`). Requiere `--ple` para cargar la tabla n-gram, `--lora-scaled` para el adaptador y `-lm mmap -lzm on` para mantener la tabla en disco.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM (32K) | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-10GB-GGUF (esta build) | 35B MoE, 66 expertos/capa | 32K-128K | 8,8 GB | Apache 2.0 | Podado con REAP + adaptador LoRA |
| Qwen4-35B-A3B-16GB-GGUF | 35B MoE, ~128 expertos/capa | no disponible | no disponible | Apache 2.0 | Misma receta, conserva la mitad de expertos |
| Qwen4-35B-A3B sin podar (unsloth UD-Q4_K_XL) | 35B MoE, 256 expertos/capa | no disponible | 23,1 GB | Apache 2.0 | Referencia de calidad; no cabe en 10 GB |

No se dispone de datos de benchmarks del modelo sin podar ni de la variante de 16 GB en la información proporcionada, por lo que la comparación de rendimiento se limita a las cifras de código del recorte plano frente a esta build.

## Limitaciones y advertencias

- El pruning elimina el 74% de los expertos por capa; aunque el adaptador recupera parte de la calidad, no se han publicado comparaciones directas con el modelo sin podar en la información disponible.
- El modelo tiende a entrar en bucles repetitivos durante el razonamiento si no se aplican los dos flags de penalización y el mecanismo de stop-and-redraw; el autor advierte que las aplicaciones de chat no lo hacen por defecto.
- El adaptador es obligatorio: el archivo de modelo sin el adaptador no fue evaluado y su calidad es desconocida.
- La tabla n-gram (`--ple`) es imprescindible para que el modelo arranque; sin ella el servidor no inicia.
- La configuración de muestreo recomendada (temperatura 0,6, top-p 0,95, top-k 20) difiere de la temperatura por defecto de Qwen (1,0); usar los valores por defecto puede degradar los resultados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el entrenamiento de selección de expertos se centró en texto con carga de código, lo que puede degradar el rendimiento en otros dominios.
- Requiere una versión reciente de llama.cpp con soporte de Qwen4; builds anteriores no cargarán el modelo.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Variante de 16 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de la receta (REAP): https://arxiv.org/abs/2611.20419
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte Qwen4 en llama.cpp: PR #33626 (merged 2026-12-03)

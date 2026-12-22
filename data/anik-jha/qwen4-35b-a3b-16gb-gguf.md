# anik-jha/Qwen4-35B-A3B-16GB-GGUF

## Resumen

Qwen4-35B-A3B-16GB-GGUF es una distribucion cuantizada y podada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 256 expertos por capa y 8 activos por token. El autor, anik-jha, aplica una poda de expertos del 50% (metodo REAP) conservando los 128 expertos por capa mas relevantes para texto con carga de codigo, y publica el resultado en formato GGUF listo para llama.cpp. El archivo del modelo baja de 23,0 GB a 12,5 GB, lo que permite ejecutarlo en una GPU de 16 GB con contexto de 32K usando 13,1 GB de VRAM.

El modelo base Qwen4-35B-A3B tiene 18.920.993.920 parametros en los pesos completos (segun metadatos del Hub) y una ventana de contexto que el autor lleva hasta 128K en este build. La relevancia practica es que permite usar un MoE de 35B en hardware de consumo: el archivo principal cabe en 16 GB, la tabla n-grama de Qwen4 (10,7 GB) permanece en disco mediante mmap y un helper opcional de decodificacion especulativa (DFlash2, 0,75 GB) acelera la generacion unas 1,4 veces.

No se re-cuantiza nada: cada peso conservado es una copia byte a byte del archivo UD-Q4_K_XL de unsloth. El repositorio incluye las selecciones de expertos por capa, datos de procedencia y mediciones de memoria y velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 256 expertos por capa, 8 activos por token; poda REAP al 50% (128 expertos por capa) |
| Parametros totales | 18.920.993.920 (pesos completos segun metadatos del Hub); archivo GGUF podado de 12,5 GB |
| Parametros activos | 8 expertos por token (el autor no publica el conteo de parametros activos) |
| Longitud de contexto | 32K con 13,1 GB de VRAM; 128K con 14,7 GB (sin helper DFlash) |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos del modelo); IQ4_NL (tabla n-grama); BF16 (helper DFlash2); cache KV en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 256 sub-redes expertas por capa, de las cuales se activan 8 por token. Este build aplica poda de expertos con el metodo REAP: se conservan los 128 expertos por capa con mayor importancia medida sobre texto con carga de codigo y se eliminan los demas, manteniendo la seleccion de 8 expertos por token entre los 128 restantes. El archivo resultante es una copia byte a byte de los pesos UD-Q4_K_XL de unsloth, sin re-cuantizacion.

Qwen4 incorpora una tabla de busqueda n-grama (PLE) que el modelo consulta leyendo 16 filas por palabra; el archivo de tabla (10,7 GB, IQ4_NL) es obligatorio y se carga con mmap desde disco. Opcionalmente se puede anadir un helper DFlash2 en BF16 (0,75 GB) para decodificacion especulativa: un modelo pequeno propone los siguientes tokens y el modelo principal los verifica en un solo paso. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto (el modelo razona antes de responder; la model card menciona etiquetas think).
- Generacion de codigo: evaluado en LiveCodeBench, HumanEval+ y MBPP+ con resultados cercanos al modelo sin podar.
- Razonamiento multi-paso y resolucion de problemas de programacion competitiva.
- Soporte de contexto largo: hasta 128K tokens con 14,7 GB de VRAM (sin helper).
- Decodificacion especulativa opcional con el helper DFlash2 incluido en el repositorio.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama-server mediante `--jinja`.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en estacion de trabajo con GPU de 16 GB: el modelo cabe completo en VRAM con 32K de contexto (13,1 GB), por lo que se puede usar como copiloto local de codigo sin depender de la nube.
- Generacion de codigo en pipelines de CI/CD: con llama-server y `--jinja` se expone una API compatible con OpenAI para generar tests, parches o revisiones de codigo de forma automatizada.
- Resolucion de problemas de programacion competitiva: los resultados en LiveCodeBench (108/130) lo hacen adecuado para entrenamiento o evaluacion de agentes de codigo.
- Atencion al cliente o chat multi-turno con contexto largo: la ventana de 128K permite mantener conversaciones extensas con historial completo, aunque en 16 GB conviene quedarse en 32K.
- Analisis de repositorios y documentacion tecnica: el contexto de 32K-128K permite pasar varios archivos y preguntar sobre ellos en local, sin enviar codigo propietario a terceros.
- Prototipado de agentes con razonamiento: el modo de razonamiento por defecto y la decodificacion especulativa (80,4 tokens/s con DFlash) permiten iterar rapido en tareas de varios pasos.
- Despliegue en hardware de consumo o edge con DGX Spark: el autor midio 56,9 tokens/s sin helper y 80,4 tokens/s con helper en un DGX Spark, un perfil adecuado para inferencia local de un solo usuario.

## Benchmarks y rendimiento

Resultados publicados por el autor (una respuesta por problema, temperatura 0, llama.cpp stock):

| Benchmark | Sin podar (UD-Q4_K_XL) | Este repo (REAP50) | Diferencia |
|---|---|---|---|
| LiveCodeBench (130 problemas) | 114 | 108 | -5 puntos (IC 95%: -12 a +2) |
| HumanEval+ (164 problemas) | 150 | 146 | -2 puntos (IC 95%: -7 a +2) |
| MBPP+ (378 problemas) | 271 | 278 | +2 puntos (IC 95%: -2 a +6) |

Rendimiento y memoria (DGX Spark, una peticion, temperatura 0, 30 problemas de codigo):

| Metrica | Sin podar | Este repo | Este repo + DFlash |
|---|---|---|---|
| Archivo del modelo | 23,0 GB | 12,5 GB | 12,5 GB + 0,75 GB |
| VRAM a 32K | 23,1 GB | 13,1 GB | 14,4 GB |
| VRAM a 128K | 24,7 GB | 14,7 GB | 16,0 GB (no cabe en 16 GB) |
| Velocidad (temp 0) | 54,8 tok/s | 56,1 tok/s | 92,7 tok/s |
| Velocidad (ajustes de "Run it") | 90,1 tok/s | 56,9 tok/s | 80,4 tok/s |

La ganancia de DFlash es de unas 1,4 veces (IC 95%: 1,33 a 1,57) con los ajustes de muestreo recomendados; con temperatura 0 el modelo acepta mas propuestas del helper (3,0 tokens por paso de verificacion frente a 2,6).

## Requisitos de hardware

- VRAM estimada: 13,1 GB a 32K con cache KV en q8_0; 14,4 GB con el helper DFlash a 32K; 14,7 GB a 128K sin helper (16,0 GB con helper, no cabe en 16 GB).
- GPU recomendadas: cualquier GPU con 16 GB o mas (RTX 4080/4090, RTX 5080, DGX Spark); el autor midio en NVIDIA DGX Spark. En GPUs de 24 GB o mas (A100, H100, RTX 3090/4090) sobra memoria para contexto mayor.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con contexto de 32K. El modelo sin podar (23,1 GB a 32K) no cabe en 16 GB y parte se ejecutaria desde memoria del sistema.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen4 (PR #33626, commit `a274a3948` verificado); el autor no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: 56,9 tokens/s sin helper y 80,4 tokens/s con DFlash en DGX Spark, una peticion, con los ajustes de muestreo recomendados. En una GPU de 16 GB los numeros seran distintos.
- RAM del sistema: el proceso llama-server uso 0,9 GB de RAM mas la cache de ficheros del sistema operativo para las filas de la tabla n-grama leidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B REAP50) | 18,9B en pesos; 128 expertos/capa | 32K-128K | LCB 108/130, HE+ 146/164, MBPP+ 278/378 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B UD-Q4_K_XL (sin podar) | 18,9B; 256 expertos/capa | 32K-128K | LCB 114/130, HE+ 150/164, MBPP+ 271/378 | Apache 2.0 | GGUF en HF (unsloth) |
| Qwen4-35B-A3B (base, BF16) | 35B nominales (18,9B en pesos) | no disponible | no disponible | Apache 2.0 | HF (Qwen) |

La comparativa se limita al propio modelo base y su version sin podar porque no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP reduce la calidad en LiveCodeBench en unos 5 puntos (114 a 108); el autor reporta un intervalo de confianza del 95% de -12 a +2, por lo que la perdida no es concluyente pero es apreciable en codigo competitivo.
- Los expertos se seleccionaron con texto con carga de codigo; el rendimiento en otros dominios (prosa, matematicas, multilingue) no se ha evaluado y puede degradarse mas.
- La tabla n-grama (10,7 GB) es obligatoria: sin `--ple` el modelo no arranca. Ademas, permanece en disco y su lectura depende de la cache del sistema operativo.
- Con el helper DFlash a 128K se necesitan 16,0 GB de VRAM, demasiado para una tarjeta de 16 GB.
- El modelo razona antes de responder por defecto (etiquetas think), lo que aumenta el numero de tokens generados y la latencia por respuesta.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgos ni de seguridad en la informacion disponible.
- Idiomas soportados no disponibles en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del archivo UD-Q4_K_XL de unsloth del que derivan los pesos.
- No se ha medido el rendimiento en una GPU de 16 GB real; las cifras de velocidad provienen de un DGX Spark.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo REAP (referencia arXiv en tags): https://arxiv.org/abs/2607.16721
- Pull request de soporte Qwen4 en llama.cpp: PR #33626 (ggml-org/llama.cpp)
- Archivo UD-Q4_K_XL de unsloth: no disponible (enlace no incluido en la informacion proporcionada)
- Helper DFlash2 de RadixArk: no disponible (enlace no incluido en la informacion proporcionada)

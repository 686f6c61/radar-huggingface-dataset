# anik-jha/Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF

## Resumen

Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF es una version podada y cuantizada del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario anik-jha. El objetivo es ejecutar un modelo de mezcla de expertos de 35.000 millones de parametros en una GPU de 10 GB de VRAM con 32K de contexto, reduciendo el archivo del modelo de 23,0 GB a 7,6 GB mediante poda de expertos (REAP) y cuantizacion UD-Q4_K_XL en formato GGUF para llama.cpp.

La innovacion principal es que las correcciones del adaptador se fusionan en los pesos de los expertos de forma anticipada, eliminando la sobrecarga de aplicar el adaptador en tiempo de ejecucion. Ademas incluye un modelo auxiliar DFlash2 para decodificacion especulativa que acelera la generacion. Segun el autor, el build logra 8,2 GB de VRAM a 32K de contexto y 102,5 tokens/s con DFlash en un NVIDIA DGX Spark, frente a 55,3 tokens/s del modelo sin podar.

Es relevante porque demuestra que es posible mantener calidad de codigo cercana al modelo original (86/130 en LiveCodeBench frente a 87/130 del build anterior) con una reduccion del 67% en el tamano del archivo, habilitando inferencia local de modelos MoE grandes en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 256 expertos por capa, 8 activos por token; poda a 66 expertos por capa (64 principales + 2 restaurados y reentrenados) |
| Parametros totales | 11.114.509.440 (pesos completos segun metadatos del Hub); el modelo base Qwen4-35B-A3B tiene 35B nominales |
| Parametros activos | 8 expertos por token (no se indica el numero exacto de parametros activos) |
| Longitud de contexto | 32K en GPU de 10 GB; 128K con 9,8 GB de VRAM segun el autor |
| Tipos de cuantizacion | UD-Q4_K_XL (modelo principal); IQ4_NL (tabla n-gram); BF16 (helper DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 subredes expertas por capa, de las cuales se activan 8 por token. Este build aplica poda de expertos mediante la tecnica REAP: conserva 66 expertos por capa (los 64 con mayor relevancia en texto con carga de codigo, mas 2 restaurados y reentrenados). El archivo pasa de 23,0 GB a 7,6 GB. Las correcciones del adaptador se fusionan en los pesos de los expertos de forma anticipada (merge), de modo que no se carga ningun adaptador en tiempo de ejecucion.

El modelo requiere una tabla de consulta n-gram (archivo IQ4_NL de 10,7 GB que permanece en disco y se lee bajo demanda, 16 filas por palabra) y opcionalmente un helper DFlash2 en BF16 (0,75 GB) para decodificacion especulativa. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La poda y el reentrenamiento de los 2 expertos restaurados se documentan en la carpeta `eval/` del repositorio, pero los detalles no se incluyen en la model card.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Generacion de codigo y razonamiento sobre codigo, con evaluacion en LiveCodeBench, HumanEval+ y MBPP+.
- Razonamiento multi-paso (tag reasoning).
- Soporte de decodificacion especulativa mediante el helper DFlash2 opcional.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistente de codigo local en GPU de 10 GB: el modelo cabe en 8,2 GB de VRAM con 32K de contexto, lo que permite autocompletado, generacion de funciones y refactorizacion en estaciones de trabajo con RTX 3080/4070 o similares.
- Generacion de codigo en pipelines de CI/CD: al ejecutarse con llama.cpp y servirse con 16 peticiones simultaneas (como en la evaluacion del autor), puede integrarse como servicio de revision o generacion de tests en entornos con GPU limitada.
- Razonamiento sobre bases de codigo con contexto largo: los 128K de contexto con 9,8 GB de VRAM permiten analizar archivos o modulos extensos en una sola pasada.
- Despliegue en hardware de borde o DGX Spark: el autor reporta 102,5 tokens/s con DFlash en un DGX Spark, adecuado para entornos de desarrollo con requisitos de baja latencia y un solo usuario.
- Evaluacion e investigacion de tecnicas de poda de MoE: el repositorio incluye `selections/` con los expertos conservados por capa y `eval/` con registros de entrenamiento y mediciones, util para reproducir o comparar metodos de pruning.
- Sustitucion de modelos densos de 7-8B en tareas de codigo: con calidad cercana al Qwen4-35B-A3B sin podar en LiveCodeBench (86/130 frente a 87/130 del build anterior), ofrece una alternativa MoE con menor huella de memoria.
- Servicio conversacional con control de repeticiones: el script `redraw.py` (Python 3.9+, solo biblioteca estandar) detiene respuestas repetitivas y reintenta hasta tres veces, util en atencion al cliente o generacion de documentacion.

## Benchmarks y rendimiento

Datos publicados por el autor (mismos ajustes de muestreo, servido con 16 peticiones simultaneas, `--presence-penalty 1.5 --repeat-last-n 20480` y `redraw.py`):

| Benchmark | Poda simple 25% (64/256 expertos) | Este repo (66 expertos + merge) | Build 10 GB anterior |
|---|---|---|---|
| LiveCodeBench (de 130) | 65 | 86 | 87 |
| HumanEval+ (de 164) | 126 | 137 | 135 |
| MBPP+ (de 378) | 233 | 250 | 233 |

Rendimiento y memoria (NVIDIA DGX Spark, una peticion, temperatura 0, 30 problemas de codigo):

| Metrica | UD-Q4_K_XL sin podar | Build 10 GB anterior | Este repo |
|---|---|---|---|
| Archivo del modelo | 23,0 GB | 7,6 GB | 7,6 GB |
| Adaptador | ninguno | 0,6 GB | ninguno |
| Tabla de consulta (en disco) | 10,7 GB | 10,7 GB | 10,7 GB |
| VRAM a 32K | 23,1 GB | 8,8 GB | 8,2 GB |
| VRAM a 128K | 24,7 GB | 10,4 GB | 9,8 GB |
| Velocidad sin DFlash | 55,3 tok/s | 36,6 tok/s | 56,8 tok/s |
| Velocidad con DFlash | 91,3 tok/s | 59,2 tok/s | 102,5 tok/s |

Notas del autor: las diferencias frente al build anterior en LiveCodeBench (86 frente a 87) estan dentro del margen de azar; las ganancias en HumanEval+ y MBPP+ frente a la poda simple son borderline (McNemar p = 0,07 y p = 0,06). Con los ajustes de muestreo de la seccion "Run it", la velocidad con DFlash baja a 75,4 tok/s. El modelo sin podar necesita 23,1 GB de VRAM, por lo que en una GPU de 10 GB parte correria desde memoria del sistema (no medido).

## Requisitos de hardware

- VRAM estimada: 8,2 GB a 32K de contexto y 9,8 GB a 128K, segun mediciones del autor.
- GPU recomendadas: NVIDIA DGX Spark (hardware de referencia del autor); cualquier GPU con al menos 10 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 10 GB o mas (RTX 3080 10GB, RTX 4070, RTX 4080, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (formato GGUF, tag llama.cpp); compatible con endpoints (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 56,8 tokens/s sin DFlash y 102,5 tokens/s con DFlash en DGX Spark (una peticion, temperatura 0); 75,4 tokens/s con DFlash usando los ajustes de muestreo recomendados.
- Requiere el archivo de tabla n-gram IQ4_NL (10,7 GB) en disco, leido bajo demanda; el helper DFlash2 (0,75 GB) es opcional.
- Existe una version de 16 GB que conserva la mitad de los expertos: `anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench (de 130) | VRAM 32K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (10GB-Merged-DFlash) | 35B nominales, 66 expertos/capa | 32K / 128K | 86 | 8,2 GB | apache-2.0 | GGUF en HF |
| Build 10 GB anterior | 35B nominales, 66 expertos/capa + adaptador | 32K / 128K | 87 | 8,8 GB | apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B UD-Q4_K_XL (unsloth, sin podar) | 35B nominales, 256 expertos/capa | 32K / 128K | no ejecutado | 23,1 GB | apache-2.0 | GGUF en HF |
| Version 16 GB (DFlash) | 35B nominales, ~128 expertos/capa | no disponible | no disponible | no disponible | apache-2.0 | GGUF en HF |

## Limitaciones y advertencias

- La poda de expertos reduce la calidad en dominios distintos al codigo; el autor solo evalua en benchmarks de programacion y no documenta el impacto en otras tareas.
- Las mejoras en HumanEval+ y MBPP+ frente a la poda simple son estadisticamente borderline (p = 0,06-0,07) y no se pueden descartar por azar.
- El autor no encuentra explicacion para la diferencia en MBPP+ frente al build anterior, lo que introduce incertidumbre sobre la reproducibilidad del merge.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el script `redraw.py` mitiga repeticiones, no alucinaciones.
- La tabla n-gram de 10,7 GB debe permanecer en disco y leerse bajo demanda; sin ella el modelo no funciona correctamente.
- En GPU de 10 GB, el contexto maximo practico es 32K; a 128K se necesitan 9,8 GB y margen adicional para el sistema.
- Los numeros de velocidad provienen de un unico run en DGX Spark con temperatura 0; en tarjetas de consumo los valores diferiran.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- No se documentan capacidades de vision, audio ni tool calling; no asumirlas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 10 GB anterior: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Version 16 GB con DFlash: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF
- Cuantizacion UD-Q4_K_XL de unsloth (mencionada en la model card): no disponible como enlace directo en la informacion proporcionada
- Helper DFlash2 de RadixArk (mencionado): no disponible como enlace directo en la informacion proporcionada

# donedynamics/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Cuenta con 35.000 millones de parametros totales, de los cuales solo 3.000 millones se activan por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Emplea una arquitectura hibrida de atencion lineal y dispersa, y soporta una ventana de contexto de 1.048.576 tokens.

La ficha que nos ocupa no es el modelo original, sino una conversion a formato MLX cuantizada a 6 bits realizada por el usuario donedynamics, orientada especificamente a Apple Silicon. El repositorio ocupa 45,2 GB en disco y esta pensado para ejecutarse en equipos Mac con chip de la serie M. La licencia es Apache 2.0, lo que facilita su uso comercial.

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo de Apple con una perdida de perplejidad practicamente despreciable respecto al modelo en bf16 (8,923 frente a 8,913). Ademas, la receta de cuantizacion empleada preserva modulos criticos como los mezcladores de hiperconexion en bf16, evitando la degradacion severa que produce una cuantizacion uniforme a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida lineal/dispersa (qwen4_moe) |
| Parametros totales | 55.518.000.128 (segun safetensors); el autor indica 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso); existen builds 4bit, 8bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Incorpora una arquitectura de atencion hibrida que combina mecanismos lineales y dispersos, disenada para manejar contextos de hasta 1.048.576 tokens. Una innovacion destacable es el uso de cuatro flujos residuales combinados mediante mezcladores de hiperconexion, modulos pequenos pero sensibles a la cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La conversion MLX fue realizada por donedynamics con una receta de cuantizacion no uniforme: los mezcladores de hiperconexion se mantienen en bf16, las embeddings y la cabeza de salida (lm_head) en 8 bits, y el resto en 6 bits con grupo de 32. Esta receta se justifica porque una cuantizacion uniforme a 4 bits degrada la perplejidad en un tercio (de 8,913 a 11,945), mientras que la receta de 6 bits apenas introduce una variacion de +0,010.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento con modo de pensamiento (thinking mode) activable mediante la plantilla de chat; por defecto el modelo razona antes de responder.
- Generacion de codigo, comprobada en las pruebas de sanity del autor.
- Aritmetica basica, verificada en las pruebas de sanity.
- Soporte multilingue parcial: las pruebas de sanity incluyen turco y ruso, aunque no se detalla la cobertura completa de idiomas.
- Generacion de JSON estructurado, verificado en las pruebas de sanity.
- Seguimiento de instrucciones, verificado en las pruebas de sanity.
- Capacidad de contexto largo gracias a la ventana de 1.048.576 tokens.
- No soporta vision; el autor remite a un modelo hermano VL para imagenes.
- No se menciona soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Procesamiento de documentos extensos: con una ventana de 1.048.576 tokens, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion.
- Asistencia conversacional en local para desarrolladores: al ejecutarse en Apple Silicon mediante MLX, permite mantener conversaciones multi-turno con datos sensibles sin salir del equipo del usuario.
- Generacion de codigo en entornos macOS: las pruebas de sanity confirman la generacion de codigo; puede integrarse en flujos de trabajo locales de desarrollo asistido por IA.
- Generacion de JSON estructurado para automatizacion: la capacidad verificada de producir JSON lo hace util para pipelines que necesitan salidas parseables, como extraccion de datos o generacion de configuraciones.
- Razonamiento paso a paso con thinking mode: para tareas que requieren descomposicion logica (matematicas, analisis), se puede activar el modo de pensamiento y asignar un max_tokens amplio.
- Prototipado e investigacion en hardware de consumo: investigadores con un Mac Studio o MacBook Pro de gama alta pueden experimentar con un MoE de 35B sin acceso a GPUs de datacenter.
- Traduccion y procesamiento multilingue ligero: las pruebas incluyen turco y ruso, por lo que puede emplearse en tareas de traduccion o analisis de textos en esos idiomas, con cautela sobre la cobertura real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de rendimiento de inferencia y perplejidad:

| Build | Tamano | Decodificacion | Decodificacion @16K | Prefill @16K | Memoria pico | Perplejidad |
|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 (+0,007) |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) |

Medido en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. La perplejidad se calculo sobre 64 muestras fijas de 512 tokens; el bf16 de referencia es 8,913 ± 0,151. Las pruebas de sanity (aritmetica, turco, ruso, codigo, JSON e instrucciones) dieron 6/6 en todos los builds.

## Requisitos de hardware

- Memoria pico: 47,8 GB para el build de 6 bits a 16K de contexto; el repo ocupa 45,2 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta. El autor midio en un M3 Ultra con 512 GB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (se requiere al menos ~48 GB libres para el build de 6 bits a 16K; para contexto completo de 1M se necesitara bastante mas).
- Opciones de despliegue: mlx-lm (libreria mlx). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al estar en formato MLX.
- Requisito critico: la version publicada de mlx-lm (0.32.2) no reconoce la arquitectura qwen4_moe; es necesario instalar la rama qwen4-moe desde el PR ml-explore/mlx-lm#2140 y pasar trust_remote_code.
- Latencia y throughput: 53,4 tok/s en decodificacion y 2485,2 tok/s en prefill a 16K, medidos en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B MLX 6bit (este) | 35B (55,5B en safetensors) | 3B | 1.048.576 | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B MLX 4bit | 35B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B MLX 8bit | 35B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B bf16 | 35B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors |

No se dispone de datos de benchmarks que permitan comparar con modelos de otros fabricantes de la misma categoria. Las alternativas dentro del mismo repositorio difieren en tamano, velocidad y fidelidad: el build de 4 bits es mas rapido (61,3 tok/s) y ocupa menos (35,7 GB), mientras que el de 8 bits y el bf16 ofrecen perplejidad marginalmente menor a costa de mas memoria y menor velocidad.

## Limitaciones y advertencias

- Requiere una version no publicada de mlx-lm (rama qwen4-moe); la version estable no carga la arquitectura.
- El tokenizador es codigo remoto, por lo que es obligatorio pasar trust_remote_code, lo que implica ejecutar codigo del repositorio.
- El modo de pensamiento esta activado por defecto: con max_tokens bajo puede devolver solo razonamiento y ninguna respuesta; hay que pasar enable_thinking=False para respuestas directas.
- La cuantizacion a 4 bits uniforme degrada severamente la perplejidad (de 8,913 a 11,945); no se recomienda usar recetas genericas de mlx_lm.convert -q con esta arquitectura.
- Las mediciones de rendimiento son ejecuciones unicas en una sola maquina, no una suite de benchmarks.
- La prueba de rechazos se basa en coincidencia de palabras clave, que no detecta rechazos suaves ni evalua la correccion de las respuestas.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni cobertura linguistica real.
- El modelo es solo texto; no procesa imagenes.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar el cumplimiento de las condiciones del modelo base Qwen4-35B-A3B.
- El modelo esta disenado exclusivamente para Apple Silicon; no es desplegable en GPUs NVIDIA o AMD con las herramientas habituales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Pull request de soporte mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama qwen4-moe: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Script de evaluacion de rechazos: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/eval_harmful100.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de prueba de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors

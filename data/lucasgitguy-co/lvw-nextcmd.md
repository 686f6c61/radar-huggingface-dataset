# Lucasgitguy-co/LvW-NextCmd

## Resumen

LvW-NextCmd es un modelo experimental de tipo ranker de comandos de shell desarrollado por Lucasgitguy-co (repositorio Gitguy268). No es un modelo generativo al uso: ordena 223 comandos previamente revisados y devuelve un sufijo coincidente para autocompletar lineas de shell. Se integra en dos aplicaciones locales, Glyphium (cliente de terminal con hook de zsh) y TabShell (emulador de terminal web), y acepta como entrada hasta ocho comandos previos con sus codigos de salida, el nombre de la carpeta actual, la rama de Git y el prefijo escrito hasta el momento.

El modelo usa una arquitectura transformer pequena de 30.488.640 parametros con embeddings atados, RMSNorm, RoPE y SwiGLU, y un codificador de entrada que aplica hashing sobre cada comando y campo de metadatos a un vocabulario acotado. Se publica en multiples formatos (safetensors FP32, GGUF Q8_0, ONNX INT8 y FP16, MLX FP16) bajo licencia Apache-2.0.

Su relevancia es acotada y experimental: el propio autor indica que fallo la puerta de release porque, con prompt vacio, su primera opcion fue ligeramente menos precisa que una linea base de frecuencia de comandos (-0,497 puntos porcentuales en top 1). En cambio, con prefijos a medio escribir obtuvo un 85,430% de acierto exacto frente al 73,344% de la linea base, lo que justifica su publicacion como modelo pequeno orientado a autocompletado de prefijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeno con embeddings atados, RMSNorm, RoPE y SwiGLU; codificador de entrada con hashing de comandos y metadatos |
| Parametros totales | 30.488.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de 19 ids int32: hasta 8 comandos previos con codigos de salida, carpeta, rama de Git y prefijo) |
| Tipos de cuantizacion | FP32 (safetensors), Q8_0 (GGUF), INT8 dinamico y FP16 (ONNX), FP16 (MLX) |
| Idiomas soportados | No disponible (dominio de comandos de shell, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, ONNX, MLX safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de 30,5 millones de parametros con embeddings atados, RMSNorm, RoPE y SwiGLU. La entrada no es texto libre: un codificador aplica hashing a cada comando y campo de metadatos (codigos de salida, carpeta, rama, prefijo) hacia un vocabulario acotado, por lo que pueden producirse colisiones. La salida es una puntuacion por cada uno de los 223 comandos revisados, y el sistema devuelve el sufijo del comando con mayor puntuacion.

El entrenamiento se realizo sobre el dataset publico Lucasgitguy-co/LvW-NextCmd, compuesto por 1.773 transiciones reales filtradas de sesiones (CC BY 4.0, fuente Zenodo 8136017), 36 comandos de NL2Bash (MIT, solo como ejemplos de prefijo) y 160 transiciones sinteticas (76 generadas con Qwen2.5-Coder-7B-Instruct y 84 escritas manualmente, CC BY 4.0). El modelo scratch se entreno durante 450 pasos de optimizador en MPS; se comparo tambien con un fine-tune de SmolLM2 (134.515.008 parametros) entrenado 350 pasos. No se uso historial de shell personal en ninguno de los dos candidatos publicos. No hay RLHF ni DPO documentados.

## Capacidades

- Ranking y autocompletado de comandos de shell sobre una lista cerrada de 223 comandos revisados.
- Acepta contexto estructurado: hasta 8 comandos previos con codigos de salida, nombre de carpeta actual, rama de Git y prefijo parcial.
- Devuelve un unico sufijo coincidente con el comando seleccionado; no genera argumentos, rutas ni nombres de fichero nuevos.
- Integracion con Glyphium (GGUF Q8_0) y TabShell (ONNX INT8), ambas aplicaciones locales que no ejecutan la sugerencia al aceptarla.
- Soporte de cuantizacion en GGUF, ONNX y MLX con paridad de top score del 100/100 frente a la referencia FP32 en los 100 primeros ejemplos de prueba.
- No dispone de generacion de texto libre, razonamiento general, codigo fuera del dominio de comandos, vision, audio, tool calling ni capacidades multilingues.

## Casos de uso

- Autocompletado en terminal de escritorio: integrar `nextcmd.gguf` en Glyphium con el hook de zsh para mostrar texto fantasma con el sufijo del comando mas probable; el modelo cabe en 32,6 MB en Q8_0 y responde en 18,49 ms p95 en caliente en un Apple M4.
- Autocompletado en terminal web: usar `nextcmd-int8.onnx` en TabShell dentro de un contenedor Alpine para sugerir sufijos tras prefijos escritos; la latencia medida fue de 179,20 ms p95 en VM, por encima del limite de 80 ms, por lo que es adecuado solo como funcion experimental.
- Sugerencia de navegacion entre directorios: el corpus de evaluacion esta fuertemente sesgado a `ls` y `cd` (547 de 604 objetivos), por lo que el modelo es especialmente util para acelerar tareas de navegacion repetitiva en sesiones interactivas.
- Filtrado de comandos destructivos en interfaces de terminal: la lista cerrada de 223 comandos permite restringir el espacio de salida; en las pruebas de filtro adversarial se registraron 0 sugerencias destructivas en 500 casos.
- Investigacion sobre ranking de comandos con modelos pequenos: el modelo sirve como referencia reproducible (script `run.sh data/train/eval/export`) para comparar transformers de 30M parametros frente a lineas base de frecuencia y frente a fine-tunes de SmolLM2.
- Prototipado de asistentes de shell en entornos con recursos limitados: con 32,6 MB en GGUF Q8_0 y 42,1 MB en ONNX INT8, puede desplegarse en portatiles y contenedores sin GPU dedicada.
- Evaluacion de robustez ante errores: el modelo acepta codigos de salida de hasta ocho comandos previos, lo que permite experimentar con sugerencias condicionadas al exito o fallo de comandos anteriores, aunque el corpus de test carece de codigos de salida y rama.

## Benchmarks y rendimiento

Evaluacion congelada sobre 604 predicciones en 34 ficheros de participantes retenidos (split congelado antes del entrenamiento; prefijos con la primera mitad del objetivo redondeada a la baja; comandos desconocidos y abstenciones cuentan como fallo):

| Candidato | Next exact top 1 | Next exact top 3 | Half-prefix exact | Ganancia top 1 |
|---|---:|---:|---:|---:|
| Frecuencia (linea base) | 45,199% | 57,450% | 73,344% | — |
| Scratch, 30.488.640 parametros | 44,702% | 59,106% | 85,430% | -0,497 pp |
| SmolLM2, 134.515.008 parametros | 45,530% | 60,927% | 82,781% | +0,331 pp |

Ambos candidatos superaron los requisitos absolutos de 35%, 50% y 60%, pero ninguno mejoro el top 1 en los 10 puntos porcentuales exigidos. El modelo scratch se publica por su mayor acierto en prefijos y su menor huella.

Latencia medida:

| Runtime | p95 en caliente | Limite | Sugerencias destructivas en pruebas de filtro |
|---|---:|---:|---:|
| Glyphium GGUF Q8_0 | 18,49 ms | <30 ms | 0/500 |
| TabShell ONNX INT8 en VM Alpine | 179,20 ms | <80 ms | 0/500 |

En una ejecucion final bajo carga alta del host se registro una mediana de 50,50 ms y una edicion sin sugerencia en 500 ms (contada como latencia infinita). Ejecuciones anteriores registraron 89,90 ms y 68,80 ms p95 sin fallos. Una prueba con ecos simulados en cinco prefijos midio 51,10 ms p95. Estas mediciones en caliente excluyen arranque y transporte de red.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de pesos, el modelo FP32 ocupa 121.960.696 bytes (~122 MB), GGUF Q8_0 32.618.592 bytes (~33 MB), ONNX INT8 42.139.687 bytes (~42 MB), ONNX FP16 114.184.832 bytes (~114 MB) y MLX FP16 60.983.404 bytes (~61 MB).
- GPU recomendadas: no se especifican; el entrenamiento y las mediciones se realizaron en Apple Silicon (M4), usando MPS.
- Cabe en GPU de consumo y en CPU: si, dado el tamano (inferior a 130 MB incluso en FP32).
- Opciones de despliegue: llama.cpp (GGUF Q8_0), ONNX Runtime (INT8 y FP16), MLX (FP16) y PyTorch (safetensors FP32). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: p95 en caliente de 18,49 ms en Glyphium con GGUF Q8_0 en Apple M4 y 179,20 ms en TabShell con ONNX INT8 en VM Alpine. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento top 1 / half-prefix | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LvW-NextCmd (scratch) | 30.488.640 | Entrada fija de 19 ids | 44,702% / 85,430% | Apache-2.0 | Hugging Face (safetensors, GGUF, ONNX, MLX) |
| LvW-NextCmd (fine-tune SmolLM2) | 134.515.008 | No disponible | 45,530% / 82,781% | Apache-2.0 (base) | Evaluado, no publicado como pesos en la informacion disponible |
| Linea base de frecuencia | No aplica | No aplica | 45,199% / 73,344% | No aplica | Referencia interna del proyecto |

## Limitaciones y advertencias

- El modelo fallo la puerta de release: con prompt vacio su top 1 es 0,497 puntos porcentuales inferior a la linea base de frecuencia.
- No genera argumentos, rutas ni nombres de fichero; solo devuelve sufijos de los 223 comandos revisados.
- El codificador de entrada usa hashing a un vocabulario acotado, por lo que pueden producirse colisiones entre comandos y metadatos.
- El corpus de evaluacion esta muy sesgado a navegacion (547 de 604 objetivos empiezan por `ls` o `cd`), carece de codigos de salida y de rama, y no permite concluir precision en flujos de desarrollo modernos ni reaccion ante errores reales.
- La paridad entre formatos solo se verifico en los 100 primeros ejemplos de prueba; fuera de esas sondas no esta comprobada.
- Los alias de shell y scripts locales pueden cambiar el comportamiento de un comando permitido; se recomienda inspeccionar las sugerencias antes de ejecutarlas.
- El modelo no debe usarse con prompts genericos de chat: requiere los IDs de comando y la logica de ranking del repositorio fuente.
- En TabShell la latencia p95 (179,20 ms) supera el limite de 80 ms, y bajo carga alta se observo una edicion sin sugerencia en 500 ms.
- Los datos de entrenamiento conservan sus terminos originales (CC BY 4.0 y MIT); los pesos y el codigo del proyecto son Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-NextCmd
- Ficheros del modelo: https://huggingface.co/Lucasgitguy-co/LvW-NextCmd/tree/main
- Dataset: https://huggingface.co/datasets/Lucasgitguy-co/LvW-NextCmd
- Repositorio fuente: https://github.com/Gitguy268/LvW-NextCmd
- Integracion en Glyphium (PR): https://github.com/Gitguy268/glyphium/pull/11
- Integracion en TabShell (PR): https://github.com/Gitguy268/tabshell/pull/18
- Dataset de transiciones reales (Zenodo): https://zenodo.org/records/8136017
- NL2Bash: https://github.com/TellinaTool/nl2bash/tree/master/data/bash

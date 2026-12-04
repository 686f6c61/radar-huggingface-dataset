# groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter

## Resumen

Qwen3.5-9B-Answer-Only-Coding-Adapter es un adaptador de pesos publicado por el desarrollador independiente groxaxo sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un conjunto de 2.097.152 parámetros FP32 distribuidos en ocho tensores que se conectan al modelo base en BF16 mediante hooks MLP no lineales de 64 canales en las capas 15, 19, 20 y 29, con un límite del 8 % sobre la RMS residual. El adaptador activa una ruta de codigo bajo demanda ("coding switch") para la peticion en curso.

El objetivo declarado es mejorar la sintesis y reparacion de codigo Python autocontenido mediante transferencia de activaciones desde un modelo profesor (estudio denominado Qwen4). En la comparacion de 400 tareas, el checkpoint resolvio 66 de 100 tareas de codigo frente a 55 de 100 del 9B congelado, una mejora pareada de +11 puntos con intervalo del 95 % de +2 a +20. El autor advierte que esta mejora es una estimacion post-seleccion y que la evidencia de ganancias en matematicas o razonamiento es escasa.

La relevancia del artefacto es metodologica: documenta un experimento de transferencia en espacio de pesos con codigo de reproduccion, manifiesto de hashes y verificacion en una unica RTX 3090. Es un adaptador de nicho, en ingles, con cero descargas en el momento de la consulta, y su uso esta pensado para investigacion sobre activaciones mas que para despliegue de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de pesos (hooks MLP no lineales de 64 canales) sobre transformer Qwen3.5-9B |
| Parametros totales | 2.097.152 parametros del adaptador (FP32, ocho tensores); el modelo base Qwen3.5-9B no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en FP32 y el base se carga en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (pesos y codigo); datos de codigo derivados de nvidia/OpenCodeInstruct bajo CC BY 4.0 |
| Formato de pesos | safetensors (w64_answer_only.safetensors) + scripts Python (adapter.py, run_adapter.py, requirements.txt) |

## Arquitectura y entrenamiento

El adaptador no modifica los pesos del transformer base: inserta hooks en cuatro capas concretas (15, 19, 20 y 29) que transforman las activaciones mediante un MLP no lineal de 64 canales, con un cap del 8 % sobre la RMS residual para limitar la desviacion respecto al comportamiento original. El checkpoint se selecciono a partir de un barrido de anchura dentro de un estudio de transferencia de activaciones desde un profesor (Qwen4) a un estudiante Qwen3.5-9B.

El entrenamiento usa el dataset nvidia/OpenCodeInstruct (adaptado bajo CC BY 4.0) y se evalua sobre tareas de sintesis y reparacion de codigo Python autocontenido. El experimento de profesor midio activaciones y las probo causalmente con reemplazo de medias; segun el autor, los canales seleccionados no superaron la puerta de confirmacion causal. En una comparacion separada de 40.000 tareas entre los dos checkpoints piloto originales, la supervision de activaciones movio el marcador global de 13.771 a 13.812 aciertos, con intervalo pareado del 95 % de -0,030 a +0,235 puntos. El checkpoint de este release se selecciono despues del barrido de anchura. La ruta "detached" reprodujo las 84 respuestas ordinarias archivadas y una perplejidad de texto generico de 7,320608591174246.

## Capacidades

- Generacion de codigo Python autocontenido: sintesis de funciones y reparacion de fragmentos, con activacion explicita de la ruta de codigo mediante el flag `--coding`.
- Ruta ordinaria de texto: el adaptador soporta una ruta "ordinary" probada, con una unica configuracion de ajuste por condicion.
- Transferencia de activaciones verificable: incluye manifiesto con SHA-256 y conteo de bytes para reproducir el checkpoint.
- Reproduccion en hardware de consumo: el autor reporta que una RTX 3090 reprodujo los 100 veredictos de codigo con el codigo de release.
- Capacidades del modelo base (Qwen3.5-9B): no documentadas en esta model card; el adaptador no anade tool calling, agentes, vision ni audio de forma explicita.
- Multilingue: limitado a ingles segun la etiqueta de idioma del repo.
- Sin soporte declarado de thinking mode ni etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre transferencia de activaciones: el adaptador sirve como artefacto reproducible para estudiar como hooks en capas intermedias alteran el comportamiento de un transformer de 9B, con codigo, hashes y veredictos pareados incluidos.
- Generacion de funciones Python en cuadernos de experimentacion: activando `--coding`, el modelo produce funciones autocontenidas (por ejemplo, fusion de intervalos solapados) adecuadas para prototipado rapido.
- Reparacion de fragmentos de codigo: la ruta de codigo esta orientada a sintesis y repair de Python, util en tareas de autocompletado o correccion en entornos de desarrollo locales.
- Validacion de pipelines de evaluacion: los graders exactos y las entradas congeladas permiten reutilizar el release para comparar metodologias de evaluacion de codigo en modelos de 9B.
- Estudio de robustez y seleccion de checkpoints: el intervalo pareado y la advertencia de estimacion post-seleccion lo convierten en un caso practico para analizar sesgos de seleccion en experimentos de adaptadores.
- Docencia y formacion tecnica: el repositorio incluye comandos de descarga, requisitos y manifiesto, lo que facilita demostrar el flujo completo de carga de un adaptador sobre un base BF16 en una GPU de consumo.
- Refit sin profesor: el fichero reproduction/donor.safetensors permite reentrenar el estudiante sin ejecutar el modelo profesor Qwen4, util para replicas en entornos con recursos limitados.

## Benchmarks y rendimiento

| Evaluacion | Adaptador | Qwen3.5-9B congelado | Diferencia |
|---|---|---|---|
| 400 tareas, porcion de codigo (100 tareas) | 66/100 | 55/100 | +11 puntos (IC 95 %: +2 a +20) |
| Comparacion de 40.000 tareas (pilotos, aciertos globales) | 13.812 | 13.771 | +41 aciertos (IC 95 %: -0,030 a +0,235 puntos) |
| Perplejidad de texto generico (ruta detached) | 7,320608591174246 | no disponible | no disponible |
| Respuestas ordinarias archivadas reproducidas | 84/84 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: suficiente para cargar Qwen3.5-9B en BF16 (aproximadamente 18 GB de pesos mas overhead de activaciones y KV cache); el adaptador anade solo 2,1 M de parametros FP32 (unos 8 MB).
- GPU recomendadas: RTX 3090 (verificada por el autor), o cualquier GPU CUDA con memoria suficiente para BF16 9B; no se documentan A100, H100 ni RTX 4090 en la model card.
- Cabe en GPU de consumo: si, en RTX 3090; en GPUs con menos de 24 GB requeriria cuantizacion del base, no documentada para este adaptador.
- Opciones de despliegue: script Python incluido (run_adapter.py) con PyTorch CUDA; el autor uso torch 2.13.0+cu130 y Transformers 5.5.3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Answer-Only-Coding-Adapter | 2,1 M de adaptador sobre 9B | no disponible | 66/100 en 400 tareas (porcion de codigo) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 55/100 en la misma evaluacion | no disponible en la informacion | Hugging Face (referencia del autor) |
| Adaptadores LoRA genericos para codigo | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks estandar ni de comparaciones con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora de +11 puntos es una estimacion post-seleccion: el checkpoint se eligio despues del barrido de anchura, lo que puede inflar el resultado.
- Los canales seleccionados no superaron la puerta de confirmacion causal en el experimento de profesor.
- La evidencia de ganancias en matematicas o razonamiento es escasa; el alcance se limita a sintesis y reparacion de Python autocontenido.
- El adaptador solo soporta ingles segun la etiqueta de idioma; no se documenta comportamiento multilingue.
- No se especifican sesgos conocidos ni tasas de alucinacion; al ser un adaptador de investigacion sin despliegue, no hay evaluaciones de seguridad.
- La licencia Apache 2.0 cubre pesos y codigo, pero los datos de codigo derivan de OpenCodeInstruct bajo CC BY 4.0, lo que exige atribucion en usos derivados.
- Requiere hardware CUDA con memoria para BF16 9B; no hay soporte documentado para cuantizacion ni para motores de inferencia de alto rendimiento.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- No se documenta tool calling, agentes, vision ni audio; no debe asumirse ninguna de estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter
- Checkpoint seleccionado: https://huggingface.co/groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter/resolve/main/w64_answer_only.safetensors
- Manifiesto de release: https://huggingface.co/groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter/release_manifest.json
- Archivo de reproduccion: https://huggingface.co/groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter/resolve/main/reproduction/qwen35-9b-reproduction.tar.gz
- Modelo base Qwen3.5-9B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Estudio y codigo en GitHub: https://github.com/groxaxo/qwen35-weight-space-knowledge-transfer/tree/37cf357a7b3bdcccb95ea299cc1bc9dfea5f4a75/experiments/qwen35-9b-adapter-study
- Dataset nvidia/OpenCodeInstruct: no disponible como enlace directo en la informacion proporcionada

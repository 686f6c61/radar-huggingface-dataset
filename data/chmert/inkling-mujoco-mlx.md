# chmert/Inkling-MuJoCo-mlx

## Resumen
Inkling-MuJoCo-mlx es un adaptador LoRA en formato MLX que adapta el modelo base mlx-community/Inkling-2-Mini-4bit para controlar un brazo robotico simulado en el benchmark LIBERO (MuJoCo). El modelo recibe dos imagenes de camara (tercera persona y muñeca) junto con una instruccion en lenguaje natural y emite como salida los siguientes 8 movimientos del brazo en forma de numeros planos, que el simulador ejecuta parcialmente (los primeros 4) tras muestrear 16 respuestas y aplicar un decodificador de mediana. Lo publica el usuario chmert y la investigacion original (entrenamiento y metodo) corresponde a kratikl. El repositorio solo realiza la conversion del adaptador y su evaluacion en un Mac, y el codigo de conversion esta en GitHub.

La relevancia radica en que demuestra que es posible ejecutar adaptadores de robótica basados en un modelo de lenguaje multimodal de ~7B-14B (pesos de ~17.3 GB en 4 bits) directamente sobre Apple silicon con MLX, aunque con una latencia todavía muy alta (unas 28 s por llamada, ~21 min por episodio en un M4 Pro de 48 GB). La tasa de exito en simulacion es del 89.5% (188/210 episodios), ligeramente por debajo del 92.4% del original (194/210). No está destinado a robots fisicos, solo a simulacion, y requiere un `mlx-lm` sin fusionar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal + adaptador LoRA (entrenado sobre Inkling-2-Mini-4bit) |
| Parametros totales | No disponible en la documentacion; pesos base en 4 bits: 17.3 GB; adaptador: 3.3 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (Inkling-2-Mini-4bit); adaptador LoRA sin cuantizar adicional |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (pesos y adaptador en formato nativo de MLX) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA aplicado sobre `mlx-community/Inkling-2-Mini-4bit`, un modelo de lenguaje multimodal cuantizado a 4 bits. El adaptador ha sido entrenado por kratikl (repositorio `kratikl/Inkling-MuJoCo`) usando el dataset `physical-intelligence/libero` y la tarea de control de manipulacion robotica sobre LIBERO (entorno MuJoCo). Las capturas de entrada son dos imagenes RGB de 256x256 (previamente rotadas 180 grados) mas una instruccion textual; la salida es una secuencia de 8 acciones de 7 grados de libertad cada una (`dx, dy, dz, droll, dpitch, dyaw, gripper`).

El repositorio de chmert solo convierte el adaptador al formato MLX y lo evalua. No hay informacion detallada sobre hiperparametros de entrenamiento (learning rate, epochs, rango LoRA, fusion de datos) ni sobre tecnicas de RLHF/DPO; no se indica el numero de tokens de entrenamiento ni composicion exacta del dataset. La evaluacion usa decodificacion por muestreo (16 respuestas por llamada, se ejecutan las 4 primeras con mediana), y el servidor expone una API compatible con chat completions.

## Capacidades
- Control de manipulacion robótica simulada: genera acciones continuas de 7 DoF a partir de dos imagenes e instruccion.
- Interpretacion multimodal: procesa dos camaras RGB (tercera persona y muñeca).
- Generacion secuencial de trayectorias: emite 8 acciones por llamada; el ejecutor usa las primeras 4 con mediana.
- Salida numerica estructurada con delimitadores `<|message_model|><|content_text|>` y `<|end_message|>`.
- Ejecucion local sobre Apple silicon mediante MLX.
- No destacan capacidades de tool calling, agentes multi-paso, razonamiento complejo ni multilingüismo fuera del ingles en la documentacion.

## Casos de uso
- Investigacion en manipulacion robotica simulada: ejecutar experimentos en LIBERO sin GPU NVIDIA, usando un Mac como entorno de control para validar politicas antes de llevarlas a hardware mayor.
- Prototipado de agentes de lenguaje a robot: integrar un LLM multimodal como politica de acciones con un bucle de simulacion que consuma acciones por API compatible con chat completions.
- Evaluacion comparativa de formatos y cuantizaciones: analizar la fidelidad de un adaptador LoRA convertido a MLX frente al original (diff de acciones, acuerdos de gripper).
- Reproducibilidad academica: replicar resultados publicados de LIBERO en un portatil Apple para docencia o revision de articulos.
- Pruebas de infraestructura: validar servidores locales MLX compatibles con la API de chat completions y su rendimiento en hardware de 48 GB.
- Investigacion en decodificacion y muestreo: estudiar el efecto de decodificar 16 respuestas y usar la mediana como robustez ante la varianza generativa.

## Benchmarks y rendimiento
SI hay datos de evaluacion en simulacion LIBERO (210 episodios, 36 tareas, M4 Pro 48 GB):

| Suite LIBERO | Episodios | Inkling-MuJoCo-mlx | Original, mismos inicios |
|---|---|---|---|
| Spatial | 54 | 53 (98.1%) | 53 (98.1%) |
| Object | 50 | 47 (94.0%) | 48 (96.0%) |
| Goal | 50 | 45 (90.0%) | 48 (96.0%) |
| Long (`libero_10`) | 56 | 43 (76.8%) | 45 (80.4%) |
| **Total** | **210** | **188 (89.5%)** | **194 (92.4%)** |

- Diferencia total: -2.9 puntos (IC95% -7.6 a +1.4; McNemar exacto p=0.31).
- Todas las 9,305 llamadas al modelo produjeron al menos una respuesta utilizable; los 22 fallos fueron por agotar pasos.
- Acuerdo con el original: 99.88% de respuestas con las 8 acciones (limite ≥99%), gripper coincide 98.5% (limite ≥96.4%), ratio de diferencia 1.36 (IC95% 1.21-1.54; limite ≤1.25, no cumplido).
- Diferencia absoluta media en movimientos del brazo: 1.67% del rango; varianza interna: 1.37%.

## Requisitos de hardware
- Memoria: los pesos base en 4 bits ocupan ~17.3 GB; el adaptador 3.3 GB; el servidor consumio 36 GB tras tres llamadas. Macs con menos de 48 GB no han sido probados.
- GPU recomendadas: Apple silicon M4 Pro con 48 GB es el entorno validado; no se han publicado pruebas con NVIDIA (A100, H100, RTX 4090).
- Compatibilidad consumer GPU: no verificada en GPUs NVIDIA; en Apple silicon requiere 48 GB.
- Despliegue: MLX con un `mlx-lm` sin fusionar (commit exacto `de9a97b3080b56a8f8de5846c0562c7a84ffba85`, PR #2086), servidor local `inkling_batch.py serve` expuesto en puerto 8080.
- Latencia y throughput: ~28 s por llamada (16 respuestas); ~21 min por episodio (12 min en Spatial, 38 min en Long). Demasiado lento para control en tiempo real; el simulador espera cada respuesta.

## Comparativa con modelos similares
No hay modelos equivalentes documentados en la informacion disponible. La comparacion natural es con el adaptador original `kratikl/Inkling-MuJoCo`, del que no se dispone de ficha con parametros y contexto: se apenas conocen sus resultados de LIBERO (92.4% y dos oficiales adicionales de 196 y 199 sobre estos inicios). Los modelos base de manipulacion tipicos (p. ej. politicas difusion) no se proporcionan en esta informacion, por lo que no se puede hacer comparativa detallada.

## Limitaciones y advertencias
- Solo simulacion: no conectar a un robot fisico.
- Requiere un commit no fusionado de `mlx-lm` (PR #2086); commits posteriores no probados.
- Rendimiento inferior al original en el ratio de similitud de acciones (1.36 > 1.25 limite); la causa no se conoce (posible cuantizacion 4-bit, conversion o diferencias MLX-servicio).
- Latencia muy alta (~28 s/llamada) incompatible con control en tiempo real.
- Requiere memoria alta; no probado en Macs de menos de 48 GB.
- Idiomas: solo ingles.
- No se describen sesgos; no disponible.
- Riesgo de alucinacion/variacion: son respuestas muestreadas; el decodificador de mediana mitiga pero no elimina la varianza.
- Licencia Apache-2.0 permite uso comercial, pero el aviso de simulacion y la dependencia de commit concreto suponen riesgos en produccion.
- Exclusiones de evaluacion: Spatial tarea 4 y Long tareas 3, 8 y 9 omitidas por dependencia del reinicio del simulador.

## Enlaces
- Hugging Face: https://huggingface.co/chmert/Inkling-MuJoCo-mlx
- Modelo original (kratikl): https://huggingface.co/kratikl/Inkling-MuJoCo
- Modelo base (mlx-community): https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- LIBERO (GitHub): https://github.com/Lifelong-Robot-Learning/LIBERO
- Codigo de conversion y evaluacion (GitHub): https://github.com/cagdasmert/robouse
- PR de mlx-lm requerido: https://github.com/ml-explore/mlx-lm/pull/2086
- Dataset: https://huggingface.co/datasets/physical-intelligence/libero

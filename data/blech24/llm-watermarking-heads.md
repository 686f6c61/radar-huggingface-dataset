# Blech24/llm-watermarking-heads

## Resumen

`Blech24/llm-watermarking-heads` es un conjunto de pesos entrenados para marcar y detectar codigo generado por modelos de lenguaje, desarrollado por el autor Blech24 como proyecto de curso ("Who Wrote This Code? Refactoring-Robust Code Watermarking Needs a Key"). No es un modelo generador: son cabezas de watermarking (redes de ~118M parametros) que se acoplan sobre modelos de codigo congelados (`infly/OpenCoder-1.5B-Instruct` y `Qwen/Qwen2.5-Coder-1.5B-Instruct`) para sesgar la generacion hacia una "lista verde" de tokens y permitir su deteccion posterior mediante un z-score estadistico.

El repositorio incluye tambien particiones de vocabulario con clave (keyed partitions) para un esquema de watermark agrupado, con cuatro variantes por modelo (`random_K64`, `token`, `learned_K64`, `learned_K64_split`). La relevancia practica reside en que las cabezas mantienen capacidad de deteccion tras refactorizar el codigo (renombrado de variables, eliminacion de comentarios, reformateo), un escenario donde los esquemas clasicos como WLLM y SWEET caen a AUROC de 53-57.

El repo ocupa 3,5 GB y se distribuye bajo licencia MIT, con pesos en formato PyTorch (`torch.save`, fp16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red tipo transformer de 6 capas, d=512, 8 cabezas de atencion (~118M parametros) sobre modelo base congelado; procesa los dos tokens previos y emite puntuacion por token mas una puntuacion de "switch" |
| Parametros totales | ~118M (cabeza de watermarking); modelo base 1.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la cabeza usa `context_width` de 2 tokens; el contexto del modelo base no se especifica en la informacion disponible) |
| Tipos de cuantizacion | No disponible (pesos en fp16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.save`, diccionario con `state_dict` en fp16, `vocab`, `context_width`, `gamma`, `delta`, `model`, `variant`, `step`) |

## Arquitectura y entrenamiento

La cabeza de watermarking es una red de 6 capas transformer con dimension 512 y 8 cabezas de atencion (~118M parametros), la misma arquitectura que CodeTracer, aunque el autor aclara que estos no son los checkpoints de CodeTracer sino pesos propios entrenados con su propio entrenador. La red observa los dos tokens anteriores, puntua cada token del vocabulario y emite una puntuacion adicional para el "switch". La lista verde se define como la mitad del vocabulario con mayor puntuacion (gamma = 0.5) y, cuando el switch esta activo, se suma un sesgo delta = 2.0 a los logits de los tokens verdes.

El entrenamiento combina una recompensa por calidad del codigo (tests unitarios o comprobaciones estaticas, segun la variante) con una recompensa por robustez frente a refactorizacion y una perdida de deteccion. Las variantes documentadas son `tests`, `static`, `-rob` (robustez), `-s1` (segunda semilla), `tests-nosur` (sin perdida de deteccion) y `tests-nonull` (sin negativos en la perdida de deteccion). Para OpenCoder se suben 8 cabezas; para Qwen, 4. Algunos pesos no se subieron por tamano (tercera semilla de las cabezas de tests unitarios de OpenCoder, segunda y tercera semilla de las de Qwen, y las dos redes CodeTracer).

Las particiones con clave asignan cada par (clase de contexto, token) a un grupo; una clave secreta elige los grupos verdes, de modo que el test binomial exacto es valido para codigo no marcado con esa clave. La particion `learned_K64` usa solo 53-55 de sus 64 grupos, lo que explica su bajo rendimiento en el paper.

## Capacidades

- Generacion de codigo marcada: actua como `logits_processor` en `model.generate` para sesgar la salida hacia tokens verdes (gamma = 0.5, delta = 2.0).
- Deteccion sin acceso al modelo ni al prompt: el detector solo necesita la cabeza y el tokenizador, cuenta tokens verdes con switch activo y calcula un z-score.
- Robustez a refactorizacion: mantiene AUROC de 64-74 tras eliminar comentarios, renombrar variables locales y reformatear el codigo.
- Soporte multilingue de codigo: evaluado en Python, JavaScript y Java (HumanEval, MBPP y HumanEvalPack).
- Watermark con clave mediante particiones de vocabulario (grupos aleatorios, por token, aprendidos y en modo split).
- Ablaciones controladas: variantes sin perdida de deteccion y sin negativos para analisis experimental.
- No ofrece generacion de texto general, vision, audio, tool calling ni modo de razonamiento: es un componente de watermarking, no un asistente.

## Casos de uso

- Deteccion de codigo generado por IA en repositorios: aplicar la cabeza y el detector sobre fragmentos de codigo para obtener un z-score que indique si el texto fue producido por un modelo marcado, sin necesitar el modelo generador ni el prompt original.
- Auditoria de procedencia en pipelines de CI/CD: integrar el detector como paso de analisis estatico que marque ficheros sospechosos de generacion automatica antes de fusionar un pull request.
- Trazabilidad en entornos academicos: marcar tareas de programacion generadas con OpenCoder o Qwen2.5-Coder y verificar posteriormente si el alumno entrego codigo marcado, incluso tras refactorizarlo.
- Investigacion en watermarking robusto: usar las variantes `-rob`, `tests-nosur` y `tests-nonull` para comparar el efecto de la recompensa de robustez y de la perdida de deteccion sobre AUROC y tasa de falsos positivos.
- Evaluacion de esquemas con clave: emplear `random_K64.pt` o `token.pt` como linea base de deteccion con clave secreta y comparar contra particiones aprendidas (`learned_K64`), que fallan por usar solo 53-55 grupos.
- Control de contaminacion de datasets: detectar si un corpus de codigo contiene salidas de modelos marcados antes de usarlo para entrenar o evaluar otros modelos.
- Analisis forense de codigo en produccion: comprobar si un modulo sospechoso conserva la marca tras procesos de formateo automatico, aprovechando la robustez a refactorizacion de las cabezas.

## Benchmarks y rendimiento

Resultados publicados en la model card (media sobre HumanEval, MBPP y HumanEvalPack en Python, JavaScript y Java; temperatura 0.2, delta = 2, 5 muestras por problema; negativos: soluciones humanas y codigo del mismo modelo sin marca):

| Modelo | Metodo | Cambio pass@1 (puntos) | AUROC | TPR a 5% FPR | FPR con z > 4 | AUROC tras refactor |
|---|---|---|---|---|---|---|
| OpenCoder | SWEET | -0.8 | 84.2 | 34.9 | 0.0 | 52.9 |
| OpenCoder | WLLM | -4.5 | 68.8 | 16.2 | 1.8 | 56.5 |
| OpenCoder | heads (6, sin ablaciones) | -1.2 a -5.4 | 72.6 a 79.4 | 14.8 a 26.4 | 5.9 a 20.3 | 63.8 a 72.1 |
| OpenCoder | `tests-nosur` | -2.8 | 80.8 | 37.3 | 0.8 | 65.7 |
| Qwen | SWEET | -3.6 | 87.7 | 49.6 | 0.0 | 54.8 |
| Qwen | WLLM | -6.5 | 73.7 | 25.8 | 0.1 | 57.4 |
| Qwen | heads (4) | -3.3 a -6.3 | 71.9 a 75.4 | 20.2 a 23.3 | 23.2 a 33.0 | 69.7 a 74.1 |

Conclusiones del autor: SWEET es mejor en codigo sin modificar; tras refactorizar, las cabezas conservan AUROC de 64-74 frente a 53-57 de WLLM y SWEET. El autor advierte de no usar z > 4 como umbral para las cabezas (la model card se corta en ese punto).

## Requisitos de hardware

- La cabeza de watermarking (~118M parametros en fp16) ocupa aproximadamente 0,24 GB de VRAM, por lo que cabe en cualquier GPU consumer.
- Para generar codigo marcado se necesita ademas el modelo base de 1.5B: en fp16 unos 3 GB de VRAM; en cuantizacion de 8 bits ~1,6 GB y en 4 bits ~0,9 GB (estimaciones a partir del tamano del modelo, no publicadas en la informacion disponible).
- GPU recomendadas: cualquier RTX con 8 GB o mas para el modelo base en fp16; A100 o H100 solo si se despliega en lote a gran escala.
- Opciones de despliegue: inferencia con PyTorch y `model.generate` pasando el `PolicyProcessor` a `logits_processor`; el paquete `codewm` se instala con `pip install -e .` desde el repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | Heads (este repo) | SWEET | WLLM |
|---|---|---|---|
| Tipo | Cabezas aprendidas sobre modelo congelado | Esquema de watermarking para codigo | Esquema de watermarking para codigo |
| Parametros de la cabeza | ~118M (6 capas, d=512) | No disponible | No disponible |
| Modelos base evaluados | OpenCoder-1.5B, Qwen2.5-Coder-1.5B | Mismos | Mismos |
| AUROC sin refactor (OpenCoder) | 72.6-79.4 | 84.2 | 68.8 |
| AUROC tras refactor (OpenCoder) | 63.8-72.1 | 52.9 | 56.5 |
| AUROC tras refactor (Qwen) | 69.7-74.1 | 54.8 | 57.4 |
| Perdida de pass@1 (OpenCoder) | -1.2 a -5.4 | -0.8 | -4.5 |
| Licencia | MIT | No disponible | No disponible |

## Limitaciones y advertencias

- SWEET supera a las cabezas en codigo sin modificar para ambos modelos base; las cabezas solo ganan tras refactorizacion.
- El autor advierte explicitamente de no usar z > 4 como umbral de deteccion para las cabezas; los FPR con ese umbral llegan al 20,3% en OpenCoder y al 33,0% en Qwen.
- La particion `learned_K64` usa solo 53-55 de sus 64 grupos, lo que provoca su fallo en los experimentos del paper.
- Los ficheros son pickles: solo deben cargarse con `torch.load` si se confia en la fuente.
- Faltan pesos por tamano (tercera semilla de las cabezas de tests unitarios de OpenCoder, segunda y tercera semilla de las de Qwen, y las dos redes CodeTracer), por lo que no se pueden reproducir todos los resultados.
- La evaluacion se limita a tres lenguajes (Python, JavaScript, Java) y a tres benchmarks de codigo; no hay datos de otros dominios ni idiomas naturales.
- El modelo base debe ser exactamente el mismo que el usado en el entrenamiento de la cabeza (tokenizador y vocabulario: 96.640 tokens para OpenCoder, 151.936 para Qwen).
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un proyecto de curso, no un componente con validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Blech24/llm-watermarking-heads
- Codigo en GitHub: https://github.com/sushant-k-ray/LLM-watermarking-test
- Modelo base OpenCoder: https://huggingface.co/infly/OpenCoder-1.5B-Instruct
- Modelo base Qwen2.5-Coder: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct

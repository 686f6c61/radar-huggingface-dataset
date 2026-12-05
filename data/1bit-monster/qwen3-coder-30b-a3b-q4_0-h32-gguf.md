# 1bit-MONSTER/Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF

## Resumen

Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF es una cuantización experimental del modelo Qwen3-Coder-30B-A3B-Instruct desarrollada por el usuario independiente 1bit-MONSTER. No se trata de un modelo nuevo, sino de una conversión a GGUF Q4_0 en la que las matrices de atención y los expertos enrutados del MoE han sido rotadas mediante una transformada de Walsh-Hadamard de 32 puntos. El objetivo es habilitar el cálculo W4A4 (pesos de 4 bits por activaciones de 4 bits) en las unidades matriciales de las GPU AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) a través del motor propio del autor, denominado 1bit engine.

El modelo hereda del original una arquitectura Mixture-of-Experts con 30.532.122.624 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, orientada a generación de código, razonamiento agéntico y uso de herramientas. La rotación Hadamard reduce la magnitud de los valores atípicos en las activaciones, lo que permite cuantizar estas a 4 bits con una degradación menor que la de un Q4_0 sin rotar, aunque el propio autor advierte que el resultado queda por debajo de su umbral de calidad (91,5 % de coincidencia en el token top-1 frente a Q8_0, frente al 95 % exigido).

La relevancia del artefacto es acotada y muy específica: es un experimento de velocidad para procesamiento de prompts largos en hardware Strix Halo, no una opción de calidad. Solo funciona correctamente con la compilación ROCm reducida del 1bit engine; llama.cpp estándar carga el archivo pero produce cálculos incorrectos. Para uso general se recomienda un GGUF de 5 bits o superior del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen3-Coder; pesos rotados con Walsh-Hadamard de 32 puntos |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3.000 millones (variante A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Q4_0 rotado en proyecciones de atencion y expertos enrutados (336 tensores); embedding Q4_0 sin rotar; cabeza de salida Q6_K; normas y router en F32. Media de 4,53 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (16.503 MiB, sha256 8aa9bf38cc9fd47cfd0b6e68ef40b79d69fde45ff3c1c903ffeec71de16b6b5f) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Coder-30B-A3B-Instruct, un transformer con mezcla de expertos enrutados. Esta ficha no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO), dato que no se incluye en la información disponible. Lo que sí se detalla es el proceso de cuantización: se parte del Q8_0 de Unsloth (revisión b17cb02d) y se aplica la herramienta `tools/hadamard_q4_0.py`, que rota las proyecciones de atención y los expertos enrutados con una transformada de Walsh-Hadamard de 32 puntos y los convierte a Q4_0.

La innovación técnica es la rotación Hadamard aplicada a las matrices que se multiplican, incluidos los expertos del MoE. Al rotar pesos y activaciones de la misma forma, los valores atípicos se distribuyen y la cuantización W4A4 resulta viable en las unidades matriciales de la GPU. El archivo lleva la marca `onebit.hadamard_q4_0 = 32`, que el motor 1bit detecta para seleccionar la ruta de ejecución adecuada. El embedding de tokens queda sin rotar por ser una búsqueda por fila y no una multiplicación matricial. No se aplicó imatrix a este archivo; las claves `quantize.imatrix.*` que contiene son heredadas del Q8_0 de Unsloth y no tienen efecto sobre un Q4_0 rotado.

## Capacidades

- Generación de texto y código, heredadas de Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento agéntico y multi-step, orientado a herramientas de programación.
- Soporte de tool calling y function calling, propio del modelo base.
- Procesamiento de prompts largos: el artefacto está optimizado para la ruta de prompt-processing del motor 1bit, con ventajas a partir de 2.048 tokens de prompt.
- Ejecución W4A4 en GPU AMD Strix Halo mediante el 1bit engine en su compilación ROCm reducida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Procesamiento de prompts largos en agentes de código: el artefacto está pensado para conversaciones con 2.048 tokens de prompt o más, que se enrutan a este archivo mientras las peticiones cortas van a un GGUF ordinario en Vulkan mediante `1bit serve --long-model`. Es adecuado porque a 16K tokens de prompt reduce el tiempo hasta el primer token de 24,9 s a 13,8 s.
- Evaluación de cuantización W4A4 en hardware Strix Halo: sirve para medir el impacto de la rotación Hadamard frente a un Q4_0 sin rotar, con KLD de 0,081 frente a 0,137 en el conjunto de comparación.
- Desarrollo y pruebas del 1bit engine: el archivo es un caso de prueba real para la ruta lean ROCm y para la detección automática de pesos rotados.
- Investigación sobre cuantización extrema de MoE: permite estudiar cómo se comportan los expertos enrutados a 4 bits con rotación, dado que los 336 tensores rotados incluyen los expertos.
- Prototipado local de asistentes de programación en equipos con APU Strix Halo: el consumo de 16.503 MiB permite mantener el modelo en memoria unificada de la APU sin GPU discreta.
- Benchmarking de latencia en flujos conversacionales largos: los datos de `e2e_bench.py` con 256 tokens de salida permiten comparar rutas Vulkan y ROCm en el mismo equipo.

## Benchmarks y rendimiento

Datos medidos en Strix Halo el 2026-09-28. La velocidad efectiva se define como tokens de salida divididos por el tiempo total hasta el primer token más la respuesta (256 tokens de salida, mediana de 3 ejecuciones), en tok/s:

| Tokens de prompt | 512 | 2.048 | 8.192 | 16.384 |
|---|---|---|---|---|
| Vulkan, Q4_K_M | 70,7 | 52,1 | 20,3 | 8,6 |
| ROCm W4A4, este archivo | 66,6 | 55,0 | 27,0 | 13,4 |
| `1bit serve --long-model` (ambos) | 71,3 | 53,1 | 25,5 | 13,1 |

Precisión (KLD frente al Q8_0 de Unsloth sobre wikitext-2, 40 x 512; PPL del Q8_0 8,489) y velocidad con llama-bench (3 ejecuciones):

| Configuracion | pp512 | pp2048 | tg128 | KLD medio | Mismo token top-1 |
|---|---|---|---|---|---|
| Ruta int8 exacta (`GGML_W4A4_TENSORS=`) | 1.218 | 1.186 | 79,0 | 0,048 | 91,5 % |
| W4A4 en atencion y expertos (por defecto) | 2.156 | 2.048 | 79,2 | 0,081 | 88,7 % |
| W4A4 sobre Q4_0 sin rotar (comparacion) | 2.155 | 2.058 | 79,0 | 0,137 | 85,3 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 16.503 MiB para el archivo completo (4,53 bits por peso).
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S). No se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no hay datos para GPU discretas de consumo; el diseño apunta a APU con memoria unificada.
- Despliegue: exclusivamente el 1bit engine compilado con `-DONEBIT_LEAN=ON -DONEBIT_LEAN_ROCM=ON`, mediante `1bit serve`. llama.cpp estándar carga el archivo pero calcula incorrectamente.
- Latencia: a 16K tokens de prompt el primer token llega a los 13,8 s frente a 24,9 s en la ruta Vulkan.
- Throughput: 79,0-79,2 tok/s en tg128; 2.048-2.156 tok/s en pp512 según la ruta W4A4 o int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Q4_0-H32) | 30,5B totales, ~3B activos | No disponible | Q4_0 rotado, W4A4 | Apache-2.0 | Hugging Face, requiere 1bit engine |
| Qwen3-Coder-30B-A3B-Instruct (original) | 30,5B totales, ~3B activos | No disponible | BF16 | Apache-2.0 | Hugging Face |
| unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF (Q8_0) | 30,5B totales, ~3B activos | No disponible | Q8_0 | Apache-2.0 | Hugging Face, llama.cpp estándar |
| Q4_K_M estándar del mismo modelo | 30,5B totales, ~3B activos | No disponible | Q4_K_M | Apache-2.0 | Hugging Face, llama.cpp estándar |

La comparación de rendimiento entre estas variantes solo está disponible en los datos del propio autor: el Q4_K_M en Vulkan alcanza 70,7 tok/s a 512 tokens de prompt y 8,6 tok/s a 16.384, mientras que este archivo en ROCm W4A4 logra 66,6 y 13,4 respectivamente.

## Limitaciones y advertencias

- El propio autor declara que el archivo está por debajo de su umbral de calidad: 91,5 % de coincidencia en el token top-1 y KLD medio de 0,048 en la ruta int8, con 88,7 % y 0,081 en W4A4, frente al objetivo del 95 % respecto a BF16.
- Solo funciona correctamente con la compilación ROCm reducida del 1bit engine. llama.cpp estándar lo carga pero produce resultados incorrectos, lo que supone un riesgo alto de despliegue erróneo.
- No es una opción de calidad: para producción se recomienda un GGUF de 5 bits o superior del modelo base.
- El rendimiento medido corresponde a un único equipo (Strix Halo) y a una fecha concreta; no hay datos para otras GPU.
- Se desconocen los idiomas soportados y la longitud de contexto efectiva en esta cuantización.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se heredan los del modelo base, no evaluados aquí.
- Licencia Apache-2.0, que permite uso comercial, pero la viabilidad práctica queda condicionada por la dependencia del motor propietario del autor.
- Las claves de imatrix incluidas son heredadas y no tienen efecto sobre el Q4_0 rotado, lo que puede inducir a error si se inspecciona el archivo.
- El repositorio tiene 161 descargas y 1 like, con validación externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Fuente de cuantización (Unsloth, Q8_0): https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Licencia del archivo: https://huggingface.co/1bit-MONSTER/Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF/blob/main/LICENSE

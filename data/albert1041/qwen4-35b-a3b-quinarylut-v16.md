# albert1041/Qwen4-35B-A3B-QuinaryLUT-v16

## Resumen

Qwen4-35B-A3B-QuinaryLUT-v16 es una cuantización extrema del modelo MoE Qwen/Qwen4-35B-A3B publicada por el usuario albert1041 bajo el identificador albert1041/Qwen4-35B-A3B-QuinaryLUT-v16. Se trata de una compresión sin entrenamiento (el autor la denomina 0-TRAIN) que reduce los pesos en BF16 del modelo base (que el autor cifra en 105,8 GiB, equivalentes a unos 57B parámetros) hasta 10,54 GiB mediante una técnica propietaria de cuantización de cinco niveles (quinary) con tablas de consulta (LUT) y un esquema que el autor llama V4-Trellis, con un promedio declarado de 2,27 bits por peso en las capas MoE enrutadas.

El objetivo declarado es ejecutar el modelo completo, con los 256 expertos residentes en GPU y sin offload a CPU, en tarjetas gráficas de 12 GB de VRAM, incluyendo RTX 3060, RTX 4070, RTX 4090, L4 y L40S. Para ello el autor distribuye kernels CUDA propios (Split-K Zero-Dep), decodificación especulativa EAGLE-3 y una atención denominada XNOR-ASDC, además de una librería de inferencia específica llamada quinarylut, disponible en un repositorio de GitHub.

La relevancia de esta ficha es doble: por un lado, ilustra hasta dónde llegan las técnicas de cuantización agresiva sobre arquitecturas MoE; por otro, conviene tomar con cautela los datos de la model card, ya que el modelo base Qwen4-35B-A3B no es verificable de forma independiente en el momento de redactar esta ficha y las cifras de rendimiento proceden exclusivamente del autor. No hay descargas ni likes registrados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (hereda la del modelo base Qwen/Qwen4-35B-A3B); cuantizacion QuinaryLUT V4-Trellis con LUT de 5 niveles |
| Parametros totales | 57B segun el autor (modelo base); el nombre del repo indica 35B-A3B |
| Parametros activos | 3B segun el nombre del modelo base (Qwen4-35B-A3B, no confirmado de forma independiente) |
| Longitud de contexto | Hasta 128K verificado por el autor en pruebas de recuperacion multi-archivo; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | QuinaryLUT v16 Stable: 2,27 BPW en capas MoE enrutadas, 10,54 GiB totales; variante hermana v15.1-HYPER de 1,39 BPW y 7,38 GiB para GPUs de 8 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria quinarylut, extension .qlut15) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del MoE Qwen/Qwen4-35B-A3B. La arquitectura subyacente es la del modelo base (transformer con mezcla de expertos, 256 expertos segun la model card), sobre la que el autor aplica su esquema QuinaryLUT: pesos representados en cinco niveles con tablas de consulta y un formato V4-Trellis que el autor describe como compatible entre las versiones v15 y v16. No se realizan pasos de entrenamiento ni ajuste fino (0-TRAIN); la conversión es puramente algorítmica.

Las innovaciones técnicas declaradas incluyen kernels CUDA Split-K Zero-Dep para el gate_up de los expertos MoE (el autor afirma una mejora de 3,60 veces), decodificación especulativa EAGLE-3 con un adaptador de 5,43 MiB específico para v16, atención XNOR-ASDC para contextos largos y decodificación PLD (prompt lookup decoding). El autor afirma que la salida es bit-exacta (0-ULP) respecto a la referencia B=1 CUDA-Graph en modo greedy. No se detalla la composición del dataset de entrenamiento del modelo base ni si este recibió RLHF o DPO; esa información correspondería a la model card de Qwen/Qwen4-35B-A3B, que no se ha podido verificar.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base.
- Razonamiento matemático: el autor reporta 10/10 en problemas de AIME y Olimpiada en modo greedy.
- Generación de código: 15/15 en HumanEval-15 con ejecución real en sandbox Python.
- Razonamiento STEM de nivel graduado: 12/12 en GPQA-Diamond y MMLU-Pro según el autor.
- Recuperación de contexto largo: 8/8 en recuperación multi-archivo a 32K, 60K y 128K tokens.
- Modo thinking del protocolo de chat Qwen4, aunque las pruebas se ejecutan con enable_thinking=False.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Despliegue de un MoE de gran tamaño en GPUs de consumo: con 10,54 GiB de pesos, el modelo cabe en una RTX 3060 de 12 GB o una RTX 4070, permitiendo servir un modelo de escala 35B-57B en hardware de gama media sin offload a CPU.
- Asistencia de código en estación de trabajo local: el modelo resuelve tareas de HumanEval con ejecución real y puede integrarse en un flujo de autocompletado o revisión de código en una GPU de 12 GB, con latencias estimadas de 175 a 228 tok/s en RTX 3060 y RTX 4070 según la roofline del autor.
- Análisis de repositorios y documentación extensa: la recuperación verificada a 128K tokens permite cargar varios archivos o un repositorio completo y hacer preguntas sobre ellos, útil para asistentes de documentación técnica.
- Razonamiento matemático y STEM en local: para investigadores que necesitan resolver problemas de olimpiada o de nivel graduado sin enviar datos a la nube, el modelo reporta resultados altos en AIME y GPQA en modo greedy.
- Servicio de inferencia en el borde con GPU L4: el autor mide 150,3 tok/s en L4 con 11,17 GiB de VRAM a 64K de contexto, lo que permite desplegar el modelo en instancias cloud de bajo coste con un solo acelerador.
- Prototipado de agentes con contexto largo: la ventana de 128K y la decodificación especulativa bit-exacta facilitan iterar sobre pipelines de razonamiento multi-paso sin degradar la fidelidad de la salida.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia práctica para estudiar el impacto de la cuantización a 2,27 BPW sobre un MoE, comparando con la variante v15 de 1,39 BPW.

## Benchmarks y rendimiento

Los siguientes datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado | Tasa de acierto |
|---|---|---|
| AIME / Olympiad-10 (matemáticas) | 10/10 | 100,0% |
| HumanEval-15 (ejecución Python) | 15/15 | 100,0% |
| MVCC-10 (base de datos de sistemas) | 10/10 | 100,0% |
| GPQA-Diamond / MMLU-Pro STEM-12 | 12/12 | 100,0% |
| LiveCodeBench-Hard-4 | 2/4 | 50,0% |
| Recuperación multi-archivo 32K | 8/8 | 100,0% |
| Recuperación multi-archivo 60K (L4) | 8/8 | 100,0% |
| Recuperación multi-archivo 128K (L40S) | 8/8 | 100,0% |
| Total (58 comprobaciones) | 56/58 | 96,6% |

Rendimiento medido por el autor:

| Modo de decodificación | NVIDIA L4 (300 GB/s) | NVIDIA L40S (864 GB/s) |
|---|---|---|
| B=1 CUDA-Graph sin especulación | 77,7 tok/s | no disponible |
| EAGLE-3 dk=3 | 147,5 tok/s | no disponible |
| EAGLE-3 dk=3 + PLD (recomendado) | 150,3 tok/s | 330,2 tok/s (pico 341,4) |
| Top-6 Turbo + EAGLE-3 dk=3 + PLD | 155,8 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada: 10,54 GiB de pesos; el autor mide 11,17 GiB en L4 a 64K de contexto y 11,53 GiB en L40S a 128K.
- GPUs objetivo de 12 GB o más: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090, NVIDIA L4 y L40S, con los 256 expertos en GPU y sin offload a CPU.
- GPUs de 8 GB: requieren la variante hermana v15.1-HYPER de 7,38 GiB (1,39 BPW), no este repositorio.
- Throughput estimado por roofline del autor con EAGLE-3 dk=3 + PLD: 139,6 tok/s en RTX 4060 8 GB, 175,8 tok/s en RTX 3060, 228,0 tok/s en RTX 4070, 279,9 tok/s en RTX 4070 Ti Super y 362 tok/s en RTX 4090 (cifra truncada en la información disponible).
- Opciones de despliegue: la librería quinarylut con kernels CUDA Split-K Zero-Dep y servidor compatible con la API de OpenAI, disponibles en el repositorio de GitHub del autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisito de plataforma: CUDA; no se indica soporte para ROCm, Metal ni CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QuinaryLUT-v16 | 35B-57B (MoE, 3B activos) | hasta 128K verificado | QuinaryLUT 2,27 BPW, 10,54 GiB | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-QuinaryLUT-v15 | 35B-57B (MoE, 3B activos) | no disponible | QuinaryLUT 1,39 BPW, 7,38 GiB | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-57B (MoE, 3B activos) | no disponible | BF16, 105,8 GiB | Apache-2.0 | Hugging Face |

No se dispone de datos verificables de benchmarks del modelo base ni de la variante v15 para establecer una comparación cuantitativa de precisión. La única comparación posible es de tamaño y requisitos de hardware: la v16 ocupa 10,54 GiB y la v15 7,38 GiB, con la v16 declarada como más precisa por el autor.

## Limitaciones y advertencias

- Todas las cifras de rendimiento y precisión proceden del autor y no han sido replicadas de forma independiente; deben tratarse como no verificadas.
- El modelo base Qwen/Qwen4-35B-A3B no es verificable de forma independiente en el momento de redactar esta ficha; el nombre del repo indica 35B-A3B mientras la model card habla de 57B, lo que genera ambigüedad sobre el tamaño real.
- La cuantización a 2,27 BPW puede degradar capacidades no cubiertas por los benchmarks del autor, especialmente en tareas de razonamiento abierto, generación creativa o idiomas distintos del inglés.
- Los benchmarks reportados son conjuntos muy pequeños (10, 12, 15 o 4 elementos), lo que reduce la significación estadística de los porcentajes.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni de validación por terceros.
- Requiere la librería quinarylut y kernels CUDA propios; no hay soporte declarado para vLLM, llama.cpp, Ollama, TGI ni hardware no NVIDIA.
- Riesgo de alucinación inherente al modelo base, agravado potencialmente por la cuantización agresiva; no se han publicado evaluaciones de sesgo ni de toxicidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar que la licencia del modelo base se mantiene y que los kernels CUDA del autor tienen términos compatibles.
- El contexto de 128K está verificado solo en tareas de recuperación; el comportamiento en generación long-form a esa longitud no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v16
- Variante para 8 GB: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v15
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de código, kernels CUDA y servidor OpenAI: https://github.com/AlbertCodex/quinarylut

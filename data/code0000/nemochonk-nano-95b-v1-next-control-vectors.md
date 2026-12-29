# Code0000/nemochonk-nano-95b-v1-next-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un paquete de vectores de control (control vectors) denominado OpenCAST v4, desarrollado por el usuario Code0000, que actúa como una capa de ajuste en tiempo de ejecución sobre el modelo base `nemochonk-nano-95b-v1-next`. El objetivo principal es mitigar el problema de sobre-razonamiento (overthinking) en modelos MoE de razonamiento: consecutivamente, los vectores guían los estados ocultos del modelo durante la decodificación para evitar bucles improductivos, reducir el consumo de tokens y mejorar la eficiencia en tareas de programación y razonamiento, sin modificar los pesos del modelo base.

El paquete se distribuye como un archivo `.ocrv` de 49 MB que contiene 18 bancos de vectores, junto con un controlador binario (`live_ctrl_03da00.bin`, 32 KB) y una representación JSON del mismo. La efectividad se mide en benchmarks propios (microBenchmark v4.0) y en un subconjunto de LiveCodeBench-Hard, donde el autor reporta reducciones de tokens del 45,8% y mejoras de precisión en tareas de programación de hasta 10 puntos porcentuales. Es un proyecto experimental, con 0 descargas y 0 likes en el momento de la consulta, y se considera relevante por su enfoque de «mejora de comportamiento» sin reentrenamiento, algo poco común en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control sobre un modelo base MoE (no se describe la arquitectura interna del modelo base) |
| Parametros totales | No disponible (especificacion del modelo base no incluida) |
| Parametros activos | No disponible (modelo base MoE, datos no proporcionados) |
| Longitud de contexto | No disponible (el benchmark menciona configuraciones de 16k) |
| Tipos de cuantizacion | Portable entre KTQ, IQ4R, FP8 y BF16 (segun model card) |
| Idiomas soportados | Ingles, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ocrv` (vector pack), `.bin` (controlador binario), `.json` (configuracion) |

## Arquitectura y entrenamiento

El paquete implementa una técnica de ingeniería de representaciones denominada OpenCAST v4 que actúa sobre la corriente residual del modelo base. Está compuesto por 18 bancos de vectores conformados por 72 capas y una dimensión de 9216, con un enrutador en la capa 22. Un controlador dinámico de 40 salidas actualiza la fuerza y las compuertas de seguridad cada 16 tokens de decodificación. Se incluyen mecanismos específicos: una compuerta `H1 MuDec-OOD` que mide la distancia de los prompts al dominio en un subespacio de 64 dimensiones de la capa 22 y redirige los fuera de distribución hacia el comportamiento original; un freno de razonamiento (Thinking Brake) y un detector de escape de bucles que monitorizan secuencias de repetición por similitud coseno; y bancos de tarea y formato para prosa concisa, JSON estricto y anclaje entre documentos.

No se proporcionan datos sobre el entrenamiento del modelo base ni del método de obtención de los vectores (dataset, número de tokens, uso de RLHF/DPO). La documentación menciona un cálculo de control de coste (DEER+EAT) y un sistema de salida anticipada. Todo el funcionamiento se ejecuta en el espacio de estados ocultos sin alterar los pesos, por lo que el paquete es independiente de la cuantización.

## Capacidades

- Generación de texto en inglés y alemán sobre el modelo base.
- Razonamiento y resolución de tareas de programación competitiva y matemáticas.
- Modo de «pensamiento frenado»: detecta y corrige bucles de razonamiento circulares.
- Cumplimiento de formatos: JSON estricto y anclaje entre documentos.
- Soporte de tool calling y agentes: no disponible explícitamente en la información.
- Capacidad multilingüe limitada a los dos idiomas declarados.
- Control adaptativo por prompt y durante la decodificación (cada 16 tokens).
- Interruptor de encendido/apagado por petición en el mismo servidor.
- Bypass creativo que desactiva la guía en prosa creativa o poesía.

## Casos de uso

- **Depuración de bucles de razonamiento en modelos de código**: el freno integrado detecta repeticiones y guía al modelo hacia una solución concreta, reduciendo cortes por límite de tokens en tareas de programación de dificultad alta.
- **Reducción de costes de inferencia en producción**: al reducir la longitud media de generación en un 45,8% según el autor, permite servir más peticiones por GPU con el mismo modelo base.
- **Generación de JSON estricto en pipelines de extracción**: los bancos de formato mantienen las salidas estructuradas sin necesidad de fine-tuning (el autor reporta una mejora de precisión de formato del 51,6% al 73,4%).
- **Evaluación de modelos de razonamiento sin reentrenar**: el paquete se aplica en tiempo de ejecución con Radiance, por lo que es útil para experimentar con el comportamiento del modelo sin descargar checkpoints adicionales.
- **Atención al cliente o asistentes conversacionales**: la guía para prosa concisa evita respuestas excesivamente largas y mantiene el tono natural, aunque la documentación no cuantifica la calidad conversacional.
- **Anclaje documental (cross-doc grounding)**: el banco específico sirve para tareas de pregunta-respuesta sobre varios documentos, aunque no se detallan métricas de evaluación.
- **Servidores de inferencia multi-tenant**: el interruptor por petición permite activar o desactivar el control vectorial según el tipo de solicitud en el mismo servidor.

## Benchmarks y rendimiento

| Benchmark | Base | Con OpenCAST v4 | Diferencia |
|---|---|---|---|
| microBenchmark v4.0 (64 tareas Frontier, --no-cap) | 53,12% | 56,25% | +3,13 pp |
| microBenchmark v4.0 sin visión | No disponible | 64,81% | No disponible |
| LiveCodeBench-Hard (v5+v6, 20 tareas) | 65,0% | 75,0% | +10,0 pp |
| Tokens medios (tareas sin límite) | 62.507 | 33.889 | −45,8% |
| Eficiencia de tokens | 0,86 | 1,65 | ~1,92× |
| Precisión de formato | 51,6% | 73,4% | +21,8 pp |
| Cortes (cutoffs) | No disponible | Reducción del 83%–100% | No disponible |

Los datos proceden exclusivamente del autor. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- **VRAM para el paquete de vectores**: 49 MB de almacenamiento; el consumo adicional en VRAM del controlador no está cuantificado.
- **GPU**: depende del modelo base (no especificado). El autor indica que la guía se ejecuta «en vivo en la GPU» y requiere Radiance 2.13 o RadianceOpenCast v7.0.
- **Consumer GPU**: no disponible; no se especifica si el modelo base cabe en GPUs de consumo.
- **Opciones de despliegue**: Radiance / RadianceOpenCast (servidor HTTP con endpoints como `:8200/v1`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles, salvo la reducción de tokens del 45,8% en promedio.

## Comparativa con modelos similares

| Aspecto | OpenCAST v4 (este repo) | Fine-tuning LoRA o DPO | Modelo base original |
|---|---|---|---|
| Tipo | Vectores de control en tiempo de ejecución | Adaptación de pesos | Modelo completo MoE |
| Tamaño | 49 MB | Variable (cientos de MB a GB) | No disponible |
| Contexto | No disponible | Depende del base | No disponible |
| Licencia | Apache 2.0 | Variable | No disponible |
| Portabilidad entre cuantizaciones | Sí (KTQ, IQ4R, FP8, BF16) | No necesariamente | N/A |
| Sobrecoste de entrenamiento | No se documenta | Entrenamiento adicional | N/A |

No se conocen otros paquetes de vectores de control comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes: proyecto experimental sin validación comunitaria.
- Todos los benchmarks son del propio autor; no hay evaluación independiente.
- El modelo base `nemochonk-nano-95b-v1-next` no está descrito en esta ficha; su licencia y disponibilidad se desconocen.
- El repositorio ocupa 0,1 GB, ligeramente inferior a la suma de los archivos listados (49 MB + 32 KB + 70 KB + 1,1 KB); no se detalla si faltan archivos.
- La licencia Apache 2.0 cubre el paquete; su interacción con la licencia del modelo base no se especifica.
- El sobrecoste de latencia introducido por el controlador dinámico (actualización cada 16 tokens) no está cuantificado.
- Solo se declaran dos idiomas (inglés y alemán); el comportamiento en otros idiomas es desconocido.
- Riesgo de alucinación del modelo base no evaluado en esta documentación.
- El autor recomienda validar en los propios prompts y reportar regresiones, especialmente en casos fuera de distribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Code0000/nemochonk-nano-95b-v1-next-control-vectors
- Repositorio de herramientas: https://github.com/Code000-211/RadianceOpenCast
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

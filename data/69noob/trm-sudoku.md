# 69noob/trm-sudoku

## Resumen

`69noob/trm-sudoku` es un modelo Tiny Recursive Model (TRM) de 7 millones de parámetros especializado en resolver sudokus, publicado por el usuario 69noob bajo licencia MIT. Se trata de una reproducción independiente del diseño y del código de entrenamiento originales de Samsung SAIL Montreal (repositorio `TinyRecursiveModels`), en la que el autor entrenó su propia versión, la exportó a ONNX y construyó una demo web jugable en el navegador.

La relevancia de este modelo es doble: por un lado, demuestra que una red de tan solo 7M de parámetros puede alcanzar alrededor del 82% de acierto en un conjunto de 1.536 puzles de sudoku, lo que lo convierte en un caso de estudio de razonamiento iterativo con recursos mínimos; por otro, su entrenamiento completo costó aproximadamente 18 horas en una única GPU L40S en RunPod (unos 20 dólares), lo que ilustra el bajo coste de reproducir arquitecturas recursivas de investigación.

No se trata de un modelo de lenguaje general: no genera texto ni conversación, sino que produce la solución de una cuadrícula de sudoku. La información pública disponible es escasa (repositorio de 0,2 GB, sin pipeline declarado, sin idiomas declarados y sin datos de arquitectura detallados más allá de la variante MLP-T).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny Recursive Model (TRM), variante MLP-T; red recursiva de tipo MLP, no transformer |
| Parametros totales | 7 millones (7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada y salida son cuadrículas de sudoku) |
| Tipos de cuantizacion | no disponible; se distribuye una exportación ONNX |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportación realizada por el autor); formato del checkpoint PyTorch original no disponible |
| Tamano del repositorio | 0,2 GB |
| Checkpoint final | `step_65100` |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo sigue el diseño Tiny Recursive Model de Samsung SAIL Montreal, una arquitectura recursiva en la que una red pequeña (en esta variante, de tipo MLP-T) se aplica de forma iterada sobre el estado del problema hasta converger en una solución. El autor indica que se trata de la variante MLP-T y que el entrenamiento se prolongó durante 50.000 épocas, con un checkpoint final en el paso `step_65100`.

El entrenamiento se ejecutó en una única GPU L40S en RunPod durante aproximadamente 18 horas, con un coste estimado de unos 20 dólares. No se dispone de información sobre el conjunto de datos utilizado, el número de tokens o ejemplos procesados, la composición del dataset ni la existencia de fases de ajuste como RLHF o DPO; en un modelo de este tipo dichas técnicas no resultan de aplicación directa. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia naturaleza recursiva del TRM.

## Capacidades

- Resolución de puzles de sudoku: el modelo recibe una cuadrícula y produce su solución.
- Razonamiento iterativo: la arquitectura recursiva aplica la misma red repetidamente, lo que permite refinar la solución paso a paso.
- Exportación a ONNX: permite inferencia en entornos sin PyTorch, incluido el navegador.
- Demo web interactiva disponible en `https://games.bc778.com`.
- No dispone de generación de texto, conversación, código, matemáticas generales, visión, audio ni capacidades multilingües.
- No dispone de soporte de tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Demo educativa de razonamiento recursivo: el modelo puede desplegarse en una página web mediante ONNX Runtime Web para mostrar cómo una red de 7M de parámetros resuelve sudokus de forma iterativa, tal como hace la demo del autor.
- Generación de puzles y verificación de soluciones: integrar el modelo en un generador de sudokus para validar automáticamente que cada puzle generado tiene solución y obtenerla.
- Benchmark de arquitecturas recursivas: servir como línea base reproducible para comparar TRM frente a transformers, SSM o solvers clásicos en tareas de razonamiento estructurado.
- Investigación sobre eficiencia de parámetros: estudiar cómo un modelo de 7M de parámetros alcanza ~82% de acierto, lo que permite analizar el impacto de la recursividad frente al escalado de parámetros.
- Aplicaciones de bajo consumo en dispositivos: al exportarse a ONNX y ocupar 0,2 GB el repositorio, puede ejecutarse en CPU y en navegador sin GPU dedicada.
- Validación de pipelines de exportación ONNX: el modelo sirve como caso de prueba para verificar la conversión de checkpoints PyTorch a ONNX y la paridad numérica entre ambas versiones.
- Material docente para cursos de aprendizaje profundo: permite ilustrar el ciclo completo de entrenamiento (50.000 épocas), exportación y despliegue web con un coste de cómputo de unos 20 dólares.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Resultado | Entorno |
|---|---|---|
| 1.536 puzles de test | ~82% | PyTorch |
| 256 puzles de test | 87% | ONNX |
| Referencia Samsung | ~87% | no disponible |

Los datos proceden de la model card del autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y estos no serían aplicables a un modelo especializado en sudoku.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de megabytes para 7M de parámetros en precisión completa; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer es suficiente; el entrenamiento se realizó en una NVIDIA L40S, pero la inferencia no requiere GPU dedicada.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y también en CPU.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), PyTorch para cargar el checkpoint original; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La demo web del autor sugiere latencias compatibles con uso interactivo en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 69noob/trm-sudoku | 7M | Sudoku | no aplica | ~82% (1.536 puzles, PyTorch); 87% (256 puzles, ONNX) | MIT | Hugging Face + demo web |
| Samsung SAIL Montreal TinyRecursiveModels (referencia) | no disponible | Sudoku y otras tareas de razonamiento | no aplica | ~87% reportado por Samsung | no disponible en la informacion | GitHub |
| Solvers clásicos de sudoku (backtracking, DLX) | no aplica | Sudoku | no aplica | 100% determinista | variable | multiples |

La comparativa se limita a estos tres casos porque no se dispone de información sobre otros modelos TRM publicados en el momento de redactar esta ficha. Frente a un solver clásico, el TRM ofrece una aproximación aprendida con tasa de error no nula (~13-18%), pero resulta útil como objeto de estudio de razonamiento neuronal.

## Limitaciones y advertencias

- Tasa de error no nula: aproximadamente el 18% de los puzles del conjunto de test de 1.536 no se resuelven correctamente; no es un solver fiable para uso donde se exija exactitud.
- Especialización estrecha: el modelo solo resuelve sudokus; no generaliza a otras tareas sin reentrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un dataset no documentado, no puede evaluarse el sesgo de distribución de los puzles.
- Riesgo de alucinación: en este contexto equivale a producir soluciones incorrectas o inválidas; no hay mecanismo de verificación integrado.
- Limitaciones de contexto o idioma: no aplicables, al no ser un modelo lingüístico.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; el autor reconoce la autoría del diseño original a Samsung SAIL Montreal.
- Caveat para producción: el modelo se publica sin pipeline declarado, sin idiomas declarados y con 0 descargas y 0 likes en el momento de la consulta; debe tratarse como un artefacto de investigación y no como un componente listo para producción.
- La diferencia entre el 82% (PyTorch) y el 87% (ONNX) se reporta sobre conjuntos de test distintos (1.536 frente a 256 puzles), por lo que no debe interpretarse como una mejora de la exportación ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/69noob/trm-sudoku
- Demo web: https://games.bc778.com
- Repositorio original de Samsung SAIL Montreal: https://github.com/SamsungSAILMontreal/TinyRecursiveModels

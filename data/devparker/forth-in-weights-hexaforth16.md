# DevParker/Forth-in-Weights-Hexaforth16

## Resumen

Forth-in-Weights-Hexaforth16 es un experimento de investigación neurosimbiótica de DevParker que convierte un transformer en un procesador virtual de Forth de 16 bits. El modelo, basado en la arquitectura Qwen3.5 text con 2.844.955.264 parámetros en bfloat16 y tamaño oculto de 3.072, no es un modelo de lenguaje convencional: sus pesos fueron calculados mediante el compilador QwenFX a partir de un circuito que implementa una máquina Forth, con un vocabulario de tokens de máquina que codifica direcciones, valores y fronteras de instrucción.

El artefacto puede arrancar un kernel de Forth, compilar definiciones introducidas en el prompt y ejecutarlas desde su propia memoria en ejecución, generando cada token de ejecución hasta la instrucción de halt. La demostración principal es el dibujo de una imagen de Mandelbrot de 64 × 32 en punto fijo, con 1.366.851 instrucciones ejecutadas y coincidencia del 100 % con una VM de referencia en las 9.131.805 posiciones de dibujo.

Su relevancia radica en demostrar que un transformer puede alojar un procesador completo en sus pesos, abriendo una línea de investigación sobre modelos neurosimbióticos donde un LLM decide cuándo invocar a un controlador Forth más pequeño. Es un artefacto de investigación con 35 descargas, sin licencia declarada y sin idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 text (arquitectura stock de Transformers) |
| Parametros totales | 2.844.955.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (vocabulario de tokens de máquina, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano oculto | 3.072 |
| Tamano del repositorio | 5,7 GB |
| Compilador de exportacion | QwenFX (commit 6da5a8580835a657bad6e75ee770d3a24422e65a) |
| Version de Transformers probada | 5.23.0 (con torch 2.6.0) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 text de Transformers sin modificaciones estructurales, pero sustituye el vocabulario de lenguaje natural por un vocabulario de tokens de máquina que codifica direcciones de memoria, valores y fronteras de instrucción. Los pesos no se obtuvieron por entrenamiento supervisado clásico ni por RLHF/DPO, sino que fueron calculados a partir de un circuito mediante el compilador QwenFX, una técnica de compilación de circuitos a pesos de transformer.

El artefacto almacena las páginas de memoria y los rangos de pila implementados en `fiw/forth35.py`. La aritmética envuelve a 16 bits y el modelo genera cada token de ejecución hasta halt, incluyendo operaciones de store y fetch. No requiere tokenizador de texto ni código remoto del modelo. Los accesos no soportados y las combinaciones de instrucciones fuera del dominio demostrado quedan fuera del alcance del artefacto. El diseño de la máquina está inspirado en Hexaforth de Wes Brown, que aporta el código fuente del kernel y la VM de referencia en C.

## Capacidades

- Ejecución de un kernel de Forth de 16 bits desde los propios pesos del modelo.
- Compilación de definiciones introducidas en el prompt y ejecución desde memoria en ejecución.
- Generación de trazas de ejecución completas token a token hasta halt.
- Operaciones aritméticas de 16 bits con envoltura (store, fetch, suma, etc.).
- Dibujo de imágenes en punto fijo mediante el puerto de caracteres de Forth (demostración de Mandelbrot 64 × 32).
- Coincidencia verificada con una VM de referencia en 9.131.805 posiciones de dibujo.
- No es un modelo de lenguaje natural: no hay capacidades de conversación, tool calling, agentes ni multilingüismo en lenguaje natural documentadas.
- El modelo de lenguaje que decide cuándo invocar a este controlador Forth es un artefacto separado (GGUF de Qwen3-4B).

## Casos de uso

- Investigación en modelos neurosimbióticos: el artefacto sirve como banco de pruebas para estudiar cómo un transformer puede alojar un procesador completo en sus pesos y ejecutar programas deterministas, lo que permite validar técnicas de compilación de circuitos a pesos como QwenFX.
- Verificación de compiladores de circuitos: dado que la traza de ejecución puede compararse posición a posición con una VM de referencia (9.131.805 coincidencias en el caso Mandelbrot), el modelo es útil para validar la fidelidad de un compilador de circuitos a transformer.
- Demostración educativa de máquinas virtuales en pesos: permite ilustrar en cursos o charlas cómo un modelo puede actuar como procesador, con un ejemplo reproducible en CPU o CUDA mediante `examples/run_processor.py --value 37` (pila esperada `[1380]`).
- Ejecución de programas Forth cortos en entornos sin VM externa: el modelo genera cada token de ejecución hasta halt, incluyendo store y fetch, lo que permite ejecutar definiciones compiladas en el prompt sin depender de un intérprete Forth tradicional.
- Generación de imágenes en punto fijo como caso de estrés: el dibujo de Mandelbrot 64 × 32 con 1.366.851 instrucciones y 1.188,7 segundos de tiempo de modelo en GPU sirve como benchmark de ejecución prolongada y determinista.
- Base para sistemas híbridos LLM + controlador: el artefacto está pensado para ser invocado por un LLM separado (Qwen3-4B GGUF) que decide cuándo delegar en el controlador Forth, lo que permite experimentar con arquitecturas de dos niveles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la demostración de Mandelbrot: 1.366.851 instrucciones ejecutadas, coincidencia del 100 % con la VM de referencia en 9.131.805 posiciones de dibujo, y 1.188,7 segundos de tiempo de modelo en GPU para dibujar la imagen de 64 × 32.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.844.955.264 parámetros en bfloat16, los pesos ocupan aproximadamente 5,7 GB; se recomienda al menos 8 GB de VRAM para inferencia en GPU con margen para activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo funciona en CPU o CUDA, y la demostración de Mandelbrot se ejecutó en GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores), dado el tamaño de pesos de 5,7 GB en bfloat16.
- Opciones de despliegue: Transformers 5.23.0 con torch 2.6.0 (probado); el repositorio de ejemplo usa `examples/run_processor.py`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponible; el único dato es el tiempo de modelo en GPU de 1.188,7 segundos para 1.366.851 instrucciones en la demostración de Mandelbrot.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformers que alojan procesadores Forth en sus pesos). El proyecto relacionado más cercano es el modelo de lenguaje Qwen3-4B GGUF del mismo autor, pero cumple una función distinta (decidir cuándo invocar al controlador Forth) y no es un artefacto comparable en parámetros ni en tarea.

## Limitaciones y advertencias

- No es un modelo de lenguaje natural: no tiene capacidades de conversación, generación de texto libre, tool calling, agentes ni multilingüismo documentadas.
- Dominio restringido: los accesos no soportados y las combinaciones de instrucciones fuera del dominio demostrado quedan fuera del alcance del artefacto.
- Aritmética de 16 bits con envoltura: los programas deben respetar el rango de 16 bits; desbordamientos silenciosos son posibles si no se gestionan.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial y la redistribución quedan sin marco legal explícito.
- Idiomas no disponibles: el vocabulario es de tokens de máquina, no de lenguaje natural, por lo que no aplica soporte multilingüe.
- Artefacto de investigación con 35 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Dependencia de versiones concretas: probado con transformers 5.23.0 y torch 2.6.0; versiones distintas pueden no reproducir el comportamiento.
- Riesgo de alucinación en el sentido de que el modelo puede generar tokens de ejecución fuera de la traza esperada si se le alimenta con programas fuera del dominio demostrado; el ejemplo incluye una comprobación de la traza completa tras la generación.
- El modelo de lenguaje que decide cuándo invocar al controlador Forth es un artefacto separado (GGUF de Qwen3-4B), por lo que este checkpoint por sí solo no constituye un sistema completo de dos niveles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevParker/Forth-in-Weights-Hexaforth16
- Demo en Spaces (Mandelbrot): https://huggingface.co/spaces/DevParker/forth-in-weights
- Circuito Forth (fiw/forth35.py): https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/fiw/forth35.py
- Repositorio de construcción y reproducción: https://github.com/BANTAM-ADMIN/forth-in-weights-lab
- Documentación de resultados del dibujo: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/docs/results-draw.md
- Modelo de lenguaje asociado (Qwen3-4B GGUF): https://huggingface.co/DevParker/Forth-in-Weights-Qwen3-4B-GGUF
- Proyecto upstream Hexaforth: https://github.com/wbrown/hexaforth
- Compilador QwenFX: https://github.com/divagr18/QwenFX

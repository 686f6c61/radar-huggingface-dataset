# DevParker/Forth-in-Weights-16bit

## Resumen

Forth in Weights 16-bit es un artefacto de investigación publicado por DevParker que implementa un procesador Forth directamente en los pesos de un transformer. No se trata de un modelo de lenguaje convencional: los pesos han sido calculados (no entrenados por descenso de gradiente) mediante el compilador QwenFX a partir de un circuito que emula una máquina Forth de 16 bits. El modelo es capaz de arrancar un kernel Forth, compilar definiciones introducidas en el prompt y ejecutarlas desde su propia memoria en ejecución, generando cada token de ejecución hasta la instrucción de halt.

El checkpoint contiene 2.844.955.264 parámetros en bfloat16 con arquitectura Qwen3.5 de texto (hidden size 3.072) y un vocabulario de tokens de máquina que codifica direcciones, valores y límites de instrucción. El repositorio ocupa 5,7 GB y se distribuye en formato safetensors para la librería transformers. No requiere tokenizador de texto ni código remoto: el ejemplo incluido calcula `37² + 11` y verifica la traza completa, con pila esperada `[1380]` y aritmética que envuelve a 16 bits.

La relevancia del artefacto es conceptual: demuestra que un transformer puede alojar una máquina virtual completa en sus pesos y ejecutar programas de forma determinista, con una ejecución registrada del conjunto de Mandelbrot (imagen de 64 × 32 en punto fijo, 1.366.851 instrucciones ejecutadas y coincidencia con la VM de referencia en las 9.131.805 posiciones de dibujo). Es un trabajo neurosimbólico de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 de texto (Qwen3_5ForCausalLM) con vocabulario de tokens de máquina |
| Parametros totales | 2.844.955.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; opera sobre tokens de máquina Forth) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Qwen3.5 de texto con hidden size 3.072 y 2.844.955.264 parámetros en bfloat16. La diferencia clave respecto a un LLM estándar es el vocabulario: en lugar de tokens de lenguaje natural, codifica direcciones de memoria, valores y límites de instrucción de una máquina Forth de 16 bits. Los pesos no se obtuvieron por entrenamiento supervisado ni por RLHF/DPO, sino que fueron calculados a partir de un circuito mediante el compilador QwenFX (commit `6da5a8580835a657bad6e75ee770d3a24422e65a`), un enfoque de compilación de circuitos a pesos.

El modelo almacena las páginas de memoria y los rangos de pila implementados en `fiw/forth35.py`. El diseño de la máquina está inspirado en Hexaforth de Wes Brown, que aporta el código del kernel y la VM de referencia en C para las demostraciones. La generación es determinista en el dominio demostrado: el transformer elige el siguiente token de ejecución en cada paso, incluyendo operaciones de store y fetch, y la comprobación se realiza sobre la traza completa tras la generación. Los accesos no soportados y las combinaciones de instrucciones fuera del dominio demostrado quedan excluidos del comportamiento validado.

## Capacidades

- Arranque de un kernel Forth desde un registro de boot introducido en el prompt.
- Compilación de definiciones Forth escritas en el prompt y ejecución desde la memoria en ejecución del propio modelo.
- Generación de cada token de ejecución hasta la instrucción de halt, incluyendo store y fetch de valores.
- Aritmética de 16 bits con envolvente (wrap) a 16 bits.
- Ejecución de programas completos verificables mediante comprobación de la traza (el ejemplo produce la pila `[1380]` para `37² + 11`).
- Ejecución de cargas de trabajo gráficas: dibujo de un Mandelbrot de 64 × 32 en punto fijo con 1.366.851 instrucciones y coincidencia con la VM de referencia en 9.131.805 posiciones.
- Funcionamiento en CPU o CUDA sin tokenizador de texto ni código remoto.
- No dispone de tool calling, function calling, capacidades de agente, multilingüismo ni modos de razonamiento en el sentido habitual de un LLM.

## Casos de uso

- Investigación en neurosimbolismo: estudiar cómo un circuito compilado a pesos puede comportarse como una máquina virtual determinista, comparando la traza generada con la de una VM de referencia en C.
- Verificación de compiladores a pesos: usar el ejemplo `run_processor.py --value 37` como test de aceptación de la cadena QwenFX, comprobando la pila `[1380]` tras la generación completa.
- Enseñanza de arquitectura de computadores y Forth: ejecutar programas cortos y observar la traza de instrucciones generada token a token para ilustrar el funcionamiento de pila, memoria y compilación de definiciones.
- Reproducción de experimentos de ejecución gráfica: replicar el dibujo del Mandelbrot de 64 × 32 y validar la coincidencia con la VM de referencia en las 9.131.805 posiciones registradas.
- Estudio de robustez y límites de dominio: probar accesos no soportados y combinaciones de instrucciones para caracterizar dónde falla el modelo frente al dominio demostrado.
- Base para trabajos sobre procesadores en pesos: servir de punto de partida para investigar la incorporación de otras máquinas o kernels en los pesos de un transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento registrados en la model card son específicos de la demostración del Mandelbrot: 1.366.851 instrucciones ejecutadas, coincidencia con la VM de referencia en 9.131.805 posiciones de dibujo y un tiempo de modelo en GPU de 1.188,7 segundos para dibujar el frame.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB en bfloat16 (tamaño del repo); no se han publicado estimaciones para otras precisiones.
- GPU recomendadas: no disponibles de forma específica; la model card indica que funciona en CPU o CUDA.
- Cabe en GPU de consumo: sí, en términos de tamaño de pesos (unos 5,7 GB en bfloat16), aunque no se han publicado requisitos mínimos verificados.
- Opciones de despliegue: transformers 5.23.0 (probado con torch 2.6.0) mediante `Qwen3_5ForCausalLM`; el repositorio de ejemplo se ejecuta con `python examples/run_processor.py --value 37`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato registrado es el tiempo de dibujo del Mandelbrot (1.188,7 segundos en GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forth in Weights 16-bit (DevParker) | 2.844.955.264 | no disponible | Procesador Forth compilado a pesos | no disponible | Hugging Face (safetensors) |
| Forth in Weights Qwen3-4B GGUF (DevParker) | no disponible | no disponible | LLM que decide cuándo invocar el controlador Forth | no disponible | Hugging Face (GGUF) |
| Hexaforth (wbrown) | no aplica | no aplica | Kernel Forth y VM de referencia en C | no disponible | GitHub |

No se dispone de modelos comparables de la misma categoría (procesadores compilados a pesos) más allá del propio ecosistema del proyecto; el resto de alternativas son LLM convencionales y no resultan comparables en parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa ni genera texto natural, por lo que no sirve para tareas de NLP, código, matemáticas o visión en el sentido convencional.
- Dominio limitado: los accesos no soportados y las combinaciones de instrucciones fuera del dominio demostrado quedan fuera del comportamiento validado y pueden producir resultados incorrectos.
- Aritmética de 16 bits con envolvente: los desbordamientos no se detectan, simplemente envuelven.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idiomas no disponibles: el vocabulario de máquina no cubre idiomas naturales.
- Riesgo de divergencia fuera de la traza validada: la coincidencia con la VM de referencia solo está demostrada para los programas y trazas publicados.
- Artefacto de investigación sin descargas ni likes en el momento de la ficha: no hay evidencia de uso en producción ni de validación independiente.
- El modelo de lenguaje que decide cuándo invocar el controlador Forth es un artefacto separado (GGUF de Qwen3-4B) y no forma parte de este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevParker/Forth-in-Weights-16bit
- Demo del Mandelbrot (Space): https://huggingface.co/spaces/DevParker/forth-in-weights
- Circuito del procesador (forth35.py): https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/fiw/forth35.py
- Repositorio del laboratorio: https://github.com/BANTAM-ADMIN/forth-in-weights-lab
- Documentación del dibujo del Mandelbrot: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/docs/results-draw.md
- Modelo GGUF asociado (Qwen3-4B): https://huggingface.co/DevParker/Forth-in-Weights-Qwen3-4B-GGUF
- Proyecto Hexaforth (Wes Brown): https://github.com/wbrown/hexaforth
- Compilador QwenFX: https://github.com/divagr18/QwenFX

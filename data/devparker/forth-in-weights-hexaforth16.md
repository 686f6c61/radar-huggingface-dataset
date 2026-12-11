# DevParker/Forth-in-Weights-Hexaforth16

## Resumen

Hexaforth-16 es un artefacto de investigación publicado por DevParker que implementa una máquina Forth completa dentro de los pesos de un transformer. No es un modelo de lenguaje en el sentido convencional: sus pesos han sido calculados (no entrenados por descenso de gradiente) mediante el compilador QwenFX a partir de un circuito que describe el procesador, y la red resultante ejecuta instrucciones Forth token a token, incluyendo compilación de definiciones y acceso a memoria.

El modelo emplea la arquitectura Qwen3.5 de texto (hidden size 3.072, precisión bfloat16) con un vocabulario de tokens de máquina que codifica direcciones, valores y límites de instrucción. Con 2.844.955.264 parámetros, el artefacto demuestra una aproximación neurosimbólica: el transformer actúa como procesador determinista cuyo estado recurrente (pila y páginas de memoria) se materializa en la generación.

Su relevancia es fundamentalmente investigadora: muestra que es posible compilar semántica de bajo nivel (un kernel Forth con aritmética de 16 bits con wrap) en los pesos de un transformer y verificar la ejecución contra una máquina virtual de referencia. El autor reporta una ejecución completa de un programa Mandelbrot de 64 × 32 con 1.366.851 instrucciones y coincidencia total en 9.131.805 posiciones de dibujo frente a la VM de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 de texto (Qwen3_5ForCausalLM), con vocabulario de tokens de máquina y memoria recurrente |
| Parametros totales | 2.844.955.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; opera sobre tokens de máquina Forth) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 5,7 GB) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Qwen3.5 de texto con hidden size 3.072, pero sus pesos no proceden de entrenamiento supervisado ni de RLHF: se calculan a partir de un circuito mediante el compilador QwenFX (commit `6da5a8580835a657bad6e75ee770d3a24422e65a`). El vocabulario está adaptado para codificar direcciones de memoria, valores y fronteras de instrucción, de modo que cada paso de decodificación emite un token de ejecución de la máquina Forth.

El estado del procesador (pila y páginas de memoria) se almacena en rangos implementados en `fiw/forth35.py`, y los programas se inyectan mediante un registro de arranque (boot record). La aritmética opera con wrap a 16 bits. El autor advierte que los accesos no soportados y ciertas combinaciones de instrucciones quedan fuera del dominio demostrado. No se dispone de información sobre volumen de datos de entrenamiento, composición del dataset ni procesos de alineación, ya que el artefacto no se entrena de forma convencional.

## Capacidades

- Ejecución de un kernel Forth: arranque del kernel, compilación de definiciones escritas en el prompt y ejecución desde la memoria del propio modelo.
- Generación de trazas de ejecución completas token a token hasta la instrucción de halt, incluyendo store y fetch de memoria.
- Aritmética entera de 16 bits con wrap (el ejemplo de la model card calcula 37² + 11 y deja `[1380]` en la pila).
- Dibujo de gráficos de punto fijo: la ejecución registrada de un Mandelbrot de 64 × 32 requirió 1.366.851 instrucciones.
- Verificación determinista: la elección de siguiente token coincidió con la VM de referencia en las 9.131.805 posiciones de dibujo.
- No soporta tool calling, function calling, agentes, multilingüismo ni modos de razonamiento en lenguaje natural; es un procesador, no un asistente.
- El modelo de lenguaje que decide cuándo invocar este controlador Forth se distribuye por separado (GGUF Qwen3-4B del mismo autor).

## Casos de uso

- Investigación en neurosimbolismo: estudiar cómo se materializa la semántica de una máquina de pila en los pesos de un transformer y comparar la ejecución con una VM de referencia.
- Verificación de compiladores: usar el artefacto como oráculo ejecutable para validar que QwenFX compila correctamente circuitos de procesador a pesos.
- Docencia sobre arquitecturas de computación: ejecutar programas Forth cortos y observar la traza completa de instrucciones generada por el modelo.
- Reproducción de experimentos: replicar la ejecución del Mandelbrot registrada y medir tiempos de GPU (el autor reporta 1.188,7 segundos de tiempo de modelo en GPU para el dibujo).
- Pruebas de determinismo en decodificación: emplear la coincidencia con la VM de referencia como banco de pruebas de fidelidad de la generación.
- Integración como coprocesador simbólico: en un sistema mayor, un LLM separado decide cuándo delegar cálculos exactos a este procesador Forth.
- Estudio de límites de representación: explorar qué combinaciones de instrucciones y accesos quedan fuera del dominio demostrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de la ejecución del Mandelbrot:

| Metrica | Valor |
|---|---|
| Instrucciones ejecutadas (Mandelbrot 64 × 32) | 1.366.851 |
| Posiciones de dibujo verificadas | 9.131.805 |
| Coincidencia con VM de referencia | 100 % en las posiciones de dibujo |
| Tiempo de modelo en GPU (dibujo) | 1.188,7 s |
| Aritmética | Entera, wrap a 16 bits |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,7 GB solo para pesos (2,84 mil millones de parámetros × 2 bytes), más overhead de activaciones y memoria del estado Forth.
- Cabe en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores); también funciona en CPU según la model card.
- GPUs profesionales recomendadas para ejecuciones largas: A100, H100 o L40S, dado el coste de generar cientos de miles o millones de tokens por programa.
- Despliegue mediante Transformers 5.23.0 con soporte de `Qwen3_5ForCausalLM` y torch 2.6.0 (versiones probadas por el autor); no requiere tokenizador de texto ni código remoto.
- Latencia y throughput: no disponibles de forma agregada; el dato de 1.188,7 s para 1.366.851 instrucciones en GPU da una referencia aproximada de la velocidad de decodificación en ese experimento.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada artefactos comparables que compilen una máquina Forth en pesos de transformer con verificación contra una VM de referencia. Como referencia arquitectónica, el propio autor menciona el modelo de lenguaje Qwen3-4B (GGUF) que actúa como controlador de este procesador, pero no es un equivalente funcional.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no comprende ni genera lenguaje natural, por lo que no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Dominio limitado: los accesos no soportados y ciertas combinaciones de instrucciones quedan fuera de lo demostrado; el comportamiento en esos casos no está garantizado.
- Aritmética de 16 bits con wrap: los desbordamientos son silenciosos y pueden producir resultados incorrectos si el programa no los gestiona.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: la ausencia de capacidades multilingües es total.
- Riesgo de alucinación en el sentido de que la generación podría divergir de la semántica Forth fuera del dominio verificado; el autor solo certifica la coincidencia en el experimento del Mandelbrot.
- Artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso independiente ni de validación por terceros.
- Dependencia de versiones concretas de Transformers y torch; cambios de versión pueden romper la carga del modelo.
- El checkpoint contiene pesos calculados, no entrenados; no admite fine-tuning convencional con sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevParker/Forth-in-Weights-Hexaforth16
- Demo (Space): https://huggingface.co/spaces/DevParker/forth-in-weights
- Modelo de lenguaje controlador (GGUF): https://huggingface.co/DevParker/Forth-in-Weights-Qwen3-4B-GGUF
- Repositorio del laboratorio: https://github.com/BANTAM-ADMIN/forth-in-weights-lab
- Circuito del procesador: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/fiw/forth35.py
- Método y resultados del dibujo: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/docs/results-draw.md
- Máquina Hexaforth original: https://github.com/wbrown/hexaforth
- Compilador QwenFX: https://github.com/divagr18/QwenFX

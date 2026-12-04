# benjiaiplayground/Inkblot-R3H-gen5

## Resumen

Inkblot-R3H-gen5 es un ajuste fino por auto-mejora recursiva (recursive self-improvement, RSI) del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por el usuario benjiaiplayground. El modelo parte de una arquitectura de transformer con mezcla de expertos (MoE) y bucles (looped transformer) de 26,4 mil millones de parametros totales y 3,4 mil millones activos, en la que las capas centrales (L6-L17) se ejecutan tres veces por token en el modo nativo.

El problema que aborda es el de mejorar el razonamiento matematico de un modelo sin recurrir a un profesor externo ni a etiquetas humanas: el propio modelo genera soluciones, las verifica con un evaluador determinista y actualiza unicamente los tensores de control y enrutamiento del bucle (386 tensores, unos 659 millones de parametros), manteniendo congelados los expertos cuantizados. El resultado declarado es un aumento de la precision en el conjunto de validacion de problemas Hendrycks MATH L4/L5 del 53,1 % al 84,4 % (+31,3 puntos porcentuales) a lo largo de cinco generaciones aceptadas.

Es relevante ahora porque demuestra un mecanismo de mejora acotada sobre un modelo multimodal ya entrenado, con trazabilidad por tensor (weight_edit_report.json) y una puerta de aceptacion estricta que rechaza generaciones regresivas. La licencia es Apache 2.0 y el checkpoint publicado pesa 39,7 GB, lo que refleja que conserva los expertos cuantizados en NVFP4/FP8 ademas de los tensores de control en BF16/FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped MoE); capas L6-L17 ejecutadas 3 veces por token (48 aplicaciones de capa desde 24 capas de pesos) |
| Parametros totales | 26.388.646.440 (26,39 B) |
| Parametros activos | 3,4 B (aproximado, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en NVFP4/FP8; tensores de control en BF16/FP32; tag 8-bit / modelopt |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo personalizado (custom_code); compatible con transformers y endpoints |

## Arquitectura y entrenamiento

La base es Inkling-2-Mini, un transformer MoE con bucles en el que las capas centrales se reaplican tres veces por token. La dinamica del bucle la gobiernan un conjunto reducido de tensores no cuantizados: puertas de memoria, enrutadores MoE, convoluciones cortas y proyecciones de salida de atencion. El ajuste RSI modifica exclusivamente esos tensores de control y enrutamiento (386 tensores, aproximadamente 659 millones de parametros), mientras que los 24,4 mil millones de parametros de los expertos cuantizados permanecen intactos, lo que se traduce en un recuento de parametros identico al del modelo base y cero deriva en los expertos.

El entrenamiento combina una etapa inicial de estabilizacion del control del bucle en forma cerrada (FP-Solve, sin retropropagacion ni etiquetas) con seis generaciones de Loop-Advantage GSPO mas DAPO. El procedimiento incluye busqueda por autojuego, calificacion con un verificador determinista de equivalencia numerica o de fracciones (sin juez LLM), ratios de importancia a nivel de secuencia, recorte asimetrico DAPO (0,20 / 0,28), ventajas de grupo sin sesgo y filtrado dinamico de frontera. Se aplica un limite de norma de Frobenius relativa por generacion de 0,05 y una puerta de aceptacion estricta en modo nativo de tres pasadas: una generacion solo se acepta si la precision en el conjunto de validacion mejora estrictamente (o se mantiene con ganancia de completitud) y la repeticion queda dentro de tolerancia. El curriculum escala de MATH L3/L4/L5 a Omni-MATH 4.0, 4.5, 5.0 y 5.5-6.25, con respuestas numericas. El entrenamiento se ejecuto en una NVIDIA DGX Spark (GB10, sm_121) con 121 GB de memoria unificada, CUDA 13.0, torch 2.14.1+cu130 y transformers 5.24.1.

## Capacidades

- Generacion de texto y razonamiento matematico de nivel avanzado, con enfasis en problemas de competicion (MATH L4/L5, Omni-MATH).
- Entrada multimodal imagen-texto (pipeline image-text-to-text), heredada del modelo base.
- Razonamiento multi-paso mediante el bucle nativo de tres pasadas, que reaplica las capas centrales y permite modos mas profundos (4 pasadas o RK2 amortiguado) aunque fuera de distribucion.
- Capacidad de auto-mejora verificada: el modelo genera, verifica y refina soluciones con un evaluador determinista.
- Soporte de conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta optimizado para problemas de nivel L4/L5 de Hendrycks MATH y Omni-MATH, con un verificador determinista que permite integrarlo en pipelines de evaluacion automatica de soluciones numericas.
- Generacion de material didactico de matematicas: puede producir soluciones paso a paso a problemas avanzados, adecuado para plataformas de aprendizaje que necesiten explicaciones verificables.
- Evaluacion de modelos y conjuntos de validacion: sirve como referencia para estudiar tecnicas de RSI y edicion selectiva de tensores, ya que publica el registro completo de edicion por tensor (weight_edit_report.json).
- Investigacion en auto-mejora recursiva: el checkpoint permite reproducir y auditar el efecto de editar solo tensores de control sobre el rendimiento, comparando con el modelo base Inkling-2-Mini.
- Experimentos de arquitecturas con bucles: al mantener intactos los expertos, es util para aislar el impacto de la dinamica del bucle en tareas de razonamiento.
- Procesamiento multimodal de documentos con contenido matematico: al heredar la entrada imagen-texto, puede extraer y resolver expresiones a partir de imagenes, aunque la evaluacion publicada se centra en texto.
- Prototipado de asistentes tecnicos en ingles: con contexto conversacional y capacidad de razonamiento matematico, para entornos donde el idioma de trabajo sea el ingles.

## Benchmarks y rendimiento

| Checkpoint | Banda de entrenamiento | Aciertos en puerta R3 (de 64) | Precision | Repeticion |
|---|---|---|---|---|
| Init (FP-Solve etapa 1) | — | 34/64 | 53,1 % | 3 |
| gen1 | MATH L4/L5 | 35/64 | 54,7 % | 2 |
| gen2 | MATH L5 | 47/64 | 73,4 % | 0 |
| gen3 | Omni-MATH 4.0 | 50/64 | 78,1 % | 0-1 |
| gen4 | Omni-MATH 4.5 | 52/64 | 81,2 % | 0 |
| gen4 candidato (rechazado) | Omni-MATH 5.0 | 51/64 | 79,7 % | rechazado (-1) |
| gen5 (este modelo) | Omni-MATH 5.5-6.25 | 54/64 | 84,4 % | 0 |

La puerta de evaluacion son 64 problemas reservados de Hendrycks MATH L4/L5 con respuesta numerica, disjuntos del entrenamiento, decodificacion codiciosa, modo nativo de tres pasadas y limite de 1024 tokens. La ganancia neta es de +31,3 puntos porcentuales y la repeticion se reduce a 0. Una segunda ronda de RSI iniciada desde este checkpoint no produjo ganancias adicionales aceptadas, lo que indica saturacion en torno al 84,4 % con edicion limitada a tensores de control. La retencion en benchmarks generales (MMLU, codigo) no se volvio a medir de forma exhaustiva.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 39,7 GB; en BF16 puro los 26,39 B de parametros requeririan unos 53 GB, pero los expertos ya estan cuantizados en NVFP4/FP8, por lo que la huella efectiva se aproxima al tamano del repo mas overhead de activaciones.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 121 GB de memoria unificada) fue el hardware de entrenamiento; para inferencia se recomiendan GPU con al menos 48-80 GB (A100 80 GB, H100, L40S) para el checkpoint cuantizado.
- GPU de consumo: probablemente no cabe en GPU de consumo de 24 GB en su configuracion nativa; se desconoce si existe una variante GGUF.
- Opciones de despliegue: transformers (version reciente con soporte de Inkling 2), con AutoModelForMultimodalLM y AutoProcessor; el tag endpoints_compatible sugiere despliegue en endpoints gestionados. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada. El modo nativo de tres pasadas implica 48 aplicaciones de capa por token, lo que incrementa el coste computacional respecto a un transformer de 24 capas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkblot-R3H-gen5 | 26,39 B / 3,4 B | no disponible | Apache 2.0 | Ajuste RSI de Inkling-2-Mini; 84,4 % en puerta MATH L4/L5 |
| thinkingmachines/Inkling-2-Mini | 26,4 B / 3,4 B | no disponible | no disponible | Modelo base; 53,1 % en la misma puerta antes del ajuste |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Evaluacion centrada exclusivamente en matematicas: la puerta mide 64 problemas de MATH L4/L5 y no se han vuelto a medir de forma exhaustiva benchmarks generales como MMLU o generacion de codigo, por lo que puede haber deriva en capacidades generales no detectada.
- Solo ingles: el modelo declara soporte unicamente para ingles.
- Riesgo de alucinacion: pese a la mejora en problemas verificables, el modelo sigue siendo un generador de texto y puede producir razonamientos incorrectos en dominios fuera de su distribucion de entrenamiento.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Modos de bucle no nativos: los modos de 4 pasadas o RK2 amortiguado quedan fuera de distribucion; la model card indica usar el modo nativo de tres pasadas.
- Dependencia de version: requiere una version reciente de transformers con soporte de Inkling 2 y codigo personalizado (custom_code), lo que puede complicar el despliegue en entornos con versiones fijadas.
- Contexto maximo: no disponible; no se debe asumir una ventana larga sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Inkling-2-Mini conviene revisar las condiciones del modelo base.
- Reproducibilidad: el entrenamiento se realizo en hardware especifico (DGX Spark, sm_121) con compilacion de causal_conv1d desde fuente, lo que puede afectar a la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benjiaiplayground/Inkblot-R3H-gen5
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de la receta RSI: https://github.com/eelbaz/Recursive-Self-Improving-Loopers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Registro de edicion de pesos: weight_edit_report.json (incluido en el repositorio del modelo)

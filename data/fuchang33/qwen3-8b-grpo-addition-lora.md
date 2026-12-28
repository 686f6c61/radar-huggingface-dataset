# fuchang33/Qwen3-8B-GRPO-Addition-LoRA

## Resumen
Qwen3-8B-GRPO-Addition-LoRA es un adaptador LoRA publicado por el usuario fuchang33 sobre el modelo base Qwen/Qwen3-8B, entrenado mediante GRPO (Group Relative Policy Optimization) con TRL. Su alcance es deliberadamente estrecho: en modo no-thinking, responde correctamente a sumas de dos digitos planteadas como "What is a + b?" dentro de un limite de 104 tokens generados.

El adaptador no mejora la precision maxima del modelo base, sino que comprime la longitud de la respuesta. Sobre 500 problemas de suma de dos digitos no vistos en entrenamiento, acierta el 97,2% dentro de 104 tokens frente al 23,8% del modelo base; con 256 tokens disponibles, las cifras son 96,0% frente a 99,0%, lo que confirma que el cambio principal es de eficiencia en tokens (77,8 tokens por respuesta frente a 102,9).

Es relevante como demostracion reproducible de RL con GRPO sobre un modelo de 8B en hardware modesto (4 nucleos de CPU, 234 minutos, 16 actualizaciones en dos tandas de 8) y como pieza de una serie de cuatro adaptadores equivalentes sobre Qwen3-0.6B, 1.7B, 4B y 8B. El repositorio ocupa 0,2 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B; el modelo base es un transformer decoder-only de Qwen3 |
| Parametros totales | No disponible el detalle del adaptador; el modelo base Qwen3-8B tiene 8B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el autor indica que la evaluacion usa pesos del decoder en 8 bits, como en entrenamiento |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el modelo base Qwen/Qwen3-8B) |

## Arquitectura y entrenamiento
El adaptador se monta sobre Qwen3-8B mediante PEFT y se entrena con GRPO usando la libreria TRL y el codigo de qwen4-reasoning-lab. El entrenamiento consistio en 16 actualizaciones, repartidas en dos ejecuciones de 8, sobre 4 nucleos de CPU durante 234 minutos. La recompensa es una verificacion basada en reglas: una respuesta se considera correcta si el ultimo bloque `\boxed{}` contiene la suma exacta, sin juez modelo.

El diseno del limite de tokens es la innovacion clave del experimento. El autor elige, para cada tamano de Qwen3, el limite mas corto en el que el modelo sin entrenar ya acierta aproximadamente una quinta parte de las respuestas (en Qwen3-8B, 104 tokens; con 48 tokens el modelo base no acierta ninguna, por lo que todas las recompensas serian iguales y GRPO no tendria senal de comparacion). Los problemas de test se extraen de las 8.100 parejas de dos digitos entre 10 y 99, excluyendo las 2.000 parejas del fichero de entrenamiento en ambos ordenes, lo que deja 4.622 candidatas de las que se muestrean 500 con semilla 12345. La evaluacion usa decodificacion greedy en modo no-thinking con el prompt de entrenamiento.

## Capacidades
- Generacion de texto con foco en aritmetica: resuelve sumas de dos digitos planteadas en el formato "What is a + b?".
- Modo no-thinking: el adaptador esta entrenado y evaluado en modo no-thinking; no hay datos sobre su comportamiento con etiquetas think.
- Redaccion breve de la solucion: produce explicaciones paso a paso mucho mas cortas que el modelo base (77,8 tokens de media frente a 102,9).
- Formato de respuesta verificable: tiende a terminar con una expresion `\boxed{}` con el resultado.
- No hay evidencia de soporte de tool calling, function calling, razonamiento multi-paso general, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso
- Evaluacion de tecnicas de RL con GRPO: el adaptador y su codigo de evaluacion sirven como caso reproducible para estudiar como la recompensa basada en reglas reduce la longitud de la respuesta sin degradar la precision en un modelo de 8B.
- Reproduccion de experimentos de bajo presupuesto: permite replicar un entrenamiento completo de 16 actualizaciones en 4 nucleos de CPU y 234 minutos, util para docencia o validacion de pipelines de TRL.
- Benchmark de eficiencia en tokens: comparar el comportamiento del modelo base y el adaptador con distintos limites (80, 96, 100, 104, 112 y 128 tokens) permite medir el compromiso entre longitud y acierto.
- Investigacion sobre "lost carries": el analisis de los 14 errores del adaptador (13 con suma incorrecta, 8 con diferencia de 10 o 100) ofrece un caso concreto de fallo aritmetico para estudios de mecanismos internos.
- Generacion de datos sinteticos verificables: el prompt, la recompensa y el verificador `\boxed{}` pueden reutilizarse para construir conjuntos etiquetados de sumas con formato uniforme.
- Pruebas de integracion de PEFT: al ser un adaptador pequeno (repo de 0,2 GB) sobre un modelo estandar, es un caso simple para validar cargas con `PeftModel` y `transformers` en pipelines propios.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados), decodificacion greedy, modo no-thinking, prompt de entrenamiento y pesos del decoder en 8 bits:

| Metrica | Qwen3-8B | Con este adaptador |
|---|---:|---:|
| Acierto dentro de 104 tokens (500 problemas) | 23,8% | 97,2% |
| Intervalo de confianza al 95% | 20,3-27,7% | 95,4-98,3% |
| Respuestas que terminan dentro de 104 tokens | 20,2% | 99,8% |
| Tokens por respuesta | 102,9 | 77,8 |
| Acierto tras las primeras 8 actualizaciones | no disponible | 66,6% |
| Acierto dentro de 256 tokens (primeros 100 problemas) | 99,0% | 96,0% |
| Tokens por respuesta con limite de 256 | 124,3 | 79,0 |

Serie del mismo autor, mismos 500 problemas reservados, cada tamano puntuado con su propio limite:

| Adaptador | Limite (tokens) | Sin entrenar | Con adaptador | Actualizaciones |
|---|---:|---:|---:|---:|
| Qwen3-0.6B | 48 | 22,8% | 100,0% | 8 |
| Qwen3-1.7B | 96 | 37,2% | 85,6% | 8 |
| Qwen3-4B | 160 | 33,6% | 98,4% | 8 |
| Qwen3-8B | 104 | 23,8% | 97,2% | 16 |

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. Como referencia general, un modelo de 8B en fp16 requiere del orden de 16 GB solo para pesos, y en 8 bits alrededor de 8 GB, mas el overhead de contexto y el adaptador LoRA.
- GPU recomendadas: no disponibles; el autor solo documenta el entrenamiento en 4 nucleos de CPU y la evaluacion con pesos del decoder en 8 bits.
- Encaje en GPU de consumo: no confirmado por el autor; con cuantizacion de 8 bits o inferior un 8B es desplegable en GPUs de consumo de gama alta con 16 GB o mas, pero este dato no aparece en la informacion disponible.
- Opciones de despliegue: no documentadas para este adaptador; al ser PEFT/LoRA sobre Qwen3-8B, se carga con `transformers` y `peft` segun el ejemplo de la model card, y teoricamente admite fusionar el adaptador en el modelo base para servirlo con otros motores, aunque no hay instrucciones ni pruebas publicadas.
- Latencia y throughput: no disponibles. El unico dato temporal publicado es el coste de entrenamiento (234 minutos en 4 nucleos de CPU).

## Comparativa con modelos similares
No hay benchmarks independientes publicados para estos adaptadores; la tabla recoge unicamente las cifras del autor de la serie.

| Adaptador | Modelo base | Limite (tokens) | Acierto sin entrenar | Acierto con adaptador | Licencia |
|---|---|---:|---:|---:|---|
| Qwen3-0.6B-GRPO-Addition-LoRA | Qwen3-0.6B | 48 | 22,8% | 100,0% | Apache 2.0 |
| Qwen3-1.7B-GRPO-Addition-LoRA | Qwen3-1.7B | 96 | 37,2% | 85,6% | Apache 2.0 |
| Qwen3-4B-GRPO-Addition-LoRA | Qwen3-4B | 160 | 33,6% | 98,4% | Apache 2.0 |
| Qwen3-8B-GRPO-Addition-LoRA | Qwen3-8B | 104 | 23,8% | 97,2% | Apache 2.0 |
| Qwen/Qwen3-8B (base, sin adaptador) | Qwen3-8B | 104 | 23,8% | 96,0% (a 256 tokens) | Apache 2.0 |

## Limitaciones y advertencias
- Alcance muy restringido: solo se ha entrenado y evaluado para sumas de dos digitos en ingles con el prompt de entrenamiento; no hay datos de generalizacion a otros enunciados, otros rangos numericos u otras operaciones.
- Riesgo de sobreajuste al formato: la recompensa premia que el ultimo `\boxed{}` contenga la suma, por lo que el modelo aprende a acortar y a cerrar con ese formato; fuera de ese patron no hay garantias.
- Errores aritmeticos residuales: de los 14 fallos del adaptador, 13 terminaron con suma incorrecta y 8 eran diferencias de 10 o 100 (acarreo perdido), lo que indica una debilidad concreta en el manejo de acarreos.
- Modo thinking no evaluado: el autor solo documenta el comportamiento en modo no-thinking; no hay resultados con etiquetas think.
- Idioma: la model card declara unicamente ingles; no hay evaluacion multilingue.
- Datos no verificados: las metricas estan marcadas como `verified: false` en el model-index y no existe evaluacion de terceros.
- Uso comercial: la licencia Apache 2.0 del adaptador lo permite, pero conviene revisar la licencia y condiciones del modelo base Qwen/Qwen3-8B antes de desplegar.
- Requiere el modelo base: el repositorio solo contiene el adaptador (0,2 GB); no es un modelo autonomo.
- Advertencia del autor: el trabajo no es un resultado de Qwen4 y los adaptadores Qwen4-35B-A3B aun no estaban entrenados en el momento de publicar.
- Sin traccion comunitaria: 0 descargas y 0 likes en el momento de consultar el repositorio, sin validacion externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fuchang33/Qwen3-8B-GRPO-Addition-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de evaluacion (carpeta `eval/`): https://huggingface.co/fuchang33/Qwen3-8B-GRPO-Addition-LoRA/blob/main/eval
- Fichero de prueba del limite (`eval/probe.json`): https://huggingface.co/fuchang33/Qwen3-8B-GRPO-Addition-LoRA/blob/main/eval/probe.json
- Grafica de precision en held-out: https://huggingface.co/fuchang33/Qwen3-8B-GRPO-Addition-LoRA/resolve/main/assets/heldout_accuracy.png
- Grafica de la serie: https://huggingface.co/fuchang33/Qwen3-8B-GRPO-Addition-LoRA/resolve/main/assets/series.png
- Codigo de GRPO utilizado (qwen4-reasoning-lab): https://github.com/Risingrode/qwen4-reasoning-lab
- Adaptador hermano Qwen3-0.6B: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA
- Adaptador hermano Qwen3-1.7B: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA
- Adaptador hermano Qwen3-4B: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA

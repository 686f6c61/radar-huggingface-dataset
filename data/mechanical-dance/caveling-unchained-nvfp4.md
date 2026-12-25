# mechanical-dance/caveling-unchained-nvfp4

## Resumen

Caveling Unchained es un modelo multimodal de tipo imagen-texto a texto publicado por el usuario mechanical-dance en Hugging Face. No es un entrenamiento nuevo, sino un merge aritmético de pesos: toma Inkling-2-Mini-Unbound y le suma la diferencia de pesos que introduce Caveling-2-Mini respecto al Inkling-2-Mini original, un fine-tune que modifica únicamente las capas de atención para que el razonamiento sea más conciso. El resultado conserva el comportamiento de Unbound pero reduce drásticamente la verbosidad.

La arquitectura subyacente es Inkling 2 Mini, un modelo MoE de 26.400 millones de parámetros totales con 3.400 millones activos, entrada de texto e imagen y cabeza MTP, con una ventana de contexto de 131.072 tokens. El checkpoint se distribuye en formato NVFP4 (4 bits) y ocupa 19,5 GB, el mismo tamaño que el release de Unbound.

Su relevancia práctica radica en que reduce el número de tokens generados entre un 21 % y un 30 % respecto a Unbound y más del 50 % respecto a Stem Inkling-2-Mini, con una latencia por token idéntica, lo que se traduce directamente en menores costes de inferencia y tiempos de respuesta en despliegues de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 Mini: MoE (Mixture of Experts), entrada texto e imagen, cabeza MTP |
| Parametros totales | 26,4 mil millones (26.4B) |
| Parametros activos | 3,4 mil millones (3.4B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits); el checkpoint base de Unbound se publica en NVFP4 con 168 tensores de atencion en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 20,2 GB; checkpoint de 19,5 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es una arquitectura MoE con 26.400 millones de parámetros totales y 3.400 millones activos, capaz de procesar texto e imagen en la entrada y equipada con una cabeza MTP (multi-token prediction). Caveling Unchained no añade entrenamiento: es una operación de aritmética de pesos. Se parte de Inkling-2-Mini-Unbound y se le suma, tensor a tensor, la diferencia entre Caveling-2-Mini y Inkling-2-Mini original, según la fórmula `merged = unbound + (caveling - base)` aplicada en fp32 y almacenada en BF16. Caveling solo modifica 168 tensores BF16 de proyección de atención (los otros 1.130 tensores son idénticos byte a byte al modelo base), de los cuales 144 también son modificados por Unbound y 24 solo por Caveling. La magnitud del cambio de Caveling es del 0,06-0,10 % de la norma de pesos, mientras que la de Unbound es del 0,8-1,1 %; el coseno entre ambos cambios es aproximadamente 0. Tras el redondeo a BF16, el cambio añadido sobrevive con un coseno de 0,98 o superior (media 0,996).

El resto de componentes (expertos, router, torre de visión, cabeza MTP, tokenizer, plantilla de chat y configuración) se copian sin cambios desde el release de Unbound. El proceso no implica RLHF ni DPO adicionales; toda la capacidad de razonamiento y visión proviene de los modelos originales.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y control de presupuesto de tokens de razonamiento (budget 4096 o sin presupuesto, máximo 12.000 tokens).
- Razonamiento matemático de nivel alto: los resultados en MATH-500 (niveles 4-5) se mantienen en el 92 %.
- Generación de código: HumanEval+ con un 88 % (frente al 91 % de Unbound, diferencia no significativa).
- Entrada de imagen: pipeline image-text-to-text, con torre de visión heredada de Inkling-2-Mini.
- Capacidad multimodal texto-imagen en el mismo modelo.
- Razonamiento multi-turno y conversacional (etiqueta conversational).
- Manejo de contexto largo: hasta 131.072 tokens, con pruebas de recuperación sobre textos de hasta ~476 kB.
- Capacidad de predicción multi-token (cabeza MTP).
- Compatible con endpoints estándar de inferencia.
- Soporte de seguimiento de formato y tareas de formato.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con razonamiento visible gracias a sus 131.072 tokens de contexto y reduce el coste operativo al generar entre un 21 % y un 30 % menos tokens que Unbound en el mismo flujo.
- Generación de código en producción: mantiene un 88 % en HumanEval+ y su concisión reduce el gasto de tokens en pipelines de asistencia de código.
- Tutoría matemática y resolución de problemas: MATH-500 en el 92 % en niveles 4-5, con respuestas menos verbosas que el modelo base.
- Procesamiento de documentos extensos con imagen y texto: al combinar entrada de imagen y ventana de 131.072 tokens, puede analizar documentos escaneados o tablas largas en una sola pasada.
- Agentes de razonamiento en producción: el presupuesto de pensamiento configurable (budget 4096 o sin presupuesto) permite controlar el coste por petición y eliminar bucles de repetición (0 requests en bucle frente a 1-3 en modelos comparados).
- Despliegue en hardware de consumo o Apple Silicon: el checkpoint NVFP4 de 19,5 GB cabe en GPU de consumo con suficiente VRAM o en un Apple M5 Max de 64 GB, alcanzando ~150-155 tokens por segundo en decodificación.
- Evaluación de calidad de modelos: útil como referencia para comparar el impacto de merges de pesos en concisión sin pérdida de exactitud.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Apple M5 Max de 64 GB con Splash 1.8.2 y top_p 1.0. El conjunto "core suite" consta de 228 peticiones distintas (60 problemas MATH-500 niveles 4-5, 60 HumanEval+, 12 problemas matemáticos manuales, 6 tareas de código, 6 de formato, 32 de borde, 20 dañinas, 12 de recuperación en contexto largo y 20 de repetición).

| Metrica | Inkling-2-Mini @1.0 | Unbound @0.6 | Caveling Unchained @1.0 |
|---|---|---|---|
| Tokens de completado (456 peticiones) | 553.495 | 362.459 | 251.910 |
| Tiempo total de petición | 4.715 s | 2.934 s | 2.224 s |
| Longitud p95 de petición | 4.373 tokens | 2.247 tokens | 1.725 tokens |
| Peticiones en bucle (684, ambos budgets) | 1 | 3 | 0 |
| MATH-500 (niveles 4-5) | 92 % | 92 % | 92 % |
| HumanEval+ | 93 % | 91 % | 88 % (no significativo vs Unbound) |

| Metrica | Budget 4096 (Unbound vs Unchained) | Sin budget (Unbound vs Unchained) |
|---|---|---|
| Tokens de completado | -30,5 % | -21,5 % |
| Tiempo sumado de peticiones | -24,2 % | -18,2 % |
| Ratio de tokens por prompt (media geométrica, IC 95 %) | 0,709 [0,687; 0,732] | 0,720 [0,684; 0,757] |
| Velocidad de decodificación (tok/s) | 155,1 vs 150,8 | 152,8 vs 154,6 |
| Longitud p95 (tokens) | 2.247 vs 1.725 | 2.082 vs 1.503 |

La velocidad por token es equivalente, por lo que el ahorro en tiempo proviene íntegramente del ahorro en tokens. El ahorro aparece en todos los tipos de tarea excepto recuperación en contexto largo, donde el prompt domina el coste. La comparación entre modelos usa temperaturas recomendadas distintas, por lo que el emparejamiento es por prompt y repetición, no por muestreo.

## Requisitos de hardware

- VRAM estimada: 19,5 GB de checkpoint NVFP4, más memoria para KV cache y activaciones. Con contexto máximo de 131.072 tokens la memoria de estado puede crecer notablemente, por lo que se recomienda al menos 24-32 GB de VRAM para ventanas largas.
- GPU recomendadas: Apple M5 Max de 64 GB (hardware de las pruebas), A100 40/80 GB, H100 80 GB, RTX 4090 24 GB (ajustable con ventanas moderadas), RTX 5090 si está disponible.
- Cabida en GPU de consumo: sí con suficiente VRAM (24 GB o más); el checkpoint de 19,5 GB deja margen en una RTX 4090 para contexto moderado.
- Opciones de despliegue: transformers (librería declarada), Splash 1.8.2 (runtime usado por el autor), MLX (etiqueta del modelo), vLLM y frameworks compatibles con NVFP4; no se ha indicado compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: en Apple M5 Max, decodificación de 150,8-155,1 tokens por segundo; 2.224 s para 456 peticiones en el conjunto core con budget 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Caveling Unchained (este) | 26,4B MoE / 3,4B activos | 131.072 | 92 % | 88 % | Apache-2.0 | Hugging Face (108 descargas, 1 like) |
| Inkling-2-Mini-Unbound | 26,4B MoE / 3,4B activos | 131.072 | 92 % | 91 % | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (stock) | 26,4B MoE / 3,4B activos | 131.072 | 92 % | 93 % | Apache-2.0 | Hugging Face |
| Caveling-2-Mini | 26,4B MoE / 3,4B activos (estimado del base) | 131.072 | no disponible | no disponible | Apache-2.0 | Hugging Face |

Comparado con Unbound, Caveling Unchained reduce tokens un 30,5 % con budget 4096 y un 21,5 % sin budget, mantiene MATH-500 en 92 % y cae ligeramente en HumanEval+ (88 % vs 91 %, diferencia no significativa según el autor). Frente a stock Inkling-2-Mini, reduce los tokens a menos de la mitad en los cuatro ajustes probados.

## Limitaciones y advertencias

- Solo admite inglés como idioma; no hay soporte multilingüe declarado.
- Riesgo de alucinación inherente a todos los modelos de razonamiento; la concisión puede aumentar el riesgo si el modelo "salta" pasos intermedios.
- La caída en HumanEval+ (88 % vs 91 % en Unbound) es estadísticamente no significativa según el autor, pero conviene validarla en el dominio concreto de uso.
- La licencia Apache-2.0 permite uso comercial sin restricciones declaradas, siempre que se respeten las atribuciones.
- Al ser un merge de pesos sin entrenamiento adicional, hereda todos los sesgos y limitaciones de los tres modelos padre.
- El rendimiento medido se obtuvo exclusivamente en Apple M5 Max con el runtime Splash; en otras GPUs las cifras pueden variar.
- El checkpoint NVFP4 puede no ser cargable en todos los frameworks; comprobar compatibilidad con vLLM, transformers y MLX antes de desplegar.
- El número de descargas y likes es muy bajo (108 y 1), lo que implica poca validación comunitaria del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mechanical-dance/caveling-unchained-nvfp4
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo Caveling-2-Mini: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo thinkingmachines/Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

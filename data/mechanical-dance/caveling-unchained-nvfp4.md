# mechanical-dance/caveling-unchained-nvfp4

## Resumen

Caveling Unchained es un modelo multimodal de tipo image-text-to-text obtenido mediante aritmetica de pesos (merge) a partir de tres modelos de la familia Inkling 2: Inkling-2-Mini (thinkingmachines), Inkling-2-Mini-Unbound (nokeepai) y Caveling-2-Mini (caveman-so). El autor, mechanical-dance, aplica el delta de Caveling-2-Mini sobre el checkpoint Unbound, de modo que el resultado hereda la verbosidad reducida de Caveling sin perder los cambios de Unbound. No hay entrenamiento nuevo: exactamente 168 tensores BF16 de proyecciones de atencion se modifican y el resto (expertos, router, torre de vision, cabeza MTP, tokenizer y config) se copia tal cual de Unbound.

La arquitectura subyacente es Inkling 2 Mini, un MoE de 26,4B parametros totales con 3,4B activos, entrada de texto e imagen y cabeza MTP (multi-token prediction). El checkpoint se distribuye en formato NVFP4 (19,5 GB) con un contexto de 131.072 tokens segun las pruebas del autor. Su relevancia practica es que reduce entre un 21,5% y un 30,5% los tokens de salida respecto a Unbound en el mismo conjunto de pruebas, manteniendo MATH-500 en 92% y con una ligera caida en HumanEval+ (88% frente a 91-93%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y cabeza MTP (Inkling 2 Mini) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | 131.072 tokens (segun pruebas del autor) |
| Tipos de cuantizacion | NVFP4 (checkpoint publicado); el autor indica que el merge se calcula en fp32 y se almacena en BF16 para los 168 tensores modificados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, NVFP4) |

## Arquitectura y entrenamiento

El modelo es un merge aritmetico, no un entrenamiento. La receta exacta documentada por el autor es `merged = unbound + (caveling - base)` aplicada sobre los 168 tensores BF16 de proyecciones de atencion que Caveling-2-Mini modifica respecto a Inkling-2-Mini, calculada en fp32 y almacenada en BF16. Caveling solo toca capas de atencion (168 tensores frente a los 1.130 restantes, que son identicos byte a byte a la base). Unbound modifica 144 de esos mismos tensores y deja 24 sin tocar; el cambio de Caveling relativo a la norma de los pesos es de aproximadamente 0,06-0,10%, mientras que el de Unbound es de 0,8-1,1%, y el coseno entre ambos cambios es cercano a 0 (casi ortogonales). Tras el redondeo a BF16, el cambio anadido sobrevive con un coseno de 0,98 o superior (media 0,996).

La arquitectura de base, Inkling 2 Mini, es un MoE de 26,4B parametros totales y 3,4B activos con capacidad de entrada de texto e imagen y una cabeza MTP para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en los modelos originales, ya que la informacion proporcionada no los incluye.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (la model card menciona presupuesto de tokens de razonamiento; se usan etiquetas think en la practica).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento matematico de nivel avanzado: MATH-500 niveles 4-5 con 92% de acierto.
- Generacion de codigo: HumanEval+ con 88% en la configuracion recomendada.
- Seguimiento de formato y tareas de instrucciones estructuradas (evaluadas en el conjunto de pruebas del autor).
- Recuperacion en contexto largo: probado con prompts de hasta aproximadamente 476 kB de texto.
- Razonamiento conciso: reduce tokens de salida entre un 21,5% y un 30,5% respecto a Unbound.
- Cabeza MTP para decodificacion especulativa (heredada de Inkling 2 Mini).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene 92% en MATH-500 niveles 4-5 con menos tokens de salida, lo que lo hace adecuado para tutoria o resolucion de problemas en produccion donde el coste por token importa.
- Generacion de codigo en pipelines de integracion: con 88% en HumanEval+ y respuestas mas cortas, encaja en tareas de autocompletado o generacion de tests donde la latencia y el coste de salida son criticos.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto con instrucciones textuales.
- Recuperacion en contexto largo: con 131.072 tokens de contexto, es util para resumir o responder preguntas sobre contratos, informes o bases de codigo extensas.
- Agentes conversacionales con presupuesto de razonamiento: el control de presupuesto de tokens de pensamiento permite limitar el coste en conversaciones multi-turno.
- Evaluacion de modelos y benchmarking: sirve como referencia para estudiar el efecto de merges de pesos sobre la verbosidad y la calidad en modelos MoE.
- Despliegue en hardware Apple Silicon: el autor lo probo con el runtime Splash 1.8.2 en un Apple M5 Max de 64 GB, con velocidades de decodificacion de 150-155 tok/s.

## Benchmarks y rendimiento

Resultados del autor en Apple M5 Max (64 GB), runtime Splash 1.8.2, mismo conjunto de 228 peticiones (60 MATH-500 niveles 4-5, 60 HumanEval+, 12 problemas de matematicas manuales, 6 tareas de codigo, 6 de formato, 32 prompts limite, 20 daninos, 12 de recuperacion en contexto largo y 20 disenados para provocar repeticion):

| Metrica | Inkling-2-Mini @1.0 | Unbound @0.6 | Caveling Unchained @1.0 |
|---|---:|---:|---:|
| Tokens de salida (456 peticiones) | 553.495 | 362.459 | 251.910 |
| Tiempo total de peticiones | 4715 s | 2934 s | 2224 s |
| Percentil 95 de longitud de peticion | 4.373 tokens | 2.247 tokens | 1.725 tokens |
| Peticiones en bucle (684) | 1 | 3 | 0 |
| MATH-500 (niveles 4-5) | 92% | 92% | 92% |
| HumanEval+ | 93% | 91% | 88% |

| Comparacion | Presupuesto 4096 | Sin presupuesto |
|---|---:|---:|
| Tokens, Unbound @0.6 | 362.459 | 178.086 |
| Tokens, Unchained @1.0 | 251.910 (-30,5%) | 139.723 (-21,5%) |
| Tiempo sumado | 2934 s vs 2224 s (-24,2%) | 1627 s vs 1332 s (-18,2%) |
| Ratio de tokens por prompt (media geometrica, IC 95%) | 0,709 [0,687; 0,732] | 0,720 [0,684; 0,757] |
| Velocidad de decodificacion (tok/s) | 155,1 vs 150,8 | 152,8 vs 154,6 |
| Percentil 95 de longitud (tokens) | 2.247 vs 1.725 | 2.082 vs 1.503 |

Frente a Inkling-2-Mini stock, Caveling Unchained escribe la mitad o menos de tokens en las cuatro configuraciones probadas. La velocidad por token es practicamente identica, por lo que el ahorro de tiempo equivale al ahorro de tokens. El ahorro se observa en todos los tipos de tarea salvo la recuperacion en contexto largo, donde el prompt domina y la respuesta es muy corta.

## Requisitos de hardware

- VRAM estimada: el checkpoint NVFP4 ocupa 19,5 GB en disco, por lo que la inferencia requiere al menos unos 20-24 GB de memoria efectiva (no confirmado en la informacion proporcionada).
- GPU recomendadas: no disponible de forma explicita; el autor solo documenta pruebas en Apple M5 Max con 64 GB de memoria unificada.
- Cabe en GPU de consumo: no disponible; el tamano del checkpoint (19,5 GB) sugiere que no cabe en GPUs de 16 GB y seria ajustado en modelos de 24 GB.
- Opciones de despliegue: transformers (libreria declarada), runtime Splash 1.8.2 (usado por el autor), MLX (etiqueta presente en el modelo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 150,8-155,1 tok/s de decodificacion en Apple M5 Max con Splash 1.8.2; tiempo total de 2224 s para 456 peticiones con presupuesto de 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (4-5) | HumanEval+ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Caveling Unchained (NVFP4) | 26,4B MoE / 3,4B activos | 131.072 | 92% | 88% | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (stock) | 26,4B MoE / 3,4B activos | 131.072 (asumido) | 92% | 93% | Apache-2.0 | Hugging Face |
| Inkling-2-Mini-Unbound | 26,4B MoE / 3,4B activos | 131.072 (asumido) | 92% | 91% | Apache-2.0 | Hugging Face |
| Caveling-2-Mini | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

Los tres modelos de la familia comparten arquitectura y licencia; la diferencia principal es la verbosidad (Caveling Unchained genera entre un 21,5% y un 30,5% menos tokens que Unbound) a costa de una caida de 3-5 puntos en HumanEval+.

## Limitaciones y advertencias

- La caida en HumanEval+ (88% frente a 93% de la base) es estadisticamente significativa frente al stock (p = 0,04) pero no frente a Unbound (p = 0,22); debe considerarse en tareas de codigo sensibles a la precision.
- El modelo solo declara soporte de ingles; no hay datos de rendimiento multilingue.
- Es un merge aritmetico sin entrenamiento nuevo: los cambios de comportamiento dependen de la ortogonalidad de los deltas y pueden no generalizar fuera de las tareas evaluadas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se apoya en tres modelos base cuyas condiciones deben verificarse individualmente.
- El checkpoint NVFP4 puede requerir hardware o runtimes con soporte especifico de ese formato (el autor uso Splash y menciona MLX); no se garantiza compatibilidad con todos los backends.
- El contexto de 131.072 tokens esta documentado "segun pruebas del autor", no como especificacion oficial del modelo base.
- El modelo tiene muy pocas descargas (22) y ningun like en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mechanical-dance/caveling-unchained-nvfp4
- Modelo base Inkling-2-Mini-Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base Caveling-2-Mini: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

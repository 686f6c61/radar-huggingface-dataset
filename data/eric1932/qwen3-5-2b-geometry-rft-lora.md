# Eric1932/Qwen3.5-2B-geometry-rft-lora

## Resumen

Qwen3.5-2B-geometry-rft-lora es un adaptador LoRA publicado por Eric1932 sobre el modelo base Qwen/Qwen3.5-2B, orientado a preguntas de geometria con entrada imagen-texto (pipeline image-text-to-text). El autor lo entrena mediante rejection-sampling fine-tuning para que el modelo complete sus soluciones paso a paso en lugar de agotar el limite de 1024 tokens sin llegar a escribir la linea final de respuesta.

El adaptador no anade conocimiento nuevo: se ha entrenado con soluciones cortas y correctas generadas por el propio modelo base, de modo que aprende a ser mas conciso. En MathVista testmini la mejora global es de +1.3 puntos (68.7% a 70.0%), estadisticamente indistinguible de cero (p = 0.35); el unico efecto claro se observa en el subconjunto de geometria (+10.1 puntos, p = 0.0055), donde una simple frase anadida al prompt sin entrenamiento ya consigue dos tercios de esa ganancia.

El propio autor lo presenta explicitamente como un proyecto de aprendizaje publicado con todas sus cifras y advierte de que no es un modelo para elegir por precision: tres categorias de MathVista pierden unos 4 puntos y la precision entre respuestas finalizadas baja de 82.8% a 76.4%. Su relevancia es metodologica, como ejemplo transparente de evaluacion con controles y tests pareados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8, alpha 16) sobre las proyecciones de atencion de las 24 capas del modelo de lenguaje de Qwen3.5-2B; modelo base de tipo transformer multimodal (imagen-texto) |
| Parametros totales | no disponible (el adaptador deja 0.0 GB en el repositorio; el modelo base Qwen3.5-2B no detalla parametros en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan `max_new_tokens=1024` de generacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (adaptador LoRA para el ecosistema de Hugging Face; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 8 y alpha 16 aplicado sobre las proyecciones de atencion (`self_attn.q_proj`, entre otras) de las 24 capas del modelo de lenguaje de Qwen3.5-2B. El modelo base es multimodal y recibe imagenes y texto, lo que permite abordar preguntas de geometria que incluyen figuras.

El entrenamiento emplea rejection-sampling fine-tuning: el modelo base respondio 1500 preguntas de geometria con una frase de pista anadida al prompt ("Keep it short: at most 6 brief steps, and do not re-check your work."). Se conservaron 615 muestras que cumplian cuatro criterios simultaneos: respuesta correcta, longitud maxima de 400 tokens, formato requerido y ausencia de retrocesos o re-comprobaciones. Los prompts de entrenamiento no incluyen la pista. En dos rondas adicionales con preguntas mas dificiles (823 y 739 muestras) los adaptadores obtenidos puntuaron 64.7% y 63.3% en las 300 preguntas de geometria reservadas, sin diferencia apreciable frente a esta primera ronda (p > 0.6).

## Capacidades

- Generacion de texto e imagen-texto orientada a la resolucion de problemas de geometria con figuras.
- Razonamiento matematico paso a paso con salida en el formato de linea final `Answer: X`.
- Mayor tasa de finalizacion de respuestas: reduce las respuestas que alcanzan el limite de 1024 tokens de 171 a 84 sobre MathVista testmini.
- Soluciones mas concisas sin instrucciones explicitas: la longitud mediana de las respuestas finalizadas es de 146 tokens frente a 258 en el modelo base.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial de modo pensamiento: no disponible; las evaluaciones se realizaron con el thinking desactivado.

## Casos de uso

- Prototipado de tutoria automatica de geometria: el adaptador reduce el numero de respuestas truncadas en ejercicios con figura, de modo que un bot educativo puede devolver una solucion completa en lugar de un texto cortado, siempre que se acepte su menor precision entre respuestas finalizadas.
- Investigacion sobre rejection-sampling fine-tuning: como referencia reproducible con codigo, controles y tests estadisticos publicados, sirve para estudiar como destilar el propio modelo base en respuestas mas cortas.
- Ajuste de formato de salida en modelos pequenos: el adaptador demuestra un patron para forzar una linea final de respuesta extraible por reglas sin necesidad de un juez LLM, aplicable a pipelines de evaluacion automatica.
- Estudio de calibracion entre dominios: el contraste entre +21.7 puntos en preguntas de geometria reservadas y +1.3 puntos en MathVista permite analizar por que una mejora de finalizacion no transfiere a otros conjuntos.
- Analisis de sensibilidad numerica en inferencia: el caso expone que el mismo modelo base con identico codigo puntua 66.7% en Apple MPS y 68.7% en CUDA (p = 0.042, unos 80 cambios de respuesta), lo que lo convierte en una referencia para auditorias de reproducibilidad en decodificacion codiciosa.
- Pruebas comparativas prompt-only frente a adaptadores: resulta util en experimentos que intenten separar la contribucion de un LoRA del efecto de una instruccion de formato en el prompt, ya que publica ambas mediciones con tests de McNemar.

## Benchmarks y rendimiento

Todas las cifras proceden de MathVista testmini (1000 preguntas), decodificacion codiciosa, `max_new_tokens=1024`, thinking desactivado, extracion por regla de la linea final y sin juez LLM. Mediciones realizadas en una Colab con RTX PRO 6000 Blackwell (CUDA).

| Metrica | Base | Base + pista | Adaptador (sin pista) |
|---|---|---|---|
| Global (1000) | 68.7% (687) | 68.0% (680) | 70.0% (700) |
| Resolucion de problemas de geometria (208) | 57.2% (119) | 63.9% (133) | 67.3% (140) |
| Respuestas que alcanzan el limite de tokens | 171 | 105 | 84 |
| Precision entre las respuestas finalizadas | 82.8% | 76.0% | 76.4% |
| Longitud mediana de la respuesta finalizada (tokens) | 258 | 146 | 146 |

Comparacion pareada (test exacto de McNemar, por pregunta):

| Antes -> despues | Subconjunto | bien->bien | bien->mal | mal->bien | mal->mal | p |
|---|---|---|---|---|---|---|
| Base -> adaptador | todas | 611 | 76 | 89 | 224 | 0.35 |
| Base -> adaptador | geometria | 103 | 16 | 37 | 52 | 0.0055 |
| Base + pista -> adaptador | todas | 621 | 59 | 79 | 241 | 0.11 |
| Base + pista -> adaptador | geometria | 120 | 13 | 20 | 55 | 0.30 |
| Base -> base + pista | todas | 608 | 79 | 72 | 241 | 0.63 |
| Base -> base + pista | geometria | 106 | 13 | 27 | 62 | 0.039 |

Desglose por categoria (adaptador menos base):

| Categoria | Base | Base + pista | Adaptador | Adaptador - base |
|---|---|---|---|---|
| Figure QA (269) | 75.1 | 77.0 | 77.3 | +2.2 |
| Geometry problem solving (208) | 57.2 | 63.9 | 67.3 | +10.1 |
| Math word problem (186) | 84.4 | 77.4 | 79.6 | -4.8 |
| Textbook QA (158) | 67.7 | 68.4 | 67.1 | -0.6 |
| Visual QA (179) | 57.0 | 49.2 | 54.8 | -2.2 |
| Algebraic reasoning (281) | 61.6 | 64.8 | 67.6 | +6.0 |
| Arithmetic reasoning (353) | 67.4 | 62.3 | 66.6 | -0.8 |
| Geometry reasoning (239) | 59.0 | 64.0 | 67.0 | +8.0 |
| Logical reasoning (37) | 13.5 | 24.3 | 29.7 | +16.2 |
| Numeric commonsense (144) | 47.2 | 37.5 | 43.1 | -4.1 |
| Scientific reasoning (122) | 63.9 | 68.9 | 68.0 | +4.1 |
| Statistical reasoning (301) | 88.0 | 87.4 | 87.7 | -0.3 |
| Multiple choice (540) | 68.5 | 71.5 | 74.4 | +5.9 |
| Free-form answer (460) | 68.9 | 63.9 | 64.8 | -4.1 |

Preguntas de geometria reservadas (300, misma fuente que los datos de entrenamiento):

| | Base | Base + pista | Adaptador |
|---|---|---|---|
| Precision | 43.3% | 59.0% | 65.0% |
| Respuestas que alcanzan el limite de tokens | 158 | 102 | 75 |

Divergencia por hardware en el modelo base (mismo codigo y pesos):

| | Mac (MPS) | Colab (CUDA) | bien->mal | mal->bien | p |
|---|---|---|---|---|---|
| Base | 66.7% | 68.7% | 34 | 54 | 0.042 |
| Base + pista | 68.0% | 68.0% | 39 | 39 | 1.0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0.0 GB y es un adaptador LoRA, por lo que los requisitos de memoria los determina el modelo base Qwen3.5-2B; con pesos en bf16 y un modelo multimodal de pocos miles de millones de parametros, el consumo queda en el rango de una GPU de consumo con memoria holgada, aunque la cifra exacta no consta en la informacion disponible.
- GPU recomendadas: toda la evaluacion se realizo en una RTX PRO 6000 Blackwell en Colab (CUDA). El autor tambien reporta resultados en Apple MPS (Mac), ambientes ambos compatibles con el adaptador.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 2B, el despliegue en GPU de consumo es viable en terminos de tamano, pero no hay mediciones de latencia ni de memoria publicadas.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el adaptador se distribuye en formato PEFT/LoRA sobre Qwen/Qwen3.5-2B y las pruebas se hicieron con un script propio de generacion.
- Latencia y throughput: no disponibles. El unico dato operativo indirecto es que se evaluo una pregunta cada vez, en decodificacion codiciosa, con `max_new_tokens=1024`.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | MathVista testmini | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B (base) | Modelo multimodal completo | no disponible (2B por nombre) | no disponible | 68.7% | no disponible en la informacion proporcionada | Hugging Face |
| Eric1932/Qwen3.5-2B-geometry-rft-lora | Adaptador LoRA sobre el anterior | no disponible (repo 0.0 GB) | no disponible | 70.0% (global), 67.3% en geometria | Apache 2.0 | Hugging Face |
| Base + pista en el prompt (sin entrenamiento) | Control | no aplica | no disponible | 68.0% (global), 63.9% en geometria | no aplica | no aplica |
| Otros modelos de la misma categoria | Alternativas de razonamiento multimodal de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La mejora global en MathVista testmini (+1.3 puntos, p = 0.35) no es estadisticamente distinguible de cero; el unico efecto significativo es el del subconjunto de geometria (p = 0.0055).
- Frente al control sin entrenamiento (pista en el prompt), el adaptador supera en ambas filas pero ninguna diferencia es significativa; una frase en el prompt ya consigue 6.7 de los 10.1 puntos de mejora en geometria.
- La precision entre respuestas finalizadas empeora: 82.8% en base frente a 76.4% en el adaptador. El modelo completa mas respuestas, pero comete mas errores en las que completa.
- Regresiones por categoria: Math word problem -4.8, Numeric commonsense -4.1, Free-form answer -4.1, Visual QA -2.2, Textbook QA -0.6, Arithmetic reasoning -0.8, Statistical reasoning -0.3.
- La gran ganancia en las 300 preguntas de geometria reservadas (+21.7 puntos) no transfiere a MathVista; ademas el modelo base agota el limite de tokens en mas de la mitad de esas preguntas, frente al 17% en MathVista.
- Inestabilidad por hardware: el mismo modelo base obtiene 66.7% en Apple MPS y 68.7% en CUDA con codigo y pesos identicos (p = 0.042, unos 80 cambios de respuesta), atribuido a diferencias de punto flotante amplificadas token a token en decodificacion codiciosa. La causa no se ha investigado y las cifras no deben compararse con mediciones de otra maquina, incluida la del 66.7%.
- La evaluacion no usa juez LLM y extrae la respuesta por regla de una linea final `Answer: X`; una respuesta que agota el limite de tokens cuenta como incorrecta salvo que haya escrito ya la linea final.
- El adaptador no anade conocimiento nuevo: solo modifica el estilo y la concision de las soluciones.
- Idioma limitado al ingles segun la model card; el resto de idiomas de Qwen3.5-2B no han sido evaluados con este adaptador.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado especificamente; el aumento de respuestas finalizadas reduce el numero de truncamientos pero no garantiza correccion.
- Licencia Apache 2.0 con 0 descargas y 0 me gusta en el momento de la consulta; el autor recomienda no elegir este modelo por precision.
- Para uso en produccion conviene fijar el hardware de inferencia y validar el subconjunto de geometria con pruebas pareadas propias, dado el ruido numerico observado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eric1932/Qwen3.5-2B-geometry-rft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Referencias citadas en los tags (identificadores arXiv, sin URL detallada en la informacion disponible): arxiv:2605.23872, arxiv:2608.11233, arxiv:2511.07384, arxiv:2510.07358, arxiv:2610.22075
- Repositorios, blogs o demos adicionales: no disponibles en la informacion proporcionada.

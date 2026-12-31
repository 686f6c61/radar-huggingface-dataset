# amayuelas/Qwen3.5-4B-MatRL-MT-RL-Argon

## Resumen

Qwen3.5-4B-MatRL-MT-RL-Argon es un ajuste fino de Qwen3.5-4B orientado a agentes de descubrimiento de materiales inorganicos, publicado por el usuario amayuelas. El modelo se inicializa desde el checkpoint SFT `amayuelas/Qwen3.5-4B-MatRL-MT-SFT-Argon` y aplica un entrenamiento de refuerzo multi-turno con algorítmica tipo GRPO sobre el entorno `matrl-multiturn`, donde el agente recupera materiales conocidos, propone candidatos en representacion de Wyckoff, comprueba novedad, evalua estabilidad con potenciales interatomicos y presenta la estructura final.

Su relevancia radica en que demuestra un flujo agentico de descubrimiento de cristales con modelos abiertos de 4.500 millones de parametros: parte del modelo base sin ajuste solo envía estructuras en el 32,6 % de los episodios, mientras que esta variante alcanza el 94,1 % en el conjunto en dominio y el 95,6 % fuera de dominio, con tasas de estructuras estables, unicas y novedosas (S.U.N.) bajo el criterio eSEN de hasta el 29,5 % / 27,9 %. El modelo tiene 4.539.265.536 parametros, ventana de 40.960 tokens durante el entrenamiento y licencia Apache 2.0, lo que facilita su uso comercial e investigador.

Es, por tanto, un modelo especializado y no de proposito general: sin las herramientas del entorno no se espera que sea util. Su interes para desarrolladores e investigadores es servir como referencia reproducible de RL multi-turno aplicado a ciencia de materiales y como componente en pipelines agenticos que combinan recuperacion, simulacion y validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con canal nativo de razonamiento; no disponible el detalle de capas y dimensiones |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens en entrenamiento, hasta 4.096 tokens por respuesta; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se enumeran variantes GGUF o AWQ) |
| Idiomas soportados | No disponible (no se declaran idiomas en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 9,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B: un transformer de 4.539.265.536 parametros con canal nativo de razonamiento que se preserva a lo largo de las llamadas a herramientas. El entrenamiento parte del checkpoint `amayuelas/Qwen3.5-4B-MatRL-MT-SFT-Argon`, obtenido con datos SFT generados con Gemini 4 Argon, y aplica una fase de refuerzo con algoritmo tipo GRPO, ventaja centrada en la media, 8 prompts por 16 episodios en cada paso, 300 pasos, optimizador AdamW con learning rate 1e-6 y estado del optimizador en fp32. La muestra se toma con temperatura 1,15 y cada episodio consta de 10 turnos y 8 evaluaciones de estabilidad.

Los prompts de entrenamiento se reparten en un 50 % de conjuntos de elementos, 20 % de formulas, 10 % sin restriccion, 10 % de band gap y 10 % de modulo de volumen. La recompensa combina validez, novedad, estabilidad tras relajacion con EquFlashV2, credito compartido entre estructuras repetidas dentro del grupo, diversidad del grupo, cumplimiento de objetivos de propiedades y presentacion final. Respecto a la variante entrenada con datos Gemini 3.1 Pro se introducen dos cambios: el termino de estabilidad usa el peor de los valores de energia sobre la envolvente (hull) de EquFlashV2 y Orb-v3, y el credito de descubrimiento se reduce a la mitad para estructuras situadas entre 0 y 0,1 eV/atomo por encima de la envolvente. El entrenamiento se realizo con `prime-rl`.

## Capacidades

- Generacion de texto dentro de un bucle agentico de descubrimiento de materiales inorganicos.
- Uso de herramientas especificas del entorno `matrl-multiturn`: `retrieve_materials`, `propose_structure`, `substitute_element`, `check_novelty`, `evaluate_structure`, `predict_band_gap`, `calculate_bulk_modulus` y `submit`.
- Propuesta de estructuras cristalinas en representacion de Wyckoff.
- Razonamiento multi-turno de hasta 10 turnos y 8 evaluaciones de estabilidad por episodio.
- Mantenimiento del canal nativo de razonamiento (etiquetas think) entre llamadas a herramientas, siempre que se deje activado.
- Prediccion de propiedades mediante modelos sustitutos durante el episodio: band gap y modulo de volumen.
- Soporte de interfaces compatibles con endpoints de Hugging Face y despliegue con vLLM usando parser de razonamiento `qwen3` y parser de tool calling `qwen3_coder`.
- Capacidades multimodales: los tags del Hub incluyen `image-text-to-text` y el repo incluye configuraciones de procesador de imagen y video, pero la model card no describe tareas de vision; la evaluacion publicada es solo de texto y herramientas.

## Casos de uso

- Descubrimiento de cristales inorganicos novedosos: el agente recupera materiales de referencia de Materials Project, propone candidatos en representacion de Wyckoff y los valida con `check_novelty` y `evaluate_structure` antes de enviarlos; en el conjunto fuera de dominio alcanza una tasa S.U.N. del 27,9 % bajo eSEN con E_hull < 0,1.
- Generacion condicionada por composicion: con prompts del tipo conjunto de elementos o formula, el modelo produce estructuras candidatas y las relaja hasta 500 pasos (fmax 0,02), lo que resulta adecuado para explorar familias quimicas concretas.
- Cribado de estabilidad en pipelines de alto rendimiento: al integrar el modelo en un flujo con EquFlashV2, Orb-v3 y evaluacion frente a la envolvente de Materials Project, se obtiene una primera pasada de filtrado antes de lanzar calculos DFT.
- Optimizacion de propiedades electronicas y mecanicas: los prompts de band gap y modulo de volumen permiten al agente iterar sustituciones de elementos con `substitute_element` y `predict_band_gap` hasta cumplir un objetivo.
- Generacion no condicionada para exploracion abierta: con 10.000 muestras sin restricciones, el 45,9 % resultan estables y el 5,5 % son S.U.N., util para generar candidatos diversos antes de pasar a un filtro mas estricto.
- Investigacion sobre RL multi-turno: el modelo y su configuracion (GRPO, 10 turnos, 8 evaluaciones, recompensa con credito compartido y diversidad de grupo) sirven de base reproducible para estudiar recompensas y algoritmos en entornos con herramientas.
- Agente integrado en asistentes de laboratorio o herramientas de quimica computacional: via vLLM con tool calling activado, el modelo puede actuar como planificador que decide que recuperar, que proponer y cuando enviar, dejando la ejecucion fisica de simulaciones a servicios externos.
- Evaluacion comparativa de modelos cientificos: el protocolo publicado (100 prompts por 8 episodios, relajacion de hasta 500 pasos, doble juez Orb-v3 y eSEN) permite medir modelos candidatos con una metrica S.U.N. bien definida.

## Benchmarks y rendimiento

Tasa S.U.N. (estable, unica y novedosa) en porcentaje, expresada como en dominio / fuera de dominio. Los conjuntos en dominio provienen del split de validacion de MP-20 y los fuera de dominio de WBM; 100 prompts por 8 episodios, 800 por tarea. Las estructuras se relajan hasta 500 pasos (fmax 0,02) y se puntuan frente a la envolvente de Materials Project. La columna "consensus" exige que tanto Orb-v3 como eSEN declaren estable la estructura.

| Modelo | Enviadas | Consensus, E_hull <= 0 | Consensus, E_hull < 0,1 | eSEN, E_hull <= 0 | eSEN, E_hull < 0,1 |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-4B (base) | 32,6 / 31,1 | 0,0 / 0,1 | 1,6 / 1,2 | 0,6 / 0,2 | 2,9 / 1,9 |
| SFT | 94,0 / 95,2 | 2,0 / 3,6 | 11,4 / 11,5 | 3,0 / 4,2 | 15,4 / 14,2 |
| SFT + RL | 99,4 / 99,8 | 2,8 / 5,4 | 20,5 / 20,1 | 3,9 / 6,9 | 24,4 / 23,0 |
| SFT, datos Argon | 89,8 / 90,5 | 4,1 / 6,1 | 23,5 / 20,5 | 4,9 / 7,1 | 27,1 / 23,9 |
| SFT + RL, datos Argon | 94,1 / 95,6 | 4,4 / 7,1 | 25,9 / 25,0 | 5,1 / 8,1 | 29,5 / 27,9 |

Nota de comparacion: Orb-v3 formo parte de la recompensa del modelo RL con datos Argon, por lo que para ese modelo solo las columnas eSEN son estrictamente fuera de muestra; para el resto, ambos jueces lo son.

Resultados adicionales con 10.000 muestras no condicionadas (juez eSEN, E_hull <= 0, novedad frente a MP-20): 45,9 % de estructuras estables y 5,5 % S.U.N. La model card atribuye la diferencia frente a las tareas condicionadas a que sin restriccion en el prompt el agente repite estructuras con frecuencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra en la informacion disponible. Como referencia de pesos, el repositorio ocupa 9,1 GB en safetensors (4.539.265.536 parametros); en bf16/fp16 los pesos rondan los 9 GB, y con cuantizacion de 8 bits o 4 bits se reduciria aproximadamente a la mitad o a un cuarto, respectivamente, aunque no se distribuyen cuantizaciones oficiales.
- El despliegue recomendado en la model card usa `vllm serve` con `--max-model-len 32768`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- GPU recomendadas: no disponible. La model card no especifica modelos de GPU; por tamano, cabria en tarjetas de gama profesional (A100, H100) con amplio margen y en GPUs de consumo con 16-24 GB si se usa cuantizacion, pero no hay datos publicados que lo confirmen.
- Persistencia de la configuración de procesador de imagen y video: el autor indica que es necesaria para esta clase de modelo en vLLM incluso en servicio solo de texto.
- Latencia y throughput estimados: no disponibles.
- Opciones de despliegue adicionales (llama.cpp, Ollama, TGI): no se documentan en la informacion disponible; el formato publicado es safetensors con la libreria transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa S.U.N. relevante (eSEN, E_hull < 0,1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-MatRL-MT-RL-Argon (este modelo) | 4,54 B | 40.960 tokens en entrenamiento; 32.768 en el ejemplo de vLLM | 29,5 / 27,9 | apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la ficha |
| Qwen3.5-4B (base) | Familia Qwen3.5-4B (no disponible el detalle) | No disponible | 2,9 / 1,9 | No disponible en esta ficha | Hugging Face |
| Qwen3.5-4B-MatRL-MT-RL (datos Gemini 3.1 Pro) | 4,54 B (misma familia) | 40.960 tokens | 24,4 / 23,0 | apache-2.0 | Hugging Face |
| Qwen3.5-4B-MatRL-MT-SFT-Argon | 4,54 B (misma familia) | 40.960 tokens | 27,1 / 23,9 | apache-2.0 | Hugging Face |

La diferencia entre la variante RL con datos Argon y la variante RL con datos Gemini 3.1 Pro es de 5,1 puntos en el caso eSEN con E_hull < 0,1 (29,5 frente a 24,4 en dominio). No hay modelos comparables de otros autores en la informacion disponible.

## Limitaciones y advertencias

- La estabilidad se estima con potenciales interatomicos entrenados por aprendizaje automatico, no con DFT: los resultados deben tratarse como candidatos a verificar, no como materiales confirmados.
- Las predicciones de propiedades durante el episodio provienen de modelos sustitutos, con el error asociado a los mismos.
- El modelo se entreno con celdas de 20 atomos como maximo; no se ha validado en celdas mayores.
- Orb-v3 formo parte de la recompensa de esta variante, por lo que las metricas con doble juez (consensus) no son completamente fuera de muestra para ella; el autor recomienda usar las columnas eSEN.
- Sin las herramientas del entorno `matrl-multiturn` y el prompt de sistema no se espera que el modelo sea util; no es un generador de proposito general.
- Debe mantenerse activado el modo de pensamiento: el razonamiento se entrena en el canal nativo de etiquetas think y se conserva entre llamadas a herramientas; `enable_thinking=false` lo desactiva.
- En generacion no condicionada el agente tiende a repetir estructuras: solo el 5,5 % de 10.000 muestras son S.U.N., frente al 45,9 % de estabilidad.
- Sesgos conocidos e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y de atribucion del modelo base y de los checkpoints intermedios.
- El repositorio tiene 0 descargas y 0 likes y se creo el 31 de diciembre de 2026, por lo que no existe aun validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-RL-Argon
- Checkpoint base (SFT con datos Argon): https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-SFT-Argon
- Variante SFT con datos Gemini 3.1 Pro: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-SFT
- Variante RL con datos Gemini 3.1 Pro: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-RL
- Entorno y codigo del proyecto: https://github.com/amayuelas/mat-rl
- Framework de entrenamiento: https://github.com/PrimeIntellect-ai/prime-rl

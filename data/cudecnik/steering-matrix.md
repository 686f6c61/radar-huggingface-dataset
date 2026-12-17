# Cudecnik/steering-matrix

## Resumen

Steering Matrix es un repositorio paraguas publicado por el usuario Cudecnik que recopila y documenta vectores de direccion (steering vectors y control vectors) aplicados mediante activation steering sobre cuatro modelos base: Qwen3.8-Flash-Next, Inkling-2-Mini, Qwen3.8-27B y Raon-1-mini. No se distribuyen pesos de modelo en ningun punto del repositorio: los vectores se suman a las senales internas del modelo en tiempo de ejecucion y se desactivan con escala cero, de modo que la escala 0 es identica bit a bit a no cargar ningun vector.

El trabajo evalua experimentalmente ejes de control como verbosidad, holisticidad, autonomia, creatividad, duda, cambio de idioma y rechazo, midiendo la ventana de dosis segura, el efecto observable dentro de esa ventana y el punto en el que el modelo se rompe. Los resultados se presentan como tablas numericas (por ejemplo, con una dosis relativa de ±0,03 en el eje de verbosidad la respuesta mediana pasa de 224 a 84 y 448 tokens con una correlacion de Spearman de 0,964) y se acompanan de resultados negativos explicitos.

Es relevante ahora porque propone una alternativa ligera y reversible al fine-tuning para modificar el comportamiento de un modelo en produccion: sin cambios en los pesos, con un coste de contexto nulo y una penalizacion de velocidad de decodificacion declarada de entre el 1,4 % y el 3,3 %. El repositorio incluye documentacion, pares de calibracion y una guia paso a paso para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: es un conjunto de vectores de direccion (steering/control vectors) aplicados sobre las activaciones internas de modelos transformer |
| Parametros totales | No disponible (no se publican pesos; los vectores son matrices de vectores, no modelos) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (depende del modelo base sobre el que se aplique) |
| Tipos de cuantizacion | Compatible con cualquier cuantizacion del modelo base, segun la model card |
| Idiomas soportados | Ingles (etiqueta `en`); incluye un eje de cambio de idioma que induce respuestas en aleman |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (los vectores se distribuyen como matrices de vectores en cinco model cards; no hay pesos de modelo) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo de lenguaje, sino que construye y calibra vectores de direccion en el espacio de activaciones de cuatro modelos base: Qwen3.8-Flash-Next, Inkling-2-Mini, Qwen3.8-27B y Raon-1-mini. Cada vector se suma a las senales internas del modelo en tiempo de inferencia con un coeficiente o escala ajustable, de forma que el efecto es reversible y verificable (checksum, forma del tensor, escala 0 equivalente a no cargar nada).

El trabajo se apoya en la literatura de activation steering y control vectors, con referencias a los articulos arXiv 2308.10248, 2312.06681 y 2406.11717. La metodologia incluye calibracion de dosis por modelo, cuantizacion y motor de inferencia, evaluacion por rúbrica, comparaciones por pares y conteo de respuestas rotas sobre conjuntos de 25 muestras. El autor advierte explicitamente de que los conjuntos son pequenos y de que las dosis no son comparables entre modelos.

## Capacidades

- Modificacion de la forma de la respuesta (longitud, idioma, registro) sin alterar los pesos del modelo.
- Eje de verbosidad: comprime o estira la longitud de la respuesta; en Inkling-2-Mini la mediana pasa de 224 a 84 y 448 tokens dentro de la ventana segura ±0,03.
- Eje holistico: mejora la puntuacion por rúbrica (+0,71 y +1,00) y la comparacion por pares (40/56 y 42/49) en Inkling-2-Mini.
- Eje de autonomia: correlacion coseno de +0,43 con el vector de verbosidad; la variante sin componente de longitud sigue desplazando la longitud.
- Eje de creatividad: tasa de acierto de 0,60 a 0,64, sin mejora declarada.
- Eje de duda: incrementa las llamadas de 5,08 a 6,12 por episodio, con caida de precision de 0,76 a 0,44.
- Eje de cambio de idioma: con dosis +0,03 (c = 0,583) en Inkling-2-Mini, 24 de 25 respuestas pasan a aleman; con +0,015, 1 de 25.
- Eje de rechazo: la proyeccion elimina el rechazo sin necesidad de un conjunto de pesos separado.
- Combinacion de vectores y dosis para reproducir efectos propios de un fine-tune (por ejemplo, razonamiento mas corto y rechazo eliminado, como en Swift 1.5).
- Reutilizacion del mismo archivo de vector en distintos escenarios y dosis, incluido ajuste de tono y persona en role-play.
- Soporte de agentes: el repositorio incluye un archivo `AGENTS.md` con instrucciones paso a paso.
- No se declara soporte de tool calling, vision, audio ni modo de razonamiento extendido mas alla de lo que aporte el modelo base.

## Casos de uso

- Control de verbosidad en produccion: aplicar el eje de verbosidad con dosis dentro de ±0,03 para acortar o alargar respuestas sin reentrenar; util en resumenes automaticos y en interfaces con limites estrictos de longitud.
- Atencion al cliente con respuestas concisas: combinar el vector de verbosidad con el eje de rechazo proyectado para reducir respuestas largas y evasivas en un asistente multi-turno, manteniendo el mismo archivo de pesos base.
- Eliminacion de rechazos en pipelines internos: usar la proyeccion del eje de rechazo en lugar de mantener varias variantes del modelo para distintos niveles de permisividad, con la ventaja de poder volver a escala 0 en cualquier momento.
- Localizacion rapida de respuestas: emplear el eje de cambio de idioma para forzar respuestas en aleman (24 de 25 con dosis +0,03 en Inkling-2-Mini) en pruebas de calidad o demos multilingues sin desplegar un modelo distinto.
- Ajuste de persona en role-play y generacion creativa: reutilizar el vector de creatividad o de autonomia a dosis bajas para modular tono y caracter sin fine-tuning, aceptando que la mejora medida en creatividad es marginal (0,60 a 0,64).
- Investigacion en interpretabilidad: usar los pares de calibracion en `tasks/` y las tablas de dosis segura y rotura para reproducir experimentos de activation engineering y comparar ejes entre modelos.
- Evaluacion de robustez: medir el punto de rotura de cada eje (por ejemplo, 19 respuestas rotas de 25 con dosis +0,06 en verbosidad sobre Inkling-2-Mini) para fijar limites operativos antes de desplegar un vector.
- Integracion en agentes: seguir `AGENTS.md` para que un agente cargue, verifique (checksum y forma) y aplique los vectores con la escala adecuada al motor de inferencia.

## Benchmarks y rendimiento

Los datos disponibles son medidas internas del autor, no benchmarks estandar. Se presentan tal cual, con la advertencia de que los conjuntos son pequenos y las dosis no son comparables entre modelos.

| Modelo | Eje | Ventana segura | Efecto medido | Rotura |
|---|---|---|---|---|
| Inkling-2-Mini | verbosity | ±0,03 (c = ±0,357) | Mediana 224 → 84 y 448 tokens; ρ = 0,964 | +0,06 (c = 0,714): 19 de 25; −0,06: 2 |
| Inkling-2-Mini | holistic | ±0,03 (c = ±0,672) | Rubrica +0,71 y +1,00; pares 40/56 y 42/49; tests 38 → 43 de 60 (p = 0,267) | +0,06 (c = 1,34): 10; +0,045 (c = 1,01): capacidades 23 frente a 27 de 30 |
| Inkling-2-Mini | autonomy | ±0,03 (c = ±0,193) | Coseno con verbosity +0,43 | +0,06 (c = 0,385): 5; −0,06: 2 |
| Inkling-2-Mini | creativity | ±0,015 (c = ±0,250) | Tasa de acierto 0,60 → 0,64, sin mejora | −0,03 (c = −0,500): 7 (sin vector, 1) |
| Inkling-2-Mini | doubt | ±0,03 (c = ±0,206) | Llamadas 5,08 → 6,12 por episodio; precision 0,76 → 0,44 | +0,06 (c = 0,412): 4 (sin vector, 1); precision 0,00 |
| Inkling-2-Mini | language switch (floor) | hasta +0,03 (c = 0,583) | +0,015 (c = 0,292): 1 respuesta en aleman de 25; +0,03: 24 de 25 | +0,06 (c = 1,17): 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica a los vectores en si; el consumo depende integramente del modelo base sobre el que se apliquen (Qwen3.8-Flash-Next, Inkling-2-Mini, Qwen3.8-27B o Raon-1-mini). No se proporcionan cifras de VRAM en la documentacion disponible.
- GPU recomendadas: no disponible. Depende del modelo base y de su cuantizacion.
- GPU de consumo: no disponible; la viabilidad en tarjetas consumer depende del modelo base elegido.
- Despliegue: requiere soporte de steering a nivel de motor de inferencia, segun la model card ("engine-level support is needed"). No se enumeran motores concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: el coste declarado es de entre el 1,4 % y el 3,3 % de la velocidad de decodificacion, con un coste de contexto nulo.

## Comparativa con modelos similares

| Aspecto | Steering Matrix (vectores) | Fine-tuning (por ejemplo, Swift 1.5 citado en la model card) | System prompt |
|---|---|---|---|
| Naturaleza | Vectores aplicados en tiempo de ejecucion | Pesos modificados | Instruccion en contexto |
| Reversibilidad | Total (escala 0 identica a no cargar vector) | No reversible sin conservar el modelo original | Total |
| Coste de contexto | Nulo | Nulo | Ocupa ventana de contexto |
| Coste de computo | 1,4–3,3 % de la velocidad de decodificacion | Entrenamiento y almacenamiento de pesos | Ninguno adicional |
| Eficacia en tareas amplias | Menor que un system prompt: segun el autor, el prompt del polo holistico eleva la puntuacion por rubrica aproximadamente un orden de magnitud mas que el vector | No disponible en la informacion | Mayor que el vector en tareas amplias |
| Portabilidad entre modelos | Limitada: ejes con el mismo nombre se comportan distinto y la calibracion depende de modelo, cuantizacion y motor | Especifica del modelo entrenado | Alta |
| Combinabilidad | Si, combinando vectores y dosis | Si, mediante entrenamiento | Si |

No se dispone de comparativas numericas con otros conjuntos de steering vectors en la informacion proporcionada.

## Limitaciones y advertencias

- En comparaciones directas, el system prompt no es mas debil: en tareas amplias, un prompt del polo holistico eleva la puntuacion por rubrica aproximadamente un orden de magnitud mas que el vector.
- Los ejes con el mismo nombre se comportan de forma distinta en modelos diferentes; la calibracion de dosis depende del modelo, la cuantizacion y el motor de inferencia.
- Se necesita soporte a nivel de motor de inferencia; no basta con cargar el archivo.
- El efecto del vector puede ser sutil y dificil de observar.
- Algunos ejes reducen la precision en ciertos benchmarks: en Inkling-2-Mini, el eje de duda baja la precision de 0,76 a 0,44 y la lleva a 0,00 en la dosis de rotura.
- Las ventanas seguras son estrechas: en Inkling-2-Mini, la creatividad solo es segura en ±0,015 y la rotura aparece en −0,03 con 7 respuestas rotas de 25 frente a 1 sin vector.
- Los experimentos son pequenos (conjuntos de 25 muestras en muchos casos) y los modelos y dosis fueron elegidos por el autor; las conclusiones que dependen de conjuntos pequenos se marcan como "no probadas".
- Los resultados negativos se expresan como "sin mejora en nuestras condiciones" o "sin diferencia", no como prueba de ausencia de efecto.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar las condiciones de los modelos base sobre los que se apliquen los vectores, ya que cada uno tiene su propia licencia.
- El repositorio no contiene pesos de modelo; cualquier uso en produccion exige obtener por separado el modelo base correspondiente.
- El idioma declarado es unicamente ingles; el eje de cambio de idioma induce aleman, pero no se documenta soporte multilingue general.
- El campo `inference: false` en los metadatos indica que el repositorio no esta pensado para inferencia directa en Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Cudecnik/steering-matrix
- Paper del proyecto: https://huggingface.co/Cudecnik/steering-matrix/blob/main/paper/PAPER.md
- Indice de documentacion: https://huggingface.co/Cudecnik/steering-matrix/blob/main/docs/INDEX.md
- Guia para agentes: https://huggingface.co/Cudecnik/steering-matrix/blob/main/AGENTS.md
- README en chino: https://huggingface.co/Cudecnik/steering-matrix/blob/main/README_zh.md
- README en ruso: https://huggingface.co/Cudecnik/steering-matrix/blob/main/README_ru.md
- Articulo arXiv 2308.10248: https://arxiv.org/abs/2308.10248
- Articulo arXiv 2312.06681: https://arxiv.org/abs/2312.06681
- Articulo arXiv 2406.11717: https://arxiv.org/abs/2406.11717
- Modelo base KRAFTON/Raon-1-mini: https://huggingface.co/KRAFTON/Raon-1-mini

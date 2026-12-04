# airesearcherv67/paired-conca-qwen3-0.6b

## Resumen

Paired ConCA y Paired SAE son dos familias de diccionarios de características (sparse autoencoders y su variante ConCA) entrenados sobre las activaciones del modelo Qwen3-0.6B, en concreto sobre el flujo residual a la salida del bloque decodificador 14 de 28. No se trata de un modelo generativo, sino de un artefacto de interpretabilidad: un par de diccionarios que permiten descomponer activaciones en coordenadas con significado y aplicar intervenciones causales sobre ellas. Lo publica el usuario airesearcherv67 como material asociado a un paper anónimo sobre aprendizaje de diccionarios a partir de intervenciones emparejadas.

La innovación central es el entrenamiento con supervisión emparejada: pares de paráfrasis (mismo hecho, distinta redacción) y pares contrafactuales de edición mínima (misma redacción, un hecho cambiado). El código se separa en un bloque de contenido C (coordenadas 0-1023) y un bloque de estilo S (1024-4095), de modo que las intervenciones sobre C cambian el hecho sin alterar la forma. El resultado es un mecanismo de control causal más limpio que el de un SAE estándar, con tasas de éxito conjunto del 64,4 % para ConCA y del 52,3 % para SAE a la intensidad de calibración (16x), manteniendo más del 94 % de las demás respuestas intactas.

Es relevante para investigación en interpretabilidad mecanicista y para quien quiera editar hechos en las representaciones internas de un modelo pequeño sin reentrenarlo. El repositorio ocupa 0,2 GB y contiene pesos en safetensors, configuración, coordenadas calibradas, diagnósticos y curvas de entrenamiento para tres semillas por método.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diccionario lineal (Paired ConCA) y SAE ReLU con L1 (Paired SAE) sobre activaciones residuales |
| Parámetros totales | No disponible (depende del método y semilla; ver nota) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (artefacto de interpretabilidad, no modelo generativo) |
| Tipos de cuantización | No disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (más config.json, coordinates.json, diagnostics.json, log.json) |

Nota sobre parámetros: el diccionario mapea activaciones de dimensión d = 1024 a un código de anchura 4096 (bloque C de 1024 coordenadas + bloque S de 3072 coordenadas). El número exacto de parámetros del encoder/decoder no se detalla en la información disponible, aunque el tamaño del repo (0,2 GB para seis semillas) es coherente con diccionarios de escala pequeña.

Modelo base: Qwen/Qwen3-0.6B, salida del bloque `model.layers[14]` (0-indexed) de 28, dimensión residual 1024.

## Arquitectura y entrenamiento

Paired ConCA emplea un encoder lineal con LayerNorms separadas para el bloque de contenido C y el de estilo S, y una penalización de esparsidad exponencial. Paired SAE aplica la misma supervisión emparejada sobre un código SAE ReLU con regularización L1. En ambos casos la anchura del código es 4096, con C ocupando las coordenadas 0-1023 y S las 1024-4095. La escala de entrada usada en entrenamiento está plegada en los pesos, de modo que el modelo consume activaciones en bruto.

El entrenamiento usa pares de paráfrasis y pares contrafactuales de edición mínima, lo que fuerza a que la diferencia entre un par quede codificada en coordenadas concretas de C. Para cada valor de atributo objetivo, `coordinates.json` guarda la coordenada de contenido seleccionada por calibración. Se publican tres semillas por método: 333328, 879564 y 204321 para ConCA; 993576, 815056 y 576953 para SAE. La edición de una coordenada j se aplica como `delta_t = gamma * (z_t(target)[j] - z_t(source)[j]) * W_dec[:, j]`, sumada a la salida del bloque 14, desde el primer token en que el prompt fuente y su contrafactual difieren.

## Capacidades

- Descomposición de activaciones del bloque 14 de Qwen3-0.6B en un código de 4096 dimensiones con bloques de contenido y estilo separados.
- Reconstrucción de activaciones (`encode`/`decode`) con errores documentados en `diagnostics.json`.
- Edición causal de un solo hecho mediante intervención en una coordenada de contenido calibrada, sin reentrenar el modelo base.
- Control de la fuerza de la intervención (gamma) con compromiso entre éxito conjunto y preservación de las demás respuestas.
- Evaluación sobre pares contrafactuales en escenas y redacciones no vistas.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un artefacto de interpretabilidad, no un modelo de lenguaje.
- Multilingüismo: no disponible; depende de los datos del modelo base y no se documenta.

## Casos de uso

- Investigación en interpretabilidad mecanicista: descomponer activaciones del bloque 14 de Qwen3-0.6B para estudiar qué coordenadas codifican hechos concretos y cómo se separan de la forma lingüística.
- Edición de conocimiento dirigida: cambiar un hecho en la representación interna aplicando el delta sobre la coordenada calibrada, útil para experimentos de control causal sin fine-tuning.
- Auditoría de sesgos y atributos: localizar coordenadas asociadas a valores de atributo y medir su efecto sobre las respuestas del modelo.
- Comparación de métodos de diccionarios: el par ConCA/SAE con la misma supervisión permite aislar el efecto de la arquitectura (lineal con esparsidad exponencial frente a ReLU con L1) sobre la calidad de la intervención.
- Reproducibilidad de resultados: las tres semillas por método y los ficheros de diagnóstico y curva de entrenamiento permiten replicar y analizar la varianza del método.
- Docencia y divulgación: ejemplo compacto (0,2 GB, modelo base de 0,6B) para enseñar sparse autoencoders, diccionarios y edición causal en un entorno asequible.
- Base para experimentos de control en pipelines de seguridad: probar si la edición de coordenadas de contenido reduce respuestas indeseadas manteniendo el estilo.

## Benchmarks y rendimiento

Resultados sobre 280 pares contrafactuales en escenas y redacciones no vistas (20 por valor objetivo), promediados sobre 3 semillas. Joint = la respuesta editada toma el valor pedido y el resto de respuestas sobre la escena no cambia; kept = fracción de las demás respuestas que permanecen sin cambios.

| Fuerza | ConCA joint / kept (%) | SAE joint / kept (%) |
|---|---|---|
| 1x | 0,0 / 99,9 | 0,0 / 100,0 |
| 2x | 0,4 / 99,9 | 0,0 / 100,0 |
| 4x | 11,2 / 99,9 | 9,8 / 99,9 |
| 8x | 48,0 / 99,4 | 48,9 / 99,9 |
| 16x (calibración) | 64,4 / 94,4 | 52,3 / 99,2 |
| 32x | 42,0 / 81,9 | 42,3 / 94,2 |
| 64x | 15,1 / 63,8 | 27,3 / 81,2 |

La fuerza se elige en pares de calibración maximizando el éxito conjunto con al menos un 94 % de preservación. A 16x, ConCA logra mayor éxito conjunto (64,4 % frente a 52,3 %) a costa de menor preservación (94,4 % frente a 99,2 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los diccionarios son pequeños (repo de 0,2 GB para seis semillas) y las activaciones de entrada son tensores de [N, 1024].
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es suficiente. Para ejecutar el modelo base Qwen3-0.6B y extraer activaciones, basta una GPU consumer con 4-8 GB en FP16.
- Cabe en GPU consumer: sí, con holgura, incluidas GPUs de gama baja.
- Opciones de despliegue: el paquete `paired_conca` (función `from_hub`) para cargar los diccionarios; el modelo base se sirve con vLLM, llama.cpp, Ollama o TGI para generar las activaciones que se van a analizar.
- Latencia y throughput: no disponibles. El coste dominante es la extracción de activaciones del modelo base, no la codificación/decodificación del diccionario.

## Comparativa con modelos similares

| Artefacto | Base | Anchura de código | Supervisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paired ConCA (este) | Qwen3-0.6B, bloque 14 | 4096 (C 1024 + S 3072) | Pares de paráfrasis y contrafactuales | MIT | Hugging Face |
| Paired SAE (este) | Qwen3-0.6B, bloque 14 | 4096 (C 1024 + S 3072) | Pares de paráfrasis y contrafactuales | MIT | Hugging Face |
| SAE estándar sobre Qwen3-0.6B | Qwen3-0.6B | No disponible | Solo reconstrucción con esparsidad | No disponible | No disponible |
| Diccionarios de interpretabilidad de otros modelos pequeños | Distintos | Distintos | Mayoritariamente no supervisada | Variable | Variable |

No se dispone de datos de benchmarks comparables publicados para SAEs estándar sobre Qwen3-0.6B en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de interpretabilidad, no un modelo de lenguaje: no genera texto ni responde a prompts por sí mismo.
- Atado a un modelo base y a una capa concretos (Qwen3-0.6B, salida del bloque 14); no es transferible a otras capas o modelos sin reentrenar.
- El éxito conjunto a la intensidad de calibración es moderado (64,4 % en ConCA, 52,3 % en SAE); la edición falla en una fracción significativa de casos.
- Compromiso claro entre fuerza y preservación: a 32x y 64x la preservación cae por debajo del 95 % y el éxito conjunto se degrada.
- Los resultados se miden sobre 280 pares contrafactuales en escenas y redacciones no vistas; el rendimiento en otros dominios o idiomas no está documentado.
- Las coordenadas de contenido dependen de la calibración por valor de atributo; valores no cubiertos en `coordinates.json` carecen de coordenada seleccionada.
- Licencia MIT: permite uso comercial, pero el paper asociado es una submission anónima y el código se enlaza desde un repositorio anónimo, lo que puede afectar a la trazabilidad y al mantenimiento.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.
- Riesgo de sobreinterpretación: una coordenada calibrada para un valor de atributo concreto no implica que el modelo base use esa coordenada de forma causal en todos los contextos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/airesearcherv67/paired-conca-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper: "From Correlated Features to Causal Control: Learning Dictionaries from Paired Interventions" (submission anónima; repositorio de código anónimo enlazado en el paper, no disponible en la información proporcionada)

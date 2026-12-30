# Muesli-HQ/qwen35-2b-muesli-cleanup-v16-mlx-8bit

## Resumen

Qwen3.5-2B Muesli Cleanup v16 (MLX 8-bit) es un modelo derivado de la familia Qwen3.5 (2B parametros) publicado por Muesli-HQ, optimizado para una tarea muy concreta: la limpieza y formateo de transcripciones de dictado en ingles. No es un modelo de proposito general, sino un artefacto afinado para integrarse como paso de postprocesado en una aplicacion de dictado.

Se construye mediante una fusion lineal en el espacio de pesos de las variantes v14 y v15 (0.60·v14 + 0.40·v15, con similitud coseno de 0.99862), seguida de una poda del vocabulario ingles de 248.320 a 65.536 tokens sin recuantizar. El objetivo es reducir el peso en disco (de 2.020 MB a 1.604 MB, un 20,6% menos) y acelerar la carga en frio y la inferencia en Apple Silicon, manteniendo mejoras de calidad frente a v15.

Es relevante porque ejemplifica el patron de "modelo de tarea especifica empaquetado para despliegue local": 8 bits, formato MLX, con metricas de rendimiento (WER, exactitud de identidad) medidas sobre un conjunto interno en lugar de benchmarks academicos. La ficha refleja unicamente los datos declarados por el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (tipo de modelo declarado: `qwen3_5_text`); detalles de capas y atencion no disponibles |
| Parametros totales | No disponible (el recuento aparece en el nombre del modelo como 2B, pero la plataforma no lo verifica) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); los pesos primarios del repositorio son cuantizaciones de 8 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`), tokenizador JSON incluido |

Datos adicionales del repositorio: tamano del repo 1.6 GB; `tokenizer.json` reducido de 20,0 MB a 2,3 MB; autores Muesli-HQ; creado y actualizado el 29 de diciembre de 2026; 0 descargas y 0 likes en el momento de la consulta; modelo base `Muesli-HQ/qwen35-2b-muesli-cleanup-v14-mlx-8bit` y `Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit`.

## Arquitectura y entrenamiento

La arquitectura base es la de un modelo de texto de la familia Qwen3.5, de aproximadamente 2.000 millones de parametros segun la nomenclatura del autor, distribuido en pesos safetensors cuantizados a 8 bits para el runtime MLX. La model card no detalla numero de capas, dimension de atencion, tokens de entrenamiento ni composicion del dataset, por lo que esos datos figuran como no disponibles.

Sobre ese checkpoint se aplican dos transformaciones documentadas:

- Fusion lineal en espacio de pesos de v14 y v15 con pesos 0,60 y 0,40 respectivamente (similitud coseno resultante de 0,99862). El autor declara que la fusion recupera la disciplina de "passthrough conservador" de v14 (dejar la transcripcion sin tocar cuando ya es correcta) mientras conserva las ganancias de formateo y autocorreccion de v15.
- Poda de vocabulario preservando el cierre del conjunto de tokens: de 248.320 a 65.536 tokens, sin recuantizacion de los pesos. Se conserva el respaldo lossless de bytes UTF-8 para los 256 valores de byte, simbolos, emoji y texto no latino, de modo que el modelo no pierde la capacidad de emitir caracteres fuera del vocabulario ingles reducido.

El autor no informa de RLHF, DPO ni de un proceso de entrenamiento adicional especifico para esta version; el cambio respecto a v15 es de fusion y poda.

## Capacidades

- Limpieza de transcripciones de dictado en ingles: correccion de puntuacion, mayusculas, muletillas y repeticiones, con comportamiento conservador (passthrough) cuando la entrada ya es correcta.
- Formateo de estructura: generacion de listas y bloques de texto, con una tasa baja de listas falsas segun la evaluacion interna del autor.
- Autocorreccion de errores tipicos de ASR (siglas, numeros, palabras compuestas) dentro del dominio declarado.
- Emision de simbolos, emoji y texto no latino mediante respaldo de bytes UTF-8, pese a la poda de vocabulario.
- Generacion de texto de la familia Qwen3.5 en ingles, en la medida en que la cuantizacion a 8 bits y la poda de vocabulario lo preservan.
- Soporte de tool calling, modo de razonamiento con etiquetas think, agentes multi-paso, vision y audio: no disponible; no se documenta ninguno de estos usos.
- Capacidades multilingues: no disponibles; la unica lengua declarada es ingles.

## Casos de uso

- Postprocesado de dictado en aplicaciones de escritorio en macOS: el modelo se ejecuta sobre MLX y recibe el texto crudo de ASR para devolver una version limpia y con puntuacion. Encaja por su huella reducida (1,6 GB en disco) y por el comportamiento de passthrough, que evita reescrituras innecesarias cuando la transcripcion ya es correcta.
- Entrada de voz para escribiremos (email, notas, mensajes): el modelo normaliza formato y correccion en local, sin salida a la red, lo que resulta adecuado para contenido sensible.
- Subtitulado y transcripcion de reuniones: aplicado en tanda sobre segmentos de ASR en ingles, con coste por token bajo gracias al tamano de 2B y a la cuantizacion de 8 bits.
- Dictado dentro de herramientas de desarrollo: limpieza de comentarios y mensajes de commit dictados, manteniendo intactos los identificadores tecnicos gracias al criterio conservador de no reescritura.
- Sistemas con presupuesto de memoria estricto (portatiles Apple Silicon de gama de entrada): la reduccion de 558 MB de RSS maximo y 454 MB de huella pico frente a v15 permite coexistir con el resto de la aplicacion.
- Entornos sin GPU discretas: al depender de MLX, el modelo se despliega en equipos Mac sin tarjeta grafica dedicada y con carga en frio hasta 3,7-5 veces mas rapida que v15.
- Pipeline de voz a texto autoalojado: como etapa de normalizacion entre ASR y la interfaz de usuario, con throughput medido de 81,9 tok/s en el motor `Qwen35MetalEngine` del autor.

## Benchmarks y rendimiento

El autor publica evaluaciones internas (no benchmarks academicos) comparando v16 con v15 y con la variante sin poda `merge_a40_q8`:

| Metrica | v16 | v15 | Notas |
|---|---|---|---|
| WER en conjunto `held` | 8,01% | 8,55% | Mejor en v16 |
| WER en conjunto `format` | 1,81% | 2,06% | Listas falsas: 3 en v16 frente a 4 en v15 |
| Passthrough en conjunto `cov` | 80% | 60% | WER 2,79% frente a 3,31%; 0 frente a 1 salidas erroneas |
| Exactitud de caracteres frente a `merge_a40_q8` sin poda | 97,1% | No disponible | Sobre 1.146 filas |
| Throughput (MLX, `Qwen35MetalEngine`) | 81,9 tok/s | No disponible | +187 MB de huella pico frente a v15 |
| Carga en frio y memoria (MLX) | Hasta 3,7-5x mas rapida; -558 MB RSS max; -454 MB huella pico | Referencia | Frente a v15 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores provienen exclusivamente de la model card del autor y no incluyen tamaños de los conjuntos `held`, `format` y `cov`.

## Requisitos de hardware

- VRAM o memoria unificada: no disponible de forma verificada; el autor solo informa de deltas relativos frente a v15 (-558 MB de RSS maximo y -454 MB de huella pico). Con un repositorio de 1,6 GB en disco, una estimacion prudente ronda los 2 a 3 GB de memoria unificada en inferencia a 8 bits, pero no hay dato confirmado.
- GPU compatibles: el formato es MLX, por lo que el despliegue es sobre Apple Silicon (chip unificado). No se documenta soporte para GPU NVIDIA ni AMD.
- Encaje en GPU de consumo: no aplicable en el sentido habitual (RTX 4090 u similares) al no haber convertibles CUDA o GGUF en la informacion disponible.
- Opciones de despliegue: runtime MLX con el motor `Qwen35MetalEngine` de Muesli; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 81,9 tok/s en `Qwen35MetalEngine` (medicion del autor). La mejora de velocidad mediana en limpieza se cifra entre el 5% y el 20% frente a v15 segun el caso. La latencia absoluta no esta publicada.
- Memoria en carga: la carga en frio es 3,7-5 veces mas rapida que en v15, atribuida a la reduccion del tokenizador (20,0 MB a 2,3 MB) y del vocabulario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B Muesli Cleanup v16 (MLX 8-bit) | ~2B segun nomenclatura, no verificado | No disponible | WER 8,01% en `held`, 1,81% en `format`, 81,9 tok/s | Apache 2.0 | MLX, 1,6 GB en disco |
| Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit | ~2B (misma familia) | No disponible | WER 8,55% en `held`, 2,06% en `format` | No disponible en la informacion | MLX, 2,02 GB en disco |
| Muesli-HQ/qwen35-2b-muesli-cleanup-v14-mlx-8bit | ~2B (misma familia) | No disponible | No disponible | No disponible en la informacion | MLX |
| Modelos de limpieza de dictado de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos de terceros comparables en la informacion buscada; las busquedas web devolvieron unicamente resultados sobre el alimento muesli, sin relacion con el modelo, por lo que no se incluyen como referencias.

## Limitaciones y advertencias

- Idioma: uso previsto exclusivamente en ingles (`en`). Aunque el respaldo de bytes UTF-8 preserva la emision de caracteres no latinos, no se documenta capacidad multilingue funcional.
- Dominio: el modelo esta especializado en limpieza de dictado. Su uso como asistente general, para razonamiento, codigo o matematicas no esta validado.
- Riesgo de alucinacion o reescritura silenciosa: en tareas de limpieza, un exceso de edicion puede alterar el contenido dictado. El autor lo mitiga con el criterio de passthrough (80% en el conjunto `cov`), pero el 20% restante incluye ediciones que conviene revisar en aplicaciones criticas.
- Riesgo de perdida por poda de vocabulario: el autor declara una identidad exacta de caracteres del 97,1% frente al modelo sin poda sobre 1.146 filas; el 2,9% restante supone diferencias de texto, aunque el respaldo de bytes evita la emision invalida.
- Plataforma: dependencia de MLX y de Apple Silicon. No hay pesos GGUF, safetensors CUDA ni conversiones publicadas, lo que limita el despliegue fuera de macOS.
- Cuantizacion: el uso de 8 bits puede degradar matices de puntuacion o correccion frente a una version sin cuantizar; no se publica comparativa frente al modelo en precision completa.
- Evaluacion: las metricas proceden de conjuntos internos sin tamaño ni metodo de muestreo publicados, por lo que no son directamente comparables con WER de referencia academicas.
- Licencia: Apache 2.0, sin restricciones documentadas para uso comercial; no obstante, es responsabilidad del adoptante verificar la licencia de la familia Qwen3.5 base y la ausencia de clausulas adicionales en el modelo ascendente.
- Datos de ficha incompletos: contexto, arquitectura detallada, parametros verificados y rendimiento absoluto no estan publicados. El autor declara que el recuento de parametros no esta verificado por la plataforma.
- Riesgo de mantenimiento: versiones muy rapidas (v14, v15, v16 en pocos dias) con 0 descargas en el momento de la consulta; conviene fijar una revision concreta en produccion.
- Nota semantica: la busqueda web sobre "Muesli" devuelve resultados sobre el alimento homonimo, sin relacion con este modelo; no existen enlaces externos utiles aparte del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v16-mlx-8bit
- Modelo base (v14): https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v14-mlx-8bit
- Modelo base (v15): https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit
- Perfil del autor: https://huggingface.co/Muesli-HQ
- Articulos, papers, blogs o demos: no disponibles en la informacion proporcionada (las busquedas web solo devolvieron paginas sobre el alimento muesli: https://es.wikipedia.org/wiki/Muesli, https://fr.wikipedia.org/wiki/Muesli, https://en.wikipedia.org/wiki/Muesli).

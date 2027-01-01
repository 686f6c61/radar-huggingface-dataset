# ExclusiveMovies/mrex-sovereign-small-dialect-ce-s1-trained-800-20261225

## Resumen

mrex-sovereign-small-dialect-ce-s1-trained-800-20261225 es un checkpoint de clasificacion de dialecto arabe en cinco clases (msa, egypt, gulf, levant y magreb) desarrollado por ExclusiveMovies. Se construye sobre la arquitectura `SovereignArabicLLM` en su preset small, con 6.638.481 parametros, y corresponde a una continuacion del checkpoint previo `mrex-sovereign-small-dialect-ce-s1` (step 1412) tras 800 pasos adicionales de ajuste sobre el corpus ArSarcasm-v2.

El modelo resuelve una tarea concreta de etiquetado de variedad linguistica arabe a nivel de texto, con una ventana de secuencia limitada a 64 tokens. Su relevancia es mas bien metodologica que de rendimiento: el propio autor documenta que el checkpoint no supera la linea base mayoritaria en exactitud (0,5060 frente a 0,7743 prediciendo siempre `msa`), aunque si mejora en macro-F1 (0,2362 frente a 0,2000) y en recall de las clases minoritarias, a costa de degradar la clase mayoritaria.

Se trata de un modelo experimental de investigacion, con licencia propietaria de Exclusive Movies Ltd., publicado sin descargas ni interacciones en el momento de redactar esta ficha, y con documentacion tecnica exhaustiva de sus limites en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `SovereignArabicLLM` (preset small) con cabeza de clasificacion de 5 clases; detalles internos de la arquitectura no disponibles |
| Parametros totales | 6.638.481 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 64 tokens de secuencia maxima durante el entrenamiento; contexto maximo de inferencia no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (variedades msa, egypt, gulf, levant y magreb); el campo de idiomas del repositorio figura como no disponible |
| Licencia | propietaria, `proprietary-exclusive-movies-ltd` (Exclusive Movies Ltd.) |
| Formato de pesos | checkpoint PyTorch `.pt` (`ce-s1-trained-800-20261225.pt`, 26.584.789 B) |

## Arquitectura y entrenamiento

El modelo parte del preset small de `SovereignArabicLLM`, con 6.638.481 parametros construidos y 6.638.481 registrados en el checkpoint, y anade una cabeza de clasificacion de cinco clases sobre el corpus ArSarcasm-v2. No se dispone de informacion sobre el numero de capas, dimensiones internas, mecanismo de atencion ni datos de preentrenamiento de la base `SovereignArabicLLM`; la model card solo documenta la verificacion de carga (`load_state_dict(..., strict=True)` con 0 claves ausentes y 0 inesperadas, 76 tensores, pesos identicos tras guardar y recargar) y el hash SHA-256 del checkpoint.

El ajuste consistio en 800 pasos con entropia cruzada balanceada por clase sobre msa, egypt, gulf y levant, con peso 1.0 para magreb (43 filas en todo el CSV de entrenamiento, 4 en dev y 2 en test, consideradas no medibles, lo que descarta un peso de 57,9x sobre cuatro filas). Se uso AdamW con tasa de aprendizaje 3e-4, planificador OneCycle de 800 pasos, batch de 32, secuencia maxima de 64, semilla 13 y un split de desarrollo retenido del 10 % por clase. La perdida pasa de 0,851252 en el primer batch a 0,784795 en el ultimo. El split estratificado resultante tiene 1253 ejemplos: msa 856, egypt 267, gulf 64, levant 62 y magreb 4; el autor senala que los soportes de dev del card original (856/268/64/62/58, n = 1308) no son compatibles con los datos publicados, que contienen solo 43 filas de magreb en total.

## Capacidades

- Clasificacion de texto en cinco variedades de arabe: msa, egypt, gulf, levant y magreb.
- Salida de etiqueta unica por secuencia, con soporte de probabilidades por clase derivadas de la cabeza de clasificacion.
- Manejo de secuencias cortas, hasta 64 tokens, adecuado para frases o publicaciones breves.
- Deteccion parcial de clases minoritarias: recall en test de 0,1242 en gulf (40/322) y 0,2766 en levant (13/47), donde el checkpoint previo obtenia 0.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de razonamiento extendido.

## Casos de uso

- Etiquetado exploratorio de corpus arabes: el modelo puede asignar una variedad a publicaciones cortas de redes sociales para analisis sociolinguistico preliminar, aceptando que la exactitud global es inferior a la linea base mayoritaria y que conviene revisar manualmente las clases minoritarias.
- Filtrado de datos para construir conjuntos balanceados: aunque la precision en minorias es baja (0,0207 en levant), el recall recuperado permite localizar candidatos que despues se validan con anotadores humanos, algo inviable con un clasificador que nunca predice esas clases.
- Estudio de calibracion y umbrales: el propio autor indica que el siguiente paso es aplicar una prior de clase o un umbral de decision; el checkpoint sirve como material de partida para experimentos de post-procesado sobre un modelo de 6,6 millones de parametros entrenable en CPU.
- Linea base de referencia en investigacion comparativa: al publicar sus cifras junto a las lineas base mayoritarias en dev y test, es util como punto de comparacion honesto para futuros clasificadores de dialecto sobre ArSarcasm-v2.
- Pruebas de integracion en pipelines PyTorch: el checkpoint ligero (26,6 MB) permite validar rapidamente tuberias de carga, serializacion y evaluacion antes de escalar a modelos mayores.
- Demostracion de gobierno de modelos y reproducibilidad: con hashes, semilla, receta y discrepancias documentadas, se puede usar como caso practico de auditoria de checkpoints y de deteccion de incoherencias entre model card y datos reales.

## Benchmarks y rendimiento

| split | exactitud | exactitud mayoria | macro-F1 (5 clases) | macro-F1 mayoria | macro-F1 excl. msa | macro-F1 4 clases | mayor. 4 clases |
|---|---|---|---|---|---|---|---|
| dev 1253, antes | 0,7518 | 0,6832 | 0,2961 | 0,2000 | 0,1523 | 0,3701 | 0,2500 |
| dev 1253, despues | 0,6696 | 0,6832 | 0,3589 | 0,2000 | 0,2411 | 0,4486 | 0,2500 |
| test 3000, antes | 0,5867 | 0,7743 | 0,2028 | 0,2000 | 0,0676 | 0,2535 | 0,2500 |
| test 3000, despues | 0,5060 | 0,7743 | 0,2362 | 0,2000 | 0,1254 | 0,2953 | 0,2500 |

Recall por clase en test, antes y despues de los 800 pasos:

| variedad | ejemplos en test | recall antes | recall despues | precision despues |
|---|---|---|---|---|
| msa | 2323 | 0,6759 | 0,5717 | 0,8379 |
| egypt | 306 | 0,6209 | 0,4477 | 0,2473 |
| gulf | 322 | 0 (0/322) | 0,1242 (40/322) | 0,1724 |
| levant | 47 | 0 (0/47) | 0,2766 (13/47) | 0,0207 |
| magreb | 2 | 0 (0/2) | 0 (0/2) | no medible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores corresponden exclusivamente a la tarea de clasificacion de dialecto sobre ArSarcasm-v2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27 MB en precision de 32 bits (26,58 MB de checkpoint mas la cabeza y buffers), y del orden de 13-15 MB en fp16. Cabe holgadamente en cualquier GPU con mas de 100 MB de memoria, incluida VRAM integrada en APUs y CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (por ejemplo, GTX 1050, RTX 3050, RTX 4060 o superiores). Para lotes grandes, una RTX 4090 o una A100 no aportan ventaja practica significativa.
- Cabe en GPU consumer: si, en practicamente todas las graficas disponibles en el mercado desde hace anos.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load` del checkpoint `.pt` y `load_state_dict(..., strict=True)`; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que los pesos no se publican en formatos GGUF o safetensors con tokenizador estandar.
- Latencia y throughput estimados: no disponibles; con 6,6 millones de parametros y secuencias de maximo 64 tokens se espera una latencia por debajo de milisegundos en CPU moderna, pero no hay mediciones publicadas. El tamanio de lote usado en entrenamiento fue de 32 y la precision de los pesos del checkpoint no figura en la informacion disponible.

## Comparativa con modelos similares

| modelo | parametros | contexto | tarea | licencia | disponibilidad |
|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-ce-s1-trained-800-20261225 | 6.638.481 | 64 tokens en entrenamiento | clasificacion de dialecto arabe en 5 clases | propietaria (Exclusive Movies Ltd.) | publico en Hugging Face, sin descargas registradas |
| mrex-sovereign-small-dialect-ce-s1 (step 1412) | no disponible | no disponible | misma tarea, checkpoint previo | propietaria (Exclusive Movies Ltd.) | referenciado en la model card |
| Clasificadores de dialecto arabe sobre ArSarcasm-v2 de terceros | no disponible | no disponible | clasificacion de dialecto arabe | no disponible | no disponible |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada; la unica comparacion documentada es la del propio checkpoint antes y despues de los 800 pasos y frente a las lineas base mayoritarias.

## Limitaciones y advertencias

- Exactitud inferior a la linea base mayoritaria en test: 0,5060 frente a 0,7743 prediciendo siempre `msa`. El modelo no debe usarse donde la precision global sea el criterio principal.
- Sobre-prediccion de clases minoritarias: precision de 0,0207 en levant (13 aciertos de 629 predicciones) y 0,1724 en gulf, lo que genera una tasa alta de falsos positivos en esas variedades.
- magreb no es evaluable: solo 43 filas en todo el entrenamiento, 4 en dev y 2 en test, con recall 0 en test; la clase no tiene peso explicito en la perdida.
- Limitacion de contexto a 64 tokens en el entrenamiento: textos mas largos no estan cubiertos y su comportamiento no esta documentado.
- Riesgo de sobreajuste al split: el desarrollado se retuvo con semilla 13 y el 10 % por clase; la caida de dev antes/despues sugiere que el ajuste adicional penaliza la exactitud.
- Discrepancia documentada en los datos: los soportes de dev del card original (856/268/64/62/58) no son compatibles con el CSV publicado, que contiene 43 filas de magreb en total.
- Licencia propietaria de Exclusive Movies Ltd.: se requiere consultar `LICENSE` antes de cualquier uso comercial o redistribucion; los derechos de uso en produccion no estan claros.
- Modelo experimental sin soporte de la comunidad: 0 descargas y 0 likes en el momento de la consulta, sin tokenizador o pipeline estandar documentado en la informacion disponible.
- Sesgo de dominio y variedad: el corpus ArSarcasm-v2 es de sarcasmo y redes sociales, y el desequilibrio extremo (2323 ejemplos de msa frente a 2 de magreb en test) condiciona todo el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-ce-s1-trained-800-20261225
- Licencia (`LICENSE` en el repositorio): https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-ce-s1-trained-800-20261225/blob/main/LICENSE
- Checkpoint previo referenciado (`mrex-sovereign-small-dialect-ce-s1`, step 1412): enlace no disponible

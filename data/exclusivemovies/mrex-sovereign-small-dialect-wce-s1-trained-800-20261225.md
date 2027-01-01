# ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-trained-800-20261225

## Resumen

`mrex-sovereign-small-dialect-wce-s1-trained-800-20261225` es un cabezal de clasificacion de texto para dialectos arabes (msa, egypt, gulf, levant y magreb) construido sobre el preset `small` de la familia `SovereignArabicLLM`. Lo publica el usuario ExclusiveMovies en Hugging Face y consiste en un ajuste adicional de 800 pasos sobre ArSarcasm-v2 a partir del checkpoint `mrex-sovereign-small-dialect-wce-s1` (paso 1412).

El modelo tiene 6.638.481 parametros y un repositorio de 0,1 GB, con pesos en formato PyTorch y una licencia propietaria de Exclusive Movies Ltd. El propio autor advierte de que el resultado no supera la linea base mayoritaria en exactitud (0,4543 frente a 0,7743 prediciendo siempre `msa`), aunque si la mejora en macro-F1 de cinco clases (0,2312 frente a 0,174563) y en macro-F1 de cuatro clases (0,2890 frente a 0,218204).

Su relevancia es, por tanto, metodologica y experimental: documenta con detalle el efecto de 800 pasos adicionales de entrenamiento con entropia cruzada balanceada por clase sobre un clasificador de dialectos muy desbalanceado, incluyendo la caida de recall en la clase minoritaria `gulf` (de 0,3385 a 0,1584). No es un modelo apto para uso en produccion segun los propios numeros publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion de texto sobre `SovereignArabicLLM` (preset small); tipo exacto de backbone no disponible |
| Parametros totales | 6.638.481 (6.638.481 construidos y 6.638.481 registrados en el estado cargado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | Secuencia de entrenamiento <= 64 tokens; longitud maxima de inferencia no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (variedades msa, egypt, gulf, levant y magreb); el campo de idiomas de la ficha de Hugging Face figura como no disponible |
| Licencia | Propietaria: `proprietary-exclusive-movies-ltd` (Exclusive Movies Ltd), con archivo `LICENSE` en el repositorio |
| Formato de pesos | PyTorch (`load_state_dict(..., strict=True)`); sha256 y tamano en bytes del checkpoint en el registro adjunto |
| Tarea | Clasificacion de texto, 5 clases de dialecto arabe |
| Biblioteca | PyTorch |

## Arquitectura y entrenamiento

El modelo es un cabezal de clasificacion de cinco clases (msa, egypt, gulf, levant, magreb) montado sobre el preset `small` de `SovereignArabicLLM`, con 6.638.481 parametros. La arquitectura interna del backbone no se detalla en la informacion disponible. El proceso de entrenamiento continuado parte del checkpoint `mrex-sovereign-small-dialect-wce-s1` (paso 1412) y aplica 800 pasos adicionales sobre ArSarcasm-v2.

La receta usa entropia cruzada balanceada por clase para msa, egypt, gulf y levant, con peso 1,0 para magreb (que solo tiene 4 filas de desarrollo y 2 de test, por lo que no es medible). El optimizador es AdamW con tasa de aprendizaje 3e-4, planificador OneCycle de 800 pasos, batch de 32, secuencias de hasta 64 tokens y semilla 13. La perdida del primer batch es 1,257533, la del ultimo batch 1,193809 y la media de los ultimos 20 batches es 0,727268; el autor atribuye la diferencia entre el ultimo batch y la media a la volatilidad, no a una convergencia incompleta. El autor verifica `load_state_dict(..., strict=True)` con 0 tensores faltantes y 0 inesperados, y una autoprueba de reanudacion en la que cada tensor es identico tras guardar y recargar.

## Capacidades

- Clasificacion de texto en cinco etiquetas de variedad de arabe: msa, egypt, gulf, levant y magreb.
- Salida de etiqueta unica por ejemplo, con precision y recall publicados por clase en el conjunto de test.
- Rendimiento superior a la linea base mayoritaria en macro-F1 de cinco clases y de cuatro clases, aunque no en exactitud.
- Capacidad de arbitraje limitada en clases minoritarias: gulf presenta precision 0,2417 y recall 0,1584; levant, precision 0,0195 y recall 0,2340.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, modo de razonamiento con etiquetas think, ni multimodalidad.
- No se documenta soporte multilingue fuera del arabe estandar y sus variantes dialectales.

## Casos de uso

- Evaluacion comparativa de cabezales de clasificacion dialectal: el modelo sirve como punto de referencia reproducible (semilla 13, receta y numeros por split publicados) para medir el efecto de pasos adicionales de ajuste fino sobre un clasificador ya entrenado.
- Estudio del colapso hacia la clase mayoritaria: con una linea base mayoritaria de exactitud 0,7743 y un modelo que obtiene 0,4543, el resultado se puede usar para ilustrar como el ajuste fino con clases desbalanceadas degrada el recall de clases minoritarias (gulf de 0,3385 a 0,1584).
- Analisis de metricas apropiadas en datos muy desbalanceados: el modelo muestra la divergencia entre exactitud y macro-F1 (0,174563 de linea base frente a 0,2312 del modelo en macro-F1 de cinco clases) y el caso de magreb con 2 filas de test, que se declara no medible.
- Validacion de pipelines de carga y reproducibilidad de checkpoints: la comprobacion con `load_state_dict(..., strict=True)` y la autoprueba de reanudacion permiten usar el modelo para verificar flujos de carga estricta y de reanudacion de entrenamiento en entornos PyTorch.
- Ejercicios academicos sobre clasificacion dialectal arabe: con 2323 filas de msa, 306 de egypt, 322 de gulf, 47 de levant y 2 de magreb en test, el desglose por clase sirve para analizar el coste de errores en variedades poco representadas.
- Deteccion de fallos de calibracion por clase: la precision de levant (0,0195) con 564 predicciones para 47 filas reales hace del modelo un ejemplo util para construir alarmas de sobreprediccion en sistemas de clasificacion.
- No es adecuado para etiquetado dialectal en produccion ni para moderacion, analisis de sentimiento o enrutamiento de usuarios por dialecto, dado que la exactitud queda por debajo de la linea base trivial.

## Benchmarks y rendimiento

Resultados publicados en la model card (ArSarcasm-v2, cinco clases):

| Split | Exactitud | Exactitud linea base mayoritaria | Macro-F1 (5) | Linea base (5) | Macro-F1 (4) | Linea base (4) |
|---|---|---|---|---|---|---|
| dev 1253, antes | 0,6089 | 0,6832 | 0,3748 | 0,162352 | 0,4685 | 0,202940 |
| dev 1253, despues | 0,6656 | 0,6832 | 0,4189 | 0,162352 | 0,5236 | 0,202940 |
| test 3000, antes | 0,3850 | 0,7743 | 0,2176 | 0,174563 | 0,2720 | 0,218204 |
| test 3000, despues | 0,4543 | 0,7743 | 0,2312 | 0,174563 | 0,2890 | 0,218204 |

Desglose por clase en test (recall y precision antes y despues):

| Variedad | Ejemplos en test | Recall | Precision |
|---|---|---|---|
| msa | 2323 | 0,3590 a 0,4757 | 0,9368 a 0,8500 |
| egypt | 306 | 0,6732 a 0,6405 | 0,4790 a 0,2121 |
| gulf | 322 | 0,3385 a 0,1584 | 0,2324 a 0,2417 |
| levant | 47 | 0,1277 a 0,2340 | 0,0155 a 0,0195 |
| magreb | 2 | 0 a 0 | no medible |

Perdida durante el entrenamiento: primer batch 1,257533, ultimo batch 1,193809, media de los ultimos 20 batches 0,727268.

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 6.638.481 parametros, un calculo aproximado de memoria de pesos (reparto conservador) situa la carga en el orden de decenas de MB, pero no se publican requisitos oficiales.
- GPU recomendadas: no disponible. Por tamano de modelo no se requiere GPU de centro de datos; cualquier GPU consumer es sobrada.
- Cabe en GPU consumer: si, por tamano de parametros; no se documenta una lista de tarjetas verificadas.
- Opciones de despliegue: el repositorio usa PyTorch (`library_name: pytorch`) y carga con `load_state_dict(..., strict=True)`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 0,1 GB.
- Secuencia de entrenamiento: hasta 64 tokens; el comportamiento con secuencias mas largas no esta documentado.

## Comparativa con modelos similares

No se dispone de una comparativa con otros clasificadores dialectales arabes en la informacion proporcionada. La unica referenciacion interna es con el checkpoint de origen y con la linea base mayoritaria:

| Referencia | Exactitud test | Macro-F1 (5) test | Macro-F1 (4) test | Recall gulf test |
|---|---|---|---|---|
| Linea base mayoritaria (msa) | 0,7743 | 0,174563 | 0,218204 | no aplica |
| Checkpoint origen (paso 1412) | 0,3850 | 0,2176 | 0,2720 | 0,3385 |
| Este modelo (800 pasos extra) | 0,4543 | 0,2312 | 0,2890 | 0,1584 |

## Limitaciones y advertencias

- No supera la linea base mayoritaria en exactitud: 0,4543 frente a 0,7743 para el clasificador trivial que predice siempre `msa`.
- Regresion en la clase arbitrable: el recall de gulf cae de 0,3385 (109/322) a 0,1584 (51/322), con precision casi sin cambios (0,2324 a 0,2417). Los 800 pasos desplazan el modelo hacia las clases mayoritarias a costa de la minoritaria que antes detectaba.
- Sobreponderacion de clases: levant genera 564 predicciones para 47 filas reales (precision 0,0195), nueve o doce predicciones por ejemplo real segun el calculo del autor.
- Clases con soporte insuficiente: magreb solo tiene 4 filas de desarrollo y 2 de test, por lo que su recall es 0 y su precision no es medible. Levant, con 47 filas de test, se declara no medible de forma fiable en ninguna direccion.
- Precision de egypt degradada de 0,4790 a 0,2121 tras el ajuste, mientras su recall apenas cambia (0,6732 a 0,6405).
- La perdida por batch muestra volatilidad: el ultimo batch (1,193809) esta muy por encima de la media de los ultimos 20 (0,727268); el autor no acredita convergencia.
- Licencia propietaria de Exclusive Movies Ltd (`proprietary-exclusive-movies-ltd`, archivo `LICENSE`): el uso comercial y la redistribucion requieren revisar los terminos del propietario, que no se detallan en la informacion disponible.
- Campo de idiomas de la ficha de Hugging Face sin declarar; el soporte dialectal se infiere solo de las etiquetas y la documentacion del autor.
- Ventana limitada a 64 tokens durante el entrenamiento: el comportamiento en textos largos no esta validado.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero si existe riesgo de etiquetado erroneo sistematico en las clases minoritarias descritas.
- Sin uso en produccion: los numeros publicados desaconsejan desplegar el modelo para etiquetado dialectal, moderacion, analisis de sentimiento o enrutamiento de usuarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-trained-800-20261225
- Ficha del autor y model card en el propio repositorio (README, seccion "Load proof", "Recipe", "Numbers" y "Licence")
- Archivo `LICENSE` en el repositorio (licencia propietaria Exclusive Movies Ltd)
- Checkpoint de origen mencionado en la model card: `mrex-sovereign-small-dialect-wce-s1` (sin URL especifica en la informacion disponible)
- Conjunto de datos citado: ArSarcasm-v2 (sin URL especifica en la informacion disponible)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.

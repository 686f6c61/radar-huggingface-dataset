# huggingface-mic/unispeech-large-1500h-cv-mic

## Resumen

`unispeech-large-1500h-cv-mic` es un artefacto de prueba (fixture) publicado por el usuario `huggingface-mic`, no un modelo utilizable. Deriva de `microsoft/unispeech-large-1500h-cv`, un modelo UniSpeech de preentrenamiento para representaciones de voz, pero ha sido reducido a una configuracion minima de 5,56 millones de parametros (frente a los cientos de millones del original) mediante la regla generica de reduccion de `sweep.py` del repositorio `transformers-mic`, que deja el modelo en 2 capas ocultas.

Su proposito es servir como fixture de integracion: un repositorio que empaqueta pesos reducidos, uso ejecutable con Transformers y un directorio de expectativas de framework, para validar que las integraciones de Transformers cargan y ejecutan correctamente la arquitectura `UniSpeechForPreTraining` sin necesidad de descargar el checkpoint completo. Los pesos son aleatorios (semilla 17) y no se ha realizado entrenamiento alguno; la unica garantia es que superan una puerta de sensibilidad a la entrada (cada perturbacion de las entradas mueve los logits al menos 0,001).

Es relevante unicamente en el contexto de pruebas de integracion y CI de la libreria Transformers. No debe emplearse para inferencia real, evaluacion de calidad ni produccion. El tag `test-artifact` existe precisamente para excluirlo de las busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UniSpeech (transformer para representaciones de voz), clase `UniSpeechForPreTraining` |
| Parametros totales | 5.563.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en float32; finito tambien en bfloat16 y float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es una version reducida de la arquitectura UniSpeech de Microsoft, orientada al preentrenamiento de representaciones de voz. La configuracion se ha reducido con la regla generica de `sweep.py` (`num_hidden_layers` = 2), manteniendo los mismos nombres de tensores que el checkpoint real `microsoft/unispeech-large-1500h-cv`. Los ficheros del procesador (`preprocessor_config.json`) se copiaron byte a byte del modelo original, de modo que el preprocesado de audio es identico al del checkpoint de referencia.

No hubo entrenamiento: los pesos son aleatorios con semilla 17. Para justificar que el fixture es ejecutable, se aplico una puerta de sensibilidad a la entrada que exige que cada perturbacion de las entradas mueva los logits al menos 0,001; la perturbacion mas debil (`input_values:halve`) produjo un desplazamiento de 0,794. El modelo es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. El fixture cubre todos los checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya config coincide tras la reduccion (clave de fixture `55994c9f75ff`).

## Capacidades

- Ejecucion del forward de `UniSpeechForPreTraining` con pesos y nombres de tensores equivalentes al checkpoint real.
- Validacion de integraciones de Transformers: carga de configuracion, procesador y pesos en el framework.
- Verificacion de estabilidad numerica en float32, bfloat16 y float16 (forward, loss y gradientes).
- Comprobacion de sensibilidad a la entrada mediante perturbaciones controladas.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues evaluadas ni modo thinking.

## Casos de uso

- Pruebas de integracion en CI de Transformers: cargar el fixture y ejecutar el forward para detectar regresiones en la clase `UniSpeechForPreTraining` sin descargar el checkpoint completo.
- Validacion de pipelines de audio: comprobar que el `preprocessor_config.json` copiado del modelo original se aplica correctamente sobre entradas de audio de prueba.
- Verificacion de compatibilidad de dtypes: ejecutar el modelo en float32, bfloat16 y float16 para asegurar que no aparecen NaN ni infinitos en loss y gradientes.
- Pruebas de sensibilidad: perturbar las entradas y comprobar que los logits cambian por encima del umbral de 0,001, como control de que el grafo computacional esta conectado.
- Desarrollo de herramientas de reduccion de modelos: servir como ejemplo reproducible del proceso de `sweep.py` y de `build_fixtures.py`.
- Documentacion de contratos de framework: usar el directorio de expectativas (`integrations/transformers/expectations`) como referencia de comportamiento esperado de la integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier metrica de calidad (WER, precisión, etc.) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (5,56 M de parametros, aproximadamente 22 MB de pesos); aun menor en float16 o bfloat16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: carga directa con Transformers (`UniSpeechForPreTraining`); no se ha validado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, la ejecucion es practicamente instantanea, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `huggingface-mic/unispeech-large-1500h-cv-mic` | 5,56 M | no disponible | Fixture de prueba | no disponible | Hugging Face |
| `microsoft/unispeech-large-1500h-cv` | no disponible en la informacion | no disponible | Preentrenamiento de voz real | no disponible | Hugging Face |
| Otros fixtures `*-mic` de `huggingface-mic` | variable (reducidos) | no disponible | Pruebas de integracion | no disponible | Hugging Face |

La comparacion relevante es con el checkpoint original de Microsoft: mismo procesador y misma arquitectura, pero el fixture reduce las capas a 2 y sustituye los pesos entrenados por pesos aleatorios. No es un sustituto funcional del modelo original.

## Limitaciones y advertencias

- Es un artefacto de prueba, no un modelo utilizable: los pesos son aleatorios y no producen representaciones de voz significativas.
- No debe usarse en produccion, evaluacion de calidad ni investigacion sobre voz.
- No dispone de licencia declarada; verificar antes de cualquier redistribucion.
- No se han documentado sesgos, pero al no haber entrenamiento, no aplica un analisis de sesgo convencional.
- El riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero las salidas son esencialmente ruido.
- La configuracion reducida (2 capas) no refleja el comportamiento del checkpoint completo; los resultados de integracion no son extrapolables al modelo original.
- El tag `test-artifact` lo excluye de busquedas de modelos candidatos; no debe tratarse como un modelo de referencia.
- No se han validado opciones de despliegue en servidores de inferencia (vLLM, TGI, etc.).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huggingface-mic/unispeech-large-1500h-cv-mic
- Modelo base: https://huggingface.co/microsoft/unispeech-large-1500h-cv
- Como se redujo el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/unispeech-large-1500h-cv-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de reduccion `sweep.py`: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion `build_fixtures.py`: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py

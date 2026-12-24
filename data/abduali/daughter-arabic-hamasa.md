# Abduali/daughter-arabic-hamasa

## Resumen

Daughter Arabic · Dīwān al-Ḥamāsa es un modelo de generacion de texto a nivel de caracter en arabe, desarrollado por Abduali, que adapta el checkpoint original "Daughter" de OpenAI a la antologia poetica clasica Dīwān al-Ḥamāsa recopilada por Abu Tammam. El modelo se entrenó con vocabulario arabe y frecuencias de caracteres derivadas exclusivamente del split de entrenamiento de esa antologia, lo que lo distingue de otros experimentos similares del mismo autor como daughter-arabic, basado en el corpus de Tarab.

Con aproximadamente 491.520 parametros (638.976 segun los metadatos del Hub) y una ventana de contexto fija de 128 posiciones, se trata de un experimento de escala muy reducida orientado a la investigacion: genera fragmentos de verso verosimiles pero no garantiza metrica ni rima. Su relevancia es metodologica, no aplicada: documenta de forma detallada el proceso de extraccion del corpus (871 extractos candidatos reducidos a 847 tras depurar duplicados), el particionado sin fugas por lineas o subcadenas compartidas, y las metricas de validacion y test a nivel de caracter, incluyendo una perplexidad de 8,679 y una tasa elevada de clipping del gradiente (89,3 % de las actualizaciones), señalada por el propio autor como digna de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de lenguaje a nivel de caracter, 128 posiciones de contexto; la model card no especifica si es transformer) |
| Parametros totales | 491.520 segun la model card (638.976 segun metadatos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 posiciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | No disponible (el corpus fuente OpenITI esta bajo CC BY-NC-SA 4.0; los pesos del sampler original no declaran licencia) |
| Formato de pesos | Safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: solo indica que es un modelo a nivel de caracter de 128 posiciones derivado del "original Chinese Daughter checkpoint" publicado por OpenAI. El vocabulario arabe y las frecuencias fijas de caracteres se construyeron exclusivamente con el split de entrenamiento de Dīwān al-Ḥamāsa.

El corpus proviene de la edicion comentada de al-Tabrizi (Shamela 6907), digitalizada por OpenITI, identificada como `0502IbnCaliTabriziShaybani.DiwanHamasa.Shamela0006907-ara1`. El extractor selecciona verso de las secciones de texto principal, excluyendo introduccion y notas, une lineas partidas y elimina atribuciones, puntuacion y vocalizacion. Tras depurar un pasaje repetido de 22 extractos y dos fragmentos redundantes, quedan 847 extractos repartidos en: entrenamiento (703 extractos, 3.053 lineas, 154.134 caracteres objetivo), validacion (94 / 391 / 19.468) y test (50 / 206 / 9.961). Los extractos que comparten una linea plegada o una subcadena de 18 caracteres permanecen en el mismo split para evitar fugas.

El entrenamiento se realizo en una Amodo H200 NVL durante 12 epocas, con ocho ventanas empaquetadas por batch y 128 posiciones por ventana. Optimizador AdamW con warmup de 60 pasos hasta 0,0015 y decaimiento coseno hasta 0,00015; semilla 857960057. El clipping del gradiente con norma 1,0 afecto a 1.618 de 1.812 actualizaciones (89,3 %), un porcentaje que el propio autor considera anormalmente alto. La evaluacion de validacion se hizo en la inicializacion, cada 50 actualizaciones y al final, con perdida de log-verosimilitud negativa en nats por caracter puntuado.

## Capacidades

- Generacion de texto a nivel de caracter en arabe, orientada a fragmentos de verso clasico.
- Salida con prompts de tipo `python sample.py 'لو كنت' --seed 42 --temperature 0.85 --length 90`, imprimiendo el texto completo incluido el prompt.
- Eliminacion de diacriticos y puntuacion en la salida.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades de vision, audio ni modo de pensamiento.
- No incluye restriccion explicita de metrica ni rima.

## Casos de uso

- Investigacion academica sobre modelos a nivel de caracter en arabe: permite reproducir y analizar el comportamiento de un sampler de OpenAI adaptado a un corpus real, con splits documentados y metricas de perdida por caracter.
- Estudio de corpus poeticos clasicos: el pipeline de extraccion sobre la edicion de al-Tabrizi sirve como referencia metodologica para otros proyectos de digitalizacion de antologias arabes.
- Analisis de fugas de datos en splits: el criterio de agrupacion por linea plegada o subcadena de 18 caracteres es un ejemplo reutilizable al disenar particiones para modelos de lenguaje.
- Educacion sobre perplexidad y confianza en modelos pequenos: con perplexidad de 8,679 y precision del 38,21% en prediccion de siguiente caracter, sirve para ilustrar el techo de un modelo de 0,5 M de parametros.
- Generacion de fragmentos experimentales de poesia arabe en entornos de investigacion, sin uso de produccion y con revision humana obligatoria.
- Analisis de sensibilidad al clipping del gradiente: la tasa del 89,3 % convierte al modelo en un caso de estudio para ajustar umbrales de clipping en entrenamientos de baja escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card reporta unicamente metricas internas de entrenamiento y evaluacion:

| Medicion | Valor |
|---|---:|
| Perdida de validacion inicial | 3,86574 |
| Perdida de validacion minima (paso 1.650) | 2,16779 |
| Perdida de validacion final (paso 1.812) | 2,17020 |
| Perdida de test del modelo seleccionado | 2,16091 |
| Perplexidad de caracter en test | 8,679 |
| Precision en todos los objetivos (test) | 38,21 % |
| Precision sobre letras (test) | 28,11 % |

El SHA-256 de los mejores pesos es `95627acf4a614bbdba19a3684bd8dd9084e24ebd69f6e499b34c07a44e4b1e85`. El test se excluyó tanto del entrenamiento como de la seleccion de checkpoint. La calidad poetica no ha sido evaluada formalmente.

## Requisitos de hardware

- Inferencia en CPU: la model card documenta explicitamente la generacion en CPU, coherente con los ~0,5 M de parametros del modelo (pesos del orden de unos pocos MB en float32).
- VRAM estimada: no disponible; por tamano de parametros, del orden de megabytes, sin necesidad de GPU.
- GPU recomendadas: no disponible; el entrenamiento se ejecuto en una Amodo H200 NVL, pero la inferencia no requiere acelerador.
- Compatibilidad con consumer GPU: si, cabe en cualquier GPU integrada o dedicada y en CPU.
- Opciones de despliegue: el repositorio incluye `requirements.txt` y `sample.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| daughter-arabic-hamasa (Abduali) | 491.520 | 128 posiciones | Caracter en arabe, antologia Hamasa | No disponible | Hugging Face |
| daughter-arabic (Abduali) | No disponible | No disponible | Caracter en arabe, corpus Tarab | No disponible | Hugging Face |
| Checkpoint "Daughter" original (OpenAI) | No disponible | No disponible | Caracter en chino | No declarada por el sampler | URL en la model card |

No se ha identificado un modelo comparable de igual escala y misma tarea con datos publicados lo suficientemente detallados; la comparativa se limita al ecosistema "Daughter" descrito por el autor.

## Limitaciones y advertencias

- El modelo puede emitir fragmentos verosimiles, formas inventadas y frases repetidas; no existe restriccion explicita de metrica ni de rima.
- La model card advierte explicitamente de que no se ha evaluado la calidad poetica.
- La precision sobre letras es solo del 28,11 %, lo que implica un alto riesgo de generaciones incorrectas a nivel lexico.
- Riesgo de alucinacion presente en cualquier generacion: el modelo produce texto plausible sin garantia de fidelidad al diwan.
- Limitacion de contexto severa (128 posiciones) y sin capacidad de manejar conversaciones multi-turno.
- Licencia del modelo no disponible: el corpus fuente OpenITI esta bajo CC BY-NC-SA 4.0, lo que impide usos comerciales del corpus; los pesos del sampler original de OpenAI no declaran licencia separada, por lo que el uso comercial de los pesos es incierto.
- Pueden persistir errores de transcripcion y fronteras de variante en los datos extraidos.
- La tasa de clipping del gradiente del 89,3 % sugiere posibles problemas de estabilidad numerica durante el entrenamiento.
- El uso en produccion no esta respaldado por ninguna evaluacion ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Abduali/daughter-arabic-hamasa
- Modelo homonimo separado (corpus Tarab): https://huggingface.co/Abduali/daughter-arabic
- Checkpoint original "Daughter" (OpenAI): https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
- Edicion comentada de al-Tabrizi (Shamela 6907): https://shamela.ws/book/6907
- OpenITI: https://openiti.org/documentation/
- Texto digital fijado (OpenITI): https://raw.githubusercontent.com/OpenITI/0525AH/54df944932a726b19c9fc93da4d68ce044a70bb6/data/0502IbnCaliTabriziShaybani/0502IbnCaliTabriziShaybani.DiwanHamasa/0502IbnCaliTabriziShaybani.DiwanHamasa.Shamela0006907-ara1
- Licencia CC BY-NC-SA 4.0 (corpus OpenITI): https://creativecommons.org/licenses/by-nc-sa/4.0/

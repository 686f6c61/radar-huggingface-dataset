# muser-audio/muser-singer-base-zh-15m

## Resumen

muser-singer-base-zh-15m es un modelo base de s�ntesis de voz cantada (singing voice synthesis) en mandarín desarrollado por muser-audio. Su particularidad es que aprende a pronunciar mandarín a partir de 218 personas leyendo en voz alta (corpus AISHELL-3), y después se adapta a una voz nueva con unos minutos de lectura normal, sin necesitar grabaciones cantadas. El modelo no genera audio directamente: predice parámetros acústicos de WORLD (105 valores cada 5 ms) que un vocoder convierte en audio a 32 kHz.

Con 15.029.073 parámetros y pesos en precisión media (30 MB), es un modelo extremadamente ligero pensado como punto de partida para adaptación de hablante (few-shot), no como cantante listo para producción. La adaptación completa se puede hacer en menos de 5 minutos en una RTX 4090 o unos 17 minutos en un Apple M4 Pro, y la inferencia no requiere GPU. Está publicado bajo licencia Apache-2.0 y entrenado con datos Apache-2.0, lo que facilita su uso y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de predicción de parámetros acústicos WORLD (entrada por trama de 5 ms: inicial, final, sílabas vecinas, posición en la sílaba, pitch y hablante) |
| Parametros totales | 15.029.073 (30 MB en precisión media) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; procesa por tramas de 5 ms |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión media) |
| Idiomas soportados | Mandarín (pinyin, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (model.safetensors, replay.safetensors) |
| Salida | 105 parámetros WORLD por trama: envolvente espectral (100), aperiodicidad (4), sonoridad (1) |
| Vocoder | WORLD, audio a 32 kHz |
| Pitch y ritmo | Provienen de la partitura (score), no se predicen |
| Datos de entrenamiento | AISHELL-3: 218 hablantes (42 hombres, 176 mujeres), 35,8 horas, más copias con estiramiento temporal |
| Entrenamiento | 34.000 pasos, 22 minutos en una RTX 4090 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo recibe, por cada trama de 5 ms, información lingüística y prosódica: la inicial y la final pinyin, las sílabas vecinas, la posición dentro de la sílaba, el pitch y el identificador de hablante. La salida son 105 parámetros WORLD por trama (100 de envolvente espectral, 4 de aperiodicidad y 1 de voicing), que el vocoder WORLD convierte en audio a 32 kHz. El pitch y el ritmo no los predice el modelo: se toman de la partitura.

El entrenamiento se realizó sobre AISHELL-3 (218 hablantes, 35,8 horas de lectura en mandarín, con copias estiradas en el tiempo) durante 34.000 pasos (22 minutos en una RTX 4090). El repositorio incluye además `replay.safetensors`, con 45 minutos de parámetros acústicos calculados de AISHELL-3 (sin audio), que se mezclan al 15% durante la adaptación para evitar el olvido del mandarín. El hablante 0 es el slot reservado para una voz nueva y parte de la media de los 218 hablantes originales.

## Capacidades

- Síntesis de voz cantada en mandarín a partir de pinyin y partitura (pitch y timing externos).
- Adaptación de hablante few-shot: con una lectura de las letras de una canción (el estudio reporta 172 segundos para 22 líneas) se adapta a una voz nueva; no requiere grabaciones cantadas.
- Eficiencia de datos: en escucha ciega, unos 40 minutos de grabaciones no fueron preferidos frente a 4 minutos.
- Mejora tras adaptación: con una nueva canción, la versión adaptada con una sola lectura de las letras fue preferida frente a un modelo anterior sin adaptar en 9 de 10 preguntas.
- Salida acústica para WORLD: permite manipular pitch, timing y parámetros antes de la síntesis final con el vocoder.
- Funciona sin GPU en la fase de síntesis; la adaptación se ejecuta en M4 Pro o RTX 4090.
- No incluye tool calling, agentes, visión ni capacidades multilingües: está limitado al mandarín.

## Casos de uso

- Adaptación de voz personal para demos musicales: un usuario graba unas líneas leyendo las letras y el pipeline (trainer.py con `--method base`) adapta el modelo a su timbre para cantar la canción completa en menos de 5 minutos en una RTX 4090.
- Investigación en síntesis de voz cantada: el modelo sirve como baseline reproducible y ligero (15 M parámetros, 35,8 h de datos) para experimentos de adaptación de hablante y evaluación de vocoders WORLD.
- Prototipado de canciones en estudio: compositores que necesitan una maqueta vocal en mandarín a partir de letras y partitura pueden generar parámetros acústicos y audio sin depender de un cantante.
- Experimentos de personalización con pocos datos: el modelo permite comparar estrategias de adaptación (duración de lectura, mezcla de replay, congelación de capas) sobre una arquitectura pequeña y un dataset público.
- Educación y docencia en síntesis: por su tamaño reducido y entrenamiento de 22 minutos en una GPU de consumo, es apto para laboratorios de másters o talleres que quieran reproducir un pipeline TTS completo.
- Evaluación de vocoders y representaciones acústicas: al separar la predicción de parámetros WORLD de la síntesis final, permite estudiar el impacto de la envolvente espectral, la aperiodicidad y el voicing de forma aislada.
- Despliegue en entornos con recursos limitados: al no necesitar GPU para cantar y ocupar 0,2 GB de repositorio, puede ejecutarse en ordenadores portátiles o máquinas de desarrollo modestas para prototipos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las medidas reportadas por el autor son de escucha y adaptación:

| Medida | Resultado reportado |
|---|---|
| Adaptación con una lectura de 22 líneas de letra (172 s) | Permitió cantar la canción completa con una voz masculina adulta |
| Escucha ciega: 40 minutos de grabaciones frente a 4 minutos | Sin preferencia por las 40 minutos |
| Canción nueva con una lectura de letras: modelo adaptado frente a modelo anterior sin adaptar | Preferido en 9 de 10 preguntas |
| Contexto de evaluación | 1 hablante y 1 oyente (la misma persona); reporte técnico no publicado (en chino) |

## Requisitos de hardware

- Pesos del modelo: 30 MB en precisión media; el repositorio completo ocupa 0,2 GB.
- Inferencia (sing.py): no necesita GPU; puede ejecutarse en CPU.
- Adaptación de hablante (trainer.py con `--method base`): unos 17 minutos en un Apple M4 Pro y menos de 5 minutos en una RTX 4090.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos (30 MB) y el perfil de entrenamiento reportado (RTX 4090) cabe holgadamente en GPUs de consumo actuales.
- Opciones de despliegue: el proyecto muser-singer (trainer.py y sing.py) que descarga los archivos automáticamente con el método `base`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de entrenamiento/adaptación.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia técnica aportada es el corpus AISHELL-3 (base de datos TTS multi-hablante en mandarín, no un modelo generativo comparable).

| Modelo | Parametros | Contexto / alcance | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| muser-singer-base-zh-15m | 15.029.073 | Mandarín, tramas de 5 ms, salida WORLD a 32 kHz | Medidas subjetivas del autor (ver arriba) | Apache-2.0 | Disponible en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un punto de partida, no un cantante: usado directamente sin adaptación, la dicción es pobre.
- Evaluación limitada: un solo hablante (adulto masculino) y un solo oyente, que además es la misma persona; los resultados no son generalizables.
- No probado con voces femeninas, infantiles ni con acentos regionales; el 81% de los hablantes del corpus de entrenamiento son mujeres.
- Solo mandarín; la frase prosódica deriva de reglas fijas, sin emoción ni hábitos personales.
- El pitch y el ritmo provienen de la partitura; el modelo debe grabarse/leerse aproximadamente a la altura a la que se quiera cantar, y los pitches muy alejados de las grabaciones suenan sintéticos.
- Riesgo de uso indebido: el autor pide adaptar solo a la propia voz o a voces con consentimiento explícito, no usar para suplantación y declarar el origen sintético al publicar.
- El contexto de evaluación es un informe técnico no publicado en chino, lo que dificulta la verificación independiente.
- Sin benchmarks objetivos públicos (MOS, MCD, F0 RMSE): la comparación cuantitativa con otros sistemas no es posible con la información disponible.
- Licencia Apache-2.0 permisiva para uso comercial, pero los datos de entrenamiento (AISHELL-3, Apache-2.0) y las condiciones éticas del autor deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/muser-audio/muser-singer-base-zh-15m
- Repositorio GitHub: https://github.com/muser-audio/muser-singer
- Informe técnico (chino, no publicado): https://github.com/muser-audio/muser-singer/blob/main/docs/read-once-sing.md
- Corpus AISHELL-3: https://www.openslr.org/93/
- Paper AISHELL-3 (arXiv:2010.11567): https://arxiv.org/abs/2010.11567

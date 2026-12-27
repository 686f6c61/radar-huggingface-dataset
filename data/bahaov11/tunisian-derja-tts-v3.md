# bahaov11/tunisian-derja-tts-v3

## Resumen

Tunisian Derja TTS v3 es un ajuste fino (fine-tune) del modelo Chatterbox Multilingual, en concreto del checkpoint `oddadmix/lahgtna-chatterbox-v1`, orientado a la síntesis de voz en derja tunecina (arabe dialectal de Túnez). Lo desarrolla el usuario bahaov11 y resuelve un problema concreto: la mayoria de los sistemas TTS multilingues cubren arabe estandar (Fusha/MSA) pero no dialecto tunecino con una pronunciacion aceptable. La version v3 retoma la receta de v1 (3 epocas, enmascarado de prompt de 150 tokens) tras un intento de v2 que, segun el autor, presentaba sobreajuste.

El modelo es una adaptacion parcial: unicamente se entrena el submodelo T3 (texto a tokens de habla), mientras que el codificador de voz y el decodificador S3Gen permanecen congelados. Esto implica que la identidad vocal no esta fijada en los pesos: se obtiene en tiempo de inferencia a partir de un clip de referencia de 6 a 10 segundos. El repositorio tiene un tamano de 2,1 GB, se distribuye bajo licencia MIT y fue entrenado el 20 de diciembre de 2026 en una unica GPU T4 (~5,9 horas).

La relevancia practica del modelo radica en que, pese a ser un experimento de baja difusion (0 descargas, 0 likes en Hugging Face), publica de forma transparente las limitaciones del entrenamiento, incluido un aviso de que la perdida de validacion fue NaN en las 43 evaluaciones, por lo que no existe curva de evaluacion utilizable. El propio autor recomienda juzgar el checkpoint escuchando las muestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T3 (texto a tokens de habla) de Chatterbox Multilingual, con codificador de voz y decodificador S3Gen congelados |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (etiqueta `ar`); derja tunecina con ranura de idioma `tn` |
| Licencia | MIT |
| Formato de pesos | Safetensors (`t3_mtl23ls_v2.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Chatterbox Multilingual. En lugar de entrenar de extremo a extremo, v3 congela el codificador de voz y el decodificador S3Gen y ajusta solo el modelo T3, que convierte texto en tokens de habla. La voz resultante se controla mediante un clip de referencia (6–10 s) en el momento de la generacion, de modo que el checkpoint no memoriza un hablante concreto. El repositorio contiene unicamente los pesos ajustados `t3_mtl23ls_v2.safetensors`.

El entrenamiento parte del base Lahgtna y usa 9.629 clips unicos de entrenamiento (18,23 h) tras un filtrado ligero del corpus LinTO tunecino (SNR >= 12, puntuacion de derja >= 0, clips de 3 a 12 s) mas 705 clips (0,63 h) de Elyadata/SLURP-TN. Se aplico un sobremuestreo x2 de clips ricos en vocabulario de atencion al cliente y marcadores tunecinos, con un tope del 15 % de filas extra, llegando a 11.328 filas de entrenamiento (21,52 h) y un conjunto de desarrollo de 230 clips. La receta consistio en 3 epocas, 4.248 pasos, tasa de aprendizaje 1,5e-5 con 50 pasos de calentamiento, lote efectivo de 8 (lote 2 x acumulacion 4), `mask_prompt_tokens=150`, precision fp16 y ~5,9 h en una T4. La perdida media de entrenamiento fue aproximadamente 6,26 (primer valor registrado ~7,78, ultimo ~6,73). En ortografia se decidio mantener la grafia con ق pese a que el tokenizador incluye ڨ پ چ ڤ, porque el corpus no contiene ninguna de esas letras, de modo que entrenamiento y generacion usan la misma convencion.

## Capacidades

- Sintesis de voz (texto a audio) en derja tunecina escrita en alfabeto arabe.
- Clonacion de voz mediante clip de referencia de 6 a 10 segundos, sin necesidad de reentrenar.
- Soporte de palabras en frances con cambio de codigo (code-switching): se escriben en alfabeto latino y se insertan en el texto arabe.
- Ranura de idioma `tn` dentro del modelo Chatterbox Multilingual.
- No traduce de Fusha/MSA a derja: hay que proporcionar el texto ya escrito en derja.
- No se ha documentado soporte de tool calling, agentes, vision ni modo de razonamiento; el pipeline es `text-to-speech`.

## Casos de uso

- Confirmaciones de pedidos en comercio electronico: el autor publica muestras concretas con textos de confirmacion de pedido de varias frases, generados con voces de referencia profesionales en tunecino. Encaja porque la ortografia de derja y el vocabulario de atencion al cliente fueron objeto de sobremuestreo durante el entrenamiento.
- Atencion al cliente por voz automatizada: el sobremuestreo x2 de clips con vocabulario de soporte busca precisamente mejorar la pronunciacion en este dominio, y el uso de un clip de referencia permite fijar una voz de marca.
- Aplicaciones de transporte y logistica con avisos hablados: el conjunto Elyadata/SLURP-TN aporta clips de dominio de voz (intenciones de asistente) que complementan al corpus LinTO.
- Locucion de contenido para redes sociales en tunecino: al no estar fijada la voz, se pueden generar distintas voces masculinas o femeninas cambiando el clip de referencia, como muestran las muestras con "Girl 2" y tres voces masculinas.
- Accesibilidad y lectura en voz alta para usuarios tunecinos: convierte texto derivado de derja a audio, un nicho que los TTS de arabe estandar no cubren con naturalidad.
- Prototipado de asistentes conversacionales con cambio de codigo arabe-frances: el modelo admite palabras francesas en latino dentro del texto arabe, lo que refleja el habla real de Tunez.
- Evaluacion comparativa interna de recetas de ajuste fino: el repositorio conserva el checkpoint del paso 4.000 y el final (paso 4.248) y ofrece muestras A/B para escuchar las diferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe evaluacion formal de MOS (Mean Opinion Score) ni de CER (Character Error Rate), y que la perdida de validacion fue NaN en las 43 evaluaciones realizadas, por lo que no hay curva de validacion utilizable. La unica perdida documentada es la de entrenamiento (~6,26 de media). La valoracion de la calidad se ha hecho mediante escucha subjetiva de muestras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2,1 GB y se distribuye en fp16, lo que sugiere un requisito de memoria del orden de 2 GB de pesos mas el overhead de inferencia de Chatterbox (no confirmado).
- GPU de entrenamiento documentada: una unica Nvidia T4 en Kaggle, con un tiempo de entrenamiento de ~5,9 horas para 4.248 pasos con lote efectivo 8 en fp16.
- GPU recomendadas para inferencia: no disponibles en la informacion proporcionada; por tamano de pesos, cabe previsiblemente en GPU de consumo (no verificado).
- Opciones de despliegue: el autor no documenta alternativas a la carga del modelo base Chatterbox Multilingual y la sustitucion del fichero `t3_mtl23ls_v2.safetensors`; no hay informacion sobre vLLM, llama.cpp, Ollama ni TGI, y el pipeline declarado es `text-to-speech` con libreria `chatterbox`.
- Latencia y throughput: no disponibles. Las muestras publicadas se generaron a velocidad 0,95, pero no se indica tiempo de sintesis.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tunisian Derja TTS v3 (este) | No disponible | No disponible | Sin MOS/CER; eval loss NaN | MIT | Repositorio privado en Hugging Face |
| oddadmix/lahgtna-chatterbox-v1 (base) | No disponible | No disponible | No disponible | MIT | Publico en Hugging Face |
| Chatterbox Multilingual (original) | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible |
| Otros TTS de derja tunecina | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de parametros de los modelos comparables, por lo que la comparativa se limita a licencia y disponibilidad. Un punto diferencial claro es la restriccion de acceso: v3 se describe como repositorio privado, mientras que la base Lahgtna es publica y MIT.

## Limitaciones y advertencias

- Ausencia de evaluacion objetiva: no hay MOS ni CER, y la perdida de validacion fue NaN en las 43 evaluaciones, de modo que la calidad solo esta respaldada por escucha subjetiva del autor.
- Riesgo de sobreajuste documentado: la version v2, con 6 epocas sobre un subconjunto pequeno, se percibia peor que v1, lo que llevo a volver a la receta de 3 epocas.
- Ortografia restringida: el tokenizador incluye ڨ پ چ ڤ pero el corpus tiene cero ocurrencias, asi que la generacion debe usar la grafia con ق; escribir esas letras puede degradar el resultado.
- Idioma muy acotado: solo derja tunecina; no traduce Fusha/MSA a derja y no cubre otros dialectos arabes.
- Licencia del dataset parcialmente incierta: LinTO (CC-BY-4.0, atribucion a LINAGORA / LinTO) es compatible, pero Elyadata/SLURP-TN no declara licencia en su pagina de Hugging Face y el autor no reclama ninguna para esa porcion. Esto puede afectar a un uso comercial en produccion.
- Consentimiento de voces: los hablantes del dataset no consintieron la clonacion de voz; hay que usar un clip de referencia con consentimiento para cualquier publicacion o uso final, y restringir el uso a contextos neutros o de atencion al cliente.
- Marca de agua: el audio generado lleva la marca de agua de Chatterbox; si se publica, debe declararse que la voz es generada por IA.
- Sesgos: no se ha documentado analisis de sesgos en vocabulario, acento o genero.
- Riesgo de alucinacion en el texto: no aplica de la misma forma que en LLM de texto, pero un TTS puede producir pronunciaciones incorrectas o artefactos audibles; no hay datos de tasa de error.
- Estado del repositorio: privado, 0 descargas y 0 likes, sin soporte comunitario demostrado; los dos ultimos checkpoints son los unicos conservados (paso 4.000 y final 4.248), no se guardo el checkpoint de la epoca 2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bahaov11/tunisian-derja-tts-v3
- Modelo base: https://huggingface.co/oddadmix/lahgtna-chatterbox-v1
- Dataset LinTO tunecino: https://huggingface.co/datasets/linagora/linto-dataset-audio-ar-tn
- Dataset SLURP-TN: https://huggingface.co/datasets/Elyadata/SLURP-TN
- Muestras de audio: carpeta `samples/` dentro del repositorio del modelo

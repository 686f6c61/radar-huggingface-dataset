# Fatima6216/whisper-small-urdu

## Resumen

whisper-small-urdu es un ajuste fino de openai/whisper-small (244 millones de parametros) especializado en reconocimiento automatico del habla en urdu. Lo desarrolla Fatima Ismail, investigadora predoctoral en ingenieria informatica en la NUST (Pakistan), y se publica bajo licencia Apache 2.0. El modelo resuelve un problema concreto de bajos recursos: el whisper-small original, entrenado de forma multilingue, obtiene un WER del 41,1 % en el conjunto de test FLEURS ur_pk, mientras que este ajuste lo reduce al 28,2 % (una mejora relativa del 31 %) y el CER del 16,8 % al 10,1 % (40 % relativo).

La arquitectura es la del transformer encoder-decoder de Whisper, con 241.734.912 parametros reales en safetensors y una ventana de contexto de audio de 30 segundos, que es la nativa de la familia Whisper. El entrenamiento se realizo sobre la particion de entrenamiento de FLEURS en urdu de Pakistan, con 1.500 pasos en una unica GPU NVIDIA T4, lo que lo convierte en un ejemplo de ajuste fino asequible para una lengua de bajos recursos.

Su relevancia actual radica en que demuestra que un ajuste fino ligero y bien documentado, con una normalizacion de texto explicita, puede mejorar de forma sustancial un modelo multilingue en un idioma concreto. Es un punto de partida util para pipelines de transcripcion en urdu y para investigacion sobre normalizacion ortografica en escrituras arabigas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por ventana (nativa de Whisper) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32/fp16) |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura completa de Whisper small: un encoder convolucional mas transformer que procesa espectrogramas mel de 80 canales en ventanas de 30 segundos, y un decoder autorregresivo que genera tokens de texto. No hay cambios estructurales respecto al modelo base; todo el trabajo es un ajuste fino supervisado sobre pares audio-transcripcion.

El entrenamiento uso la particion train de FLEURS ur_pk, con 1.500 pasos, batch de 16, learning rate de 1e-5 con 150 pasos de warmup y decaimiento lineal, optimizador AdamW, precision mixta fp16 y gradient checkpointing en una sola NVIDIA T4. El mejor checkpoint se selecciono en el paso 1.250 por WER de validacion (28,7 %). Una innovacion destacable no es arquitectonica sino de evaluacion: se aplico una normalizacion Unicode NFKC del texto urdu que unifica formas arabes y urdu de la misma letra (ي/ى a ی, ك a ک, ه a ہ), convierte digitos urdu y arabigo-indicos a ASCII, elimina diacriticos y caracteres de ancho cero, y elimina puntuacion. Esta normalizacion se aplico por igual a referencias, objetivos de entrenamiento y predicciones, de modo que las cifras de WER solo son comparables con otras evaluaciones que usen las mismas reglas.

## Capacidades

- Transcripcion de voz a texto en urdu a partir de audio de 16 kHz mono.
- Generacion de texto sin puntuacion y sin diacriticos, tal como se definio en la normalizacion de entrenamiento.
- Manejo de audio de hasta 30 segundos por ventana; para audios mas largos es necesario trocear o usar el pipeline con chunking.
- Reconoce habla leida y relativamente limpia, que es el dominio de FLEURS.
- No soporta traduccion a otros idiomas de forma fiable (el ajuste se hizo solo con tarea transcribe).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente: es un modelo puramente ASR.
- Capacidad multilingue limitada al urdu; el resto de idiomas del modelo base no se han evaluado tras el ajuste.

## Casos de uso

- Transcripcion de audios de investigacion en urdu: el modelo permite convertir corpus de habla leida en texto para analisis linguistico o entrenamiento de otros sistemas, con la ventaja de que su WER en FLEURS ur_pk (28,2 %) es claramente inferior al del whisper-small original (41,1 %).
- Generacion de subtitulos para contenido educativo en urdu: para clases grabadas o pódcasts con habla relativamente clara, el modelo produce transcripciones utiles que despues pueden revisarse manualmente; conviene trocear el audio en ventanas de 30 segundos.
- Preprocesado de datos para pipelines de NLP en urdu: las transcripciones sin diacriticos y normalizadas encajan directamente con tecnicas de limpieza posteriores, lo que reduce el trabajo de normalizacion en la etapa siguiente.
- Investigacion sobre reconocimiento de habla en lenguas de bajos recursos: sirve como linea base reproducible (hardware T4, hiperparametros documentados) para comparar tecnicas de regularizacion como SpecAugment o aumento de datos.
- Prototipado de asistentes de voz en urdu: aunque no es conversacional, puede integrarse como primer modulo ASR en un pipeline que despues pase el texto a un LLM; su tamano (244 M de parametros) permite desplegarlo en una GPU consumer.
- Evaluacion de normalizacion ortografica: el modelo y su documentacion permiten estudiar cuanto del error aparente en urdu proviene de variantes de escritura (ي frente a ی, digitos, espaciado) frente a errores reales de reconocimiento, gracias a la diferencia entre CER (10,1 %) y WER (28,2 %).
- Analisis de habla infantil o con trastornos: dado el interes declarado de la autora, el modelo puede servir como componente inicial en estudios de evaluacion automatica del habla, aunque requerira validacion especifica porque solo se entreno con habla leida adulta de FLEURS.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre FLEURS ur_pk test con normalizacion y decodificacion greedy:

| Modelo | Test WER | Test CER |
|---|---|---|
| openai/whisper-small (zero-shot) | 41,1 % | 16,8 % |
| whisper-small-urdu (este modelo) | 28,2 % | 10,1 % |

Comparacion de decodificacion en validacion:

| Decodificacion | WER validacion | CER validacion | Tiempo |
|---|---|---|---|
| Greedy | 28,85 % | 10,37 % | 103 s |
| Beam search (5 haces) | 29,96 % | 10,65 % | 255 s |

Greedy resulto mas rapido y ligeramente mas preciso, por lo que es la configuracion usada en el test. WER de validacion en el mejor checkpoint (paso 1.250): 28,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (244 M de parametros), alrededor de 0,5 GB en cuantizacion de 8 bits y unos 0,25 GB en 4 bits, sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio entrenamiento se hizo en una NVIDIA T4. Funciona tambien en A100, H100, RTX 4090, RTX 3090 y GPUs consumer de gama media.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien puede ejecutarse en CPU con latencias mayores.
- Opciones de despliegue: transformers pipeline (referencia de la model card), vLLM no aplica de forma nativa a ASR, llama.cpp no soporta Whisper de forma directa, faster-whisper y whisper.cpp son alternativas viables tras conversion de pesos; TGI no esta orientado a ASR.
- Latencia y throughput: no se han publicado cifras de throughput en la informacion disponible; el unico dato temporal es el de evaluacion (103 s para el conjunto de validacion con greedy en una T4, sin especificar el numero de utterances).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER FLEURS ur_pk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-urdu | 244 M | 30 s | 28,2 % (declarado) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s | 41,1 % (zero-shot, misma evaluacion) | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de otros ajustes finos de Whisper para urdu en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la referencia de la familia Whisper.

## Limitaciones y advertencias

- Solo habla leida: FLEURS contiene frases leidas; el rendimiento en habla conversacional, con ruido o telefonica sera previsiblemente peor.
- Sobreajuste: la perdida de entrenamiento bajo hasta aproximadamente 0,003 mientras la de validacion subio a partir del paso 250, de modo que la mayor parte de la mejora se produjo pronto; se espera que regularizacion (SpecAugment, dropout) y mas datos ayuden.
- Patrones de error documentados: confusion entre letras homofonas (ذ/ز, ت/ط), confusiones de sonoridad y aspiracion (چ/ج, گھ/خ) y espaciado inconsistente de palabras (جارہا frente a جا رہا).
- Salida sin puntuacion y sin diacriticos por diseno; si se necesita texto puntuado habra que posprocesar.
- Las cifras de WER solo son comparables con evaluaciones que apliquen la misma normalizacion Unicode descrita; otras metricas publicadas pueden no ser directamente equiparables.
- Algunas transcripciones de referencia de FLEURS contienen errores ortograficos, lo que introduce ruido en la evaluacion.
- Riesgo de alucinacion en pasajes de silencio o ruido, comportamiento comun en la familia Whisper; conviene aplicar deteccion de actividad vocal y filtros de repeticion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del dataset FLEURS y del modelo base para el caso concreto.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; no hay validacion independiente publicada.
- Modelo de bajas descargas (6) y reciente, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fatima6216/whisper-small-urdu
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- ORCID de la autora: https://orcid.org/0009-0007-5457-9002
- LinkedIn de la autora: https://www.linkedin.com/in/fatima-ismail-66131b174/

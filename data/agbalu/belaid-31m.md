# agbalu/Belaid-31M

## Resumen

Belaid-31M es un modelo de clasificación de tokens de 31,4 millones de parámetros desarrollado por agbalu para la restauración de puntuación y mayúsculas en cabileño (taqbaylit, código `kab_Latn`), una lengua bereber de bajos recursos. Se obtiene por ajuste fino del modelo base agbalu/Masinissa-31M y está diseñado para procesar texto sin puntuar ni capitalizar, como las transcripciones brutas de ASR generadas por agbalu/Fadhma-300M, prediciendo por token los signos de puntuación y la capitalización de cada palabra.

El modelo opera estrictamente mediante clasificación de tokens, sin modificar la ortografía subyacente de los caracteres. Su ventana de contexto es de 128 subpalabras, lo que lo orienta a enunciados individuales; para prosa continua o párrafos largos el autor recomienda su variante Belaid-75M, con 1.024 tokens de contexto. Es relevante porque cubre una carencia habitual en pipelines de ASR para lenguas de bajos recursos: la ausencia de puntuación y mayúsculas en las transcripciones, con resultados medidos sobre Common Voice 22.0 y sobre prosa cabileña fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de clasificación de tokens (token classification) sobre backbone agbalu/Masinissa-31M |
| Parametros totales | 31.423.751 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 subpalabras |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Cabileño (taqbaylit, `kab_Latn`) |
| Licencia | agbalu-community-model-1.0 (uso no comercial gratuito; uso comercial sujeto a acuerdo) |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

Belaid-31M es un modelo de clasificación de tokens construido por ajuste fino del backbone agbalu/Masinissa-31M. La tarea se formula como etiquetado por token con dos cabezas conceptuales: puntuación, con cinco clases (`NONE`, `COMMA`, `PERIOD`, `QUESTION`, `COLON`), y capitalización, con dos clases (`LOWER`, `UPPER_INIT`). Los signos de exclamación y los puntos y coma se mapean a `PERIOD` debido al escaso soporte en los datos de entrenamiento. El modelo incluye un método auxiliar `restore()` que alinea las predicciones de subpalabras con palabras completas, aplicando mayúsculas a los caracteres de la palabra y adjuntando los signos de puntuación.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Los datos de evaluación indican que el ajuste se realizó sobre el split de test de Common Voice 22.0 en cabileño (5.160 frases, 26.969 palabras, tras descontaminación) y que se reservó prosa larga del corpus `imsidag/kabyle-corpus-hca` (45.028 registros, 1.000.928 palabras) como conjunto fuera de dominio. El modelo requiere `trust_remote_code=True` para cargar el código personalizado.

## Capacidades

- Restauración de puntuación en cabileño: inserta o etiqueta comas, puntos, signos de interrogación y dos puntos por token.
- Restauración de mayúsculas: capitaliza la primera letra de palabras, con especial rendimiento en nombres propios no iniciales.
- Clasificación de tokens sin alterar la ortografía: no modifica caracteres, solo añade marcas y mayúsculas.
- Postprocesado de ASR: pensado para limpiar transcripciones acústicas brutas de agbalu/Fadhma-300M.
- Normalización de texto: recapitalización y puntuación de corpus web o en minúsculas.
- Soporte de entrada de enunciado único de hasta 128 subpalabras.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de forma nativa; es un modelo especializado de etiquetado.

## Casos de uso

- Postprocesado de ASR en cabileño: integrar Belaid-31M tras el reconocedor Fadhma-300M para convertir transcripciones sin puntuar en texto legible con puntos, comas y mayúsculas, aprovechando su 86,3 % de coincidencia exacta por frase en Common Voice.
- Normalización de corpus web: recapitalizar y puntuar textos cabileños raspados de la web o almacenados en minúsculas antes de usarlos para entrenar otros modelos o indexarlos.
- Generación de subtítulos y transcripciones: aplicar el modelo a enunciados cortos de audio para producir subtítulos con puntuación estándar en plataformas de vídeo o archivos orales.
- Limpieza de datasets para investigación lingüística: restaurar puntuación en corpus de bajos recursos para facilitar análisis sintácticos y estudios de frecuencia de signos.
- Preprocesado de entradas para modelos generativos: añadir puntuación y mayúsculas a prompts o textos de entrada antes de pasarlos a un modelo de lenguaje cabileño, mejorando la segmentación de frases.
- Evaluación de calidad de ASR: usar las marcas predichas para detectar límites de frase y errores de segmentación en pipelines de reconocimiento de voz.
- Herramientas educativas y de accesibilidad: presentar textos cabileños correctamente puntuados en materiales didácticos o interfaces de lectura.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Common Voice 22.0 cabileño, split de test descontaminado (5.160 frases, 26.969 palabras), frente a una línea base heurística que capitaliza la primera palabra y añade un punto final:

| Metrica | Baseline | Belaid-31M |
|---|---|---|
| Macro-F1 sobre marcas | 0,227 | 0,793 |
| Exactitud del signo final de frase | 0,837 | 0,970 |
| Coincidencia exacta (marcas + mayúsculas, frase completa) | 0,592 | 0,863 |
| F1 de capitalización de nombres propios no iniciales | 0,000 | 0,933 |

Rendimiento por clase de puntuación en el mismo conjunto:

| Etiqueta | Soporte | Predichas | Precision | Recall | F1 |
|---|---|---|---|---|---|
| `NONE` | 20.904 | 20.897 | 0,989 | 0,988 | 0,988 |
| `COMMA` | 804 | 843 | 0,680 | 0,713 | 0,696 |
| `PERIOD` | 4.357 | 4.351 | 0,978 | 0,976 | 0,977 |
| `QUESTION` | 861 | 838 | 0,911 | 0,886 | 0,898 |
| `COLON` | 43 | 40 | 0,625 | 0,581 | 0,602 |

Evaluación fuera de dominio sobre prosa larga de `imsidag/kabyle-corpus-hca` (45.028 registros, 1.000.928 palabras):

| Metrica | Baseline | Belaid-31M |
|---|---|---|
| Macro-F1 sobre marcas | 0,168 | 0,635 |
| Exactitud del signo final de frase | 0,925 | 0,955 |
| F1 de capitalización de nombres propios no iniciales | 0,000 | 0,674 |
| F1 de `COMMA` | 0,000 | 0,580 |
| F1 de `COLON` | 0,000 | 0,721 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 31,4 millones de parámetros; en fp32 ocupa aproximadamente 0,13 GB de pesos y en fp16 unos 0,06 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM, incluidas RTX 3060, RTX 4090, A100 y H100; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las tarjetas actuales e incluso en hardware integrado.
- Opciones de despliegue: transformers con `trust_remote_code=True`; el modelo es de clasificación de tokens y no se documentan otros formatos de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Belaid-31M | 31,4 M | 128 subpalabras | Puntuación y mayúsculas en cabileño | agbalu-community-model-1.0 | Hugging Face |
| Belaid-75M | No disponible | 1.024 tokens | Puntuación y mayúsculas en cabileño (prosa larga) | No disponible | Hugging Face |
| Masinissa-31M | No disponible | No disponible | Modelo base de Belaid-31M | No disponible | Hugging Face |
| Fadhma-300M | No disponible | No disponible | ASR en cabileño (modelo complementario) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la referencia del autor a que Belaid-75M está pensado para párrafos y prosa continua.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado principalmente con Common Voice 22.0, puede reflejar la distribución de ese corpus y degradarse en dominios alejados.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens no genera texto libre, pero puede insertar o omitir signos de puntuación incorrectamente, especialmente comas y dos puntos, con F1 de 0,696 y 0,602 en dominio y 0,580 y 0,721 fuera de dominio.
- Limitaciones de contexto: la ventana de 128 subpalabras lo restringe a enunciados cortos; para párrafos o prosa continua el autor recomienda Belaid-75M.
- Limitaciones de idioma: solo cubre cabileño (`kab_Latn`); no está entrenado para otras lenguas bereberes ni para otros idiomas.
- Restricciones de licencia: la licencia agbalu-community-model-1.0 permite uso personal no comercial, educativo, de investigación y comunitario; el uso por empresas, servicios de pago, trabajo para clientes y salidas monetizadas requiere un acuerdo comercial separado, y se aplican también los términos del modelo base.
- Caveats de producción: requiere `trust_remote_code=True`, los signos de exclamación y los puntos y coma se mapean a `PERIOD`, y el modelo no realiza segmentación estructural de documentos ni redivisión de párrafos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Belaid-31M
- Licencia del modelo: https://huggingface.co/agbalu/Belaid-31M/blob/main/LICENSE-MODEL
- Modelo base Masinissa-31M: https://huggingface.co/agbalu/Masinissa-31M
- Variante para prosa larga Belaid-75M: https://huggingface.co/agbalu/Belaid-75M
- Base de Belaid-75M Masinissa-73M: https://huggingface.co/agbalu/Masinissa-73M
- Modelo ASR complementario Fadhma-300M: https://huggingface.co/agbalu/Fadhma-300M
- Dataset Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Corpus cabileño HCA: https://huggingface.co/datasets/imsidag/kabyle-corpus-hca
- Contacto para acuerdos comerciales: abderahmane.ainouche.ai@gmail.com

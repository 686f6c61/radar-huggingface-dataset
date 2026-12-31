# Flo976/malagasy-tts

## Resumen

Malagasy TTS es un modelo de síntesis de voz (text-to-speech) para malgache oficial, desarrollado por el usuario Flo976. Convierte texto en audio hablado mediante dos voces sintéticas, una femenina y otra masculina, ambas generadas artificialmente: ninguna corresponde a una grabación de una persona real y, según el autor, se compararon con 777 voces conocidas para evitar imitar a un individuo existente.

El modelo destaca por su reducido tamaño (21 MB según las insignias de la model card) y por estar exportado en formato ONNX, lo que permite ejecutarlo en CPU sin conexión a internet. Esto lo orienta a escenarios de despliegue en dispositivos con recursos limitados, algo especialmente relevante para el malgache, un idioma de bajos recursos computacionales. El repositorio ocupa 0,0 GB y no registra descargas ni valoraciones en el momento de la consulta.

La model card incluye resultados de una evaluación propia sobre 120 frases no vistas durante el entrenamiento, comparando las dos voces del modelo con otro sistema público de voz en malgache (mg-voca) y con lectores humanos reales. Estos datos permiten situar el modelo en calidad percibida, aunque la propia tarjeta advierte de que solo una persona hablante nativa ha revisado las voces hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech exportado en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malgache oficial (código `mg`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Tamano del modelo | 21 MB (según la model card) |
| Voces | 1 femenina y 1 masculina, ambas sintéticas |
| Entorno de ejecución | CPU, sin conexión |
| Dataset asociado | `assomaidi/ENGBENCHMARK_MLG_1_1993` |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo (tipo de red, número de parámetros, capas o mecanismo de generación de audio). La única indicación técnica es que la librería declarada es ONNX y que el modelo está diseñado para ejecutarse en un procesador convencional sin conexión. Tampoco se detallan los datos de entrenamiento: número de tokens, horas de audio, composición del dataset ni proceso de entrenamiento (RLHF, DPO u otros).

Sí se menciona explícitamente que ambas voces son inventadas y que se llevó a cabo una comparación contra 777 voces conocidas para evitar copiar a una persona real. La model card indica además que se corrigió la entonación de las preguntas tras una revisión por parte de un hablante fluido de malgache, lo que sugiere un ajuste iterativo basado en retroalimentación humana, aunque no se describe el procedimiento técnico.

## Capacidades

- Síntesis de voz en malgache oficial a partir de texto, con dos voces seleccionables: femenina y masculina.
- Lectura de números, precios en ariary, horas y fechas (la model card incluye ejemplos con "2500 ariary", "9 ora sy 30 minitra" y "26 Jona 1960").
- Ejecución local en CPU sin necesidad de conexión a internet.
- Despliegue en dispositivos con recursos muy limitados gracias a su tamaño (21 MB).
- Generación de voz sintética sin imitar a personas reales, según la validación declarada contra 777 voces conocidas.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni otras modalidades como visión o audio de entrada.
- Limitación idiomática declarada: no cubre los hablantes regionales del malgache, y los préstamos del francés son su punto más débil.

## Casos de uso

- Atención al cliente telefónica en malgache: el modelo puede convertir respuestas de texto generadas por un sistema conversacional en audio para menús interactivos o respuestas automáticas, ejecutándose en local sin depender de servicios en la nube.
- Lectura de información pública para personas con discapacidad visual: permite narrar avisos, noticias o documentos administrativos en malgache oficial desde dispositivos sin GPU.
- Sistemas de megafonía y avisos en lugares públicos de Madagascar: la síntesis de números, horas y fechas facilita anuncios como horarios de transporte o precios.
- Aplicaciones educativas offline: el modelo puede leer lecciones o ejercicios en malgache en dispositivos de bajo coste, útil en zonas con conectividad limitada.
- Integración con reconocimiento de voz en sistemas bidireccionales: la model card menciona un modelo de escucha emparejado (w2v-bert-malagasy), lo que habilita asistentes de voz completos en local.
- Generación de locuciones para contenidos digitales: permite producir audio para vídeos, pódcast o materiales de formación con dos voces sin recurrir a grabaciones humanas.
- Prototipado de interfaces accesibles: al ser un archivo ONNX de 21 MB, se puede embarcar en aplicaciones móviles o de escritorio para pruebas rápidas de experiencia de voz.

## Benchmarks y rendimiento

La model card incluye una evaluación propia sobre 120 frases no vistas en entrenamiento (60 de uso cotidiano y 60 extraídas de grabaciones reales) comparando el modelo con mg-voca y con lectores humanos. Los resultados disponibles parcialmente en la información proporcionada son los siguientes:

| Metrica | Este modelo, voz femenina | Este modelo, voz masculina | mg-voca, femenina | mg-voca, masculina | Lectores reales |
|---|---|---|---|---|---|
| Naturalidad (sobre 10) | 6,2 | 4,0 | 5,0 | 4,5 | 9,2 |
| Acento (sobre 10) | 7,7 | 6,7 | 6,2 | 6,1 | 9,7 |
| Letras mal interpretadas, frases largas | 1,7 % | 1,5 % | 1,6 % | 1,8 % | 3,4 % |
| Letras mal interpretadas, frases cotidianas | 5,1 % | 4,8 % | 3,8 % | 3,7 % | no disponible |
| Duración frente a la esperada | 0,85× | 0,89× | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) porque no son aplicables a un modelo de síntesis de voz. Los datos de la tabla proceden de la evaluación subjetiva y de inteligibilidad descrita por el autor; la voz femenina obtiene mejores puntuaciones que la masculina en naturalidad y acento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está orientado a CPU y no requiere GPU.
- GPU recomendadas: no aplica; funciona en procesador convencional.
- Cabe en GPU consumer y en CPU: sí, con un tamaño de 21 MB y ejecución declarada en CPU sin conexión.
- Opciones de despliegue: ONNX Runtime (formato de pesos del repositorio); no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Voces | Idioma | Licencia | Tamaño | Naturalidad (sobre 10) | Disponibilidad |
|---|---|---|---|---|---|---|
| Malagasy TTS (este modelo) | 1 femenina, 1 masculina | Malgache | CC-BY-4.0 | 21 MB | 6,2 (femenina) / 4,0 (masculina) | Hugging Face, ONNX |
| mg-voca | 1 femenina, 1 masculina | Malgache | Licencia libre (no especificada en la información) | no disponible | 5,0 (femenina) / 4,5 (masculina) | Hugging Face |
| Lectores humanos reales | no aplica | Malgache | no aplica | no aplica | 9,2 | no aplica |

La comparación directa disponible se limita a mg-voca, ejecutado por el autor con los ajustes de su creador sobre las mismas 120 frases. En naturalidad y acento, la voz femenina de este modelo supera a ambas voces de mg-voca; la voz masculina obtiene peor naturalidad que mg-voca femenina pero mejor acento. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo una persona hablante fluida de malgache ha revisado las voces hasta la fecha; la propia model card señala que una única opinión no es suficiente y solicita más retroalimentación.
- No cubre los hablantes regionales del malgache, únicamente el malgache oficial.
- Los préstamos del francés son el punto más débil declarado del modelo.
- La voz masculina presenta una naturalidad notablemente inferior a la femenina (4,0 frente a 6,2 sobre 10).
- En frases cotidianas, la tasa de letras mal interpretadas (5,1 % y 4,8 %) es superior a la de mg-voca (3,8 % y 3,7 %).
- La duración del audio generado es inferior a la esperada (0,85× y 0,89×), lo que puede afectar a la cadencia percibida.
- Riesgo de sesgos no evaluado en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y la licencia.
- El repositorio no registra descargas ni valoraciones; no hay evidencia de uso en producción.
- Al ser voces sintéticas, no se recomienda su uso para suplantar identidades ni para fines engañosos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Flo976/malagasy-tts
- Modelo comparable mg-voca: https://huggingface.co/darioooooo0o/malagasy-tts-mgvoca
- Dataset asociado: https://huggingface.co/datasets/assomaidi/ENGBENCHMARK_MLG_1_1993
- Foro de discusión del modelo: https://huggingface.co/Flo976/malagasy-tts/discussions

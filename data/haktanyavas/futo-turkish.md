# haktanyavas/futo-turkish

## Resumen

futo-turkish es un paquete de artefactos de IA en dispositivo (on-device) para el teclado FUTO Keyboard y la entrada de voz FUTO Voice Input en turco. Lo publica el usuario haktanyavas en Hugging Face y el código fuente y el pipeline están en el repositorio de GitHub yavashaktan/futo-turkish. No es un único modelo, sino un conjunto de tres piezas complementarias: un modelo de reconocimiento automático de voz (ASR) basado en Whisper con ajuste ACFT, un modelo de lenguaje tipo Llama de aproximadamente 36 millones de parámetros en formato GGUF para autocorrección y predicción de texto, y un diccionario binario AOSP con 200.000 palabras y 415.250 bigramas.

El problema que resuelve es la ausencia de soporte decente de turco en un teclado Android que funciona completamente sin conexión: dictado por voz, autocorrección y predicción de la siguiente palabra. Todo el conjunto está pensado para ejecutarse en un teléfono móvil, con tamaños que van de los 2,8 MB del diccionario a los 252 MB del modelo de voz, lo que permite su uso sin GPU dedicada ni conexión a internet.

La relevancia actual está en la privacidad y la latencia: al ser modelos locales, no se envía audio ni texto a servidores externos. La licencia MIT facilita la integración en productos comerciales. La model card reporta un WER del 19,13 % en FLEURS tr_tr para el ASR y un Top-1 del 84,0 % en autocorrección turca para el LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de tres artefactos: ASR Whisper small con ajuste ACFT (ggml), LM transformer tipo Llama (~36M, GGUF v2) y diccionario binario AOSP |
| Parametros totales | 36.348.416 (solo el LM; el ASR y el diccionario no reportan recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ASR: q8_0 (ggml). LM: GGUF v2 (cuantización específica no indicada). Diccionario: binario AOSP |
| Idiomas soportados | Turco (tr); el título de la model card menciona también inglés, pero el tag de idioma oficial es solo tr |
| Licencia | MIT |
| Formato de pesos | GGUF (LM), ggml bin (ASR), .dict binario AOSP (diccionario) |

## Arquitectura y entrenamiento

El componente de voz es un Whisper small adaptado al turco con la técnica ACFT (adaptación del modelo base para mejorar la transcripción), empaquetado en formato ggml con cuantización q8_0. La model card no detalla el volumen de datos de entrenamiento, la composición del corpus ni si hubo ajuste fino supervisado adicional más allá del ACFT, por lo que esos datos deben considerarse no disponibles.

El componente de lenguaje es un transformer tipo Llama de aproximadamente 36 millones de parámetros, serializado en GGUF v2 y orientado a la predicción de texto y autocorrección en el teclado. El tercer artefacto es un diccionario binario AOSP con 200.000 palabras y 415.250 bigramas, que aporta el conocimiento léxico y de coocurrencia para la corrección ortográfica. No se documentan en la información disponible detalles sobre el dataset de entrenamiento del LM, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático de voz en turco para dictado, con salida de texto a partir de audio.
- Autocorrección de texto en turco, con una métrica reportada de Top-1 del 84,0 %.
- Predicción de la siguiente palabra y del texto siguiente mediante el LM transformer.
- Corrección léxica y de bigramas mediante el diccionario AOSP integrado.
- Funcionamiento completamente en dispositivo, sin conexión a red.
- Integración nativa con FUTO Keyboard y FUTO Voice Input en Android.
- Soporte de importación manual de los tres artefactos desde los ajustes del teclado.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en turco en el móvil: el usuario habla y el modelo Whisper small con ACFT transcribe localmente, sin enviar audio a la nube; adecuado por su tamaño de 252 MB y su WER del 19,13 % en FLEURS tr_tr.
- Autocorrección en el teclado Android: el LM de 36M y el diccionario de bigramas corrigen palabras mal escritas mientras el usuario teclea, con un Top-1 del 84,0 %, lo que reduce la fricción en la escritura diaria.
- Predicción de la siguiente palabra: el LM transformer sugiere la palabra siguiente en la barra de sugerencias del teclado, acelerando la escritura en conversaciones y correos.
- Privacidad en entornos sensibles: periodistas, personal sanitario o abogados que necesitan dictar y escribir sin que el contenido salga del dispositivo; el conjunto funciona completamente offline.
- Aplicaciones de accesibilidad: personas con dificultades motoras que dependen del dictado por voz en turco pueden usar el ASR local como entrada principal en el móvil.
- Integración en teclados de terceros o apps Android: al estar en GGUF y ggml con licencia MIT, los artefactos se pueden incorporar en otras aplicaciones que usen llama.cpp o ggml para ASR y LM en dispositivo.
- Desarrollo de correctores ortográficos turcos offline: el diccionario AOSP y el LM se pueden reutilizar en editores de texto o apps de notas que necesiten corrección local sin dependencia de servicios externos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Referencia |
|---|---|---|---|
| FLEURS tr_tr | WER | 19,13 % | ACFT base: 22,20 % |
| Autocorrección turca | Top-1 | 84,0 % | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el ASR en q8_0 ocupa 252 MB y el LM GGUF 61,5 MB; el diccionario 2,8 MB. En total, menos de 350 MB de almacenamiento, con requisitos de memoria RAM en el rango de cientos de MB durante la inferencia.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para CPU de teléfono Android (ARM). En escritorio podría ejecutarse en CPU sin problema.
- Cabe en GPU de consumo: sí, cualquier GPU de consumo con más de 1 GB de VRAM puede alojarlo, aunque no es su objetivo.
- Opciones de despliegue: FUTO Keyboard y FUTO Voice Input en Android (importación desde ajustes); en escritorio, llama.cpp para el GGUF y herramientas ggml/whisper.cpp para el ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| futo-turkish | ~36M (LM) + Whisper small (ASR) | No disponible | Teclado y voz en turco, on-device | MIT | Hugging Face, GitHub |
| Whisper small original | ~244M | 30 s de audio | ASR multilingüe | MIT | OpenAI, Hugging Face |
| Modelos de teclado AOSP | No disponible | No aplica | Diccionario y predicción básica | AOSP | Android Open Source Project |

No se dispone de datos de benchmarks comparativos directos con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El tag de idioma oficial es solo turco (tr); aunque la model card menciona inglés en el título, no hay evidencia de rendimiento en inglés.
- El WER del 19,13 % en FLEURS tr_tr implica que aproximadamente una de cada cinco palabras se transcribe mal en condiciones de benchmark; en audio ruidoso o con acentos podría degradarse.
- El LM de 36M es muy pequeño, por lo que su capacidad de predicción y corrección es limitada frente a modelos de mayor tamaño; el Top-1 del 84,0 % deja un 16 % de correcciones fallidas.
- No se documentan sesgos conocidos, pero al estar entrenado principalmente con datos turcos, puede tener un sesgo hacia el turco estándar de Turquía.
- Riesgo de alucinación en el LM: al ser un modelo pequeño de predicción, puede generar sugerencias incorrectas o poco naturales en contextos especializados (jerga técnica, nombres propios).
- No se especifican restricciones de licencia para uso comercial más allá de la licencia MIT, que permite uso comercial con atribución.
- El despliegue está orientado a Android y a FUTO Keyboard; fuera de ese ecosistema requiere trabajo de integración con llama.cpp y whisper.cpp.
- La fecha de creación del repositorio (2026-11-28) y la actualización (2026-11-28) figuran en el futuro respecto a la fecha habitual de consulta; conviene verificar la vigencia de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/haktanyavas/futo-turkish
- GitHub (código y pipeline): https://github.com/yavashaktan/futo-turkish
- GitHub Releases v1.0.0: https://github.com/yavashaktan/futo-turkish/releases/tag/v1.0.0

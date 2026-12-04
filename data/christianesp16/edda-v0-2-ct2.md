# ChristianESP16/edda-v0.2-ct2

## Resumen

edda-v0.2-ct2 es una conversión a CTranslate2 del modelo de reconocimiento automático del habla (ASR) edda-v0.2, desarrollado originalmente por el Alexandra Institute y publicado por danish-foundation-models. Esta versión, mantenida por el usuario ChristianESP16, mantiene los mismos pesos que el modelo original pero los empaqueta en formato CTranslate2 con cuantización float16, lo que permite su uso con faster-whisper y reduce los requisitos de memoria y la latencia de inferencia respecto a la implementación en Transformers.

El modelo está especializado exclusivamente en danés y se entrenó sobre 2.600 horas de habla en ese idioma. Su arquitectura deriva de Whisper, aunque no se especifica en la información disponible la variante concreta de tamaño (tiny, base, small, medium o large). El repositorio ocupa 1,6 GB, lo que sugiere un tamaño intermedio, compatible con pesos en float16.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desplegar ASR en danés con faster-whisper en entornos de producción, con métricas de error declaradas sobre el corpus CoRal-v3. No obstante, la conversión no ha sido evaluada de forma independiente y las cifras de CER proceden del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (derivada de danish-foundation-models/edda-v0.2); variante de tamano no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, valor exacto no indicado) |
| Tipos de cuantizacion | float16 (unica cuantizacion documentada en la conversion) |
| Idiomas soportados | danes (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo original edda-v0.2 se basa en la arquitectura Whisper de OpenAI, un transformer encoder-decoder disenado para transcripcion de audio. La model card indica que fue entrenado con 2.600 horas de habla en danes, aunque no se detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. Tampoco se especifica la variante concreta de Whisper empleada.

Esta version concreta es una conversion mecanica del modelo original mediante la herramienta ct2-transformers-converter, aplicando cuantizacion float16 y copiando los ficheros tokenizer.json y preprocessor_config.json. No se han modificado los pesos ni se ha realizado un reentrenamiento. La innovacion principal es operativa: el formato CTranslate2 permite inferencia mas rapida y con menor huella de memoria que la implementacion estandar en Transformers, y es el formato nativo de faster-whisper.

## Capacidades

- Transcripcion de audio a texto en danes, unica tarea soportada.
- Reconocimiento de habla leida (read aloud) con alta precision segun las metricas declaradas.
- Reconocimiento de habla conversacional, con mayor tasa de error que en habla leida.
- Inferencia acelerada mediante faster-whisper y CTranslate2.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multimodales mas alla del audio de entrada.
- No soporta otros idiomas distintos del danes.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y actas en danes: el modelo puede procesar audio de reuniones y generar transcripciones con un CER declarado del 8,93 % en habla conversacional, adecuado para generar borradores que un humano revise.
- Subtitulado automatico de contenido audiovisual en danes: con un CER del 3,64 % en habla leida, es apropiado para generar subtitulos de narraciones, podcasts o locuciones con revision posterior.
- Atencion al cliente por voz en danes: integrado en un pipeline de ASR mas NLU, permite transcribir llamadas de soporte en tiempo real gracias a la inferencia optimizada de faster-whisper.
- Analisis de encuestas y entrevistas: permite transcribir grandes volumenes de audio grabado en danes para su posterior analisis cualitativo o cuantitativo.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en danes.
- Archivado y busqueda de audio: transcripcion masiva de archivos de audio historicos en danes para indexacion y busqueda textual.
- Investigacion linguistica: obtencion de transcripciones a gran escala de corpus orales en danes para estudios foneticos o lexicos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (heredados del modelo original, medidos por el Alexandra Institute; la conversion no fue evaluada de forma independiente):

| Dataset | Configuracion | Metrica | Valor |
|---|---|---|---|
| CoRal-v3 (test) | read_aloud | CER | 0,0364 (3,64 %) |
| CoRal-v3 (test) | conversation | CER | 0,0893 (8,93 %) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,6 GB en float16, por lo que la huella en memoria es del orden de esa cifra mas el overhead de inference.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente; no se especifican modelos concretos en la informacion disponible.
- Compatible con GPU de consumo: si, previsiblemente cualquier GPU consumer moderna con suficiente VRAM; no se confirma un listado concreto.
- Opciones de despliegue: faster-whisper (nativo), CTranslate2; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (CoRal-v3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edda-v0.2-ct2 | no disponible | no disponible | 3,64 % (read_aloud) / 8,93 % (conversation) | Apache 2.0 | Hugging Face |
| danish-foundation-models/edda-v0.2 | no disponible | no disponible | mismos valores (origen) | Apache 2.0 | Hugging Face |
| Whisper large-v3 (OpenAI) | 1.550 M | ventana de audio Whisper | no disponible en esta informacion | MIT | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas especificas en danes; los valores de CER de otros modelos no estan en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce danes; no soporta otros idiomas.
- Las metricas de CER proceden del modelo original y no han sido verificadas de forma independiente para esta conversion.
- El rendimiento en habla conversacional (CER 8,93 %) es notablemente peor que en habla leida (3,64 %), lo que limita su uso sin revision en escenarios de audio espontaneo.
- No se documenta el comportamiento ante ruido de fondo, acentos regionales o audio de baja calidad.
- Riesgo de alucinacion en segmentos de silencio o audio ininteligible, comun en modelos Whisper.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo original.
- El repositorio tiene cero descargas y cero likes, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifica la variante de Whisper ni el numero de parametros, lo que dificulta estimar con precision los requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChristianESP16/edda-v0.2-ct2
- Modelo original: https://huggingface.co/danish-foundation-models/edda-v0.2
- Dataset CoRal-v3: https://huggingface.co/datasets/CoRal-project/coral-v3
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2

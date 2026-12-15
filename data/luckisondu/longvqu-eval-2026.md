# luckisondu/LongVQU-Eval-2026

## Resumen

LongVQU-Eval-2026 es un paquete de solucion para el reto VQualA-2026 LongVQU-Eval Challenge, publicado por el usuario luckisondu. No es un modelo entrenado desde cero, sino un conjunto de adaptadores QLoRA (rango 16) sobre el modelo base Qwen/Qwen3-VL-32B-Instruct, acompanado de un pipeline de codigo Python, un regresor de severidad y los ficheros de predicciones y logs de la participacion final. El objetivo del reto es la evaluacion de calidad de video de larga duracion (LongVQU): responder preguntas de opcion multiple sobre calidad, severidad, localizacion temporal y puntuacion global de videos.

El paquete alcanzo el segundo puesto en la clasificacion publica con una precision de 0,680 (204/300 respuestas correctas), desglosada en 0,72 en LQU, 0,58 en CQR y 0,74 en GQU, frente a 0,683 del primero y 0,650 del tercero. La relevancia actual reside en que documenta una metodologia completa y reproducible para adaptar un VLM de 32B a tareas de evaluacion de calidad de video mediante QLoRA en 4 bits NF4, con inferencia en una unica GPU de 48 GB y unos 24 GB de VRAM efectiva.

El repositorio ocupa 1,6 GB e incluye tres adaptadores LoRA, caracteristicas por fotograma, un regresor de severidad basado en gradient boosting, scripts de entrenamiento e inferencia, y las predicciones finales con sumas MD5 para verificar la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores QLoRA (rango 16) sobre Qwen3-VL-32B-Instruct (transformer multimodal vision-language) |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen3-VL-32B-Instruct tiene 32B |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; el pipeline usa 6 pares de fotogramas y contexto temporal de 40 s |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) para el modelo base en inferencia |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA), pickle (regresor scikit-learn), JSON/CSV (caracteristicas y predicciones) |

## Arquitectura y entrenamiento

El sistema se construye sobre Qwen3-VL-32B-Instruct, un modelo vision-language de 32.000 millones de parametros. Sobre el se entrenan tres adaptadores QLoRA de rango 16: `lora_f21_paraval`, que responde las preguntas LQU y CQR; `lora_f26`, que responde las preguntas GQU; y `lora_f29`, continuado desde F21 con estadisticas por fotograma anadidas al prompt, que aporta 4 respuestas LQU del bloque final. El entrenamiento se realiza con el modelo base cuantizado en 4 bits NF4, lo que permite ajustar un VLM de 32B en una GPU de 48 GB.

El pipeline combina la salida de los adaptadores con reglas y modelos auxiliares. Se genera una linea temporal de distorsion por segundo (`timeline.py`), se ejecuta inferencia con promedio sobre permutaciones de opciones (`--perm-avg 4`), se aplica un regresor de severidad E1 (bagging de 5 gradient-boosted regressors de scikit-learn sobre 97 estadisticas de linea temporal a nivel de segmento) y se fusionan los resultados con una lista de 56 anulaciones (`blocks_final.json`). La respuesta base de cada pregunta es el argmax de F21 o F26, y las anulaciones provienen de 12 respuestas de severidad del regresor E1, 10 de localizacion por regla de pico z, 4 de deteccion, 3 de puntuacion global, 20 de cuatro bloques validados en el leaderboard y 7 del bloque LQU mixto final. El pipeline tambien incluye generacion de distorsiones sinteticas (`synth.py`) para entrenamiento.

## Capacidades

- Evaluacion de calidad de video de larga duracion mediante preguntas de opcion multiple (LQU, CQR, GQU).
- Localizacion temporal de segmentos degradados mediante reglas de pico z sobre la linea temporal de distorsion.
- Estimacion de severidad de distorsion con un regresor de gradient boosting sobre estadisticas de linea temporal.
- Deteccion de distorsiones y puntuacion global de calidad de video.
- Inferencia multimodal video-texto con Qwen3-VL-32B-Instruct como base.
- Promedio sobre permutaciones de opciones para reducir el sesgo de posicion en preguntas de opcion multiple.
- Extraccion de caracteristicas por fotograma (ratio de casi-duplicados, variacion de diferencia entre fotogramas) dentro del intervalo consultado y en 40 s de contexto.
- Reproduccion determinista de la entrega final mediante sumas MD5.

## Casos de uso

- Evaluacion automatica de calidad en plataformas de video: el pipeline responde preguntas de calidad sobre videos largos combinando el VLM adaptado con reglas temporales, lo que permite puntuar contenido subido por usuarios sin revision manual.
- Control de calidad en pipelines de transcodificacion: la linea temporal de distorsion por segundo y el regresor de severidad localizan que segmentos sufren artefactos tras compresion o reescalado, util para validar codificadores.
- Investigacion en evaluacion de calidad de video: el paquete sirve como linea base reproducible para el reto VQualA-2026, con logs de probabilidades por opcion y scripts de reconstruccion de la entrega.
- Deteccion de distorsiones sinteticas en datos de entrenamiento: el generador `synth.py` y los adaptadores permiten construir y evaluar conjuntos con degradaciones controladas.
- Ajuste eficiente de VLMs en hardware limitado: la receta QLoRA en 4 bits NF4 sobre un modelo de 32B con inferencia en ~24 GB de VRAM es directamente reutilizable para otras tareas de evaluacion multimodal.
- Auditoria de resultados de competicion: las sumas MD5 y los ficheros de anulaciones permiten verificar byte a byte que las predicciones corresponden a la entrega final (204/300, segundo puesto).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision global (test, 300 preguntas) | 0,680 (204/300) |
| LQU | 0,72 |
| CQR | 0,58 |
| GQU | 0,74 |
| Posicion en leaderboard publico | 2.o (1.o: 0,683; 3.o: 0,650) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB con el modelo base Qwen3-VL-32B-Instruct en 4 bits NF4; el entorno de referencia es una GPU con 48 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 48 GB; con 24 GB efectivos podria funcionar en RTX 4090 (24 GB) al limite.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB con cuantizacion NF4, aunque el autor recomienda 48 GB.
- Opciones de despliegue: inferencia via Hugging Face Transformers (>=4.57) con peft, bitsandbytes y accelerate; el pipeline propio (`code/vq/run.py`) usa un backend `hf:`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: unos 7 s por pregunta en una GPU; aproximadamente 35 min por adaptador para las 300 preguntas del conjunto de test; la linea temporal se calcula en CPU a ~1 min por video con 8 procesos.
- Requisitos adicionales: Python 3.11, ffmpeg en el PATH, opencv-python-headless, numpy, scipy, scikit-learn y safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en LongVQU-Eval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongVQU-Eval-2026 (luckisondu) | 32B base + LoRA r16 | No disponible | 0,680 (2.o) | apache-2.0 | Hugging Face |
| Equipo 1.o del leaderboard | No disponible | No disponible | 0,683 | No disponible | No disponible |
| Equipo 3.o del leaderboard | No disponible | No disponible | 0,650 | No disponible | No disponible |

No se dispone de datos publicos de los demas participantes ni de modelos comparables de evaluacion de calidad de video en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo autonomo: requiere descargar Qwen3-VL-32B-Instruct por separado y ejecutar un pipeline de varios pasos (linea temporal, inferencia, fusion) para obtener predicciones.
- El rendimiento depende de reglas y anulaciones manuales (56 overrides) validadas en el leaderboard; no es un sistema puramente aprendido y puede no generalizar a otros conjuntos de evaluacion.
- La re-ejecucion de la inferencia en otra GPU o pila de software puede alterar algunas respuestas argmax; la reproducibilidad byte a byte solo esta garantizada con los logs archivados.
- La precision en CQR (0,58) es notablemente inferior a LQU (0,72) y GQU (0,74), lo que indica debilidad en ese tipo de preguntas.
- No se especifican idiomas soportados ni sesgos conocidos del modelo base; al heredar Qwen3-VL-32B-Instruct, arrastra sus sesgos y riesgo de alucinacion.
- La licencia apache-2.0 del paquete no exime de verificar la licencia del modelo base Qwen3-VL-32B-Instruct para uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay validacion comunitaria independiente.
- El pipeline asume videos transcodificados a 640 px de ancho y senales normalizadas por video; resoluciones muy distintas pueden requerir ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/luckisondu/LongVQU-Eval-2026
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Informe de metodologia: `report/LongVQU_report.pdf` (incluido en el repositorio)
- Contacto del autor: luckisondu@gmail.com

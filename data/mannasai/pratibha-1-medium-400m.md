# MannasAI/pratibha-1-medium-400M

## Resumen

MANAS-1 medium es un modelo fundacional de electroencefalografía (EEG) desarrollado por MannasAI, presentado como el primer modelo de su familia dedicado a la extracción de características sobre señales cerebrales. Se trata de un encoder transformer de aproximadamente 400 millones de parámetros (403.819.520 según los metadatos del Hub) entrenado con un esquema de masked autoencoder para aprendizaje de representaciones. El modelo procesa EEG a 200 Hz en parches de 200 muestras (un segundo) con un solapamiento de 180 muestras (0,1 segundos), y acepta un número variable de canales y longitudes de señal de al menos 200 muestras.

Su relevancia radica en que ofrece una alternativa de código abierto (licencia Apache 2.0) para tareas de neurociencia computacional, como la clasificación de señales EEG y el fine-tuning sobre datasets clínicos o de interfaces cerebro-máquina. En la evaluación publicada con EEG-FM-Bench mediante linear probing, MANAS-1 medium supera a modelos comparables como CBraMod, BIOT, CSBrain y REVE en cinco de las siete tareas evaluadas, lo que lo sitúa como un candidato destacado para investigación aplicada en decodificación de señales cerebrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con masked autoencoder (32 capas, 16 cabezas de atención, embeddings de 1024 dimensiones) |
| Parametros totales | 403.819.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica en el sentido de tokens; procesa ventanas de al menos 200 muestras a 200 Hz (1 segundo) con parches de 200 muestras y stride de 180 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; el modelo procesa señales, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

MANAS-1 medium es un transformer encoder de 32 capas con 16 cabezas de atención y dimensión de embedding de 1024. El modelo opera sobre tensores de entrada con forma `[batch, channels, samples]` en float32, junto con posiciones de electrodos `[batch, channels, 3]` en centímetros, y devuelve características con forma `[batch, patches, channels, 1024]`. El preprocesado de la señal (filtrado, remuestreo a 200 Hz y normalización por canal) debe realizarse externamente: el modelo no filtra, remuestrea, normaliza ni aplica pooling de forma interna. Los parches tienen 200 muestras (1 segundo) con un solapamiento de 180 muestras (0,1 segundos), y las muestras finales incompletas se descartan.

El entrenamiento se basa en un esquema de masked autoencoder orientado a aprendizaje de representaciones, según las etiquetas de la model card. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO (no aplicable en un modelo de representación de señales). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de características de señales EEG a 200 Hz con soporte para número variable de canales y longitudes de señal de al menos 200 muestras.
- Generación de embeddings por parche, canal y ventana temporal (`[batch, patches, channels, 1024]`), aptos para linear probing o fine-tuning.
- Manejo de posiciones de electrodos mediante una tabla de búsqueda incluida (`get_channel_positions`) que devuelve coordenadas en centímetros; si un nombre no está en la tabla, se deben proporcionar coordenadas explícitas.
- Aprendizaje de representaciones mediante masked autoencoder, orientado a tareas downstream de clasificación y decodificación.
- No es un modelo generativo de texto ni soporta tool calling, function calling, agentes o razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.

## Casos de uso

- Clasificación de tareas de imaginación motora en interfaces cerebro-máquina: el modelo genera embeddings por ventana de un segundo que pueden alimentar un clasificador lineal o una cabeza de clasificación entrenada sobre datasets como BCIC-2A, aprovechando su ventana de 200 muestras a 200 Hz.
- Detección de anomalías neurológicas en señales clínicas: los embeddings por parche y canal permiten entrenar clasificadores para distinguir patrones patológicos en datasets como TUAR o TUSL, con la ventaja de que el encoder ya ha aprendido representaciones generales de EEG.
- Fine-tuning supervisado en datasets pequeños: al ser un modelo fundacional con licencia Apache 2.0, se puede adaptar con pocas muestras etiquetadas para tareas específicas de un laboratorio o hospital, reduciendo la necesidad de entrenar desde cero.
- Análisis de carga cognitiva y estados mentales: las representaciones por ventana temporal permiten monitorizar cambios en la actividad cerebral en tareas como WORKLOAD, donde el modelo obtuvo un 59,7 % en linear probing.
- Investigación en neurociencia computacional: el modelo sirve como extractor de características reproducible para comparar hipótesis sobre representaciones de señales cerebrales, con pesos abiertos y código de inferencia documentado.
- Integración en pipelines de adquisición en tiempo real: al procesar ventanas de un segundo con solapamiento de 0,1 segundos y aceptar números variables de canales, puede conectarse a flujos de EEG en streaming tras el preprocesado (filtrado, remuestreo y normalización) para generar embeddings continuos.
- Evaluación comparativa de modelos fundacionales de EEG: sirve como referencia en benchmarks como EEG-FM-Bench para validar nuevos encoders frente a CBraMod, BIOT, CSBrain y REVE.

## Benchmarks y rendimiento

Resultados publicados en la model card con EEG-FM-Bench (Xiong, 2026) mediante linear probing. Valores en porcentaje:

| Modelo | bcic_2a | adftd | workload | motor_mv_img | siena_scalp | tuar | tusl |
|---|---:|---:|---:|---:|---:|---:|---:|
| CSBrain | 28,5 +/- 1,81 | 47,2 +/- 2,36 | 53,0 +/- 2,09 | 26,4 +/- 0,78 | 50,0 +/- 0,00 | 27,2 +/- 2,12 | 54,6 +/- 6,86 |
| CBraMod | 36,4 +/- 0,43 | 37,5 +/- 2,40 | 48,5 +/- 0,41 | 52,4 +/- 0,29 | 67,8 +/- 1,63 | 27,4 +/- 0,32 | 44,5 +/- 1,77 |
| BIOT | 24,8 +/- 1,69 | 42,7 +/- 4,11 | 51,9 +/- 2,56 | 27,0 +/- 0,62 | 64,0 +/- 1,66 | 27,1 +/- 0,51 | 55,9 +/- 6,78 |
| REVE | 32,5 +/- 0,24 | 34,2 +/- 5,15 | **65,5 +/- 1,75** | 45,9 +/- 1,07 | 61,4 +/- 3,33 | 25,3 +/- 1,89 | 55,6 +/- 3,95 |
| **MANAS-1-medium** | **49,4 +/- 1,29** | **53,1 +/- 2,90** | 59,7 +/- 3,61 | **59,8 +/- 0,63** | **87,1 +/- 1,18** | **37,2 +/- 3,27** | **59,3 +/- 2,69** |

MANAS-1 medium lidera en bcic_2a, adftd, motor_mv_img, siena_scalp, tuar y tusl, y queda por detrás de REVE en workload. No se han publicado otros benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 403,8 millones de parámetros en float32, los pesos ocupan aproximadamente 1,6 GB; en float16 o bfloat16, unos 0,8 GB. El repositorio ocupa 3,9 GB, lo que sugiere que puede incluir pesos en precisión completa u otros artefactos.
- GPU recomendadas: no se especifican en la model card. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en float16, y en GPUs de datacenter como A100, H100 o L40S para inferencia por lotes.
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas con 8 GB o más de VRAM en float16.
- Opciones de despliegue: la model card documenta el uso con `transformers>=4.57,<5`, `torch>=2.2` y `safetensors>=0.4`, con `trust_remote_code=True` y `AutoModel.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de extracción de características con código personalizado, el despliegue estándar es mediante transformers en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (media de tareas del benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MANAS-1-medium | 403,8 M | Parches de 200 muestras a 200 Hz, stride 180 | Lidera en 6 de 7 tareas (bcic_2a 49,4; siena_scalp 87,1) | Apache 2.0 | Hugging Face (MannasAI/pratibha-1-medium-400M) |
| CBraMod | no disponible | no disponible | Segundo en siena_scalp (67,8) y motor_mv_img (52,4) | no disponible | no disponible |
| BIOT | no disponible | no disponible | Resultados inferiores en la mayoría de tareas (tuar 27,1; bcic_2a 24,8) | no disponible | no disponible |
| REVE | no disponible | no disponible | Mejor en workload (65,5); inferior en el resto | no disponible | no disponible |
| CSBrain | no disponible | no disponible | Resultados bajos en bcic_2a (28,5) y motor_mv_img (26,4) | no disponible | no disponible |

No se dispone de información detallada sobre parámetros, contexto o licencia de los modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no realiza preprocesado interno: el usuario debe filtrar, remuestrear a 200 Hz y normalizar cada canal antes de la inferencia. Omitir este paso degrada las representaciones.
- Descarta las muestras finales incompletas cuando la longitud de la señal no es múltiplo del tamaño de parche con el stride configurado.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código del repositorio antes de ejecutarlo en entornos de producción.
- Solo se ha documentado entrenamiento y evaluación en inglés y sobre señales EEG; no hay evidencia de generalización a otros tipos de señales fisiológicas ni a otros idiomas (no aplicable a texto).
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de representaciones poco fiables en dominios de EEG muy distintos a los datos de entrenamiento, cuyo detalle no se documenta.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento ni sobre su composición demográfica, lo que limita la evaluación de equidad en aplicaciones clínicas.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento puede plantear dudas sobre la procedencia de los datos.
- El modelo está orientado a extracción de características y fine-tuning; no debe usarse como clasificador final sin entrenar una cabeza supervisada.
- Los resultados de benchmarks provienen de linear probing sobre tareas concretas y pueden no reflejar el rendimiento en datos clínicos reales con ruido y artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/MannasAI/pratibha-1-medium-400M
- Organización MannasAI en Hugging Face: https://huggingface.co/MannasAI
- Referencia al benchmark EEG-FM-Bench (Xiong, 2026): no se proporciona URL en la información disponible.

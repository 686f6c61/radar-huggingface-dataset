# cyttic/hmt-trocrscratchreg-geom4-s42

## Resumen
cyttic/hmt-trocrscratchreg-geom4-s42 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) entrenado desde cero por el autor cyttic dentro de un estudio de aumento de datos denominado "htr-metrics-transfer". Se trata de un modelo de tipo TrOCR con cabeza CTC (Connectionist Temporal Classification) que combina un codificador de imagen con un decodificador-sólo transformer que emite secuencias de caracteres alineadas de forma laxa, optimizado para transcribir líneas de escritura manuscrita.

El modelo tiene 22.421.004 parámetros (unos 22,4 millones), ocupa aproximadamente 0,1 GB en el repositorio del Hub y está pensado para el hebreo (`he`). Se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de dev, con una configuración de aumento de datos geométrico "geom4" y semilla 42.

Su relevancia es acotada pero técnica: documenta la configuración concreta de un experimento reproducible de HTR (aumento `geom4`, semilla 42) y publica sus métricas de evaluación (CER 0,2424, WER 0,8114 con decodificación voraz y sin modelo de lenguaje) en el archivo results.json. La licencia CC BY-NC-SA 4.0 restringe su uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (TrOCR con cabeza CTC) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la familia TrOCR: un codificador visual (tipo ViT) procesa la imagen de la línea manuscrita y un decodificador transformer genera la secuencia de caracteres mediante una cabeza CTC, lo que permite alineamientos flexibles entre píxeles y símbolos sin requerir segmentación previa a nivel de carácter. El nombre del repositorio (`trocrscratchreg`) indica que el codificador/decodificador se entrena desde cero (scratch), con una regularización o configuración específica descrita como `reg`.

El entrenamiento se realizó sobre el split train de `cyttic/hhd-optionb-split`, retirando los escritores del conjunto de desarrollo para la evaluación. La variante de aumento de datos es `geom4` con semilla 42. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO; el modelo es puramente supervisado sobre transcripciones manuscritas.

## Capacidades
- Reconocimiento de texto manuscrito en líneas de imagen (HTR).
- Salida secuencial mediante decodificación CTC (greedy decoding evaluado sin modelo de lenguaje).
- Transcripción monolingüe en hebreo (`he`).
- Evaluación con métricas CER y WER (documentadas en results.json).
- No se indica soporte de tool calling, function calling, agentes, visión generalista, audio ni modo de razonamiento extendido.

## Casos de uso
- Digitalización de manuscritos hebreos históricos: el modelo transcribe líneas escaneadas en hebreo con decodificación CTC, útil en archivos y colecciones documentales.
- Procesamiento de formularios y notas manuscritas en hebreo: integrable en pipelines de OCR para digitalizar anotaciones de campo.
- Evaluación de técnicas de aumento de datos: el modelo sirve como punto de referencia reproducible (semilla 42, aumento `geom4`) para comparar configuraciones de HTR.
- Investigación en reconocimiento manuscrito de bajo recurso: su tamaño de 22,4M de parámetros permite experimentación rápida en entornos académicos.
- Extracción de anotaciones en exploración documental: se puede encadenar con separadores de línea para reconocer páginas completas.
- Banco de pruebas para métricas CER/WER: el archivo results.json y el split HHD Option-B permiten reproducir y comparar resultados frente a otras variantes del estudio.

## Benchmarks y rendimiento
Resultados publicados en la model card (HHD Option-B test, decodificación voraz, sin modelo de lenguaje):

| Metrica | Valor |
|---|---|
| CER | 0.2424 |
| WER | 0.8114 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 22,4M de parámetros, más memoria para las activaciones del codificador visual; cifra exacta no disponible.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer es suficiente (no se especifican modelos concretos en la información).
- Compatible con GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM (no confirmado en la model card).
- Opciones de despliegue: no disponible; el formato safetensors sugiere carga habitual con las librerías de Hugging Face Transformers (no confirmado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER/WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-geom4-s42 | 22.421.004 | no disponible | CER 0,2424 / WER 0,8114 | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos TrOCR para HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparables de otros modelos en la información proporcionada.

## Limitaciones y advertencias
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia.
- Idioma limitado a hebreo (`he`); no se garantiza funcionamiento en otros idiomas.
- WER alto (0,8114) y CER moderado (0,2424) en decodificación voraz sin modelo de lenguaje: la calidad puede degradarse en escritura, ruido o escaneos distintos al dataset de entrenamiento.
- Riesgo de sesgo hacia las fuentes y escritores del split `cyttic/hhd-optionb-split` (los escritores de dev se excluyeron del entrenamiento).
- Riesgo de alucinación de caracteres en imágenes de baja calidad al usar CTC sin LM de corrección.
- Interés principalmente académico/reproducible; no se documenta soporte de agentes, tool calling ni despliegue en producción.
- No disponible información sobre contexto, cuantizaciones soportadas ni requisitos de despliegue oficiales.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-geom4-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Archivo de resultados: results.json (incluido en el repositorio del modelo)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

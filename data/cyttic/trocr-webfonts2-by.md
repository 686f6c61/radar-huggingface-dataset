# cyttic/trocr-webfonts2-BY

## Resumen
`trocr-webfonts2-BY` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (Vision Encoder-Decoder) y publicado por el usuario `cyttic` en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo `cyttic/exp2-frozen-benyehuda-cont`, orientado a la transcripción de texto procedente de fuentes web (de ahí el sufijo `webfonts2`), y con el sufijo `BY` que sugiere un conjunto de datos o variante asociada a fuentes o textos en hebreo/ben Yehuda, aunque este extremo no está confirmado en la documentación disponible.

El modelo tiene 299.495.168 parámetros y un tamaño de repositorio de 3,6 GB, con pesos en formato safetensors y compatibilidad con la librería `transformers` mediante el pipeline `image-text-to-text`. Su relevancia radica en que ofrece un OCR especializado con métricas de error publicadas (CER de 0,0294 y WER de 0,0836 en el conjunto de evaluación), lo que permite evaluar su idoneidad para tareas de digitalización de texto renderizado con tipografías web.

La información pública es limitada: la model card fue generada automáticamente y no describe el conjunto de datos de entrenamiento ni los usos previstos. La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Encoder-Decoder (TrOCR) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura TrOCR, un esquema encoder-decoder de tipo transformer en el que un codificador de visión procesa la imagen del texto y un decodificador autoregresivo genera la secuencia de caracteres correspondiente. El modelo parte de `cyttic/exp2-frozen-benyehuda-cont` como modelo base, sobre el que se aplica un ajuste fino supervisado.

El entrenamiento se realizó durante 3 épocas con un total de 46.500 pasos, learning rate de 2e-05, batch size total de 16 (batch de 8 con 2 pasos de acumulación de gradiente), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 4.650 pasos de warmup y semilla 42. El conjunto de datos de entrenamiento no está descrito en la model card ("an unknown dataset"). Las métricas de evaluación muestran una convergencia estable: la pérdida de validación baja de 1,4127 en el paso 2.000 a 0,5723 en el paso 46.500, con CER descendiendo de 0,1299 a 0,0294 y WER de 0,3080 a 0,0836. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) sobre imágenes de texto renderizado, en particular texto procedente de fuentes web.
- Generación de texto a partir de imagen mediante el pipeline `image-text-to-text`.
- Transcripción de líneas de texto con métricas de error caracter (CER) y palabra (WER) reportadas.
- Integración con la librería `transformers` y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión general (más allá del OCR), audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Digitalización de texto renderizado con tipografías web: el modelo puede transcribir capturas o renders de texto con fuentes personalizadas, un escenario frecuente al procesar contenido de sitios web o documentos generados dinámicamente.
- Extracción de texto en pipelines de accesibilidad: convertir imágenes de texto en texto plano para lectores de pantalla o indexación, aprovechando su especialización en fuentes web.
- Procesamiento de capturas de interfaz: transcribir etiquetas y textos de capturas de pantalla de aplicaciones web donde las fuentes no son estándar.
- Verificación de renderizado tipográfico: comparar el texto transcrito con el texto esperado para detectar errores de renderizado o glifos corruptos en pruebas de fuentes.
- Indexación de archivos de imagen con texto: alimentar motores de búsqueda o bases documentales a partir de imágenes que contienen texto renderizado.
- Análisis de corpus de fuentes: construir conjuntos de datos texto-imagen para investigación en tipografía o evaluación de modelos OCR, dado que el modelo está ajustado específicamente a fuentes web.
- Automatización de pruebas de regresión visual: extraer el texto de capturas generadas en CI para comprobar que el contenido renderizado coincide con el esperado.

## Benchmarks y rendimiento
La model card declara métricas en el conjunto de evaluación, pero el campo `model-index` no contiene resultados estructurados (`results: []`). Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,5723 |
| CER | 0,0294 |
| WER | 0,0836 |

Evolución durante el entrenamiento (selección de hitos):

| Paso | Validation Loss | CER | WER |
|---|---|---|---|
| 2.000 | 1,4127 | 0,1299 | 0,3080 |
| 10.000 | 0,9810 | 0,0659 | 0,1784 |
| 20.000 | 0,7515 | 0,0389 | 0,1130 |
| 30.000 | 0,6375 | 0,0305 | 0,0901 |
| 40.000 | 0,5918 | 0,0314 | 0,0878 |
| 46.500 | 0,5723 | 0,0294 | 0,0836 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 299,5 M de parámetros, en precisión completa (fp32) los pesos ocupan aproximadamente 1,2 GB, y en fp16/bf16 alrededor de 0,6 GB, a lo que hay que sumar la memoria de activaciones y del codificador de visión.
- GPU recomendadas: no disponible; por tamaño, el modelo es apto para GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM, aunque este dato no está confirmado en la documentación.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos en la información proporcionada. Como referencia estructural, el modelo pertenece a la familia TrOCR (encoder-decoder de visión), pero no se han publicado comparaciones con alternativas concretas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-webfonts2-BY | 299,5 M | no disponible | CER 0,0294 / WER 0,0836 (eval. propia) | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas TrOCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card fue generada automáticamente y no describe el conjunto de datos de entrenamiento ni los usos previstos, lo que dificulta evaluar su generalización fuera del dominio de fuentes web.
- El sufijo `BY` y el modelo base `exp2-frozen-benyehuda-cont` sugieren una especialización en un dominio concreto (posiblemente hebreo o fuentes asociadas a Ben Yehuda), pero esto no está confirmado; el modelo podría tener un rendimiento deficiente en otros alfabetos o idiomas.
- Riesgo de alucinación en la transcripción: como todo modelo generativo de OCR, puede producir caracteres o palabras plausibles pero incorrectas, especialmente con texto borroso, fuentes decorativas o baja resolución.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, además de atribución.
- No se documentan sesgos conocidos ni limitaciones de contexto o idioma, pero tampoco se aporta información para descartarlos.
- El modelo tiene solo 16 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se especifican requisitos de hardware ni opciones de cuantización, por lo que el despliegue en producción requeriría validación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-webfonts2-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

# cyttic/trocr-fonts3

## Resumen

`cyttic/trocr-fonts3` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (Vision Encoder Decoder) y publicado por el usuario `cyttic`. Se trata de un ajuste fino (fine-tuning) del modelo `cyttic/exp2-frozen-benyehuda-cont`, orientado a la transcripción de texto en imágenes, presumiblemente con especial atención a variantes tipográficas o de fuente, a juzgar por el nombre del repositorio.

El modelo cuenta con 299.495.168 parámetros y un tamaño de repositorio de 2,4 GB, lo que lo sitúa en la categoría de modelos de visión-lenguaje de tamaño medio. Su pipeline declarado es `image-text-to-text` y está pensado para integrarse en flujos de digitalización de documentos mediante la librería `transformers`.

Es relevante como ejemplo de un modelo OCR especializado y ligero, entrenado con métricas específicas de reconocimiento de texto (CER y WER), que alcanza un CER de 0,0260 y un WER de 0,0731 en el conjunto de evaluación. Su licencia CC BY-NC-SA 4.0 restringe el uso comercial, por lo que su interés principal es académico o de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Encoder Decoder (TrOCR) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Vision Encoder Decoder propia de TrOCR: un codificador de visión que procesa la imagen de entrada y un decodificador de texto autorregresivo que genera la transcripción. El modelo parte de `cyttic/exp2-frozen-benyehuda-cont`, un checkpoint previo del mismo autor, sobre el que se ha realizado un ajuste fino adicional.

El entrenamiento se realizó con los siguientes hiperparámetros: tasa de aprendizaje de 2e-05, tamaño de lote de entrenamiento de 8, tamaño de lote efectivo de 16 (con 2 pasos de acumulación de gradiente), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, planificador lineal con 0,1 pasos de calentamiento, semilla 42 y 2 épocas completas (31.000 pasos). El conjunto de datos de entrenamiento no está especificado en la model card ("unknown dataset"). El framework utilizado fue Transformers 5.9.0 con PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de texto.
- Generación de texto a partir de imágenes mediante pipeline `image-text-to-text`.
- Transcripción de documentos con métricas de error de carácter (CER) y de palabra (WER).
- Integración con la librería `transformers` y compatibilidad con endpoints.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o visión adicional.

## Casos de uso

- Digitalización de documentos históricos o impresos: el modelo transcribe imágenes de páginas escaneadas a texto plano, con un CER bajo (0,0260) que lo hace adecuado para corpus de investigación donde se requiere fidelidad de caracteres.
- Extracción de texto en pipelines de archivado: puede integrarse en flujos automatizados que convierten lotes de imágenes en texto indexable para búsqueda posterior.
- Reconocimiento de tipografías específicas: por el nombre del repositorio (`trocr-fonts3`), el modelo parece especializado en variantes de fuente, útil para proyectos de análisis tipográfico o verificación de documentos.
- Evaluación comparativa de OCR: sirve como línea base en experimentos académicos que comparan modelos TrOCR ajustados frente a versiones genéricas.
- Procesamiento de formularios y etiquetas: para tareas de lectura de texto corto en imágenes estructuradas, donde el bajo WER (0,0731) reduce la necesidad de corrección manual.
- Investigación en visión-lenguaje: como punto de partida para experimentos de fine-tuning adicional sobre dominios específicos, dado su tamaño moderado (299M parámetros) y su formato safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara métricas de evaluación del autor (no incluidas en el model-index, que está vacío):

| Metrica | Valor (conjunto de evaluacion) |
|---|---|
| Loss | 0,4888 |
| CER | 0,0260 |
| WER | 0,0731 |

Evolución durante el entrenamiento (selección de pasos):

| Paso | Epoch | Validation Loss | CER | WER |
|---|---|---|---|---|
| 2000 | 0,1290 | 1,8901 | 0,1587 | 0,3491 |
| 8000 | 0,5161 | 0,9302 | 0,0644 | 0,1624 |
| 16000 | 1,0323 | 0,6285 | 0,0370 | 0,1002 |
| 24000 | 1,5484 | 0,5245 | 0,0290 | 0,0801 |
| 31000 | 2,0 | 0,4888 | 0,0260 | 0,0731 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 299M parámetros en precisión completa (fp32) rondaría los 1,2 GB de pesos, y en fp16/bf16 aproximadamente 0,6 GB, más el overhead de activaciones y del codificador de visión.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo pertenece a la familia TrOCR (Vision Encoder Decoder) y comparte categoría con otros modelos OCR de tamaño similar, pero no se han aportado métricas ni especificaciones de alternativas para una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/trocr-fonts3 | 299.495.168 | no disponible | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas TrOCR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos comerciales sin permiso adicional.
- El conjunto de entrenamiento es desconocido ("unknown dataset"), lo que impide evaluar sesgos de dominio o cobertura de idiomas.
- No se especifican los idiomas soportados; el modelo podría estar sesgado hacia el idioma o la tipografía del corpus de entrenamiento.
- Riesgo de alucinación en la transcripción: como todo modelo generativo de OCR, puede producir caracteres o palabras inexistentes en la imagen, especialmente con texto degradado o manuscrito.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que faltan detalles sobre usos previstos y limitaciones declaradas por el autor.
- No se han publicado benchmarks en el model-index; las métricas CER/WER proceden únicamente del autor y no han sido verificadas de forma independiente.
- El modelo tiene solo 20 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/trocr-fonts3
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont

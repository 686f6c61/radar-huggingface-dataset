# cyttic/hmt-trocrscratch-photo2-s42

## Resumen

`cyttic/hmt-trocrscratch-photo2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en TrOCR y entrenado desde cero (*scratch*) por el usuario `cyttic`. Forma parte de un estudio de aumento de datos (*htr-metrics-transfer*) en el que se comparan distintas estrategias de aumento sobre un conjunto de datos hebreo, en esta ficha concreta la variante `photo2` y semilla 42.

El modelo resuelve el problema de transcribir texto manuscrito en hebreo a texto digital, empleando un esquema de decodificación CTC y una arquitectura TrOCR (encoder de visión más decoder de texto) con 22,4 millones de parámetros en sus pesos completos. Su relevancia es principalmente experimental: sirve como punto de referencia para medir cómo afectan los aumentos de tipo fotográfico al rendimiento en HTR y para comparar transferencia de métricas entre configuraciones.

El repositorio ocupa aproximadamente 0,1 GB y los pesos se distribuyen en formato safetensors. La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial, y el único idioma declarado es el hebreo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder de visión + decoder de texto), decodificación CTC |
| Parámetros totales | 22.421.004 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, una arquitectura transformer que combina un encoder de visión para procesar la imagen de la línea o región de texto manuscrito con un decoder de texto que genera la secuencia de caracteres. En esta variante se emplea decodificación CTC, tal como indican las etiquetas `htr` y `ctc` del repositorio, y se decodifica de forma voraz (*greedy decoding*) sin modelo de lenguaje auxiliar.

El entrenamiento se realizó desde cero (*trocrscratch*) sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo. La configuración corresponde al estudio de aumento `photo2` con semilla 42. No se dispone de información detallada sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Los detalles completos del experimento se remiten a un archivo `results.json` del repositorio, no incluido en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC con decodificación voraz y sin modelo de lenguaje.
- Salida de transcripción a nivel de caracteres y palabras, evaluable mediante CER y WER.
- No se declara soporte de tool calling, function calling ni capacidades de agente.
- No se declara capacidad multimodal más allá de la lectura de imagen para transcripción.
- No se declara modo de razonamiento (*thinking*) ni capacidades de audio.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe imágenes de líneas de texto para convertir documentos históricos o administrativos en texto editable, dentro de un flujo de HTR con evaluación por CER/WER.
- Investigación en aumento de datos para HTR: sirve como punto de referencia de la configuración `photo2` para comparar cómo los aumentos fotográficos afectan la transferencia de métricas frente a otras variantes del estudio.
- Evaluación comparativa de arquitecturas TrOCR: al estar entrenado desde cero con una configuración fija, permite aislar el efecto de la arquitectura y del aumento frente a modelos preentrenados.
- Línea base para sistemas de OCR manuscrito en producción: puede integrarse como componente de transcripción en pipelines de digitalización, aunque su WER alto exige revisión humana posterior.
- Generación de datos etiquetados para entrenamiento: las transcripciones pueden usarse como pseudoetiquetas en procesos de destilación o ampliación de corpus, con control de calidad por CER.
- Experimentación académica sobre semillas y reproducibilidad: la semilla 42 y el nombre del experimento permiten reproducir y comparar resultados en estudios de robustez de HTR.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de test HHD Option-B con decodificación voraz y sin modelo de lenguaje:

| Conjunto | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,3811 | 0,9713 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 22,4 millones de parámetros y pesos en safetensors, el modelo es de tamaño reducido y previsiblemente cabe en GPU de consumo, aunque no se confirma el dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño de parámetros es plausible, pero no se dispone de dato verificado.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia interna es el resto de variantes del estudio `htr-metrics-transfer` del mismo autor, cuyos resultados no se incluyen en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-photo2-s42 | 22,4 M | no disponible | CER 0,3811 / WER 0,9713 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El WER de 0,9713 y el CER de 0,3811 indican un rendimiento bajo en el conjunto de test declarado; no es adecuado para transcripción automática sin revisión humana.
- Solo soporta hebreo (`he`); no se declara cobertura multilingüe.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia, además de atribución.
- Entrenado desde cero y sin modelo de lenguaje en decodificación, lo que limita la corrección contextual de errores.
- No se dispone de información sobre sesgos, datos de entrenamiento ni riesgo de alucinación específico; en HTR el riesgo principal es la sustitución errónea de caracteres.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- No se documentan requisitos de hardware ni formatos de cuantización, lo que dificulta planificar su despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-photo2-s42
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

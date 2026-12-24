# cyttic/hmt-trocrscratchstem-geom3-s42

## Resumen

`cyttic/hmt-trocrscratchstem-geom3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` como parte de un estudio de aumentación de datos denominado `htr-metrics-transfer`. Se basa en la arquitectura TrOCR entrenada desde cero (`trocrscratchstem`) y se ha especializado en hebreo (`he`), con un cabezal de decodificación CTC (*Connectionist Temporal Classification*) en lugar del decodificador autorregresivo típico de TrOCR.

El modelo tiene 24.928.588 parámetros y un tamaño de repositorio de aproximadamente 0,1 GB, lo que lo sitúa en la categoría de modelos ligeros. Su relevancia es acotada: se trata de un experimento de investigación sobre transferencia de métricas y aumento geométrico (`geom3`) con semilla 42, entrenado sobre el conjunto `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, y reporta un CER de 0,0619 y un WER de 0,2826 sobre el conjunto de test HHD Option-B con decodificación voraz y sin modelo de lenguaje.

La licencia `cc-by-nc-sa-4.0` restringe el uso comercial y obliga a compartir bajo la misma licencia, por lo que el modelo está orientado a investigación y evaluación, no a despliegue productivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR con decodificación CTC (variante `trocrscratchstem`) |
| Parámetros totales | 24.928.588 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR (transformer de visión y texto para reconocimiento óptico) en su variante entrenada desde cero (`trocrscratchstem`), sustituyendo la decodificación secuencial habitual por un cabezal CTC, tal como indican las etiquetas `htr` y `ctc`. Con 24,9 millones de parámetros, es un modelo compacto pensado para líneas o regiones de texto manuscrito en hebreo.

El entrenamiento se realizó sobre el split de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en el conjunto de desarrollo, y aplicando una aumentación geométrica identificada como `geom3` con semilla 42. No se dispone de información sobre el número de tokens o muestras de entrenamiento, la composición del dataset ni la presencia de etapas de RLHF o DPO; los metadatos del repositorio remiten a un archivo `results.json` para los detalles experimentales.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo mediante transcripción a nivel de línea o región.
- Decodificación CTC con cálculo de métricas CER y WER en inferencia voraz.
- Evaluación reproductible bajo un protocolo controlado de aumentación de datos (`geom3`, semilla 42).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales adicionales.
- No se dispone de información sobre otras capacidades multilingües distintas del hebreo.

## Casos de uso

- Digitalización de documentos históricos en hebreo: el modelo transcribe líneas manuscritas a texto plano, adecuado para archivos y colecciones documentales que requieren OCR/HTR especializado en escritura hebrea.
- Experimentación académica en HTR: sirve como punto de partida para reproducir el estudio de aumentación `geom3` y comparar el efecto de distintas transformaciones geométricas sobre el CER y el WER.
- Transferencia de métricas entre escritores: al haberse entrenado excluyendo los escritores de desarrollo, permite evaluar la generalización a escritores no vistos dentro del protocolo del conjunto HHD Option-B.
- Benchmarking de modelos ligeros: con 24,9 millones de parámetros y pesos en safetensors de ~0,1 GB, es adecuado para comparar enfoques CTC frente a decodificadores autorregresivos en entornos con recursos limitados.
- Validación de pipelines de evaluación: la combinación de decodificación voraz sin modelo de lenguaje permite reproducir métricas de forma determinista y aislar el efecto del modelo frente al del LM.
- Investigación sobre sesgos de escritura: el modelo puede emplearse para analizar diferencias de error entre estilos de escritura hebrea dentro de los conjuntos de test disponibles.

## Benchmarks y rendimiento

| Conjunto | Decodificación | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Voraz (greedy) | No | 0,0619 | 0,2826 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son las únicas reportadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 24,9 millones de parámetros en safetensors, los pesos ocupan aproximadamente 0,1 GB en precisión de 32 bits; la VRAM total dependerá del tamaño de las imágenes de entrada y del tamaño de lote, datos no disponibles.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, pero no hay recomendaciones publicadas.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido número de parámetros, aunque no se especifican modelos concretos.
- Opciones de despliegue: no disponible; el formato safetensors es compatible con frameworks de inferencia estándar de transformers, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-geom3-s42 | 24,9 M | no disponible | CER 0,0619 / WER 0,2826 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| TrOCR (Microsoft, variantes base/large) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con alternativas concretas; las filas distintas de la primera reflejan solo referencias genéricas sin cifras verificadas.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia, lo que limita su empleo en productos.
- El modelo está entrenado exclusivamente para hebreo; no se garantiza su funcionamiento en otros idiomas.
- Las métricas reportadas (CER 0,0619, WER 0,2826) corresponden a un único conjunto de test (HHD Option-B) con decodificación voraz y sin modelo de lenguaje; el WER es elevado para aplicaciones de transcripción de alta precisión.
- Al haberse entrenado excluyendo los escritores de desarrollo, el rendimiento puede degradarse en escrituras muy distintas de las vistas en entrenamiento.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento en dominios ajenos al conjunto de entrenamiento.
- No hay información sobre cuantización, despliegue en producción ni latencia, lo que dificulta su integración directa en sistemas reales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-geom3-s42
- Conjunto de datos referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Archivo de resultados citado en la model card: `results.json` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

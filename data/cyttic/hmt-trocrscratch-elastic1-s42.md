# cyttic/hmt-trocrscratch-elastic1-s42

## Resumen

`cyttic/hmt-trocrscratch-elastic1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado *htr-metrics-transfer*. El modelo parte de la arquitectura TrOCR «scratch» (entrenada desde cero, sin inicializar con pesos preentrenados de un modelo de visión-lenguaje) y se ha ajustado con una estrategia de aumentación de datos concreta: deformación elástica (`elastic1`) y semilla 42.

El modelo maneja hebreo (`he`) como único idioma declarado y se distribuye en formato `safetensors` con 22.421.004 parámetros (aproximadamente 22,4 millones), lo que lo sitúa en la gama ligera y permite ejecutarlo en GPU de consumo. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto experimental de un barrido de hiperparámetros cuyo objetivo es medir la transferencia de métricas HTR bajo distintas aumentaciones.

Los resultados publicados por el autor en la model card son CER 0,3411 y WER 0,9363 sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje. Estos valores indican un rendimiento modesto y alejado de un sistema HTR listo para producción, coherente con un modelo entrenado desde cero y evaluado sin post-procesado lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR «scratch» (encoder visión + decoder transformer, familia TrOCR) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, un esquema encoder-decoder para reconocimiento de texto en imagen: un encoder de visión procesa la imagen de la línea manuscrita y un decoder autorregresivo genera la transcripción token a token. En esta variante «scratch» el modelo se entrena desde cero en lugar de partir de un checkpoint preentrenado, lo que explica el tamaño relativamente reducido (22,4 M de parámetros) y el rendimiento inferior al de variantes preentrenadas a gran escala.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores que forman parte del conjunto de desarrollo (*dev writers*), con el objetivo de evitar fuga de información entre escritores. La aumentación aplicada es `elastic1`, una deformación elástica sobre las imágenes, y la semilla de ejecución es 42. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en HTR). La decodificación empleada en la evaluación es greedy y sin modelo de lenguaje.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de texto en hebreo.
- Salida de transcripción mediante decodificación greedy del decoder TrOCR.
- No dispone de modelo de lenguaje acoplado, por lo que no corrige errores ortográficos ni gramaticales en la salida.
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso ni visión más allá del reconocimiento de texto en imagen.
- Capacidad multilingüe limitada al hebreo como único idioma declarado.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir líneas segmentadas de documentos históricos o administrativos, aunque el CER de 0,34 exige revisión humana posterior.
- Línea base en investigación HTR: sirve como referencia comparativa (baseline) para medir el efecto de distintas estrategias de aumentación de datos, que es precisamente el propósito del estudio `htr-metrics-transfer`.
- Evaluación de transferencia de métricas: su configuración concreta (augmentation `elastic1`, seed 42) permite reproducir experimentos y comparar CER/WER frente a otras variantes del barrido.
- Prototipado de pipelines de OCR manuscrito: al caber en GPU de consumo y pesar 0,1 GB, es adecuado para pruebas rápidas de integración en entornos de desarrollo antes de escalar a modelos mayores.
- Análisis de robustez a deformaciones: al haberse entrenado con deformación elástica, puede usarse para estudiar cómo afecta este tipo de aumentación a la precisión en escritura con variabilidad geométrica.
- Docencia y experimentación académica: permite ilustrar el flujo completo de entrenamiento y evaluación de un modelo TrOCR desde cero en un idioma de recursos limitados como el hebreo.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,3411 | HHD Option-B test, greedy, sin LM |
| WER | 0,9363 | HHD Option-B test, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; estos no aplican a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (22,4 M de parámetros en safetensors, repo de 0,1 GB), con margen para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo de visión-lenguaje tipo TrOCR, se integra típicamente con PyTorch/Transformers; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-elastic1-s42 | 22,4 M | no disponible | CER 0,3411 / WER 0,9363 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Microsoft TrOCR (variantes preentrenadas) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos del barrido `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | Hugging Face (cyttic) |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con alternativas concretas.

## Limitaciones y advertencias

- Rendimiento bajo: CER 0,3411 y WER 0,9363 implican que aproximadamente un tercio de los caracteres se transcriben incorrectamente y casi todas las palabras contienen errores; no es apto para producción sin revisión humana.
- Entrenado desde cero y sin modelo de lenguaje, por lo que no hay corrección contextual de errores.
- Limitado al hebreo como único idioma declarado.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige atribución y compartir igual cualquier obra derivada.
- Riesgo de sobreajuste a los escritores y condiciones del dataset `cyttic/hhd-optionb-split`; el autor excluyó los escritores de dev del entrenamiento, pero el conjunto de test sigue siendo el mismo dominio.
- No se documentan sesgos específicos ni datos sobre la composición demográfica o de dominio del corpus de entrenamiento.
- Modelo experimental de un barrido de aumentaciones; su mantenimiento y soporte no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-elastic1-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referenciado en la model card; enlace directo no disponible en la información proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

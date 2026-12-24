# cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de escritura manuscrita histórica, concretamente sobre el conjunto de datos Pinkas, desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, orientada a la lectura de líneas de texto, no a generación de lenguaje natural.

Es un experimento ("exp42") de ajuste fino derivado de un modelo previo del mismo autor (`cyttic/optionb-crnn-hhdonly-aug-s42`), entrenado con 108 líneas reales del conjunto Pinkas y aumentación de datos activada durante el entrenamiento, con semilla 43. El modelo se distribuye en formato `safetensors` con 5.329.926 parámetros y licencia `cc-by-nc-sa-4.0`.

Su relevancia es investigadora: documenta un run concreto de un pipeline experimental de OCR sobre manuscritos sefardíes (Pinkas), con métricas de desarrollo publicadas (CER 0,1663 y WER 0,5075 sobre 3 páginas y 108 líneas). No es un modelo de propósito general ni está pensado para despliegue comercial por la restricción no comercial de su licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (red convolucional recurrente) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea de texto, no secuencial de contexto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura CRNN (convolutional recurrent neural network) con decodificación CTC para reconocimiento de líneas de texto manuscrito. El modelo parte de un checkpoint previo del autor (`cyttic/optionb-crnn-hhdonly-aug-s42`) y se ajusta con 108 líneas reales del conjunto Pinkas de 3 páginas de adaptación, con semilla 43. La aumentación de datos en tiempo de entrenamiento está activada (script `exp42_pinkas/pinkas_augment.py`), con plegado de rotación A1 en el fold 0.

El conjunto Pinkas proviene de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0). Las páginas retenidas para evaluación son Pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1, y las páginas de desarrollo (3 páginas, 108 líneas) se evaluaron con estirado de contraste y decodificación greedy.

## Capacidades

- Reconocimiento de texto de línea sobre manuscritos históricos en el dominio Pinkas.
- Decodificación CTC a nivel de línea (no generativa).
- Ajuste fino con aumentación de datos (rotación y otras transformaciones del pipeline del autor).
- Salida evaluable en CER y WER.
- Soporte multilingüe: no disponible.
- Tool calling, agentes, razonamiento multi-paso: no aplicable.
- Capacidades multimodales (visión generativa, audio): no aplicable; solo lectura de líneas.

## Casos de uso

- Digitalización de registros comunales sefardíes: el modelo reconoce líneas manuscritas del dominio Pinkas, permitiendo transcribir páginas históricas de este corpus concreto tras la evaluación del pipeline.
- Investigación en HTR (handwritten text recognition): sirve como línea base reproducible (semilla 43, aumentación activada) para comparar configuraciones del pipeline exp42.
- Ajuste fino posterior sobre nuevos lotes de páginas: al ser un checkpoint especializado, puede servir de punto de partida para adaptación a páginas adicionales del mismo corpus.
- Evaluación experimental de aumentación de datos: permite medir el efecto de la aumentación en tiempo de entrenamiento sobre CER/WER en un conjunto retenido.
- Reproducción académica: con `results.json`, `dev_predictions.tsv` y el log de entrenamiento incluidos en el repositorio, permite auditar el experimento.
- Generación de transcripciones de referencia para revisión humana: las predicciones de desarrollo (`dev_predictions.tsv`) pueden usarse como borradores para un etiquetado asistido posterior.

## Benchmarks y rendimiento

| Conjunto | Páginas | Líneas | Decodificación | CER | WER |
|---|---|---|---|---|---|
| Dev Pinkas (contraste estirado) | 3 | 108 | Greedy | 0,1663 | 0,5075 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al tratarse de un modelo de ~5,3 M de parámetros en `safetensors`, cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquiera con soporte PyTorch (RTX 3060, RTX 4090, A100, H100), incluso CPU es viable para inferencia de líneas.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: carga directa en PyTorch; vLLM, llama.cpp, Ollama y TGI no aplican (no es un modelo autoregresivo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-f0k3p-seed43 (este) | 5,3 M | HTR/OCR de líneas Pinkas | cc-by-nc-sa-4.0 | Hugging Face (`cyttic`) |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | HTR/OCR de líneas (checkpoint base) | no disponible | Hugging Face (`cyttic`) |
| Modelos OCR genéricos (p. ej. TrOCR, Kraken) | no disponible | OCR/HTR general | variable | Hugging Face / código abierto |

La comparación de rendimiento frente a terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: uso comercial restringido y obligación de compartir bajo la misma licencia las obras derivadas.
- Corresponde a un experimento aislado; las métricas de dev (CER 0,1663, WER 0,5075) indican un rendimiento limitado para producción.
- Dominio estrecho: solo Pinkas y páginas concretas de adaptación; no hay evidencia de generalización a otros corpus.
- No se han publicado datos de sesgos, idiomas ni cuantizaciones.
- Riesgo de sobreajuste plausible dado el bajo número de líneas de adaptación (108).
- No es un modelo de lenguaje: no soporta conversación, agentes ni tool calling.
- El repositorio figura con tamaño 0,0 GB y 0 descargas, lo que limita la trazabilidad práctica de los artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Conjunto Pinkas (Zenodo 2019): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, licencia CC-BY-4.0 — referencia citada en la model card, enlace directo no disponible.
- Archivos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.

# cyttic/exp42-crnn-real-aug-fixed100-f0k3p-seed44

## Resumen

El modelo `exp42-crnn-real-aug-fixed100-f0k3p-seed44`, publicado por el usuario `cyttic`, es un reconocedor de texto de líneas manuscritas (HTR, Handwritten Text Recognition) basado en una arquitectura CRNN con decodificación CTC. Se trata de un experimento de la serie "Pinkas pilot" (exp42) entrenado sobre el corpus Pinkas, un conjunto de documentos históricos manuscritos en hebreo, y su propósito es transcribir líneas completas de esas páginas a texto.

El modelo es pequeño (5.329.926 parámetros según los metadatos del Hub) y fue entrenado "from scratch" durante una configuración fija de 100 épocas con aumentación de datos activada (rotación, fold 0). Sobre 3 páginas de desarrollo (108 líneas) obtuvo un CER de 0,2519 y un WER de 0,7010 con decodificación greedy, lo que lo sitúa como un modelo de investigación exploratoria, no como un sistema de producción.

Su relevancia es acotada: se publica con licencia CC-BY-NC-SA-4.0 (uso no comercial), sin idiomas declarados ni pipeline especificado en el Hub, y con un tamaño de repositorio que indica que los archivos de pesos no están realmente disponibles o son mínimos. Resulta útil como referencia técnica sobre entrenamiento de CRNN+CTC con aumentación para HTR histórico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (lector de líneas) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a texto, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es Pinkas, manuscrito histórico en hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (red convolucional recurrente) con salida CTC, orientada a la transcripción de líneas manuscritas. El entrenamiento es "from scratch" con semilla 44 y un plan fijo de 100 épocas, dentro de la ejecución `crnn_f0k3p_real_aug_fixed100_s44` del piloto exp42. Se utilizaron 108 líneas reales de 3 páginas de adaptación (adapt pages) del corpus Pinkas, con aumentación activada durante el entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py` (A1 rotation fold 0).

Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. La selección de modelo no se realizó según las páginas de desarrollo ("the dev pages chose nothing"), sino que se guardó el modelo final tras el plan fijo. La evaluación sobre las 3 páginas de desarrollo (108 líneas, con estirado de contraste y decodificación greedy) dio CER 0,2519 y WER 0,7010. Los datos de entrenamiento proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en líneas: dado el recorte de una línea de imagen, produce la secuencia de caracteres mediante decodificación CTC.
- Decodificación greedy integrada en la evaluación (según la model card).
- Aumentación de datos aplicada en entrenamiento, no en inferencia.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión generalista ni audio.
- No hay soporte declarado de tool calling, function calling, agentes ni multi-step reasoning.
- Capacidades multilingües: no disponibles; el único dominio conocido es el corpus Pinkas (documentos históricos manuscritos en hebreo).
- No se menciona modo thinking ni etiquetas think en la model card.

## Casos de uso

- Transcripción asistida de líneas del corpus Pinkas: el modelo puede aplicarse a recortes de líneas de páginas censales o registrales históricas similares a las del dataset para obtener una transcripción inicial que un humano revise. Es adecuado por su entrenamiento específico sobre ese corpus, aunque con CER del 25 % sobre desarrollo requiere corrección manual.
- Investigación sobre HTR con CRNN+CTC: sirve como punto de partida reproducible (semilla 44, plan de 100 épocas, aumentación documentada) para comparar configuraciones de aumentación como la rotación A1.
- Evaluación de estrategias de data augmentation: al estar documentado el script de aumentación (`exp42_pinkas/pinkas_augment.py`) y las páginas retenidas, es útil para reproducir y medir el efecto de la aumentación en HTR de bajo recurso.
- Línea base (baseline) en experimentos de adaptación: al partir de cero y con solo 108 líneas reales, es un punto de referencia para estimar cuánta mejora aporta el preentrenamiento o el fine-tuning sobre modelos mayores.
- Prototipado académico de transcripción de documentos históricos: permite montar un pipeline de recorte de líneas y decodificación CTC en entornos con pocos recursos, dado el bajo número de parámetros.
- Generación de conjuntos de predicciones para análisis de errores: la model card referencia `dev_predictions.tsv`, por lo que el modelo es aplicable a la generación de predicciones sistemáticas del conjunto de desarrollo para estudios de errores de carácter y palabra.

## Benchmarks y rendimiento

Resultados publicados en la model card (páginas de desarrollo, 3 páginas, 108 líneas, estirado de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,2519 |
| WER | 0,7010 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es de texto generativo, por lo que esas métricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma publicada. Con 5,3 M de parámetros en safetensors, la huella de pesos es de decenas de MB en float32 (unos 21 MB), por lo que cabe holgadamente en cualquier GPU de consumo; la memoria real dependerá del tamaño de las líneas de entrada y del pipeline de visión.
- GPU recomendadas: no especificadas. Cualquier GPU con al menos 2-4 GB de VRAM sería suficiente en la práctica; se trata de un modelo muy pequeño.
- Cabe en GPU de consumo: sí, cualquiera con soporte de PyTorch o de la infraestructura de decodificación usada; también en CPU.
- Opciones de despliegue: no se documentan. Al no ser un modelo de lenguaje, vLLM, llama.cpp, Ollama o TGI no aplican; el despliegue requiere el código de inferencia del pipeline CRNN+CTC del autor, no incluido en el Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables del mismo corpus ni resultados de otros pilotos de la serie exp42.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: no permite uso comercial y obliga a compartir derivados bajo la misma licencia; además exige atribución y comparte-alike.
- Rendimiento limitado: CER 0,2519 y WER 0,7010 sobre desarrollo son altos para transcripción automática sin revisión humana.
- Entrenamiento con solo 108 líneas reales de 3 páginas de adaptación, lo que supone alto riesgo de sobreajuste al dominio Pinkas y baja generalización a otros manuscritos, caligrafías o épocas.
- El modelo no fue seleccionado según las páginas de desarrollo ("the dev pages chose nothing"), por lo que no hay garantía de que sea el mejor checkpoint del plan de 100 épocas.
- No se declara el idioma ni el pipeline en el Hub; la única evidencia de dominio es el corpus Pinkas (documentos históricos en hebreo), por lo que no debe esperarse soporte multilingüe.
- Riesgo de alucinación en sentido HTR: la decodificación CTC greedy puede producir inserciones, omisiones y sustituciones de caracteres; debe validarse antes de usar las transcripciones en producción o investigaciónDocumental crítica.
- Tamaño del repositorio indicado como 0,0 GB: no está claro que los pesos estén realmente publicados y accesibles; conviene comprobar los archivos antes de asumir que el modelo puede descargarse.
- Sin código de inferencia ni documentación de preprocesamiento más allá del "contrast-stretched" en evaluación; reproducir la inferencia exige reconstruir el pipeline.
- Sin métricas de latencia ni de consumo de memoria publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f0k3p-seed44
- Pinkas Dataset, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0): referenciado en la model card; enlace exacto no disponible en la información proporcionada.
- Repositorio o paper del autor: no disponible.
- Demo: no disponible.

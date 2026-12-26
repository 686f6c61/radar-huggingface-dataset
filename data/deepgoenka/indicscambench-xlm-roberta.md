# deepgoenka/IndicScamBench-XLM-RoBERTa

## Resumen
IndicScamBench-XLM-RoBERTa es un modelo de clasificación de texto binaria desarrollado por deepgoenka, obtenido mediante fine-tuning de `FacebookAI/xlm-roberta-base`. Su tarea es distinguir mensajes SMS fraudulentos (scam/phishing) de mensajes benignos en inglés, hindi (devanagari) y hinglish (mezcla romanizada de hindi e inglés). Se publica como línea base de investigación y punto de partida para sistemas de filtrado de fraude.

El modelo tiene 278.045.186 parámetros (arquitectura XLM-RoBERTa base, encoder transformer) y una longitud de contexto efectiva de 128 tokens durante el entrenamiento, suficiente para mensajes SMS cortos. Se entrenó sobre el conjunto `deepgoenka/IndicScamBench` (67.388 filas de entrenamiento) y se evaluó una única vez sobre el split de test congelado (8.424 filas).

Su relevancia radica en que proporciona métricas verificables (98,77 % de accuracy y 98,52 % de macro-F1 en test) para una tarea de detección de fraude en lengua índica, un nicho con pocos modelos abiertos. No obstante, el propio autor advierte de que no debe usarse como detector de fraude autónomo en decisiones con consecuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa base (transformer encoder, clasificación de secuencia) |
| Parametros totales | 278.045.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en), hindi (hi), hinglish (romanización); no declara soporte para otras lenguas índicas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingüe con normalización de capas y embeddings posicionales aprendidos, y se adapta a clasificación binaria de secuencia mediante `transformers.Trainer`. El fine-tuning se realizó durante 2 épocas, con tamaño de lote 16, tasa de aprendizaje 2e-5, longitud máxima de secuencia de 128 tokens, precisión mixta `bf16` y semilla 42, sobre una única GPU NVIDIA RTX A6000.

Los datos de entrenamiento proceden del split `train` de `deepgoenka/IndicScamBench` (67.388 filas), de composición mayoritariamente inglesa (aproximadamente 89 %). No se documenta el uso de RLHF, DPO ni entrenamiento por preferencias, ya que se trata de una tarea supervisada de clasificación. Tampoco se realizó búsqueda de hiperparámetros ni promedio sobre múltiples semillas; el autor indica que las métricas exactas pueden variar entre ejecuciones en un margen de 0,2 a 0,3 puntos por no determinismo de la GPU.

## Capacidades
- Clasificación binaria de mensajes SMS cortos en dos etiquetas: `scam` y `benign`.
- Detección de phishing y fraude en inglés, hindi (devanagari) y hinglish.
- Procesamiento multilingüe en esos tres modos lingüísticos dentro de la misma arquitectura XLM-RoBERTa.
- Integración directa con el pipeline `text-classification` de Hugging Face y con la librería `transformers`.
- No soporta tool calling, ni function calling, ni agentes, ni razonamiento multi-paso: es un clasificador, no un generador.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Filtrado previo de SMS en gateways de mensajería: clasificar cada mensaje entrante como posible estafa antes de entregarlo al usuario, aprovechando la ventana de 128 tokens adecuada para SMS típicos.
- Moderación en bandejas de entrada de operadores móviles: marcar mensajes sospechosos para revisión humana en flujos de atención al cliente.
- Análisis de conjuntos de mensajes reportados en estudios de seguridad: etiquetar de forma masiva corpus cortos en inglés, hindi y hinglish.
- Alimentación de sistemas antiphishing de aplicaciones de mensajería: usar la puntuación del clasificador como señal adicional combinada con reglas heurísticas.
- Investigación académica sobre detección de fraude multilingüe: como línea base reproducible y comparable para nuevos modelos en lengua índica.
- Prototipado de clasificadores de estafa para servicios financieros: validar con el modelo la viabilidad de detectar mensajes de suplantación bancaria o sorteo antes de construir un sistema propio.
- Enriquecimiento de datasets: etiquetado asistido de nuevos SMS para ampliar el corpus IndicScamBench con revisión humana posterior.

## Benchmarks y rendimiento

Evaluación única sobre el split `test` congelado (8.424 filas):

| Metrica | Valor |
|---|---:|
| Accuracy | 98,77 % |
| Precision (scam) | 97,56 % |
| Recall (scam) | 98,27 % |
| F1 (scam) | 97,92 % |
| Macro-F1 | 98,52 % |

Matriz de confusión (filas = verdadero, columnas = predicho):

| | pred_benign | pred_scam |
|---|---:|---:|
| true_benign | 5877 | 61 |
| true_scam | 43 | 2443 |

Métricas por idioma en el split de test:

| Idioma | n | Accuracy | Precision (scam) | Recall (scam) | F1 (scam) | Macro-F1 |
|---|---:|---:|---:|---:|---:|---:|
| Inglés | 7.484 | 98,7 % | 97,4 % | 98,2 % | 97,8 % | 98,4 % |
| Hindi | 635 | 99,7 % | 98,3 % | 98,3 % | 98,3 % | 99,1 % |
| Hinglish | 300 | 99,7 % | 99,3 % | 100,0 % | 99,6 % | 99,7 % |
| Desconocido | 5 | no disponible | no disponible | no disponible | no disponible | no disponible |

El subgrupo `Unknown` (5 filas) no contiene ejemplos etiquetados como scam, por lo que precision y recall no son definibles y su macro-F1 no es comparable al resto. El autor indica que el modelo se comparó con MuRIL e IndicBERTv2 en el split de validación antes de esta evaluación final, superando a ambos en todas las métricas, aunque no se publican las cifras concretas de esa comparación en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,1 GB en fp32 (278 M de parámetros) y en torno a 0,55 GB en fp16/bf16, sin contar activaciones ni sobrecarga de framework. El tamaño del repositorio es de 1,1 GB.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM, incluida NVIDIA RTX 4090, RTX 3090, A100 y H100; el modelo cabe holgadamente en todas.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna con 2 GB o más de VRAM (por ejemplo GTX 1650, RTX 3060), y también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, servidores de inferencia basados en `transformers` (TGI u ONNX Runtime) y exportación a ONNX; no se documenta soporte GGUF ni uso con llama.cpp u Ollama por ser un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en una NVIDIA RTX A6000, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicScamBench-XLM-RoBERTa | 278.045.186 | 128 tokens | Accuracy 98,77 %; macro-F1 98,52 % en test | MIT | Hugging Face |
| MuRIL (fine-tuned) | no disponible | no disponible | Inferior en todas las métricas en validación (cifras no publicadas) | no disponible | no disponible |
| IndicBERTv2 (fine-tuned) | no disponible | no disponible | Inferior en todas las métricas en test (cifras no publicadas) | no disponible | no disponible |

El autor menciona comparaciones con MuRIL e IndicBERTv2 en los informes `reports/phase6_model_comparison.md` y `reports/final_indicbertv2_test_eval.md`, pero no se incluyen sus cifras en la model card. No se dispone de comparativas con otros modelos de detección de fraude SMS.

## Limitaciones y advertencias
- Ejecución única de entrenamiento sin promedio sobre semillas ni ajuste de hiperparámetros; se observaron variaciones de 0,2 a 0,3 puntos entre ejecuciones por no determinismo de GPU.
- Problemas conocidos de calidad de etiquetas en el dataset: se detectaron mensajes benignos etiquetados como scam (por ejemplo, cadenas de mensajes inspiracionales) y al menos una plantilla de phishing etiquetada como benigna. El error de generalización real puede diferir de las métricas publicadas.
- No hay evaluación por categoría de estafa (suplantación bancaria, fraude UPI, robo de OTP, sorteos), porque el dataset no incluye anotaciones de categoría.
- Robustez caracterizada solo parcialmente: se observó una caída de rendimiento en mensajes con subcadenas tipo URL; no se evaluó la robustez a mezcla de códigos intensa ni a plantillas de estafa no vistas.
- Conjunto desequilibrado por idioma: aproximadamente el 89 % del entrenamiento es inglés; las métricas de hindi (635 ejemplos en test) y hinglish (300) son menos sólidas estadísticamente.
- Riesgo de licencia de los datos subyacentes: 6 de las 7 fuentes del dataset tienen permisos de redistribución asumidos pero no verificados de forma independiente; el modelo hereda esa decisión de aceptación de riesgo, que no equivale a una autorización plenamente verificada.
- Alucinación y errores en ambas direcciones: puede dejar pasar estafas y generar falsos positivos sobre mensajes legítimos.
- No debe usarse como único criterio en decisiones con consecuencias (bloquear un mensaje, marcar a un usuario) sin revisión humana y evaluación propia.
- No declara soporte para otras lenguas índicas distintas de hindi y hinglish romanizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/deepgoenka/IndicScamBench-XLM-RoBERTa
- Dataset IndicScamBench: https://huggingface.co/datasets/deepgoenka/IndicScamBench
- Modelo base FacebookAI/xlm-roberta-base: https://huggingface.co/FacebookAI/xlm-roberta-base

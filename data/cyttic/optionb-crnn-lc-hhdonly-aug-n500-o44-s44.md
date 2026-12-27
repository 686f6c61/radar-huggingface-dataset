# cyttic/optionb-crnn-lc-hhdonly-aug-n500-o44-s44

## Resumen
`optionb-crnn-lc-hhdonly-aug-n500-o44-s44` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) entrenada con la función de pérdida CTC para leer líneas de texto manuscrito, siguiendo el esquema de arquitectura de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. El modelo cuenta con 5.329.926 parámetros y se publica bajo licencia MIT.

Su relevancia reside en que forma parte de un estudio de curva de aprendizaje sobre un conjunto de datos concreto (`cyttic/hhd-optionb-split`), evaluando cuánto rinde un lector de líneas CRNN cuando se entrena desde cero con tan solo 500 líneas de entrenamiento procedentes de 50 escritores. En el conjunto de test fijo (955 líneas), el modelo reporta un CER de 0,1205 y un WER de 0,4807, lo que lo convierte en un punto de referencia útil para experimentos con datos escasos en HTR.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (es un modelo de lectura línea a línea, no de secuencias con ventana de contexto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura CRNN de tres componentes: cinco bloques convolucionales que extraen características espaciales de la imagen de la línea manuscrita, una BiLSTM de tres capas que modela la secuencia a lo largo del eje horizontal y una capa de salida orientada por la función de pérdida CTC para alinear la secuencia de caracteres sin necesidad de segmentación previa. Este diseño corresponde al estilo PyLaia, habitual en tareas de HTR.

El entrenamiento se realizó desde cero (`from scratch`) sobre el split `cycltic/hhd-optionb-split` (`cyttic/hhd-optionb-split`), con la ejecución `lc_hhdonly_n500_o44_s44` y semilla 44. La configuración de curva de aprendizaje empleó 500 líneas procedentes de 50 escritores, obtenidas mediante subconjuntos anidados de escritores con `SUBSET_SEED` 44. Se aplicó aumento de datos en entrenamiento (`pinkas/pinkas_augment.py`). No hubo fase 2. La mejor época según el conjunto de desarrollo de escritores (20 % fijo) fue la 81. No se reportan datos sobre número total de tokens (no aplica en este dominio) ni sobre RLHF o DPO (no aplica).

## Capacidades
- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC codiciosa.
- No dispone de capacidades de generación de texto, razonamiento, matemáticas, visión general, tool calling ni agentes: es un modelo específico de OCR/HTR.
- Capacidades multilingües: no disponibles; no se indica el alfabeto ni el idioma del conjunto HHD.
- Capacidad especial: procesa imágenes de línea con contraste extendido (`contrast-stretched input`) según la model card.

## Casos de uso
- Digitalización de archivos manuales históricos: el modelo puede transcribir líneas de manuscrito a texto plano, útil para proyectos de preservación documental en los que se dispone de pocas líneas etiquetadas (500), escenario representativo del entrenamiento.
- Investigación en reconocimiento de escritura con pocos datos: sirve como punto de referencia de curva de aprendizaje para comparar el rendimiento de CRNN CTC con diferentes tamaños de conjunto de entrenamiento.
- Transcripción de formularios y registros administrativos: la arquitectura línea a línea permite segmentar páginas en líneas y transcribirlas de forma independiente.
- Evaluación de sistemas de OCR a nivel de línea: el CER de 0,1205 y el WER de 0,4807 permiten comparar con otros modelos sobre el mismo test de 955 líneas.
- Extracción de texto para pipelines de búsqueda posterior: aplicar el modelo en un flujo que después indexe o busque sobre el texto reconocido.
- Benchmarking de aumento de datos en HTR: reutilizar la configuración `pinkas` de data augmentation para medir su efecto en tareas de lectura manuscrita.

## Benchmarks y rendimiento
Los únicos datos disponibles proceden de la model card del autor, sobre el conjunto de test fijo (955 líneas, decodificación greedy, entrada con contraste extendido):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1205 |
| WER (Word Error Rate) | 0,4807 |

No se han publicado resultados adicionales de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: al tratarse de un modelo de 5,33 M de parámetros, el peso en fp32 ronda los 21 MB, por lo que la inferencia cabe con holgura en cualquier GPU consumer, incluida una iGPU o incluso CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) puede servir; el cuello de botella dependerá del número de líneas por segundo, no de la memoria.
- Cabe en GPU consumer: sí, ampliamente; también en CPU para lotes pequeños.
- Opciones de despliegue: no disponible en la informacion proporcionada; por el formato safetensors, sería desplegable con frameworks de PyTorch o librerías que carguen el state_dict. No se indica soporte para vLLM, llama.cpp, Ollama o TGI (orientados a LLM, no a HTR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables dentro de la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n500-o44-s44 | 5.329.926 | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenado con solo 500 líneas de 50 escritores: su capacidad de generalización a otros escritores y dominios es limitada y no se reporta evaluación fuera del split HHD.
- El WER de 0,4807 es elevado; el modelo es útil para CER moderado pero la tasa de error a nivel de palabra es alta.
- No se detalla el idioma ni el alfabeto; no puede asumirse su uso para otras lenguas sin verificación.
- Riesgo de alucinación: propio de los modelos CTC al traducir patrones ambiguos de escritura a secuencias de caracteres; no está cuantificado.
- No se indica sesgo demográfico ni su comportamiento con distintos estilos de escritura.
- Licencia MIT: permite uso comercial, pero conviene comprobar las condiciones del conjunto de datos subyacente (`hhd-optionb-split`), no detalladas aquí.
- Es un modelo de OCR línea a línea: requiere una fase previa de segmentación de página a líneas y no acepta imágenes de página completa de forma directa sin adaptación.
- La decodificación utilizada en la evaluación fue greedy; el rendimiento con decodificación por haz o corrección lingüística no está reportado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-o44-s44
- Conjunto de datos citado: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referencia mencionada en la model card)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.

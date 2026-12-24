# cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s44

## Resumen

`cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s44` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con capa CTC, publicado por el usuario `cyttic` en Hugging Face. No es un modelo de lenguaje generativo pese a las siglas "llmgen" de su nombre: el repositorio contiene un checkpoint de 5.329.926 parámetros entrenado para transcribir imágenes de líneas de texto manuscrito en el corpus HHD (Hispanic Historical Documents), en la partición Option-B `cyttic/hhd-optionb-split`.

El modelo sigue el esquema clásico de PyLaia: cinco bloques convolucionales de extracción de características seguidos de una BiLSTM de tres capas y una cabeza CTC para la decodificación de secuencias. El entrenamiento se realizó en dos fases sobre el split Option-B (4821 líneas de entrenamiento), con una primera fase sobre el 80 % de los escritores y una segunda de ajuste sobre el total, y alcanza sobre el conjunto de test (955 líneas) un CER de 0,0757 y un WER de 0,3171 con decodificación greedy.

Su relevancia es acotada pero concreta: sirve como línea base reproducible y de bajo coste computacional para transcripción de documentos manuscritos históricos en fase de investigación, con pesos en safetensors y logs de entrenamiento incluidos. La licencia no comercial `cc-by-nc-sa-4.0` lo restringe a usos académicos o de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión-secuencia, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito histórico HHD, presumiblemente español) |
| Licencia | cc-by-nc-sa-4.0 (no comercial, compartir igual) |
| Formato de pesos | safetensors (acompañado de `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es una CRNN estándar para lectura de líneas: cinco bloques convolucionales que reducen la imagen de entrada a una secuencia de mapas de características, una BiLSTM de tres capas que modela el contexto temporal en ambas direcciones y una proyección final sobre el vocabulario de caracteres con pérdida CTC. La decodificación empleada en evaluación es greedy sobre la salida CTC, con las imágenes preprocesadas mediante estirado de contraste.

El entrenamiento parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se divide en dos fases: primero se entrena sobre el 80 % de los escritores del split de entrenamiento, validando en el 20 % restante (mejor época 40), y después se ajusta durante 40 épocas sobre las 4821 líneas completas. No se han publicado detalles sobre composición del dataset, aumentos de datos ni normalización lingüística más allá de lo indicado en la model card.

## Capacidades

- Transcripción de líneas de texto manuscrito a nivel de carácter (OCR de línea, no de página).
- Decodificación CTC con estrategia greedy sobre la salida del modelo.
- Robustez parcial ante variaciones de escritura al haber sido entrenado con separación por escritor (split Option-B) para evitar fuga de identidad.
- No dispone de capacidad generativa ni conversacional: no es un LLM.
- No dispone de soporte de tool calling, agentes, visión general ni audio.
- No se documenta capacidad multilingüe explícita.

## Casos de uso

- Transcripción de archivos históricos digitalizados: el modelo toma imágenes de líneas manuscritas del corpus HHD y devuelve cadenas de texto, sirviendo de base para pipelines de digitalización de manuscritos españoles.
- Investigación en visión por computador histórica: los resultados (CER 0,0757, WER 0,3171) y los `test_predictions.tsv` permiten reproducir y comparar experimentos frente a otros modelos de la misma familia.
- Extracción combinada con detectores de línea: integrado aguas abajo de un segmentador de líneas (por ejemplo, Kraken o cualquier detector basado en proyecciones), el modelo completa la cadena OCR línea a línea.
- Generación de datos de entrenamiento sintético: al ser un modelo pequeño (5,3 M de parámetros), puede ejecutarse en CPU para anotar grandes volúmenes de líneas y generar corpus etiquetados para modelos mayores.
- Evaluación de robustez por escritor: el diseño de split por escritor permite medir generalización a manos no vistas y usarse como referencia en estudios de sesgo de escritura.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite entrenar y afinar en una única GPU de gama media o incluso en CPU para inferencia por lotes pequeños.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0757 | Test Option-B (955 líneas, greedy, contraste estirado) |
| WER | 0,3171 | Test Option-B (955 líneas, greedy, contraste estirado) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no aplican a un modelo OCR/CRNN.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para 5,3 M de parámetros; cabe en cualquier GPU consumer, incluidas integradas.
- GPU recomendadas: no se requiere GPU; RTX 3060 o superior acelera el entrenamiento y la inferencia por lotes.
- Compatibilidad con GPU consumer: sí, cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: inferencia con PyTorch directamente (formato safetensors); no consta integración con vLLM, TGI, llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| optionb-crnn-hhdft-human10bi-llmgen-50k-s44 | 5,33 M | OCR de línea manuscrita (HHD) | CC BY-NC-SA 4.0 | Hugging Face (cyttic) |
| Modelos CRNN de PyLaia/Kraken | no disponible | OCR de línea manuscrita genérica | GPL/MIT según versión | Repositorios abiertos |
| TrOCR (Microsoft) | ~334 M (base) | OCR de línea impresa y manuscrita | Licencia del repositorio (MIT en versión HF) | Hugging Face |
| Modelos de la familia HTR de Transkribus | no disponible | HTR de manuscritos históricos | Propietaria / comercial | Servicio y modelos públicos parciales |

La comparación cuantitativa con alternativas no está disponible en la documentación; el modelo solo aporta cifras CER/WER sobre su propio split de test.

## Limitaciones y advertencias

- Uso restringido a fines no comerciales: la licencia `cc-by-nc-sa-4.0` impide explotación comercial y obliga a compartir derivados con la misma licencia.
- Sesgo de dominio: entrenado exclusivamente sobre el corpus HHD Option-B (manuscrito histórico), por lo que su rendimiento fuera de ese dominio no está caracterizado.
- Sin datos sobre idioma, alfabeto ni cobertura de caracteres; los resultados fuera del vocabulario de entrenamiento pueden ser erróneos.
- No incluye segmentación de página ni detección de líneas; requiere un paso previo de segmentación.
- CER de 0,0757 y WER de 0,3171 implican errores sustanciales a nivel de palabra; para aplicaciones de producción se recomienda post-procesado o modelo mayor.
- Riesgo de alucinación en sentido laxo: no genera contenido libre, pero sí puede emitir caracteres espurios en regiones ruidosas o mal recortadas.
- Riesgo de sobreajuste al split de evaluación por la naturaleza de dos fases de entrenamiento; conviene validar con particiones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s44
- Checkpoint preentrenado referenciado: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Split utilizado: https://huggingface.co/cyttic/hhd-optionb-split

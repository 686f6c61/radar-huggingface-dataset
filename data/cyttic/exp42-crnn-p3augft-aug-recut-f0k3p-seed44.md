# cyttic/exp42-crnn-p3augft-aug-recut-f0k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-recut-f0k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) para escritura manuscrita histórica, publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector CRNN (red neuronal convolucional recurrente) con decodificación CTC, afinado (*fine-tuning*) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed44` con semilla 44, sobre 108 líneas reales del dataset Pinkas correspondientes a 3 páginas de adaptación.

El modelo es un experimento de investigación (denominado «Pinkas pilot», ejecución `new_f0k3p_ft_s44`) orientado al reconocimiento de texto manuscrito en documentos históricos del corpus Pinkas, con aumento de datos activado en entrenamiento (`exp42_pinkas/pinkas_augment.py`). Por su arquitectura CRNN y su tamaño reducido (unos 5,33 millones de parámetros según los metadatos del Hub), está pensado para transcripción de líneas de manuscritos, no para generación de texto libre ni para tareas conversacionales.

Su relevancia es acotada: se trata de un modelo muy especializado, con métricas de validación moderadas (CER 0,1567 y WER 0,5019 en 3 páginas de desarrollo) y publicado recientemente. Resulta útil como referencia reproducible para experimentos de OCR histórico y para entender el impacto del aumento de datos y del ajuste fino en el corpus Pinkas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre manuscritos del dataset Pinkas, semiticos historicos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificacion CTC: una red convolucional extrae caracteristicas de la imagen de la linea manuscrita, una capa recurrente modela la secuencia y la salida se decodifica con CTC para obtener la transcripcion. No es un transformer ni un modelo de lenguaje; su salida es una cadena de texto reconocida a partir de una imagen.

El ajuste fino parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed44` con semilla 44, sobre 108 lineas reales de Pinkas de 3 paginas de adaptacion. En entrenamiento se aplico aumento de datos (`exp42_pinkas/pinkas_augment.py`) con plegado de rotacion A1. Las paginas retenidas (*held-out*) son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documenta en la model card el numero de tokens, la composicion del dataset de preentrenamiento ni si hubo RLHF/DPO (no aplicable a un OCR CTC, pero no disponible).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas historicas del corpus Pinkas.
- Decodificacion CTC con modo voraz (*greedy*) documentado en la evaluacion de desarrollo.
- Aumento de datos activado en entrenamiento (rotacion A1, entre otros).
- Entrenado y evaluado en imagenes con contraste estirado (*contrast-stretched*).
- No dispone de generacion de texto libre, razonamiento, matematicas, codigo ni vision generalista.
- No soporta tool calling, function calling ni agentes.
- Capacidades multilingues: no disponible.

## Casos de uso

- Transcripcion de manuscritos historicos del corpus Pinkas: el modelo reconoce lineas completas de escritura semitica historica y devuelve la transcripcion mediante decodificacion CTC, adecuado para digitalizar archivos no impresos.
- Procesos de humanidades digitales: sirve como base para pipelines de indexacion de documentos historicos donde se necesita una primera transcripcion automática que luego revise un paleografo.
- Evaluacion reproducible de aumento de datos: al documentar la configuracion de entrenamiento (`exp42_pinkas/pinkas_augment.py`, rotacion fold 0, seed 44), permite comparar el efecto del aumento y del ajuste fino frente a checkpoints previos de la misma familia.
- Investigacion en OCR historico: su tamano reducido (5,33 M de parametros) facilita experimentos rapidos de ablation y reproduccion en equipos modestos.
- Linea base para modelos OCR mayores: la metrica CER 0,1567 puede usarse como referencia al evaluar arquitecturas nuevas sobre las mismas paginas de desarrollo.
- Prototipado de digitalizacion de archivos: al ser un checkpoint MIT de 5,33 M de parametros, se puede integrar en un servidor modesto para pruebas de concepto de transcripcion linea a linea.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1567 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,5019 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparativas con otros modelos).

## Requisitos de hardware

- VRAM estimada: no disponible; con 5,33 M de parametros, la inferencia cabe holgadamente en GPUs consumer de gama baja y en CPU.
- GPU recomendadas: cualquier GPU con al menos unos GB de VRAM; no se documentan requisitos especificos.
- Compatibilidad con GPU consumer: si, cualquier RTX moderna (p. ej. serie 30/40) deberia ser suficiente dado el tamano del modelo.
- Opciones de despliegue: no disponibles en la model card; al ser un CRNN en safetensors, require un runner compatible con la arquitectura y el preprocesado del proyecto `exp42_pinkas`, no vLLM ni llama.cpp (no son aplicables).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-recut-f0k3p-seed44 | 5,33 M | No disponible | 0,1567 / 0,5019 (dev) | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed44 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Modelos OCR historicos generales (p. ej. Kraken, Tesseract LSTM) | No disponible | No disponible | No disponible | Varias (open source) | Open source |

La comparativa con modelos generales de OCR historico no esta disponible como datos numericos en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: entrenado y evaluado sobre 108 lineas de 3 paginas del corpus Pinkas; no se garantiza generalizacion a otras colecciones, autores o ductus.
- CER de 0,1567 y WER de 0,5019 en desarrollo indican un rendimiento moderado; el WER alto sugiere errores frecuentes a nivel de palabra.
- Sesgado por la configuracion de evaluacion: contraste estirado y decodificacion greedy; otros preprocesados pueden degradar el resultado.
- Sin documentacion de idiomas ni de erosion por tipo de escritura; no disponible para uso multilingue general.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas de glifos poco frecuentes, especialmente en lineas con ruido o sangrado.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye como experimento de investigacion sin garantias.
- No hay informacion sobre cuantizacion ni sobre el paquete de inferencia; el despliegue exige reproducir el pipeline del proyecto `exp42_pinkas`.
- El dataset Pinkas es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019); cualquier publicacion derivada debe atribuirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-recut-f0k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed44
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset* — referencia citada en la model card

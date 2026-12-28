# cyttic/exp44-crnn-mishneh-ft-k2-f0

## Resumen

`cyttic/exp44-crnn-mishneh-ft-k2-f0` es un modelo OCR/HTR (reconocimiento de texto manuscrito) basado en arquitectura CRNN con decodificacion CTC, especializado en transcripcion automatica de escritura hebrea sefardi de epoca medieval. Lo desarrolla el usuario `cyttic` como parte del experimento `exp44` sobre el metodo de paginas no etiquetadas, y corresponde a la ejecucion `a_f0_ft_s42`, que parte del modelo afinado previo `cyttic/exp44-crnn-mishneh-pre-k2-f0` con semilla 42 y fold 0.

El modelo se ha afinado sobre 154 lineas transcritas de 2 paginas del manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardi). Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025 y las imagenes del proyecto Ktiv. En las dos paginas de desarrollo reporta un CER por busqueda codiciosa de 0,0378 y un WER de 0,1697.

Su relevancia es acotada: no es un modelo generalista, sino una pieza de un flujo de investigacion en HTR para manuscritos hebreos historicamente poco representados en los corpus estandar. Cuenta con apenas 5,3 millones de parametros, lo que lo hace desplegable en CPU y apto para iteraciones rapidas sobre datos muy pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sobre lineas de imagen, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible por metadatos; tarea orientada a hebreo sefardi manuscrito |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional-recurrente (CRNN) con cabeza CTC para transcripcion de lineas de imagen, descendiente por afinado del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f0`. No se dispone de detalles sobre el numero de capas convolucionales, tipo de celulas recurrentes, dimensiones ocultas ni vocabulario de salida.

El afinado de este checkpoint (`a_f0_ft_s42`, semilla 42, fold 0) utiliza 154 lineas transcritas procedentes de 2 paginas del *Mishneh Torah* (British Library Or. 10037, siglo XV, letra sefardi). El procedimiento encaja en la linea experimental del autor sobre paginas no etiquetadas (exp44). Las transcripciones las aporta el grupo de hebreo de la HTR Winter School 2025, liderado por Bianca Plattner, con licencia CC BY-SA 4.0, y las imagenes provienen de la British Library y la National Library of Israel mediante el proyecto Ktiv. No se publican ni las imagenes de linea ni los conjuntos sinteticos.

## Capacidades

- Transcripcion de lineas de imagen manuscrita en escritura hebrea sefardi medieval mediante CRNN + CTC.
- Salida de secuencia de caracteres alineada a nivel de linea (sin segmentacion previa por palabra).
- Evaluacion de calidad con CER y WER reportados por busqueda codiciosa.
- Entrenamiento con volumen muy reducido de datos (154 lineas), lo que permite reentrenar con ajustes minimos.
- No dispone de chat, tool calling, agentes, razonamiento textual, vision general ni capacidades multilingues documentadas.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos sefardies: se pasan lineas predimensionadas del folio al modelo para obtener borradores de transcripcion que despues se corrige manualmente; el CER de ~3,8 % sobre desarrollo reduce el trabajo de tecleo frente a transcribir desde cero.
- Investigacion en HTR con datos escasos: sirve como referencia reproducible (semilla 42, fold 0) para comparar metodos de afinado o de datos sinteticos sobre un corpus de solo 2 paginas.
- Extraccion de texto para catalogacion en bibliotecas digitales: integrar el modelo como paso de OCR en pipelines que procesan fondos de Ktiv o de la British Library sin digitalizar cada linea manualmente.
- Prototipado de herramientas de filologos: desplegado en local para generar transcripciones preliminares de *Mishneh Torah* que alimenten indices de busqueda de texto completo.
- Aumento de conjuntos de entrenamiento: uso de las salidas del modelo con umbral de confianza para preetiquetar nuevas paginas del mismo manuscrito en un ciclo de autoentrenamiento.
- Validacion de metodologia de paginas no etiquetadas: replicar el experimento exp44 comparando resultados entre folds y semillas con recursos hardware minimos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las dos paginas del conjunto de desarrollo (152 lineas, decodificacion codiciosa):

| Metrica | Valor |
|---|---|
| CER | 0,0378 |
| WER | 0,1697 |

No hay comparacion con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; por el tamano de 5,3 millones de parametros cabe en GPU consumer de gama baja o en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier RTX o tarjeta con unos pocos GB de memoria sostiene la inferencia.
- Ejecucion en CPU: viable para procesamiento por lotes de lineas de imagen, especialmente con `torch` en modo inferencia.
- Opciones de despliegue: no se documentan; al estar en safetensors habria que cargarlo con PyTorch o convertir los pesos a un formato de servidor; no se confirma compatibilidad con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; al ser una CRNN de ~5 M de parametros se espera una latencia por linea de milisegundos en GPU y decenas de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/tarea | CER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-k2-f0 | 5.329.926 | Linea de manuscrito hebreo | 0,0378 (dev) | MIT | Hugging Face |
| exp44-crnn-mishneh-pre-k2-f0 | no disponible | Checkpoint previo del que parte el afinado | no disponible | no disponible | Hugging Face (referenciada) |
| Otros modelos HTR de hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion disponible modelos comparables adicionales para esta tarea concreta.

## Limitaciones y advertencias

- Entrenado con un unico manuscrito (*Mishneh Torah*, Or. 10037) y solo 154 lineas: el rendimiento fuera de esa escritura, epoca o caligrafia es una incognita.
- Resultados publicados solo sobre el conjunto de desarrollo de 2 paginas; no hay conjunto de test independiente ni validacion cruzada reportada.
- No se publican las imagenes ni los datos sinteticos usados, lo que dificulta la reproduccion exacta de las cifras.
- Riesgo de sobreajuste a los puntos de corte de linea o a la resolucion de las imagenes de Ktiv.
- Licencia MIT en el checkpoint, pero las transcripciones de origen son CC BY-SA 4.0: si se redistribuye el modelo con datos derivados, conviene revisar la compatibilidad de atribuciones.
- No apto para captcha, OCR de impresos ni otros tipos de escritura; fuera de su dominio se degradara sin aviso.
- Sin documentacion de sesgos; no hay analisis de robustez frente a ruido, rotacion o deterioro del soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k2-f0
- Checkpoint previo citado: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f0
- Repositorio de transcripciones HTR Winter School 2025 (hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Manuscrito de referencia: British Library, Or. 10037 (via proyecto Ktiv, British Library / National Library of Israel)

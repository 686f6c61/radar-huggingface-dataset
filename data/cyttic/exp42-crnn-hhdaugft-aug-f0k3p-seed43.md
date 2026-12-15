# cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un ajuste fino (*finetune*) del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, entrenado sobre 108 líneas reales procedentes de tres páginas del dataset Pinkas, un corpus de manuscritos históricos hebreos.

El modelo no es un modelo de lenguaje generativo ni un transformer: es un lector CTC especializado en transcripción de líneas de texto manuscrito. Su relevancia radica en su aplicación a la digitalización de documentos históricos, un campo donde los modelos generalistas rinden mal debido a la variabilidad caligráfica, el desgaste del papel y la ausencia de separación clara entre palabras. Con 5.329.926 parámetros, es un modelo pequeño, ligero y desplegable en hardware modesto.

La información pública disponible es muy limitada: la model card describe el run de entrenamiento, la augmentación aplicada y las métricas de validación, pero no detalla la arquitectura interna, los idiomas soportados ni los formatos de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del dataset Pinkas, presumiblemente hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC, un diseno clasico para reconocimiento de texto en imagen: capas convolucionales que extraen caracteristicas visuales de la linea de texto, seguidas de capas recurrentes que modelan la secuencia y una capa de salida CTC que permite alinear la prediccion con la transcripcion sin segmentacion previa a nivel de caracter.

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y se ajusta con 108 lineas reales de tres paginas del dataset Pinkas, usando la semilla 43. Se aplica augmentacion en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con una rotacion A1 (fold 0). Las paginas reservadas para evaluacion son `pinkas:Page 127_1`, `Page 122_2`, `Page 113_2`, `Page 121_1`, `Page 114_2` y `Page 116_1`. No se especifican el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo tecnicas de refinamiento posteriores.

## Capacidades

- Reconocimiento de texto en imagen (OCR) a nivel de linea mediante decodificacion CTC.
- Transcripcion de manuscritos historicos del dataset Pinkas.
- Procesamiento de lineas con contraste ajustado (las paginas de desarrollo se evaluaron con *contrast-stretched*).
- Decodificacion greedy en inferencia.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se limita al corpus Pinkas.

## Casos de uso

- Digitalizacion de archivos historicos hebreos: el modelo transcribe lineas manuscritas del corpus Pinkas, facilitando la creacion de indices buscables en bibliotecas y archivos con fondos historicos.
- Pipelines de OCR para documentos degradados: al estar entrenado con augmentacion (rotacion A1) y evaluado sobre paginas con contraste ajustado, es adecuado para documentos escaneados con condiciones de iluminacion irregulares.
- Extraccion de texto en proyectos de humanidades digitales: integrable como componente de transcripcion en flujos que combinen deteccion de lineas y reconocimiento, reduciendo el trabajo manual de transcripcion.
- Prototipado de lectores CTC especializados: sirve como punto de partida (finetune) para adaptar el reconocimiento a otras colecciones manuscritas con pocas lineas anotadas, dado su bajo numero de parametros.
- Clasificacion y busqueda de contenido en corpus historicos: una vez transcritas las lineas, el texto resultante alimenta indices de busqueda y analisis linguistico.
- Evaluacion comparativa de augmentacion: el modelo documenta una configuracion concreta (rotacion A1, semilla 43) util para experimentos controlados sobre el efecto de la augmentacion en CER/WER.
- Despliegue en entornos con recursos limitados: con ~5,3 M de parametros, puede ejecutarse en CPU o GPU de gama baja para tareas de transcripcion por lotes.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de desarrollo sobre 3 paginas (108 lineas, contraste ajustado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1663 |
| WER (Word Error Rate) | 0.5075 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |
| Decodificacion | Greedy |
| Preprocesado | Contrast-stretched |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con 5.329.926 parametros en precision completa (fp32) el peso ocupa aproximadamente 21 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren aceleradores de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con unos pocos cientos de MB de VRAM libre (RTX 3060, RTX 4090, GTX 1650, etc.), asi como en CPU.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI no aplican a un CRNN/CTC); el formato safetensors sugiere carga via PyTorch o similar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la familia de lectores CTC del mismo autor (`cyttic/optionb-crnn-hhdonly-aug-s42` es su checkpoint base), pero no se han publicado metricas comparativas con otros sistemas de OCR de manuscritos en la informacion disponible.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-f0k3p-seed43 | 5.329.926 | no aplica | 0.1663 | MIT | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 (base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros lectores CTC de manuscritos | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 108 lineas reales de 3 paginas: el riesgo de sobreajuste al dominio Pinkas es alto y la generalizacion a otras colecciones o caligrafias no esta garantizada.
- WER de 0.5075 en desarrollo: aproximadamente la mitad de las palabras se transcriben con al menos un error, lo que limita su uso directo en produccion sin revision humana.
- CER de 0.1663: alrededor de 1 de cada 6 caracteres es incorrecto en el conjunto de evaluacion, con decodificacion greedy y contraste ajustado.
- Sesgos conocidos: no documentados, pero el modelo refleja las caracteristicas del dataset Pinkas (manuscritos hebreos historicos) y puede degradarse con otros idiomas, tipografias o documentos impresos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el decodificador CTC puede producir inserciones o sustituciones de caracteres en lineas ambiguas.
- Limitaciones de idioma: no se documentan idiomas soportados; el entrenamiento se circunscribe al corpus Pinkas.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; el dataset Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que se debe respetar su atribucion.
- Caveat para produccion: el repo tiene 0 descargas y 0 likes, y el tamano del repo figura como 0.0 GB en los metadatos del Hub; conviene verificar la integridad de los artefactos antes de desplegarlo.
- No se documentan tipos de cuantizacion ni frameworks de despliegue, lo que puede requerir trabajo adicional de integracion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa en la informacion disponible.

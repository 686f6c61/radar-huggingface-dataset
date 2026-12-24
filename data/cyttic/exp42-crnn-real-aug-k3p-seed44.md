# cyttic/exp42-crnn-real-aug-k3p-seed44

## Resumen

`exp42-crnn-real-aug-k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una arquitectura CRNN con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un experimento de investigación (run `crnn_real_aug_k3_s44`) entrenado desde cero sobre 83 líneas reales del dataset Pinkas, procedentes de 3 páginas adaptadas, con aumento de datos activado en tiempo de entrenamiento.

El modelo resuelve concretamente la lectura de texto manuscrito histórico del corpus Pinkas (documentos hebreos de registro comunitario). Con 5.329.926 parámetros, es un modelo muy pequeño que puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace relevante para experimentos de OCR de bajo coste y para reproducir líneas base en investigación de reconocimiento de escritura histórica.

En las 3 páginas de desarrollo proporcionadas (108 líneas, con estirado de contraste y decodificación greedy) alcanza un CER de 0,4307 y un WER de 0,9504, cifras que reflejan su naturaleza experimental y su limitado volumen de entrenamiento, no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible en metadatos; el corpus Pinkas contiene texto manuscrito en hebreo y otros idiomas historicos |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0.0 GB (metadato del Hub) |
| Descargas | 0 |
| Fecha de creacion | 2026-12-03 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN clásico para OCR: un extractor convolucional procesa la imagen de una línea de texto, una capa recurrente modela la secuencia de características y la cabeza CTC produce la transcripción sin necesidad de segmentación a nivel de carácter. La model card indica que se trata de un "crnn CTC reader" entrenado con un "finetune from scratch", es decir, no se parte de un checkpoint OCR preexistente en esta ejecucion.

El entrenamiento utilizo 83 líneas reales del dataset Pinkas extraidas de 3 páginas adaptadas, con semilla 44 y aumento de datos activado mediante `exp42_pinkas/pinkas_augment.py`. No se proporcionan datos sobre numero de epocas, hiperparametros, funcion de perdida concreta ni arquitectura detallada de las capas convolucionales o recurrentes. Tampoco se mencionan fases de RLHF o DPO, algo esperable en un modelo discriminativo de OCR. El corpus subyacente es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (OCR a nivel de linea).
- Lectura de documentos historicos del corpus Pinkas, en particular las 3 paginas de adaptacion empleadas.
- Decodificacion CTC greedy para secuencias de caracteres.
- Entrenamiento con aumento de datos, lo que introduce cierta robustez frente a variaciones de contraste (la evaluacion se hace con imagenes con contraste estirado).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de vision especializado.
- No dispone de modo de pensamiento ni capacidades de audio.
- No se documentan capacidades multilingues verificadas en los metadatos.

## Casos de uso

- Investigacion academica en OCR historico: el modelo sirve como experimento reproducible (semilla 44, script de aumento incluido en el repo) para medir el impacto del aumento de datos en el reconocimiento de manuscritos del corpus Pinkas.
- Linea base para estudios comparativos: con 5,3 M de parametros y evaluacion publicada en `results.json` y `dev_predictions.tsv`, es adecuado como referencia en articulos que comparen arquitecturas CRNN frente a transformers OCR sobre textos historicos.
- Prototipos de transcripcion de registros comunitarios judios (Pinkas): permite lanzar una primera extraccion de texto sobre lineas escaneadas antes de invertir en modelos de mayor tamano.
- Evaluacion de pipelines de preprocesado: la model card indica que la evaluacion se hizo con imagenes con contraste estirado, por lo que el modelo es util para comprobar la sensibilidad de un pipeline de normalizacion de imagen.
- Formacion docente y practicas de aprendizaje profundo: su tamano reducido permite entrenar e inferir en una estacion de trabajo o incluso en CPU, lo que facilita ejercicios de explicacion de CTC y del pipeline CRNN.
- Analisis de datos historicos asistido: para grandes colecciones de documentos es util como paso intermedio de generacion de borradores de transcripcion que luego se revisan manualmente, siempre teniendo en cuenta sus cifras actuales de error.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del conjunto de desarrollo propio del autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.4307 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0.9504 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.329.926 parametros (aproximadamente 6,4 MB en fp32 y 3,2 MB en fp16), cabe holgadamente en cualquier GPU. Se puede ejecutar incluso en CPU.
- GPU recomendadas: no procede indicar A100, H100 o RTX 4090 como requisito; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente. El cuello de botella sera el procesado de imagen, no el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en integradas.
- Opciones de despliegue: el formato safetensors permite cargar los pesos en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a CRNN de OCR.
- Latencia y throughput estimados: no disponible. Para un modelo de 5,3 M de parametros se espera una latencia por imagen de linea del orden de milisegundos en GPU y de decenas de milisegundos en CPU, pero no es un dato publicado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k3p-seed44 | 5,3 M | no disponible (OCR por linea) | CER 0.4307 / WER 0.9504 en dev propio | CC-BY-NC-SA-4.0 | Hugging Face (cyttic) |
| Modelos CRNN de OCR historico (generico) | habitualmente 5-20 M | no disponible | no disponible | variable | no disponible |
| Modelos OCR basados en transformer de la misma tarea | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa fiable con alternativas concretas; la informacion disponible se limita al propio modelo.

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0,4307 y WER de 0,9504 indican que aproximadamente la mitad de los caracteres y la casi totalidad de las palabras se transcriben de forma incorrecta en el conjunto de desarrollo; no es apto para produccion sin revision humana intensiva.
- Entrenamiento muy limitado: solo 83 lineas reales de 2 o 3 paginas, por lo que la generalizacion a otras paginas o estilos de escritura es muy incierta.
- Evaluacion sesgada de magnitud: 3 paginas y 108 lineas de desarrollo no constituyen una muestra estadisticamente significativa.
- Sesgos desconocidos: no se documenta analisis de sesgo ni de sesgo por autor, epoca o tipo de letra.
- Riesgo de alucinacion: en OCR, el modelo puede producir caracteres o palabras plausibles pero incorrectas, especialmente en zonas de baja calidad de escaneo.
- Idiomas: los metadatos no declaran idiomas soportados; no hay garantia de cobertura multilingue fuera del corpus Pinkas.
- Licencia: CC-BY-NC-SA-4.0 prohibe el uso comercial y exige atribucion y compartir igual, por lo que no puede emplearse en productos comerciales.
- Corpus subyacente: los datos Pinkas estan bajo CC-BY-4.0 y requieren atribucion a Rabaev, Kurar Barakat y El-Sana (Zenodo 2019).
- Repo practicamente vacio en cuanto a documencion operativa: no incluye pipeline, script de inferencia ni configuracion de despliegue documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k3p-seed44
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible en la informacion proporcionada como URL directa.

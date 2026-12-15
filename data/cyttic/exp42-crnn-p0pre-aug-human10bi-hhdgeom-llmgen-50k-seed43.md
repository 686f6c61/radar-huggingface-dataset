# cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43

## Resumen

`exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de tipo CRNN con decodificación CTC, entrenado desde cero por el usuario cyttic dentro del denominado "Pinkas pilot (exp42)". El modelo no es un modelo de lenguaje generativo: es un lector de líneas de texto manuscrito hebreo entrenado sobre el conjunto sintético `cyttic/heb-human10bi-hhdgeom-llmgen-50k` (50.000 muestras generadas) con aumento de datos activado en tiempo de entrenamiento.

Con 5.329.926 parámetros, es un modelo muy pequeño y ligero, pensado para experimentación en reconocimiento de escritura manuscrita histórica (el dataset Pinkas de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). Su relevancia es acotada: se trata de un run experimental concreto (seed 43) de una serie de pruebas, no de un modelo de producción. Los resultados reportados en el conjunto de desarrollo son modestos: CER 0,6286 y WER 0,9893 sobre 3 páginas y 108 líneas con preprocesado de contraste estirado y decodificación greedy.

La licencia es MIT y el repositorio incluye, además de los pesos en safetensors, el fichero `results.json`, las predicciones de desarrollo (`dev_predictions.tsv`) y el log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito historico, segun el dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico CRNN: un extractor de caracteristicas convolucional que procesa la imagen de la linea de texto, seguido de una capa recurrente que modela la secuencia y una cabeza CTC para alinear la salida con la transcripcion sin necesidad de segmentacion previa. El entrenamiento parte de cero ("pretrain from scratch"), con semilla 43, sobre el conjunto sintetico `cyttic/heb-human10bi-hhdgeom-llmgen-50k` de 50.000 muestras generadas.

Se aplico aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`. No se dispone de informacion sobre el numero exacto de tokens o pasos de entrenamiento, la composicion detallada del dataset sintetico ni el uso de tecnicas de ajuste adicionales (RLHF, DPO u otras), por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en lineas o paginas escaneadas.
- Transcripcion secuencia a secuencia mediante decodificacion CTC (greedy en la evaluacion reportada).
- Procesamiento de imagenes con preprocesado de contraste estirado (contrast-stretched), segun la evaluacion de desarrollo.
- No es un modelo de lenguaje: no genera texto libre, no razona, no escribe codigo ni resuelve matematicas.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento y la evaluacion se centran en hebreo manuscrito historico.
- No dispone de modo de razonamiento, vision general, audio ni otras capacidades especiales mas alla del OCR.

## Casos de uso

- Digitalizacion de manuscritos historicos hebreos: el modelo puede transcribir lineas de documentos escaneados del corpus Pinkas, aunque con la precision reportada (CER 0,6286) requiere revision humana posterior.
- Investigacion academica en OCR de escritura manuscrita: sirve como linea base reproducible (semilla fija, dataset sintetico identificado y log de entrenamiento incluido) para comparar arquitecturas CRNN frente a modelos basados en transformers.
- Generacion de datos sinteticos para entrenamiento: el pipeline asociado al conjunto `heb-human10bi-hhdgeom-llmgen-50k` puede reutilizarse para producir muestras etiquetadas de escritura hebrea y alimentar modelos mayores.
- Prototipado en entornos con recursos muy limitados: con 5,3 millones de parametros, el modelo cabe en CPU y en GPU de gama baja, lo que facilita experimentos rapidos de OCR sin infraestructura dedicada.
- Evaluacion de tecnicas de aumento de datos: el run permite medir el efecto del modulo `pinkas_augment.py` frente a otros runs de la serie exp42 sin aumento.
- Analisis de errores en transcripcion CTC: los ficheros `dev_predictions.tsv` y `results.json` permiten estudiar patrones de confusion de caracteres en hebreo manuscrito y guiar mejoras en el preprocesado.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de desarrollo del propio autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,6286 | 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0,9893 | 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos de OCR de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (5,3 millones de parametros, aproximadamente 21 MB en fp32), mas el coste de las activaciones de la CNN, que depende de la resolucion de la imagen de entrada.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo.
- Cabe en GPU consumer y en CPU: si, sin restricciones practicas por tamano.
- Opciones de despliegue: no se especifican en la informacion disponible; al estar en safetensors, seria necesario cargarlo con PyTorch u otro framework compatible y reconstruir la arquitectura CRNN del proyecto. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI (estas herramientas estan orientadas a modelos de lenguaje y no aplican a un CRNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43 | 5.329.926 | CRNN + CTC (OCR hebreo) | no aplica | MIT | Hugging Face (0 descargas) |
| Modelos OCR comerciales (p. ej. servicios cloud de OCR) | no disponible | no disponible | no aplica | propietaria | API comercial |
| Modelos OCR open source genericos (p. ej. Tesseract, Kraken) | no disponible en esta ficha | no disponible | no aplica | varias | repositorios publicos |

No se dispone de datos verificados de benchmarks de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa debe considerarse no disponible. La comparacion cualitativa relevante es que este modelo esta especializado en hebreo manuscrito historico y es experimental, mientras que las alternativas citadas son herramientas genericas o servicios propietarios.

## Limitaciones y advertencias

- Precision baja: CER 0,6286 y WER 0,9893 en desarrollo implican que mas de la mitad de los caracteres se transcriben incorrectamente; no es apto para produccion sin revision humana.
- Evaluacion muy reducida: solo 3 paginas y 108 lineas, con preprocesado especifico (contraste estirado) y decodificacion greedy; no hay validacion en un conjunto de test independiente.
- Sesgo de dominio: entrenado sobre un dataset sintetico concreto (`heb-human10bi-hhdgeom-llmgen-50k`); su comportamiento fuera de ese dominio (otros estilos de escritura, otras resoluciones, otros idiomas) es desconocido.
- Riesgo de alucinacion en sentido OCR: la decodificacion CTC puede producir transcripciones plausibles pero incorrectas; no hay mecanismo de confianza publicado.
- Restricciones de licencia: MIT permite uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0 y requiere atribucion a Rabaev, Kurar Barakat y El-Sana (Zenodo 2019).
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, fue creado en diciembre de 2026 y no cuenta con pipeline declarado en el Hub; debe tratarse como un artefacto de investigacion, no como un modelo mantenido.
- No apto para tareas de lenguaje: no genera texto, no responde preguntas ni ejecuta instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43
- Dataset sintetico referenciado: https://huggingface.co/datasets/cyttic/heb-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; referencia bibliografica: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019.
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.

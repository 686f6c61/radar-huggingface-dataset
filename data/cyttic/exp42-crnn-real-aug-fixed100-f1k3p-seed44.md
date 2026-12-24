# cyttic/exp42-crnn-real-aug-fixed100-f1k3p-seed44

## Resumen

exp42-crnn-real-aug-fixed100-f1k3p-seed44 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) con arquitectura CRNN y decodificación CTC, desarrollado por el usuario cyttic como parte del "Pinkas pilot (exp42)", run `crnn_f1k3p_real_aug_fixed100_s44`. Se ha entrenado desde cero (finetune from scratch) con semilla 44 sobre 83 líneas reales del corpus Pinkas Dataset repartidas en 3 páginas de adaptación, incorporando aumentación de datos en entrenamiento.

El modelo resuelve la lectura de líneas manuscritas históricas procedentes del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). Con 5.329.926 parámetros totales, es un modelo muy compacto orientado a una tarea concreta y de dominio específico: transcripción de líneas manuscritas con salida CTC.

Por su relevancia, se trata de un experimento de adaptación con presupuesto computacional mínimo (83 líneas reales, 100 épocas fijas) y con métricas de desarrollo modestas (CER 0,4798 y WER 0,9629 sobre 108 líneas de 3 páginas de desarrollo). No es un modelo de propósito general: no es un LLM, no dispone de ventana de contexto conversacional ni de capacidades de razonamiento o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa imagenes de linea manuscrita) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamano del repositorio | 0,0 GB |
| Fecha de creacion | 15 de diciembre de 2026 |
| Ultima actualizacion | 17 de diciembre de 2026 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN (convolutional recurrent neural network) con cabeza de decodificación CTC, orientado a la transcripción de línea. El entrenamiento es "finetune from scratch" con semilla 44 y un presupuesto de datos muy reducido: 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación.

Se aplicó aumentación en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con la variante A1 "rotation fold 1". El calendario de entrenamiento fue fijo: 100 épocas, con el modelo final como resultado. Las páginas de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) no intervinieron en la selección de hiperparámetros ni de checkpoints. Las páginas dejadas fuera del entrenamiento fueron pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1.

No consta información sobre la composición completa del dataset de entrenamiento más allá de las 83 líneas referidas, ni sobre el uso de técnicas de refuerzo o preferencias (RLHF, DPO).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) mediante decodificación CTC.
- Especialización en datos del corpus Pinkas, con ficheros de imagen de línea manuscrita como entrada.
- Decodificación greedy documentada para la evaluación en desarrollo.
- Salida de transcripciones de texto plano a partir de líneas manuscritas.
- No dispone de capacidades de generación de texto libre, razonamiento, código ni matemáticas.
- No dispone de soporte de tool calling, function calling ni comportamiento de agentes.
- No dispone de capacidades de visión genérica (solo el componente convolucional de lectura de línea).
- No dispone de modo de razonamiento ("thinking mode"), audio ni multimodalidad general.

## Casos de uso

- Digitalizacion de lineas manuscritas del corpus Pinkas: el modelo transcribe lineas individuales procedentes de paginas del corpus, util como componente en pipelines de transcripcion historica cuando el dominio de destino coincide con esas paginas.
- Experimentacion academica en HTR: sirve de linea base reproducible (semilla 44, calendario fijo, 83 lineas reales) para estudiar el efecto de la aumentacion de datos en modelos CRNN-CTC.
- Evaluacion comparativa de estrategias de adaptacion: permite a investigadores contrastar el regimen de adaptacion con muy pocos datos frente a modelos entrenados con corpus completos.
- Prototipado de grafos de transcripcion: al ser un modelo de 5,3 millones de parametros, se integra con facilidad en scripts de investigacion para pruebas rapidas sobre lineas concretas.
- Estudio de robustez ante aumento de datos: el modelo documenta el uso de rotacion (A1 rotation fold 1) y contraste estirado, lo que facilita reproducir y analizar esos efectos.
- Analisis de errores y metricas de evaluacion: sensibiliza a investigadores sobre el significado real de CER y WER en un regimen de pocas lineas, con resultados publicados en `results.json` y predicciones en `dev_predictions.tsv`.

## Benchmarks y rendimiento

Datos de evaluacion en desarrollo publicados por el autor:

| Conjunto | Paginas | Lineas | Comparativa | CER | WER |
|---|---|---|---|---|---|
| Pinkas (dev) | 3 | 108 | Contraste estirado, decodificacion greedy | 0,4798 | 0,9629 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Con 5.329.926 parametros, el modelo cabe holgadamente en cualquier GPU consumer reciente (por ejemplo, RTX 4090, RTX 3090, RTX 4070 o superiores).
- Tambien es ejecutable en CPU con latencia previsiblemente baja, dado el tamano, aunque no se han publicado tasas de throughput.
- La VRAM necesaria a precision completa es inferior a 1 GB en la practica; los tipos de cuantizacion no estan documentados y el unico fichero de pesos indicado es `model.safetensors`.
- Opciones de despliegue: no hay informacion especifica sobre soporte en vLLM, TGI, llama.cpp u Ollama (el modelo no es un transformer de decodificacion, por lo que esas herramientas no aplican de forma directa).
- No se han publicado estimaciones de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

| Modelo | Arquitectura | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f1k3p-seed44 | CRNN + CTC | 5.329.926 | no disponible | 0,4798 | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Efectividad limitada: CER de 0,4798 y WER de 0,9629 en desarrollo implican que cerca de la mitad de caracteres se leen incorrectamente; no es apto para produccion sin revision humana.
- Entrenamiento sobre solo 83 lineas reales y 3 paginas de adaptacion, lo que implica una cobertura muy estrecha del dominio y previsible sobreajuste.
- El modelo no es generalista: no hay indicios de generalizacion fuera del corpus Pinkas ni a otros estilos de escritura.
- Idiomas soportados no documentados; no consta explicitamente el idioma del corpus ni la cobertura de alfabetos.
- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial y obligatoria la atribucion y la distribucion bajo la misma licencia de las obras derivadas, con clausula share-alike.
- El corpus de origen (Pinkas Dataset, Zenodo 2019) esta bajo CC-BY-4.0, con lo que las obligaciones de atribucion se acumulan.
- Riesgo de alucinacion de texto (errores plausibles de transcripcion) inherente a los modelos CTC entrenados con pocos datos.
- No hay datos de sesgo, ni informacion sobre procedencia de las 83 lineas seleccionadas, ni protocolo de validacion mas alla del conjunto dev indicado.
- Se trata de un modelo experimental (piloto exp42) con un fichero de pesos por determinar en el Hub y 0 descargas, sin mantenimiento previsto documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f1k3p-seed44
- Dataset de origen (referenciado en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — DOI no disponible en la informacion proporcionada.
- No se han encontrado enlaces adicionales a papers, blogs, repositorios o demos en la informacion proporcionada.

# cyttic/exp42-crnn-real-pinkasadapt

## Resumen

`exp42-crnn-real-pinkasadapt` es un modelo de reconocimiento óptico de caracteres de línea (line-level OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. Se trata de un experimento de ajuste fino desde cero (`crnn_real_s42`, semilla 42) orientado a la lectura de texto manuscrito del corpus Pinkas, concretamente sobre 564 líneas reales procedentes de 18 páginas adaptadas.

El modelo resuelve el problema de transcribir líneas manuscritas en documentos históricos del corpus Pinkas (dataset de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). Su relevancia es acotada y experimental: no es un modelo de propósito general ni un modelo de lenguaje, sino un lector CRNN de dominio específico, con métricas de validación publicadas (CER 0,1564 y WER 0,4969 sobre 3 páginas de desarrollo, 108 líneas, con contraste estirado y decodificación greedy).

El repositorio es de tamaño mínimo (0,0 GB reportados) y contiene `model.safetensors` con 5.329.926 parámetros, junto con `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa lineas de imagen, no secuencias de texto; las lineas de entrenamiento son de paginas Pinkas de 18 paginas adaptadas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el corpus Pinkas es manuscrito historico; el modelo transcribe caracteres, no es multilingue en el sentido habitual) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: capas convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguidas de una componente recurrente y una cabeza de salida con funcion de perdida CTC, lo que permite alinear secuencias de caracteres sin segmentacion previa a nivel de caracter. La decodificacion reportada en la validacion es greedily decodificada.

El entrenamiento es un ajuste fino desde cero (`finetune from scratch`) con semilla 42, sobre 564 lineas reales del corpus Pinkas extraidas de 18 paginas adaptadas. No se documentan en la model card el numero de tokens, la composicion completa del dataset, ni si hubo etapas de alineacion o aumento de datos adicionales. La validacion se realizo sobre 3 paginas de desarrollo (108 lineas) con contraste estirado: CER 0,1564 y WER 0,4969.

## Capacidades

- Reconocimiento de lineas de texto manuscrito mediante CRNN + CTC.
- Transcripcion de documentos historicos del corpus Pinkas.
- Decodificacion greedy de la salida CTC.
- Funcionamiento sobre imagenes preprocesadas con estirado de contraste (condicion usada en la evaluacion de desarrollo).
- Salida de predicciones por linea disponible en el propio repositorio (`dev_predictions.tsv`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Transcripcion masiva de documentos historicos del corpus Pinkas: el modelo puede procesar lotes de lineas recortadas de paginas preprocesadas y devolver la secuencia de caracteres esperada mediante decodificacion CTC, acelerando la digitalizacion de archivos manuscritos.
- Apoyo a proyectos de investigacion en humanidades digitales: sirve como linea base reproducible (semilla 42, resultados publicados en `results.json`) para comparar nuevas aproximaciones sobre el mismo dataset.
- Preetiquetado para anotacion humana: las predicciones por linea del repositorio pueden usarse como borradores que un revisor humano corrige, reduciendo el coste de transcripcion manual a pesar del WER de 0,4969.
- Filtrado de calidad documental: la puntuacion de confianza implicita de la decodificacion CTC puede señalar lineas mal reconocidas que requieran revision o recaptura de imagen.
- Integracion en pipelines de OCR historico: el modelo puede colocarse como etapa posterior a la deteccion y segmentacion de lineas, encajando en flujos de procesamiento por lotes.
- Experimentacion academica con arquitecturas CRNN en escritura historica: al tener los pesos, el log de entrenamiento y las predicciones de desarrollo publicados, es un objeto de estudio apto para analisis de errores (CER/WER por pagina o por linea).

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1564 | 3 paginas de desarrollo (108 lineas), contraste estirado, decodificacion greedy |
| WER | 0,4969 | 3 paginas de desarrollo (108 lineas), contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros el modelo es muy pequeno y deberia caber en cualquier GPU de consumo actual, aunque no se documentan mediciones.
- GPU recomendadas: al ser un modelo convolucional-recurrente de pocos millones de parametros, no se especifican GPU concretas; es apto para GPU de gama baja e incluso CPU en cargas por lotes.
- Cabe en GPU de consumo: si, dado el tamano de pesos; no se indica el modelo concreto.
- Opciones de despliegue: no disponible; el repositorio solo distribuye `model.safetensors`, sin documentar exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de referencia de otros lectores CRNN sobre el corpus Pinkas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial; ademas, las obras derivadas deben compartirse bajo la misma licencia (ShareAlike) y con atribucion.
- El rendimiento en validacion es mediocre: CER 0,1564 y WER 0,4969 sobre solo 108 lineas, lo que implica errores frecuentes a nivel de palabra.
- La evaluacion se hizo con estirado de contraste y decodificacion greedy; el rendimiento con otras condiciones de preprocesado no esta documentado.
- El modelo no es multilingue ni general: esta entrenado sobre lineas del corpus Pinkas y no se garantiza su transferencia a otras escrituras, idiomas o dominios documentales.
- Riesgo de alucinacion: por la naturaleza de la salida CTC, puede generar caracteres plausibles en regiones ilegibles o mal segmentadas; requiere revision humana en contextos documentales.
- No es un modelo de lenguaje: no soporta instrucciones, tool calling, agentes ni generacion de texto libre.
- El repositorio tiene 0 descargas y 0 likes, sin procesamiento de inferencia en el Hub (`pipeline: no disponible`), por lo que se debe tratar como un artefacto experimental.
- El dataset Pinkas es de CC-BY-4.0 y debe atribuirse a Rabaev, Kurar Barakat y El-Sana (Zenodo 2019) en cualquier uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-pinkasadapt
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona URL directa en la informacion disponible; se cita como "The Pinkas Dataset, Zenodo 2019 (CC-BY-4.0)".
- Repositorio de codigo, paper o demo: no disponible.

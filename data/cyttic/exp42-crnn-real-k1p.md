# cyttic/exp42-crnn-real-k1p

## Resumen

`exp42-crnn-real-k1p` es un modelo de reconocimiento optico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de una serie de experimentos ("Pinkas pilot", experimento 42) orientados a la lectura automatica de manuscritos historicos del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

El modelo se ha entrenado desde cero (finetune from scratch) con semilla 42 sobre solo 12 lineas reales del dataset Pinkas, distribuidas en una unica pagina adaptada. El checkpoint se distribuye en formato `safetensors` con 5.329.926 parametros, lo que lo situa en la categoria de modelos ligeros de investigacion para OCR de manuscritos.

Su relevancia es fundamentalmente experimental: es un punto de partida reproducible para estudiar el efecto de datos muy limitados en tareas de transcripcion de manuscritos, y sus metricas de desarrollo (CER 0.7416, WER 1.0817) deben interpretarse como una linea base de baja calidad y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + recurrencia) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sobre lineas de texto, sin ventana de contexto textual definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (documentacion manuscrita del dataset Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica: un extractor de caracteristicas convolucional que procesa imagenes de lineas de texto y una parte recurrente que modela la secuencia, con decodificacion CTC para alinear las predicciones con la transcripcion sin necesidad de segmentacion manual. El pipeline inferido de los tags y la model card corresponde a OCR de lineas, no a generacion de texto libre.

El entrenamiento parte desde cero ("finetune from scratch", semilla 42) usando unicamente 12 lineas reales de Pinkas procedentes de una pagina adaptada. Los paginas de desarrollo son 3 paginas (108 lineas) con contraste estirado y decodificacion greedy, lo que explica las metricas tan elevadas de error. El dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) esta publicado bajo CC-BY-4.0.

No consta el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias; tampoco se detalla atencion lineal, decodificacion especulativa ni mecanismos similares.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (OCR a nivel de linea mediante CTC).
- Transcripcion orientada al dataset Pinkas de manuscritos historicos.
- Entrada de imagen con salida de secuencia de caracteres.
- No consta soporte de tool calling / function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta capacidad multilingue verificada (idiomas no disponibles).
- No consta modo de pensamiento, vision general, audio ni otras modalidades fuera de OCR de imagen.
- No disponibles: capacidades de generacion de texto abierto, codigo o matematicas.

## Casos de uso

- Reproducibilidad en investigacion: el modelo sirve como referencia reproducible (semilla 42, 12 lineas) para estudiar el impacto de datos escasos en OCR de manuscritos.
- Linea base de comparacion: util para ser punto de partida al evaluar modelos CRNN mas grandes o con aumentos de datos sobre el mismo conjunto Pinkas.
- Analisis de curvas de aprendizaje: permite comparar CER/WER frente a mayor numero de lineas de entrenamiento en las mismas paginas de desarrollo.
- Debug de pipelines CTC: al ser ligero (5,3 M de parametros) y con checkpoint publico, sirve para verificar la cadena completa de preprocesado (contraste estirado) y decodificacion greedy.
- Prototipado en entornos con muy pocos recursos: puede ejecutarse en CPU para pruebas de integracion de infraestructura de OCR sin requerir GPU.
- Sanity check de licencias y datos: util como ejemplo de uso del dataset Pinkas (CC-BY-4.0) bajo una licencia CC-BY-NC-SA-4.0 en cuadernos de investigacion.
- (Precaucion: no es adecuado para produccion de transcripcion real debido a su CER/WER.)

## Benchmarks y rendimiento

Metricas de desarrollo publicadas en la model card (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.7416 |
| WER (Word Error Rate) | 1.0817 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; con 5.329.926 parametros el modelo es muy ligero y cabe sin problema en memoria (del orden de decenas de MB en fp32).
- GPU recomendadas: cualquier GPU con pequena capacidad es suficiente; no consta la necesidad de A100, H100 ni RTX 4090.
- Cabe en consumer GPU: si, en cualquier GPU consumer (p. ej., serie GTX/RTX) e incluso en CPU.
- Opciones de despliegue: no consta soporte de vLLM, llama.cpp, Ollama ni TGI; al ser un modelo CRNN con CTC, el despliegue tipico seria via PyTorch con el checkpoint `safetensors` y un script de inferencia propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especificos para OCR de manuscritos en la busqueda web proporcionada, y no se han facilitado datos de otros experimentos de la serie `cyttic` para establecer comparacion numerica.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k1p | 5.329.926 | no aplica (OCR por linea) | 0.7416 | cc-by-nc-sa-4.0 | Hub (cyttic) |
| Alternativas CRNN genéricas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo alto de error de transcripcion: CER 0.7416 y WER 1.0817 en desarrollo indican que practicamente la mayoria de caracteres se predicen mal; no valido para uso real.
- Entrenado con solo 12 lineas reales; no hay evidencia de generalizacion a otras paginas, estilos o manuscritos.
- Idiomas no verificados; no se documenta el alfabeto ni la lengua efectivamente soportados.
- Sesgos conocidos: derivados del dataset Pinkas (manuscritos historicos) y del preprocesado de contraste forzado en paginas de desarrollo.
- Restriccion de licencia: CC-BY-NC-SA-4.0 prohibe uso comercial y exige compartir-igual derivados; revisar antes de cualquier aplicacion productiva.
- No se documentan sesgos, alucinaciones en sentido generativo (el modelo no genera texto libre) ni requisitos energeticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k1p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
- Repositorios, papers o demos adicionales: no disponibles en la busqueda web.

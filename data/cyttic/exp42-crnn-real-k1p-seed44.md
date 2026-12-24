# cyttic/exp42-crnn-real-k1p-seed44

## Resumen

`exp42-crnn-real-k1p-seed44` es un modelo OCR experimental publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector CRNN (red neuronal convolucional recurrente) con decodificacion CTC, entrenado desde cero sobre lineas reales del conjunto de datos Pinkas y guardado con la semilla 44. El modelo forma parte de una serie de experimentos piloto (prefijo `exp42`) orientados al reconocimiento de texto manuscrito historico en documentos tipo Pinkas.

El modelo tiene 5.329.926 parametros y su repositorio ocupa 0,0 GB segun los metadatos del Hub. La model card reporta un CER de 0,7443 y un WER de 1,0433 sobre un conjunto de desarrollo de 3 paginas y 108 lineas (con contraste estirado y decodificacion greedy), lo que indica un rendimiento muy limitado y propio de una prueba de concepto mas que de un sistema listo para produccion.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline CRNN+CTC aplicado a un corpus manuscrito concreto (Pinkas), con licencia CC-BY-NC-SA-4.0 que restringe el uso comercial. No hay informacion sobre idiomas, pipeline ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector de lineas de texto) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo OCR de lineas, no generativo de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: capas convolucionales para extraer caracteristicas de la imagen de la linea de texto, seguidas de capas recurrentes y una cabeza de salida entrenada con la funcion de perdida CTC, que permite alinear secuencias de caracteres sin segmentacion previa. La decodificacion empleada en la evaluacion es greedy.

El entrenamiento se realizo desde cero (*finetune from scratch*, segun la model card) con la semilla 44, sobre 12 lineas reales del corpus Pinkas y 1 pagina de adaptacion. El conjunto de desarrollo consta de 3 paginas y 108 lineas, con contraste estirado. No se indica el numero de tokens, la composicion completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo OCR). El corpus fuente es *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR de lineas), mediante decodificacion CTC.
- Salida de secuencias de caracteres a partir de recortes de linea, no generacion de texto libre.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- No dispone de modo de razonamiento (*thinking*), vision general, audio ni otras modalidades mas alla de la entrada de imagen para OCR.

## Casos de uso

- Reconocimiento de lineas manuscritas en documentos historicos tipo Pinkas: el modelo puede transcribir recortes de linea individuales, aunque con el CER de 0,7443 reportado su utilidad practica es limitada fuera de entornos de investigacion.
- Banco de pruebas para pipelines CRNN+CTC: sirve para validar el flujo completo de preprocesado (estiramiento de contraste), entrenamiento y evaluacion con CER/WER sobre un corpus concreto.
- Reproducibilidad de experimentos: al fijar la semilla 44 y publicar `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite replicar y comparar variantes de la serie `exp42`.
- Generacion de datos etiquetados preliminares: las predicciones de desarrollo pueden usarse como punto de partida para revision humana en corpus manuscritos, siempre que se asuma la alta tasa de error.
- Investigacion en adaptacion de dominio con pocas lineas: el entrenamiento sobre 12 lineas reales y 1 pagina de adaptacion lo convierte en un ejemplo de aprendizaje con datos muy escasos.
- Docencia y formacion: util como caso practico de OCR con CTC y de evaluacion mediante CER y WER en un contexto academico.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card, sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,7443 |
| WER (dev) | 1,0433 |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparativas con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida dado el tamano de 5,33 millones de parametros; en precision completa (fp32) los pesos ocupan aproximadamente 21 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es mas que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al ser un CRNN con pesos safetensors, requeriria cargar la arquitectura correspondiente (no se publica codigo de inferencia en la informacion disponible). No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-k1p-seed44 | 5.329.926 | no disponible | CER 0,7443 / WER 1,0433 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| Otros modelos CRNN/CTC para OCR manuscrito | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,7443 y WER de 1,0433 indican que la mayoria del texto transcrito contiene errores; no es apto para produccion sin revision humana.
- Entrenamiento con datos muy escasos (12 lineas reales), lo que limita la generalizacion a otras fuentes o estilos de escritura.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Riesgo de sobreajuste al corpus Pinkas y a las condiciones de preprocesado (contraste estirado, recortes de linea).
- Idiomas y alfabetos soportados no disponibles; no se puede asumir cobertura multilingue.
- No se proporciona codigo de inferencia ni pipeline en el Hub; el despliegue requiere reconstruir la arquitectura.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido de generacion libre, pero si hay riesgo de inserciones y sustituciones de caracteres por la decodificacion CTC greedy.
- Modelo sin descargas ni likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k1p-seed44
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.

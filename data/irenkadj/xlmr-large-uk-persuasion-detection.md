# irenkadj/xlmr-large-uk-persuasion-detection

## Resumen

`xlmr-large-uk-persuasion-detection` es un clasificador binario de texto en ucraniano que detecta si una frase parlamentaria contiene una tecnica de persuasion. Lo desarrolla el usuario de Hugging Face `irenkadj` como proyecto de curso ("Detecting Persuasion in Ukrainian Parliamentary Texts", NLP 2026) y se publica bajo el pipeline `text-classification`.

El modelo se construye mediante ajuste fino (fine-tuning) de `xlm-roberta-large`, un transformer encoder multilingue de aproximadamente 560 millones de parametros, sobre 1427 frases etiquetadas como `no_persuasion` o `persuasion`. El entrenamiento emplea una tasa de aprendizaje de 1e-5, batch efectivo de 16 (8 x acumulacion de gradiente 2), hasta 15 epocas con parada temprana, warmup del 10 %, perdida ponderada por clase y longitud maxima de 128 tokens en fp32.

Su relevancia es limitada pero concreta: cubre una tarea de nicho (deteccion de persuasion en discurso parlamentario ucraniano) para la que existen pocos recursos publicos, y lo hace con un encoder multilingue consolidado. Los resultados publicados son modestos (F1 de 0,590 y macro F1 de 0,656 en validacion cruzada de 5 folds), lo que indica un modelo experimental mas que un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) |
| Parametros totales | 559.892.482 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa); entrenado con max_length 128 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | `no_persuasion`, `persuasion` |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-large`, un encoder transformer con atencion bidireccional y tokenizador SentencePiece multilingue, y anade una cabeza de clasificacion para dos clases. La inferencia se realiza mediante argmax sobre los logits, sin umbral ajustable.

El ajuste fino se llevo a cabo sobre 1427 frases parlamentarias en ucraniano, con una particion de 345 frases reservadas para validacion dividida por documento (para evitar fuga de informacion entre fragmentos del mismo texto). Los hiperparametros son: learning rate 1e-5, batch 8 con acumulacion de gradiente 2, hasta 15 epocas con parada temprana, warmup del 10 %, funcion de perdida ponderada por clase para compensar el desbalanceo y precision fp32. Ademas, se ejecuto una validacion cruzada de 5 folds con la misma configuracion y division por documento, obteniendo F1 de 0,590 y macro F1 de 0,656. Los datos de entrenamiento son privados y no se publican.

## Capacidades

- Clasificacion binaria de texto en ucraniano: distingue frases con tecnica de persuasion de frases sin ella.
- Procesamiento de frases de discurso parlamentario, con un maximo de 128 tokens durante el entrenamiento (aunque la arquitectura soporta hasta 512).
- Salida directa de etiqueta mediante argmax, sin umbral configurable.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, agentes ni capacidades multimodales.
- No es un modelo instruct; no soporta modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de discurso parlamentario: clasificar automaticamente intervenciones de diputados ucranianos para cuantificar la presencia de tecnicas de persuasion en debates o transcripciones, aprovechando que el modelo esta ajustado sobre frases de ese dominio concreto.
- Investigacion en NLP politico: servir como linea base (baseline) para experimentos sobre deteccion de persuasion en ucraniano, comparando frente a otros encoders multilingues o modelos especificos del idioma.
- Monitorizacion de medios y redes: filtrar frases candidatas a contener persuasion en textos ucranianos antes de una revision humana, como etapa de pre-filtrado en un pipeline de analisis.
- Anotacion asistida: priorizar fragmentos para que anotadores humanos revisen primero las frases clasificadas como `persuasion`, reduciendo el coste de etiquetado en nuevos corpus.
- Docencia y proyectos academicos: ejemplo reproducible de fine-tuning de XLM-RoBERTa large para tareas de clasificacion en un idioma de recursos medios como el ucraniano.
- Analisis comparativo de tecnicas retoricas: agregar las predicciones por documento o por orador para estudiar patrones de persuasion a lo largo de un corpus parlamentario.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| F1 | 0,590 | Validacion cruzada de 5 folds, division por documento |
| Macro F1 | 0,656 | Validacion cruzada de 5 folds, division por documento |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se detallan precision, recall ni matrices de confusion por clase.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (560 M parametros), mas activaciones y overhead; en fp16/BF16 alrededor de 1,1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 6-8 GB o mas.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), TorchServe o FastAPI con `transformers`; tambien es posible exportar a ONNX. No se ha publicado soporte especifico para vLLM, llama.cpp u Ollama (no aplica a un encoder de clasificacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un encoder de 560 M parametros con secuencias de hasta 128 tokens, la inferencia por lote en GPU es del orden de milisegundos por frase, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `irenkadj/xlmr-large-uk-persuasion-detection` | 559,9 M | 512 (entrenado a 128) | Clasificacion binaria de persuasion en ucraniano | no disponible | Hugging Face (0 descargas al publicarse) |
| `xlm-roberta-large` (base) | 559,9 M | 512 | Encoder multilingue generico, sin cabeza de clasificacion | MIT (segun el modelo original de Facebook AI) | Hugging Face |
| `xlm-roberta-base` | 278 M | 512 | Encoder multilingue generico | MIT (segun el modelo original) | Hugging Face |
| `ukr-roberta-base` (variantes ucranianas) | ~125 M | 512 | Encoder especifico de ucraniano | variable segun variante | Hugging Face |

La comparativa se limita a encoders multilingues o ucranianos porque no se han identificado en la informacion disponible otros modelos publicos especificamente ajustados para deteccion de persuasion en ucraniano. El modelo aqui descrito se distingue por estar ajustado a la tarea, pero su rendimiento (F1 0,590) es modesto y no hay datos que permitan afirmar que supere a un XLM-R large ajustado con otra configuracion.

## Limitaciones y advertencias

- Rendimiento limitado: F1 de 0,590 y macro F1 de 0,656 en validacion cruzada indican un margen de error alto; no es adecuado para decisiones automatizadas sin revision humana.
- Datos de entrenamiento privados y no publicados: no se puede auditar la composicion del corpus ni reproducir el entrenamiento.
- Dominio muy restringido: entrenado sobre frases parlamentarias ucranianas; su comportamiento fuera de ese registro (redes sociales, prensa, conversacion) es desconocido.
- Idioma unico: solo soporta ucraniano; no hay evaluacion en otros idiomas aunque el encoder base sea multilingue.
- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial esta permitido; el modelo base `xlm-roberta-large` tiene licencia MIT, pero la del ajuste no se declara.
- Sin umbral configurable: la decision se toma por argmax, lo que limita el ajuste de precision/recall en produccion.
- Sesgos potenciales: al entrenarse sobre discurso parlamentario, puede heredar sesgos politicos y de estilo del corpus; no se han publicado analisis de sesgo.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero si puede producir falsos positivos y falsos negativos sistematicos.
- Sin soporte de cuantizacion publicado ni benchmarks adicionales que permitan estimar latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/irenkadj/xlmr-large-uk-persuasion-detection
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado en la informacion disponible otros enlaces (paper, blog, repositorio o demo) asociados al modelo.

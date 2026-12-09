# anasrz/keras-bio-scgpt-human

## Resumen

`anasrz/keras-bio-scgpt-human` es una conversion a Keras 3 del modelo fundacional de celula unica scGPT, en su variante *whole-human* de 51 millones de parametros. El modelo original (`tdc/scGPT`) se ha reimplementado como modelo nativo multi-backend de Keras 3, lo que permite ejecutarlo indistintamente sobre TensorFlow, PyTorch o JAX sin cambiar el codigo. Lo publica el usuario anasrz bajo licencia MIT.

El modelo resuelve tareas de biologia computacional sobre datos de expresion genica a nivel de celula individual: prediccion de expresion, anotacion celular y otras tareas de modelado de single-cell RNA-seq. scGPT es un transformer entrenado sobre grandes atlas de celulas humanas, y esta version empaqueta ese conocimiento en un formato portable y ligero (0,2 GB de repositorio).

Su relevancia actual radica en la portabilidad: al ser Keras 3 multi-backend, se integra en pipelines de investigacion que ya usan TensorFlow, PyTorch o JAX, y evita la dependencia del stack original. La informacion publica disponible es muy limitada (sin descargas ni likes, sin pipeline declarado y sin model card detallada), por lo que muchos datos tecnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (scGPT, modelo fundacional de celula unica) |
| Parametros totales | 51 millones (51M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | Keras 3 (multi-backend); formato de checkpoint nativo de Keras, no disponible el detalle exacto |

## Arquitectura y entrenamiento

El modelo es una conversion del scGPT original (`tdc/scGPT`) a Keras 3. scGPT es un transformer disenado para datos de single-cell RNA-seq: trata los genes como tokens y las celulas como secuencias, y se entrena de forma auto-supervisada sobre grandes corpus de celulas para aprender representaciones de expresion genica. La variante *whole-human* se entrena sobre un atlas de celulas humanas de amplia cobertura.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de ajuste fino con RLHF/DPO (poco habituales en modelos biologicos). La innovacion destacable de esta publicacion no esta en el entrenamiento sino en la implementacion: reescritura nativa en Keras 3 con soporte multi-backend (TensorFlow, PyTorch, JAX), lo que facilita su despliegue y experimentacion en distintos entornos. No se dispone de mas detalles sobre la arquitectura interna ni sobre el proceso de conversion.

## Capacidades

- Prediccion de expresion genica a partir de datos de single-cell RNA-seq (clase `ScGPTForExpressionPrediction`).
- Aprendizaje de representaciones (embeddings) de celulas y genes para tareas downstream.
- Anotacion y clasificacion de tipos celulares (uso tipico de scGPT; no confirmado explicitamente en la model card).
- Integracion y analisis de atlas celulares.
- Ejecucion multi-backend: TensorFlow, PyTorch y JAX mediante Keras 3.
- Carga sencilla mediante `from_pretrained` o `keras_bio.hub.pull`.
- Soporte de tool calling / function calling: no aplica (modelo biologico, no linguistico).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Prediccion de expresion genica: dado un perfil de entrada de una celula, el modelo estima la expresion de genes, util para imputacion y analisis de datos ruidosos de scRNA-seq.
- Anotacion celular automatizada: usar los embeddings del modelo para clasificar tipos celulares en un atlas nuevo, reduciendo la revision manual.
- Integracion de datasets: proyectar celulas de distintos experimentos en un espacio comun de representaciones para corregir lotes y comparar condiciones.
- Investigacion reproducible multi-framework: al ser Keras 3 multi-backend, un equipo puede ejecutar el mismo modelo en TensorFlow, PyTorch o JAX segun su infraestructura, sin reescribir codigo.
- Prototipado rapido en biologia computacional: el tamano reducido (51M, repo de 0,2 GB) permite iterar en estaciones de trabajo sin GPU de gran escala.
- Educacion y docencia: modelo ligero y de licencia MIT para ensenar conceptos de modelos fundacionales aplicados a single-cell.
- Integracion en pipelines de analisis: cargar el modelo con `keras_bio.hub.pull` dentro de flujos existentes de analisis de expresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51M de parametros, la huella es reducida y cabe holgadamente en GPU consumer (estimacion orientativa, no confirmada).
- GPU recomendadas: no disponible; por tamano, cualquier GPU moderna (RTX 3060 o superior) deberia ser suficiente.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo (no confirmado).
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; carga via `keras_bio` (`ScGPTForExpressionPrediction.from_pretrained` o `keras_bio.hub.pull`). No se documentan opciones como vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anasrz/keras-bio-scgpt-human | 51M | no disponible | MIT | Hugging Face (Keras 3) |
| tdc/scGPT (original) | 51M (variante whole-human) | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos fundacionales de single-cell (p. ej. Geneformer, scFoundation) | no disponible en la informacion | no disponible | no disponible | no disponible |

La comparacion con alternativas no puede completarse con los datos proporcionados; se indica como no disponible.

## Limitaciones y advertencias

- Informacion publica muy escasa: sin descargas, sin likes, sin pipeline declarado y con model card minima; la validacion por la comunidad es practicamente nula.
- Es una conversion, no un modelo nuevo: su comportamiento depende de la fidelidad de la conversion respecto a `tdc/scGPT`; no se documenta el proceso de validacion de equivalencia.
- Ambito restringido a biologia de celula unica: no es un modelo de lenguaje general ni sirve para tareas de texto.
- Posibles sesgos derivados del atlas *whole-human* de entrenamiento (sobrerrepresentacion de ciertos tejidos o poblaciones); no documentados en la model card.
- Riesgo de predicciones imprecisas en tipos celulares o tejidos poco representados en el entrenamiento.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo original `tdc/scGPT` antes de explotacion comercial.
- No apto para decision clinica sin validacion adicional.
- Sin garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anasrz/keras-bio-scgpt-human
- Modelo original scGPT: https://huggingface.co/tdc/scGPT
- Repositorio scGPT (GitHub): https://github.com/bowang-lab/scGPT
- Paper scGPT: https://www.nature.com/articles/s41592-024-02201-0
- Keras 3: https://keras.io/keras_3/

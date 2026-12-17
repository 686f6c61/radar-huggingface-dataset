# centenohugo/context-not-grammar

## Resumen

`centenohugo/context-not-grammar` es un repositorio de pesos publicado por el usuario centenohugo que recoge los artefactos de un estudio comparativo entre modelos de lenguaje de tres familias distintas: LSTM, Transformers y modelos n-grama de KenLM. Todos ellos se entrenaron sobre WikiText-103 tokenizado con un BPE a nivel de byte de 16.384 identificadores. El repositorio contiene checkpoints de la LSTM (`best.pt` y `final.pt` en distintas configuraciones de campana, tamano y semilla), junto con ficheros de metricas (`run.json`, `summary.json`) y el binario de un modelo 5-grama de KenLM.

El interes de este proyecto es metodologico mas que de producto: sirve para evaluar hasta que punto el rendimiento en modelado de lenguaje depende del contexto disponible frente a la capacidad de capturar estructura gramatical, comparando arquitecturas recurrentes, de atencion y n-grama bajo un mismo protocolo de datos y tokenizacion. No es un modelo listo para produccion ni una release de pesos de un modelo fundacional: es un conjunto de artefactos de investigacion con 6,4 GB de tamano total de repositorio.

La ficha se limita a lo que consta en la informacion disponible; la model card es muy escueta y no documenta parametros, licencia ni idiomas de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM, Transformer y n-grama (KenLM 5-grama) en un mismo repositorio de comparacion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre WikiText-103, que es principalmente ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`, `final.pt`), JSON de metricas (`run.json`, `summary.json`) y binario KenLM (`model.bin`) |
| Tamano del repositorio | 6,4 GB |
| Tokenizador | BPE a nivel de byte con 16.384 identificadores |
| Dataset | WikiText-103 |
| Presupuesto de entrenamiento | 250M tokens (segun la model card) |

## Arquitectura y entrenamiento

El repositorio agrupa tres lineas de modelos entrenados sobre el mismo corpus y tokenizador. Por un lado, LSTM organizadas en la jerarquia `lstm/<campaign>/<size>/seed<N>/`, con checkpoints de mejor validacion (`best.pt`) y de fin de entrenamiento a 250M tokens (`final.pt`), ademas de ficheros JSON con configuracion y resumen de metricas. Por otro, un Transformer entrenado en condiciones comparables. Por ultimo, un modelo 5-grama de KenLM en formato binario (`ngram/kenlm_5gram_train/model.bin`), que actua como linea base clasica de n-gramas.

La tokenizacion comun es un BPE a nivel de byte con vocabulario de 16.384 identificadores sobre WikiText-103, lo que permite comparar arquitecturas con el mismo preprocesamiento. La model card no detalla numero de capas, dimensiones ocultas, cabezas de atencion, regimen de optimizacion, composicion exacta del dataset ni si hubo tecnicas de ajuste como RLHF o DPO; tampoco se documentan innovaciones tecnicas adicionales. El codigo y los resultados asociados se enlazan en un repositorio de GitHub externo.

## Capacidades

- Modelado de lenguaje autoregresivo sobre texto en ingles (WikiText-103) con tokenizacion BPE de bytes.
- Evaluacion comparativa de perplejidad y metricas de validacion entre LSTM, Transformer y 5-grama de KenLM.
- Generacion de texto basica con los checkpoints LSTM y Transformer, condicionada a la ventana de contexto que permita cada arquitectura (no documentada).
- Linea base n-grama lista para servir con KenLM en tareas de puntuacion de frases y decodificacion.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No consta soporte multilingue documentado; el corpus de entrenamiento es WikiText-103 (ingles).

## Casos de uso

- Investigacion en modelado de lenguaje: reproducir la comparacion entre LSTM, Transformer y 5-grama bajo el mismo tokenizador y corpus, usando los ficheros `run.json` y `summary.json` para analizar curvas de validacion.
- Estudio de escalado de contexto: emplear los checkpoints de distintas configuraciones (`campaign`, `size`, `seed`) para medir como varia la perplejidad segun la ventana de contexto disponible, que es el eje del titulo del proyecto.
- Linea base para nuevos experimentos: usar el 5-grama de KenLM (`model.bin`) como referencia de perplejidad al evaluar arquitecturas neuronales propias sobre WikiText-103.
- Docencia y formacion: ilustrar en un curso la diferencia practica entre modelos n-grama y neuronales con artefactos ya entrenados y metricas registradas.
- Analisis de sensibilidad a la semilla: los directorios `seed<N>` permiten estudiar la varianza entre inicializaciones en LSTM de igual configuracion.
- Reproduccion de resultados: el repositorio de GitHub enlazado contiene codigo y resultados para reentrenar o verificar las cifras publicadas.
- Punto de partida para ajuste fino experimental: los checkpoints LSTM y Transformer pueden servir como inicializacion en tareas de modelado de lenguaje en dominio acotado, siempre que la licencia lo permita (no documentada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona ficheros `run.json` y `summary.json` con metricas por ejecucion, pero no se incluyen cifras concretas (perplejidad, MMLU, HumanEval, GSM8K u otras) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano de cada checkpoint LSTM o Transformer, que no se documenta.
- GPU recomendadas: no disponible. El repositorio ocupa 6,4 GB en total, por lo que los checkpoints individuales son presumiblemente manejables en GPU de consumo, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; el binario KenLM 5-grama y los checkpoints `best.pt`/`final.pt` son candidatos razonables, pero se requiere inspeccionar tamanos por fichero.
- Opciones de despliegue: PyTorch para los checkpoints `.pt`; KenLM para `model.bin`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| centenohugo/context-not-grammar | LSTM + Transformer + KenLM 5-grama | no disponible | no disponible | no disponible | Hugging Face (repo de investigacion) |
| Modelos LSTM de referencia sobre WikiText-103 (p. ej. AWD-LSTM) | LSTM | ~24M-60M (segun variante) | secuencia fija | codigo abierto en su mayoria | publicaciones y repos academicos |
| GPT-2 small | Transformer decoder | 124M | 1024 tokens | MIT (segun release de OpenAI) | Hugging Face, ampliamente disponible |
| KenLM 5-grama estandar sobre WikiText-103 | n-grama | no aplica | n-grama de orden 5 | licencia de KenLM (LGPL) | repositorios de KenLM |

La comparativa es aproximada: para este repositorio no se dispone de parametros, contexto ni licencia, y los modelos de referencia se incluyen por categoria y no como resultado de una evaluacion conjunta.

## Limitaciones y advertencias

- La model card no especifica licencia; no se puede asumir uso comercial sin consultar al autor.
- No hay datos de parametros, contexto ni configuracion de entrenamiento, lo que dificulta estimar requisitos y rendimiento.
- El entrenamiento se limita a 250M tokens sobre WikiText-103, un corpus pequeno y en ingles; el modelo no esta pensado para uso general ni multilingue.
- Al ser artefactos de investigacion, es esperable un riesgo alto de alucinacion y de texto incoherente fuera del dominio de WikiText-103.
- No consta soporte de tool calling, agentes ni capacidades multimodales; no es adecuado para pipelines de produccion con esas necesidades.
- El tamano del repositorio (6,4 GB) y la ausencia de cuantizaciones publicadas complican el despliegue en entornos con recursos limitados.
- No hay benchmarks publicados en la informacion disponible, por lo que cualquier comparacion de rendimiento con otros modelos carece de base verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/centenohugo/context-not-grammar
- Codigo y resultados: https://github.com/dangpmcao/Transformer-LSTM-Comparison

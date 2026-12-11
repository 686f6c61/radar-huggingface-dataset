# JTF2000/ChorusTIC

## Resumen

ChorusTIC es un modelo fundacional de clasificación de series temporales desarrollado por Juntao Fang y colaboradores (con afiliaciones que incluyen el DMIR Lab y la Universidad Paris-Dauphine, segun la lista de autores del paper). Su propuesta central es la clasificación sin entrenamiento: el modelo no ajusta un clasificador especifico para cada tarea ni actualiza sus parametros, sino que predice la etiqueta de una secuencia de consulta a partir de ejemplos etiquetados que se le pasan como contexto, es decir, aprendizaje en contexto (in-context learning).

El modelo aborda un problema clasico de la disciplina: la mayoria de los metodos de clasificacion de series temporales requieren reentrenamiento por cada dataset y por cada configuracion de canales. ChorusTIC elimina ese coste mediante una arquitectura que combina Random Subchannel Slot Concatenation con un codificador compartido de doble eje, capaz de modelar interacciones temporales y entre canales en configuraciones heterogeneas, junto con una calibracion de caracteristicas derivada del contexto.

El repositorio publicado contiene unicamente el checkpoint `ChorusTIC.ckpt` (0,2 GB), con licencia MIT. La carga del modelo, el preprocesado y el codigo de evaluacion sobre UCR/UEA estan en el repositorio oficial de GitHub. Es un artefacto de investigacion con cero descargas en el momento de la consulta, orientado a reproducir y extender los experimentos del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual-axis compartido con Random Subchannel Slot Concatenation y calibracion de caracteristicas derivada del contexto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (contexto compuesto por ejemplos etiquetados; numero de ejemplos no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo sobre series numericas, no texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint `.ckpt` (PyTorch); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

ChorusTIC emplea un codificador de doble eje compartido que procesa simultaneamente el eje temporal y el eje de canales, lo que le permite manejar series univariantes y multivariantes con configuraciones de canales heterogeneas. El mecanismo Random Subchannel Slot Concatenation construye ranuras de subcanal de forma aleatoria y las concatena, de modo que el modelo aprende representaciones invariantes al numero y la identidad de los canales de entrada. Sobre esa representacion se aplica una calibracion de caracteristicas derivada del contexto y un esquema de aprendizaje en contexto protegido contra fugas de informacion (leakage-protected), que evita que la etiqueta de la consulta se filtre a traves de los ejemplos de contexto.

El modelo esta disenado explicitamente para inferencia sin ajuste: no se actualizan parametros ni se entrena un cabezal especifico por tarea. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo sobre series temporales numericas, esas tecnicas no serian el mecanismo habitual. Tampoco se detalla el numero de parametros ni la innovacion de decodificacion, si la hubiera.

## Capacidades

- Clasificacion de series temporales univariantes sin entrenamiento especifico de la tarea.
- Clasificacion de series temporales multivariantes con configuraciones de canales heterogeneas.
- Aprendizaje en contexto: la prediccion se infiere a partir de ejemplos etiquetados proporcionados en el contexto de la consulta.
- Prediccion sin actualizacion de parametros ni ajuste de un clasificador objetivo.
- Manejo de interacciones temporales y entre canales mediante el codificador de doble eje.
- Calibracion de caracteristicas derivada del contexto para adaptar la representacion a cada conjunto de ejemplos.
- Soporte de evaluacion sobre los repositorios de referencia UCR (univariante) y UEA (multivariante).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion rapida de nuevos datasets sin reentrenamiento: al recibir un lote de ejemplos etiquetados como contexto, el modelo etiqueta las series de consulta sin coste de ajuste, lo que es util para explorar rapidamente colecciones de datos de sensores.
- Prototipado en investigacion: reproduccion de los experimentos del paper sobre UCR/UEA usando el codigo oficial, con el checkpoint publicado como referencia.
- Clasificacion de senales industriales multivariantes: con configuraciones de canales variables entre lineas de produccion, el codificador de doble eje y la concatenacion de subcanales permiten aplicar el mismo modelo a sensores con distinto numero de senales.
- Monitorizacion de sensores IoT con clases poco frecuentes: el aprendizaje en contexto permite incorporar ejemplos de la clase rara en el contexto de la consulta sin reentrenar, util en escenarios low-shot.
- Etiquetado asistido de registros clinicos o fisiologicos (ECG, EEG): clasificacion de ventanas temporales a partir de un conjunto reducido de ejemplos anotados por especialistas, siempre con validacion independiente previa a uso de alto riesgo.
- Evaluacion comparativa de modelos fundacionales de series temporales: uso del checkpoint dentro del benchmark TSC-FM para contrastar configuraciones Standard y low-shot frente a otros metodos.
- Filtrado y triaje de series anomalas en pipelines de datos: clasificacion de segmentos con ejemplos de referencia para priorizar la revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card remite al benchmark TSC-FM (`tsc-fm.dmirlab.com`) y a su leaderboard para comparar configuraciones Standard y low-shot, pero no incluye cifras concretas de accuracy, rank ni cobertura. No se deben inferir numeros a partir de esas referencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa 0,2 GB en disco, lo que sugiere un modelo de pequeno tamano, pero no se confirma el numero de parametros ni el pico de memoria en ejecucion.
- GPU recomendadas: no disponibles. Por el tamano del checkpoint, es probable que quepa en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada oficialmente.
- Opciones de despliegue: la model card solo referencia la carga mediante el codigo oficial de GitHub (`ChorusTIC.ckpt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. El benchmark TSC-FM referenciado en la model card es el lugar indicado para establecer comparaciones con otros modelos fundacionales de clasificacion de series temporales.

## Limitaciones y advertencias

- Las predicciones requieren ejemplos de contexto etiquetados con cobertura de clases adecuada; sin ellos el modelo no puede clasificar.
- El rendimiento fuera de los dominios de datos y configuraciones de canales evaluados no esta garantizado.
- El checkpoint es un artefacto de investigacion y debe validarse de forma independiente antes de cualquier uso de alto riesgo.
- No se documentan sesgos conocidos, pero tampoco se analiza el comportamiento del modelo ante desbalanceo de clases o dominios no vistos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de predicciones erroneas con alta confianza en dominios fuera de distribucion.
- Limitaciones de idioma: no aplica; el modelo opera sobre series numericas, no sobre texto.
- Restricciones de licencia: MIT permite uso comercial, pero la model card no ofrece garantias y desaconseja usos de alto riesgo sin validacion.
- No se publican datos sobre cuantizacion, por lo que el despliegue en entornos con memoria limitada requiere pruebas propias.
- El repositorio tiene cero descargas y un solo like, lo que indica ausencia de validacion por parte de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JTF2000/ChorusTIC
- Paper (arXiv): https://arxiv.org/abs/2608.24033
- Codigo oficial: https://github.com/fangjuntao/ChorusTIC
- Resultados oficiales del benchmark: https://tsc-fm.dmirlab.com/methods/chorustic
- Benchmark TSC-FM: https://tsc-fm.dmirlab.com/
- Leaderboard de clasificacion de series temporales: https://tsc-fm.dmirlab.com/leaderboard
- Protocolo de evaluacion: https://tsc-fm.dmirlab.com/evaluation

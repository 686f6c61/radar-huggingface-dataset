# JTF2000/ChorusTIC

## Resumen

ChorusTIC es un modelo fundacional de clasificación de series temporales desarrollado por JTF2000 (autoría del paper: Juntao Fang y colaboradores), diseñado para clasificación univariante y multivariante sin entrenamiento específico de la tarea. A diferencia de los enfoques clásicos, no requiere ajustar un clasificador por conjunto de datos ni actualizar los parámetros del modelo: utiliza ejemplos etiquetados como contexto y predice la etiqueta de la consulta mediante aprendizaje en contexto.

El modelo aborda el problema de la heterogeneidad en configuraciones de canales y la falta de transferencia entre dominios en series temporales. Para ello combina Random Subchannel Slot Concatenation con un codificador compartido de doble eje que modela interacciones temporales y entre canales, junto con calibración de características derivada del contexto y un mecanismo de aprendizaje en contexto protegido frente a fugas de información.

Su relevancia radica en que elimina el coste de reentrenamiento por tarea en escenarios de clasificación de series temporales, con un checkpoint de 0,2 GB y licencia MIT, lo que facilita su reproducción y extensión en investigación. El modelo se evalúa dentro del benchmark TSC-FM de modelos fundacionales de clasificación de series temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador compartido de doble eje (temporal y entre canales) con Random Subchannel Slot Concatenation y aprendizaje en contexto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales; idiomas no disponibles) |
| Licencia | MIT |
| Formato de pesos | Checkpoint propio (`ChorusTIC.ckpt`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

ChorusTIC es un modelo fundacional nativo de clasificación para series temporales univariantes y multivariantes. Su diseño se apoya en cuatro componentes: Random Subchannel Slot Concatenation, que permite manejar configuraciones heterogéneas de canales; un codificador compartido de doble eje que captura dependencias temporales y cross-channel; calibración de características derivada del contexto; y aprendizaje en contexto con protección frente a fugas de información (leakage-protected). El modelo infiere etiquetas de consulta a partir de ejemplos etiquetados de contexto sin actualizar parámetros ni entrenar un clasificador específico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. El repositorio publicado contiene el checkpoint `ChorusTIC.ckpt`, así como código de carga, preprocesado y evaluación sobre UCR/UEA en el repositorio oficial de GitHub.

## Capacidades

- Clasificación de series temporales univariantes y multivariantes mediante aprendizaje en contexto.
- Predicción sin entrenamiento específico de la tarea (training-free): no requiere ajuste de parámetros ni clasificador dedicado.
- Manejo de configuraciones heterogéneas de canales gracias a Random Subchannel Slot Concatenation.
- Modelado conjunto de interacciones temporales y entre canales mediante el codificador de doble eje.
- Calibración de características derivada del contexto para adaptar la inferencia a cada conjunto de ejemplos.
- Aprendizaje en contexto con protección frente a fugas de información.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Clasificación de señales industriales: uso de ejemplos etiquetados de sensores (vibración, temperatura, presión) como contexto para clasificar nuevas ventanas sin reentrenar, aprovechando el soporte multivariante y de configuraciones heterogéneas de canales.
- Monitorización de electrocardiogramas (ECG): clasificación de latidos o episodios arrítmicos usando un conjunto reducido de latidos etiquetados como contexto, sin ajustar un clasificador por paciente.
- Detección de anomalías en telemetría de flotas o infraestructuras: clasificación de patrones anómalos en series multivariantes con ejemplos etiquetados de contextos operativos.
- Análisis de actividad humana con sensores inerciales (UCR/UEA): clasificación de gestos o actividades a partir de series multicanales usando el protocolo de evaluación del benchmark.
- Investigación en modelos fundacionales de series temporales: reproducción y extensión de los experimentos del paper y comparación en el leaderboard TSC-FM en ajustes Standard y low-shot.
- Prototipado rápido en dominios con pocas etiquetas: evaluación de la viabilidad de clasificación en un nuevo dominio aportando un contexto etiquetado mínimo, antes de invertir en entrenamiento específico.
- Evaluación comparativa de métodos de clasificación: uso del modelo como línea base training-free frente a clasificadores entrenados por tarea en conjuntos UCR/UEA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al benchmark TSC-FM (https://tsc-fm.github.io/) y a su leaderboard para consultar los resultados oficiales en ajustes Standard y low-shot, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa 0,2 GB en disco, pero no se detalla el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del checkpoint (0,2 GB) es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la carga se realiza mediante el código oficial del repositorio de GitHub con el archivo `ChorusTIC.ckpt`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChorusTIC | no disponible | no disponible | Resultados en TSC-FM (no detallados) | MIT | Hugging Face y GitHub |
| Otros modelos del benchmark TSC-FM | no disponible | no disponible | Comparables en el leaderboard TSC-FM | no disponible | https://tsc-fm.github.io/ |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con alternativas concretas; el benchmark TSC-FM referenciado por el autor es el punto de comparación previsto.

## Limitaciones y advertencias

- Las predicciones requieren ejemplos de contexto etiquetados con una cobertura de clases adecuada; sin ellos, el modelo no puede clasificar.
- El rendimiento fuera de los dominios de datos y configuraciones de canales evaluados no está garantizado.
- El checkpoint es un artefacto de investigación y debe validarse de forma independiente antes de usarse en aplicaciones de alto riesgo.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, aunque al ser un modelo de clasificación no generativo el riesgo de alucinación textual no aplica del mismo modo.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales ni condiciones de atribución más allá de las propias de MIT.
- No se dispone de información sobre latencia, throughput ni requisitos de hardware para producción.

## Enlaces

- Hugging Face: https://huggingface.co/JTF2000/ChorusTIC
- Paper: https://arxiv.org/abs/2608.24033
- Código: https://github.com/fangjuntao/ChorusTIC
- Resultados oficiales del benchmark: https://tsc-fm.github.io/methods/chorustic/
- Benchmark TSC-FM: https://tsc-fm.github.io/
- Leaderboard: https://tsc-fm.github.io/leaderboard/
- Protocolo de evaluación: https://tsc-fm.github.io/evaluation/

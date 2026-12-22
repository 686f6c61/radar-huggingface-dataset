# felixdivo/zeitgeist

## Resumen

Zeitgeist es un release de pesos de un autoencoder disperso (SAE, *sparse autoencoder*) entrenado sobre el bloque 2 del encoder del modelo de series temporales Chronos-2. Lo publica felixdivo como material de investigación asociado a un artículo en revisión ("under review"), con el objetivo de facilitar la interpretabilidad de las representaciones internas de un modelo de forecasting. No es un modelo generativo en sentido estricto, sino un artefacto de análisis: un T-SAE de factor de expansión 4x y k=4 que descompone las activaciones del encoder en características dispersas.

El repositorio incluye la configuración de entrenamiento (`cfg.json`), los pesos y la configuración de inferencia del SAE, métricas núcleo, un fichero `feature_analysis.h5` con los resultados del análisis de características y un conjunto de datos sintéticos de series temporales con conceptos conocidos (`data/synthetic_timeseries/`). El tamaño del repositorio es de aproximadamente 0,1 GB. La licencia es CC-BY-4.0 y la información de idiomas y pipeline no está disponible.

Su relevancia radica en que permite reproducir el análisis de características sin GPU ni corpus (comando `features analyze`) y regenerar el corpus de activaciones (unos 140 GB) a partir de fuentes fijadas en el código, con verificación mediante huella almacenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T-SAE (sparse autoencoder temporal) sobre encoder de Chronos-2; bloque 2, expansión 4x, k=4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (incluye `cfg.json`, pesos y configuración de inferencia; no se especifica el formato) |

## Arquitectura y entrenamiento

El artefacto es un autoencoder disperso de tipo T-SAE con factor de expansión 4x y k=4, entrenado sobre las activaciones del bloque 2 del encoder de Chronos-2. La model card no detalla la arquitectura interna del SAE (número de capas, función de activación, función de pérdida) ni el número de tokens o pasos de entrenamiento.

El repositorio proporciona la configuración de entrenamiento en `checkpoints/.../final/cfg.json`, así como métricas núcleo y el resultado completo del análisis de características en `feature_analysis.h5`. Para el análisis se puede ejecutar `features analyze --sae-path checkpoints/chronos2-baseline-ks1m-gift5k/tsae_layer2_4x_k4/final/inference`, que no requiere GPU ni corpus. Para regenerar el atlas de activaciones es necesario ejecutar `prepare-activations`, que genera aproximadamente 140 GB de datos; las fuentes están fijadas en el código y el resultado se comprueba contra una huella almacenada, lo que permite una reproducción fila a fila.

## Capacidades

- Análisis de características dispersas de las activaciones del encoder de Chronos-2 (bloque 2).
- Extracción y estudio de conceptos interpretables mediante el SAE entrenado.
- Evaluación sobre un conjunto sintético de series temporales con conceptos conocidos (`data/synthetic_timeseries/`).
- Reproducción del análisis de características sin GPU ni corpus.
- Regeneración determinista del corpus de activaciones con verificación por huella.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni multilingüismo.

## Casos de uso

- Interpretabilidad de modelos de forecasting: usar el T-SAE para descomponer las activaciones del bloque 2 de Chronos-2 en características dispersas y estudiar qué conceptos temporales codifica el encoder.
- Auditoría de representaciones: analizar `feature_analysis.h5` para identificar características activas sobre patrones conocidos del conjunto sintético y detectar posibles sesgos o atajos aprendidos.
- Reproducción de experimentos: regenerar el corpus de activaciones con `prepare-activations` y verificar la huella para validar resultados de forma determinista.
- Investigación académica en SAEs: emplear la configuración `cfg.json` y los pesos como referencia para comparar variantes de T-SAE (otros factores de expansión o valores de k) sobre el mismo encoder.
- Desarrollo de herramientas de análisis: integrar el comando `features analyze` en pipelines de evaluación de modelos de series temporales sin necesidad de GPU.
- Docencia y formación: ilustrar el funcionamiento de autoencoders dispersos sobre representaciones de modelos de series temporales usando el conjunto sintético con conceptos conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El análisis de características (`features analyze`) no requiere GPU ni corpus.
- La regeneración del corpus de activaciones (`prepare-activations`) genera aproximadamente 140 GB de datos; no se especifican requisitos de VRAM ni de GPU.
- No se dispone de información sobre GPU recomendadas (A100, H100, RTX 4090 u otras).
- No se dispone de información sobre si el artefacto cabe en GPU de consumo.
- No se especifican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI u otras).
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El artefacto es un SAE entrenado sobre Chronos-2, y no se ofrecen alternativas ni métricas comparativas.

## Limitaciones y advertencias

- El release está asociado a un artículo "under review"; los resultados pueden cambiar antes de la publicación final.
- El SAE está entrenado únicamente sobre el bloque 2 del encoder de Chronos-2; su análisis no es extrapolable a otras capas ni a otros modelos sin reentrenamiento.
- No se documentan sesgos conocidos, pero al derivar de un modelo de series temporales puede heredar los sesgos de los datos de entrenamiento de Chronos-2.
- No se dispone de información sobre riesgos de alucinación, ya que el artefacto no es un modelo generativo.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales del código acompañante.
- El corpus de activaciones ocupa aproximadamente 140 GB, lo que supone un requisito de almacenamiento considerable para su regeneración.
- No se especifica el formato de los pesos ni los requisitos de versiones de las dependencias del código.

## Enlaces

- Hugging Face: https://huggingface.co/felixdivo/zeitgeist

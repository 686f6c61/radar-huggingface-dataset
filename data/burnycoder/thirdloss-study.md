# BurnyCoder/thirdloss-study

## Resumen

BurnyCoder/thirdloss-study es un repositorio de investigación científica publicado en Hugging Face que documenta un estudio empírico sobre el uso de derivadas de tercer orden en el entrenamiento de modelos de lenguaje causal. El autor compara tres optimizadores: AdamW estándar, regularización mediante la traza del Hessiano y la norma de Frobenius al cuadrado de la tercera derivada respecto a los pesos entrenables. El objetivo es determinar si penalizar los cambios en la curvatura de la pérdida mejora la predicción del siguiente token.

El estudio emplea dos familias de modelos: preentrenamiento desde cero sobre el dataset TinyStories y adaptadores LoRA sobre Pythia-410M. No se trata de un modelo listo para producción, sino de un artefacto de investigación que incluye pesos de checkpoints, registros de entrenamiento, resultados estadísticos y un explorador interactivo. El repositorio ocupa 0,2 GB e incluye documentación exhaustiva con pruebas pareadas por semilla, correcciones de Holm y análisis de coste computacional.

Su relevancia radica en la transparencia metodológica: todos los ensayos, incluidos los diagnósticos numéricos excluidos, tienen registro público. Los resultados muestran que la regularización de tercer orden no supera de forma significativa a AdamW en NLL de test (diferencia mediana de +0,000028 nats/token, p de Holm = 0,63672), aunque sí mejora frente a la traza del Hessiano (diferencia mediana de -0,000222 nats/token, p de Holm = 0,00781), a un coste de throughput entre 69,4 % y 92,4 % mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia TinyStories y adaptadores sobre Pythia-410M) |
| Parametros totales | No disponible (el estudio usa Pythia-410M y modelos TinyStories de tamano no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo incluye checkpoints y archivos de resultados; no se especifica formato) |

## Arquitectura y entrenamiento

El estudio evalua modelos transformer causales bajo tres regimenes de optimizacion: AdamW convencional, regularizacion con la traza del Hessiano y regularizacion con la norma de Frobenius al cuadrado de la tercera derivada respecto a los pesos. Se realizan dos experimentos principales: preentrenamiento desde cero sobre TinyStories (dataset de historias cortas en ingles para modelos pequenos) y ajuste con adaptadores LoRA sobre Pythia-410M. Cada configuracion se ejecuta con multiples semillas pareadas (8 semillas completas en TinyStories, 4 de 8 completadas en Pythia-410M al momento de la publicacion).

El diseno experimental incluye controles y ablaciones: Hessiano al cuadrado, signos aleatorizados (scrambled signs), combinacion de traza mas tercer orden, y comparacion con referencias no entrenadas (unigrama y checkpoint inicial). Tambien se mide la "anchura direccional" (directional width) de los pesos entrenados como metrica secundaria de planitud. La hipotesis preregistrada exigia que el optimizador de tercer orden obtuviera menor NLL de test que ambos baselines, criterio que no se cumplio de forma concluyente. El coste computacional es notable: el calculo de las sondas de derivadas ralentiza el entrenamiento un 69,4 % en TinyStories y un 92,4 % en Pythia-410M respecto a AdamW.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelos TinyStories y adaptadores Pythia-410M).
- Prediccion del siguiente token con evaluacion de NLL y top-1 accuracy.
- Reproduccion de experimentos cientificos con registros publicos por semilla.
- Analisis estadistico pareado con correccion de Holm incluido en los artefactos.
- Explorador interactivo de resultados en Hugging Face Spaces.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion sobre optimizadores de segundo y tercer orden: el repositorio permite reproducir y auditar experimentos que comparan AdamW con regularizacion basada en curvatura, gracias a los registros completos por semilla y los scripts publicados.
- Estudio de la relacion entre planitud de pesos y generalizacion: las mediciones de anchura direccional permiten analizar si los modelos mas planos predicen mejor, aunque el propio estudio indica que esta relacion es desconocida.
- Docencia en optimizacion de redes neuronales: los checkpoints y el explorador interactivo sirven para ilustrar el coste computacional y los resultados estadisticos de metodos de tercer orden frente a AdamW.
- Benchmark metodologico de transparencia cientifica: el repositorio es un ejemplo de preregistro, pruebas pareadas y publicacion de resultados negativos, util como referencia para disenar estudios reproducibles.
- Analisis de coste computacional en entrenamiento: los datos de throughput (69,4 % y 92,4 % mas lentos que AdamW) permiten estimar el sobrecoste de sondas de derivadas en pipelines de entrenamiento.
- Base para experimentos de adaptadores LoRA: los adaptadores sobre Pythia-410M pueden reutilizarse como punto de partida para probar variantes de regularizacion en modelos de 410 millones de parametros.
- Evaluacion de generacion de texto en ingles sobre TinyStories: los checkpoints permiten comparar cualitativamente continuaciones generadas por cada optimizador con el mismo prompt.

## Benchmarks y rendimiento

| Modelo y split | Evidencia pareada | NLL tercer orden vs AdamW (menor es mejor) | NLL tercer orden vs traza (menor es mejor) | Velocidad vs AdamW (mayor es mejor) |
|---|---|---|---|---|
| TinyStories pretraining · test | 8/8 semillas con presupuesto completo | 0,000028 mayor | 0,000222 menor | 69,4 % mas lento |
| Pythia-410M adapters · dev | 4/8 semillas con presupuesto completo | 0,000080 mayor | 0,000162 mayor | 92,4 % mas lento |

Resultados adicionales del estudio:

- TinyStories vs AdamW: el tercer orden obtuvo menor NLL de test en 4 de 8 semillas pareadas (diferencia mediana +0,000028 nats/token, p de Holm = 0,63672). No es una mejora significativa.
- TinyStories vs traza del Hessiano: menor NLL de test en 8 de 8 semillas pareadas (diferencia mediana -0,000222 nats/token, p de Holm = 0,00781). Significativo tras correccion de Holm.
- Hipotesis preregistrada: el test de superioridad frente a ambos baselines fue inconcluyente.
- A igual tiempo de entrenamiento, el tercer orden tuvo NLL de desarrollo 0,47247 mayor en TinyStories y 0,12743 mayor en Pythia-410M.
- Controles y ablaciones (una sola semilla piloto): en TinyStories, el tercer orden fue 0,001749 mejor que Hessiano al cuadrado, 0,000322 mejor que signos aleatorizados y 0,000241 mejor que traza mas tercer orden; en Pythia-410M, 0,000342 peor que Hessiano al cuadrado, 0,000051 peor que signos aleatorizados y 0,000034 mejor que traza mas tercer orden.
- Comprobacion de cordura: todas las ejecuciones entrenadas superaron a las referencias no entrenadas (margen minimo de 2,105654 nats/token en TinyStories sobre 57 ejecuciones; 0,135362 nats/token en Pythia-410M sobre 22 ejecuciones).
- Planitud: el tercer orden tuvo la mayor anchura direccional mediana en 2 de 2 familias de modelos, aunque esta medicion se anadio tras los resultados piloto y no se usa para afirmar superioridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere checkpoints pequenos (compatibles con GPU de consumo), pero no se especifica el tamano exacto de los modelos TinyStories ni el formato de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Pythia-410M con adaptadores LoRA es viable en GPU de consumo (por ejemplo, RTX 3090 o RTX 4090) por su tamano, pero el estudio no publica requisitos de despliegue.
- Cabe en GPU de consumo: probablemente si para los modelos TinyStories y Pythia-410M, aunque no se confirma en la documentacion.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El repositorio esta orientado a investigacion y reproduccion de entrenamiento, no a servir en produccion.
- Latencia y throughput: no se publican cifras absolutas; solo se reporta la penalizacion relativa de velocidad del tercer orden frente a AdamW (69,4 % y 92,4 % mas lento).

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de proposito general, sino un estudio comparativo de optimizadores; no se han publicado comparaciones con modelos de la misma categoria en la informacion disponible. Como referencia interna, el propio estudio compara el optimizador de tercer orden con AdamW y con regularizacion por traza del Hessiano, con los resultados mostrados en la seccion de benchmarks.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un artefacto de investigacion con checkpoints experimentales y sin pipeline definido.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Solo ingles: los modelos se entrenan y evaluan en ingles (TinyStories y Pythia-410M).
- Resultados negativos o inconcluyentes: la hipotesis preregistrada de superioridad frente a AdamW y traza del Hessiano no se cumplio; el tercer orden no mejora de forma significativa a AdamW en NLL de test.
- Coste computacional elevado: entre 69,4 % y 92,4 % mas lento que AdamW, lo que limita su viabilidad en entrenamientos a gran escala.
- Evidencia incompleta en Pythia-410M: solo 4 de 8 semillas completadas al momento de la publicacion.
- Mediciones secundarias sin validacion: la planitud de pesos se anadio tras el piloto y su relacion con la prediccion en datos no vistos es desconocida.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos TinyStories generan texto narrativo simple y no se han medido tasas de alucinacion.
- Sesgos: no se documentan analisis de sesgos en la model card proporcionada.
- Longitud de contexto no especificada: no se indica la ventana de contexto de los modelos entrenados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BurnyCoder/thirdloss-study
- Paper: https://huggingface.co/BurnyCoder/thirdloss-study/blob/main/research/reports/paper.pdf
- Resultados actuales: https://huggingface.co/BurnyCoder/thirdloss-study/blob/main/research/reports/summary.md
- Explorador interactivo: https://huggingface.co/spaces/BurnyCoder/thirdloss-explorer
- Coleccion: https://huggingface.co/collections/BurnyCoder/third-derivatives-in-language-model-training-6b067fb7d5ae3eca49ebb378
- Ejemplo de generacion AdamW (seed 1): https://huggingface.co/BurnyCoder/thirdloss-study/blob/main/research/results/stories-confirm-s01-ce-r00/samples.jsonl

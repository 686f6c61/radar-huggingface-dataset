# mahwizzzz/looped-modernbert

## Resumen

Looped-ModernBERT es una variante experimental de ModernBERT-base en la que el autor (mahwizzzz) ha convertido el codificador original en un transformer con bucles (looped transformer): las capas 7 a 14 se aplican dos veces por token con compuertas (gates) por pasada, mientras que las capas 0 a 6 y 15 a 21 se aplican una sola vez. El resultado son 30 aplicaciones de capa por token frente a las 22 del modelo base, manteniendo exactamente el mismo numero de parametros (149.661.378). El objetivo es estudiar si el computo recurrente adicional mejora el razonamiento sin aumentar el almacenamiento de conocimiento.

El modelo resuelve una pregunta de investigacion concreta: si repetir un bloque de capas con los mismos pesos aporta capacidad de inferencia (entailment, razonamiento) o solo sirve para memorizar. La receta sigue el trabajo divulgativo de D. Louapre sobre looped transformers y una conversion de estilo GLM-5.4: se parte de un modelo preentrenado, se introduce el bloque con bucles y se adapta mediante entrenamiento continuado de MLM sobre wikitext-103.

Es relevante ahora porque se publica como artefacto reproducible y abierto (Apache-2.0) con baseline de control incluido en el mismo repositorio, lo que permite comparar directamente bucle frente a no bucle con identico presupuesto de entrenamiento. No obstante, el presupuesto es muy reducido (unos 25M de tokens en una GPU compartida de 4,5 GB) y los resultados deben leerse como preliminares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con bloque recurrente: L0-6 una vez, L7-14 dos veces con compuertas, L15-21 una vez; 30 aplicaciones de capa por token |
| Parametros totales | 149.661.378 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de ModernBERT-base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json` y subcarpeta `control/` con el baseline sin bucle |

## Arquitectura y entrenamiento

La arquitectura es un encoder tipo transformer con atención bidireccional, derivada de answerdotai/ModernBERT-base, reorganizada en tres tramos: un preludio de 7 capas que se ejecuta una vez, un nucleo de 8 capas que se ejecuta dos veces con compuertas por pasada (carry gated) y una coda de 7 capas que se ejecuta una vez. El paso recurrente comparte pesos entre las dos aplicaciones del nucleo, de modo que el numero de parametros no cambia respecto al modelo base; solo aumenta el computo (de 22 a 30 aplicaciones de capa por token, un +36%).

El entrenamiento consiste en MLM continuado sobre wikitext-103: 3.000 pasos con batches de 16 secuencias de 512 tokens (aproximadamente 25M de tokens), learning rate 5e-5, embeddings congelados y acumulacion de gradiente 4. El fine-tuning posterior para GLUE (RTE y MNLI) usa la misma receta en el modelo con bucle y en el baseline de control. La innovacion tecnica destacable es la compuerta por pasada: segun el autor, con 1 a 6 pasadas aleatorias de entrenamiento las conexiones sin compuerta hacen crecer la norma del estado y la perdida empeora tras 6 pasadas, mientras que la conexion con compuerta se mantiene plana hasta 12 pasadas.

## Capacidades

- Relleno de mascaras (masked language modeling, pipeline `fill-mask`): predice tokens `[MASK]` en texto en ingles.
- Extraccion de estados de encoder para fine-tuning en tareas de clasificacion y entailment (`hidden=True` devuelve los estados).
- Razonamiento de entailment: la mejora observada se concentra en RTE (+3,9 puntos), no en la prediccion de tokens enmascarados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como funcionalidad de producto; el "multi-paso" aqui es interno (pasadas recurrentes), no agentico.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: bucle recurrente con compuertas, modo baseline de control en la subcarpeta `control/` para comparaciones A/B.

## Casos de uso

- Investigacion sobre looped transformers: servir de punto de partida reproducible para estudiar si el computo recurrente con pesos compartidos mejora tareas de razonamiento; el repositorio incluye scripts de entrenamiento (`looped_modernbert.py train`) y de fine-tuning (`glue.py`).
- Experimentos de entailment y NLI: fine-tuning sobre RTE o MNLI para medir el efecto del bucle en tareas de inferencia linguistica, con el baseline de control como referencia directa.
- Clasificacion de texto en ingles: usar los estados del encoder (`hidden=True`) como features para clasificadores posteriores en dominios como moderacion de contenido o analisis de sentimiento.
- Relleno de mascaras en pipelines de enriquecimiento de texto: completar terminos enmascarados en corpus ingleses para tareas de preprocesamiento o evaluacion de modelos.
- Comparativas controladas de eficiencia: medir el coste real (+36% de computo) frente a la ganancia en precision para decidir si el bucle compensa en un despliegue concreto.
- Docencia y divulgacion: ejemplo practico de conversion de un modelo preentrenado a una arquitectura con bucles, con figuras y JSON de resultados incluidos en el repositorio.
- Prototipado de extraccion de representaciones: generar embeddings contextuales de frases en ingles para busqueda semantica a pequena escala, aunque sin garantias de rendimiento frente al base.

## Benchmarks y rendimiento

Resultados publicados por el autor (misma receta de entrenamiento y fine-tuning en ambos brazos):

| Metrica | Sin bucle | Con bucle | Delta |
|---|---|---|---|
| Aplicaciones de capa por token | 22 | 30 | +36% de computo |
| RTE dev accuracy (8 semillas) | 66,3 ± 4,7 | 70,2 ± 3,9 | +3,9 (p = 0,03, 6/8 victorias) |
| MNLI-m dev accuracy (1 semilla) | 88,82 | 89,08 | +0,25 (ruido) |
| MNLI-mm dev accuracy (1 semilla) | 89,06 | 89,39 | +0,34 (ruido) |
| Perdida MLM / accuracy (wikitext-103 val) | 1,443 / 69,71 | 1,434 / 69,85 | empate |

Hallazgo lateral del autor: con 89,5M de parametros, repetir 3 capas nucleo cuatro veces supera en +1,1 puntos a ejecutarlas una sola vez, pero almacenar 6 capas distintas (104,5M) mejora otros +3 puntos; es decir, bajo compresion, almacenar supera a iterar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 149,7M de parametros; en fp32 ocupa aproximadamente 0,6 GB de pesos, en fp16/bf16 unos 0,3 GB. Con activaciones y overhead de runtime, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para fine-tuning, el autor uso una porcion de 4,5 GB de una GPU compartida.
- Cabe en GPU consumer: si, sin cuantizacion.
- Opciones de despliegue: el autor proporciona un paquete Python propio (`looped_modernbert.from_pretrained`); al estar basado en ModernBERT, es compatible con el ecosistema de `transformers` para tokenizacion y con frameworks de inferencia que soporten encoders BERT-like. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el unico dato de coste es el +36% de aplicaciones de capa por token frente al baseline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| Looped-ModernBERT | 149,7M | no disponible | MLM / encoder | Apache-2.0 | 30 aplicaciones de capa por token |
| ModernBERT-base (answerdotai) | no disponible en la informacion | no disponible | MLM / encoder | Apache-2.0 | Modelo base; 22 aplicaciones de capa por token segun el autor |
| Baseline de control (`control/`) | 149,7M | no disponible | MLM / encoder | Apache-2.0 | Misma receta sin bucle; RTE 66,3 ± 4,7 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy pequeno: aproximadamente 25M tokens de MLM continuado en una GPU compartida de 4,5 GB, insuficiente para conclusiones firmes.
- El fine-tuning no se ajusto (receta sin tuning), por lo que la precision absoluta en RTE queda por debajo de la reportada para ModernBERT; solo la comparacion bucle frente a no bucle se considera justa.
- MNLI se evaluo con una sola semilla y el dev de RTE tiene solo 277 ejemplos: la ganancia de +3,9 puntos es prometedora, no concluyente.
- Solo ingles; no hay soporte multilingue.
- Riesgo de alucinacion: al ser un modelo de relleno de mascaras, puede producir tokens plausibles pero incorrectos; no debe usarse como fuente de hechos sin verificacion.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible; al derivar de ModernBERT-base y entrenarse sobre wikitext-103, hereda los sesgos de esos datos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el metodo de conversion se atribuye a D. Louapre bajo CC-BY 4.0 y el modelo base es Apache-2.0; conviene revisar las condiciones de atribucion.
- `from_pretrained` descarga ModernBERT-base una vez para construir el esqueleto de la arquitectura, lo que anade una dependencia de red en el primer uso.
- No hay integracion documentada con servidores de inferencia estandar (vLLM, TGI, llama.cpp), lo que limita su uso en produccion sin trabajo adicional de adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahwizzzz/looped-modernbert
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Receta de referencia (D. Louapre, Looped Transformers): https://huggingface.co/spaces/dlouapre/looped-transformers
- Dataset wikitext: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue

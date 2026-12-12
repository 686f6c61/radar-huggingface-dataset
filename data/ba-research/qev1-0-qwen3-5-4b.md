# ba-research/Qev1.0-Qwen3.5-4B

## Resumen

Qev1.0-Qwen3.5-4B es un adaptador LoRA experimental publicado por ba-research sobre el modelo base Qwen3.5-4B. No se trata de un modelo conversacional autonomo, sino de un "modelo de decision" que puntua respuestas candidatas a preguntas estructuradas de tres tipos: Choice (eleccion entre opciones), Noul (sin etiqueta correcta conocida) y Score (puntuacion). El repositorio contiene un adaptador LoRA, una cabeza de decision aprendida separada y metadatos de calibracion, y requiere el modelo base y la implementacion Open-Jev para funcionar.

El modelo aborda el problema de enrutamiento y decision estructurada en pipelines de IA: en lugar de generar texto libre, produce puntuaciones calibradas sobre candidatos predefinidos. Esto es relevante para sistemas de enrutamiento, moderacion o seleccion de respuestas donde se necesita una senal de confianza cuantificable en lugar de una generacion abierta.

Con 4B parametros en el modelo base, un adaptador de rango 8 y un conjunto de entrenamiento de solo 1.000 decisiones seleccionadas, el checkpoint es deliberadamente ligero y experimental. Su interes actual reside en la comparacion publicada frente a Jeff 1.1 Qwen 4B en el conjunto OpenDecisions, que muestra un modelo mucho mas pequeno en datos de entrenamiento con resultados mixtos en calibracion pero claramente inferiores en capacidad bruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA rango 8 y cabeza de decision separada |
| Parametros totales | 4B en el modelo base; adaptador LoRA de rango 8 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (el modelo base Qwen figura como Apache-2.0; la licencia del adaptador no esta establecida) |
| Formato de pesos | safetensors (adapter_model.safetensors), head.pt, temperature.json, model.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de 4.000 millones de parametros, sobre el que se aplica un adaptador LoRA de rango 8. Ademas del adaptador, el checkpoint incluye una cabeza de decision aprendida separada (head.pt) que transforma las representaciones del modelo en puntuaciones para las tres familias de tareas (Choice, Noul, Score). La calibracion se aplica mediante una temperatura aprendida almacenada en temperature.json y aplicada por separado por el codigo de evaluacion.

El entrenamiento utilizo el checkpoint hybrid-v2 con 1.000 decisiones seleccionadas (400 Choice, 300 Noul, 300 Score), 250 pasos de optimizador y una particion de calibracion separada de 128 filas. La mezcla incluye 100 ejemplos Choice de CommonsenseQA, 100 controles Choice de Banking77, 150 ejemplos Noul de Measuring Hate Speech y 150 ejemplos Score de HelpSteer2, con el resto formado por controles derivados de Open-Jev. La revision del modelo base es `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado sobre decisiones etiquetadas.

## Capacidades

- Puntuacion de respuestas candidatas en preguntas de tipo Choice (seleccion entre opciones).
- Puntuacion en preguntas de tipo Noul (sin etiqueta correcta predefinida).
- Puntuacion en preguntas de tipo Score (asignacion de una puntuacion).
- Produccion de decisiones tipadas y estructuradas en lugar de generacion de texto libre.
- Calibracion de confianza mediante temperatura aprendida, con metricas de calibracion reportadas (ECE, TVD, Brier, NLL).
- Cobertura completa en el conjunto de validacion: 100% de cobertura y 0 rechazos.
- No soporta tool calling ni function calling de forma nativa.
- No se documentan capacidades de agente, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Enrutamiento de consultas en pipelines de IA: el modelo puede puntuar que categoria o ruta corresponde a una consulta entrante, usando la senal de calibracion para decidir cuando escalar a un humano o a un modelo mayor.
- Moderacion y clasificacion de contenido: con ejemplos de entrenamiento derivados de Measuring Hate Speech, puede puntuar la gravedad de un texto como decision tipada, integrable en un filtro previo a la publicacion.
- Seleccion de respuesta en sistemas de recuperacion aumentada: dado un conjunto de respuestas candidatas generadas por otro modelo, Qev puede puntuarlas y elegir la mas probable, aprovechando su cabeza de decision en lugar de una generacion abierta.
- Evaluacion de calidad en anotacion: para tareas de Score, puede asignar puntuaciones calibradas a respuestas de modelos o a textos de usuarios, con metricas de calibracion que permiten umbralizar la confianza.
- Investigacion sobre calibracion de modelos de decision: el checkpoint y sus metadatos permiten reproducir y comparar metodos de calibracion (temperatura, ECE, Brier) frente a alternativas como Jeff 1.1.
- Clasificacion de intenciones en asistentes conversacionales: con los controles de Banking77, puede puntuar la intencion bancaria de un mensaje como paso previo a un flujo de atencion al cliente.
- Filtrado previo en pipelines de bajo coste: al ser un adaptador sobre un modelo de 4B, puede desplegarse en hardware modesto para descartar candidatos antes de invocar modelos mayores.

## Benchmarks y rendimiento

Resultados en el conjunto de validacion OpenDecisions (2.352 items, version 1.0.1, SHA-256 `78614972006c5e5efbbfc121ce31e15cf576ef6c0cdf24a229b33d34d2bfcda6`). Son datos de desarrollo, no una prueba independiente.

| Metrica | Qev 1.0 4B (recheck) | Jeff 1.1 Qwen 4B |
|---|---:|---:|
| Capability / Intelligence / Calibration | 66,09 / 44,70 / 87,49 | 79,35 / 68,46 / 90,23 |
| Choice / Noul / Score accuracy | 68,34% / 77,13% / 56,46% | 83,87% / 88,40% / 73,81% |
| Choice / Noul / Score competence | 59,23 / 49,39 / 25,48 | 79,57 / 74,55 / 51,25 |
| Choice / Noul / Score calibration | 80,70 / 91,71 / 90,05 | 88,67 / 92,40 / 89,63 |
| Calibration-target TVD, 129 items (menor mejor) | 0,18760 | 0,08092 |
| Hard-label NLL / multiclass Brier (menor mejor) | 0,79124 / 0,43067 | 0,48293 / 0,25889 |
| Top-label ECE, 10 bins (menor mejor) | 0,02177 | 0,03816 |
| Coverage / refusals | 100% / 0 | 100% / 0 |

En la evaluacion original de desarrollo sobre el mismo conjunto, el checkpoint obtuvo una puntuacion de capacidad de 65,98, con precisiones de 68,25% (Choice), 77,30% (Noul) y 56,46% (Score).

Bootstrap por conglomerados de familia (5.000 remuestreos, 11 familias): Qev menos Jeff en Capability −13,25 puntos (IC 95% −18,96 a −10,44), Intelligence −23,76 (−31,83 a −19,46) y Calibration −2,75 (−9,47 a +1,22). Diferencias de precision: Choice −15,53 pp (−23,67 a −11,57), Noul −11,26 pp (−18,13 a −6,58) y Score −17,35 pp (−26,06 a −12,47). Diferencias pareadas suplementarias: NLL +0,308 (+0,255 a +0,403), Brier +0,172 (+0,145 a +0,222), ECE −0,016 (−0,030 a +0,020; incluye cero) y TVD +0,107 (+0,106 a +0,107). Qev lidera dos estimaciones puntuales de calibracion (ECE y calibracion Score), mientras que Jeff lidera la mayoria de metricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; un modelo base de 4B en fp16 requiere aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB, aunque el adaptador y la cabeza de decision anaden una carga marginal.
- GPU recomendadas: el autor midio latencia y memoria en una RTX 5070 Ti; modelos como A100, H100 o RTX 4090 son suficientes y sobredimensionados para el modelo base.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 5070 Ti) y en tarjetas con 4-6 GB usando cuantizacion.
- Opciones de despliegue: requiere la implementacion Open-Jev (commit `bd4118882f733574a3250a4b65fe4d884130c08b`) con sus dependencias de entrenamiento; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo estandar.
- Latencia y throughput: medidos en una RTX 5070 Ti pero mediante protocolos de servicio nativos distintos, por lo que el autor los califica de descriptivos y no de comparacion controlada; no se publican cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capability (OpenDecisions) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qev 1.0 4B | 4B (base) + LoRA r8 | no disponible | 66,09 | no disponible | Hugging Face (adaptador) |
| Jeff 1.1 Qwen 4B | 4B (base) | no disponible | 79,35 | no disponible | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparacion directa disponible es con Jeff 1.1 Qwen 4B, que supera a Qev en capacidad, inteligencia y precision en las tres tareas, mientras que Qev obtiene mejor ECE puntual y mejor calibracion en Score. No se dispone de datos de otros modelos de decision comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional autonomo: requiere el modelo base Qwen3.5-4B y la implementacion Open-Jev para cargarse y ejecutarse.
- Los resultados de evaluacion son de desarrollo, no de una prueba independiente; el panel de desarrollo es provisional y no esta congelado.
- El autor declara que no se ha establecido la generalizacion independiente, la calibracion fiable entre dominios, el ahorro de costes ni la paridad con otros modelos de decision.
- Las puntuaciones pueden ser erroneas; no deben tratarse como garantia.
- El conjunto de entrenamiento es pequeno (1.000 decisiones) y su seleccion no fue adjudicada de forma independiente ni congelada.
- Los origenes individuales de los prompts de entrenamiento no estan resueltos, lo que impide establecer la licencia del adaptador y todos los permisos de los datos de entrenamiento.
- La licencia del adaptador no esta establecida; el modelo base figura como Apache-2.0 y HelpSteer2 como CC-BY-4.0, pero estos hechos no determinan la licencia del checkpoint.
- Idioma limitado al ingles segun los metadatos.
- Riesgo de sesgo por la inclusion de ejemplos de Measuring Hate Speech y HelpSteer2, sin analisis de sesgos publicado.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Uso previsto exclusivamente para investigacion y evaluacion de decisiones estructuradas; probar en tareas representativas antes de usarlo en enrutadores o flujos con consecuencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ba-research/Qev1.0-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Implementacion Open-Jev: https://github.com/Zefan-Cai/Open-Jev
- Informe de comparacion Qev: https://github.com/stancsz/shunt/blob/main/docs/qev-comparison.md#4b-all-around-local-opendecisions-profile-qev-vs-jeff-11
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2

# Anivashisht/halo-muse-glimmer-30b-ts-forecast-lora

## Resumen

Halo Muse Glimmer 30B TS Forecast LoRA es un adaptador PEFT (LoRA) sobre el modelo base Muse Glimmer 30B, desarrollado por el usuario Anivashisht para la competición White Circle Halo, pista `ft-meta`. El adaptador convierte al modelo base en un sistema de predicción de series temporales con capacidad de abstención: recibe una secuencia, su frecuencia, el periodo estacional y el horizonte solicitado, y devuelve una predicción puntual con intervalos nominales al 80 %, un campo de confianza, o bien una abstención con motivo explícito.

El modelo resuelve un problema concreto de forecasting en producción: distinguir cuándo una predicción es fiable y cuándo conviene rechazarla en lugar de emitir un número potencialmente erróneo. Las cuatro condiciones de abstención son sintéticas. El autor advierte explícitamente de que un campo de confianza por sí solo es insuficiente para decisiones automatizadas.

El adaptador se entrenó con SFT sobre Muse Glimmer 30B en una H200 con rango 64, alpha 128, dropout 0,05 y learning rate 8e-5, seleccionando el paso 110 de 222. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Muse Glimmer 30B |
| Parametros totales | No disponible (adaptador de 0,8 GB; el modelo base tiene 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 con dropout 0,05, entrenado mediante SFT sobre el modelo base Muse Glimmer 30B con un learning rate de 8e-5, semilla 42 y una única H200. Se seleccionó el paso 110 de un total de 222. El conjunto de entrenamiento combinó 2.880 ejemplos de series temporales y 331 completions generales distintas, cada una repetida dos veces. Los datasets utilizados son `Anivashisht/halo-chronos-ts-forecast-abstain-train` y `Anivashisht/halo-chronos-ts-forecast-abstain-eval`.

La inferencia requiere cargar Muse Glimmer 30B en la revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`, adjuntar el adaptador en la revisión `22c1fc78eb6a53a8cbea74d5079dc528e2b5327a` y usar la plantilla de razonamiento de la competición con un ajuste de razonamiento bajo. El evaluador de Halo gestiona la plantilla, el parseo de JSON y la validación. El autor indica que el modelo base y el adaptador se entrenaron sin series de tipos de cambio.

## Capacidades

- Predicción de series temporales: genera una predicción puntual y límites nominales al 80 % a partir de una secuencia, frecuencia, periodo estacional y horizonte.
- Abstención con motivo: identifica cuatro condiciones sintéticas de abstención y devuelve la razón correspondiente.
- Campo de confianza: acompaña cada predicción con una puntuación de confianza.
- Salida en JSON estricto: la versión más reciente del evaluador exige JSON visible y estricto.
- Razonamiento con plantilla específica: requiere la plantilla de razonamiento de Muse y un ajuste de razonamiento bajo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Predicción de demanda con rechazo controlado: el adaptador puede emitir una predicción con intervalos al 80 % y abstenerse cuando detecta una de las cuatro condiciones sintéticas, lo que permite derivar a revisión humana los casos dudosos en lugar de automatizar decisiones sobre datos no fiables.
- Monitorización de métricas operativas: series de latencia, errores o throughput con frecuencia y estacionalidad conocidas pueden pasarse al modelo para obtener una previsión puntual y un intervalo, con abstención si la serie no cumple los supuestos.
- Evaluación de sistemas de forecasting: el par predicción/abstención sirve para construir pipelines que comparen la cobertura de intervalos y la tasa de abstenciones frente a un ensemble clásico, como hace el propio autor en su evaluación.
- Filtrado previo en pipelines de decisión: usar la abstención como primera etapa de un sistema mayor, de modo que solo las predicciones con confianza suficiente lleguen a los módulos de planificación.
- Investigación en calibración y abstención: el adaptador y sus datasets asociados permiten reproducir experimentos sobre cuándo un modelo debe rechazar una predicción en lugar de emitirla.
- Benchmarking de adaptadores LoRA sobre modelos de 30B: el repositorio documenta configuración de entrenamiento, selección de checkpoint y comparativas base/adaptador, lo que lo hace útil como referencia metodológica para SFT de bajo rango en tareas de forecasting.

## Benchmarks y rendimiento

| Evaluacion | Modelo base | Adaptador | Notas |
|---|---|---|---|
| H200, 450 casos historicos | 211 pasados | 315 pasados | Ejecución de referencia del autor |
| Casos de forecasting | No disponible | 166/300 | Sobre el total de 300 casos de forecast |
| Trampas sinteticas de abstencion | No disponible | 149/150 con motivo correcto | Cuatro condiciones sinteticas |
| Ensemble clasico | No disponible | 194 casos de forecast | Comparativa del autor |
| RTX PRO 6000, batch 32, semilla 101 | 194/450 | 316/450 | Comprobación retrospectiva |
| Subconjunto de 355 casos retenidos | 142 pasados | 248 pasados | Restricción de las predicciones anteriores |
| Sonda general registrada (paso 110 vs 222) | No disponible | 158 vs 156 | Paso 110 seleccionado |
| 20 casos de historia corta | No disponible | Ambos checkpoints pasan los 20 | Casos vinculados a un patrón de entrenamiento |
| 238 casos restantes tras eliminar casos vinculados | No disponible | 156-157 vs 154-155 | Cotas a partir de recuentos guardados |

El autor señala que el hardware y el tamaño de batch afectan a los resultados, que tres pasadas greedy reutilizaron los mismos ejemplos, que la fecha de selección respecto a la primera puntuación de test no está verificada y que la auditoría marcó 17 coincidencias cortas entre dominios en el test. El test original tenía 450 casos; 378 se comparten directamente y 72 se reconstruyen localmente desde una fuente Chronos fijada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador ocupa 0,8 GB, pero requiere cargar el modelo base de 30B.
- GPU recomendadas: el autor ejecutó el entrenamiento en una H200 y la comprobación retrospectiva en una RTX PRO 6000.
- GPU de consumo: no se documenta si el modelo base cabe en GPU de consumo.
- Opciones de despliegue: no disponibles; la inferencia debe usar la plantilla de razonamiento de Muse y el evaluador de Halo para el parseo y la validación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Muse Glimmer 30B TS Forecast LoRA | Adaptador sobre 30B | No disponible | Forecasting con abstención | Apache 2.0 | Hugging Face (29 descargas) |
| Ensemble clasico (referencia del autor) | No disponible | No aplica | Forecasting estadístico | No disponible | No disponible |
| Chronos (fuente citada para reconstruir 72 casos) | No disponible | No disponible | Forecasting de series temporales | No disponible | No disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas más allá de las cifras del ensemble clásico y la referencia a Chronos mencionadas por el autor.

## Limitaciones y advertencias

- Las cuatro condiciones de abstención son sintéticas y pueden no cubrir los modos de fallo reales.
- Un campo de confianza por sí solo es insuficiente para decisiones automatizadas, según el propio autor.
- El hardware y el tamaño de batch afectan a los resultados; las cifras no son directamente transferibles entre entornos.
- La fecha de selección del checkpoint respecto a la primera puntuación de test no está verificada.
- La auditoría marcó 17 coincidencias cortas entre dominios en el conjunto de test.
- Un caso de desarrollo M1 repite un patrón de entrenamiento M3 escalado con un desplazamiento de tres meses, y un caso de historia corta proviene de la misma serie; ambos checkpoints pasan los 20 casos de historia corta.
- El entrenamiento y el desarrollo no contienen series de tipos de cambio.
- Los términos de las fuentes de datos se remiten a las fichas de los datasets; la licencia Apache 2.0 se aplica al adaptador.
- No se documentan sesgos conocidos, riesgos de alucinación ni restricciones comerciales adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Anivashisht/halo-muse-glimmer-30b-ts-forecast-lora
- Modelo base Muse Glimmer 30B: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Dataset de entrenamiento: https://huggingface.co/datasets/Anivashisht/halo-chronos-ts-forecast-abstain-train
- Dataset de evaluación: https://huggingface.co/datasets/Anivashisht/halo-chronos-ts-forecast-abstain-eval

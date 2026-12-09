# Modularcomputing/Modular-TS-2.4M

## Resumen

Modular-TS-2.4M es un modelo fundacional de series temporales de pequeno tamano (2,41 millones de parametros) desarrollado por Modular Computing y publicado en Hugging Face en octubre de 2026. Su proposito es la prediccion probabilistica zero-shot: recibe una serie univariante o multivariante y devuelve 21 cuantiles monotonos (mas la media) para cada paso futuro, sin necesidad de ajuste fino ni de reentrenamiento sobre el dataset objetivo. Esta disenado explicitamente para entornos con recursos limitados, de modo que puede ejecutarse en CPU o en dispositivos de gama movil.

El modelo emplea una arquitectura transformer de tipo decoder con parches (estilo Timestral), con d_model 128, 2 cabezas de atencion, MLP de 320 y 8 capas que alternan atencion temporal y atencion entre variables. Soporta contextos de hasta 8.192 pasos y su salida es una distribucion cuantilica completa, lo que lo hace util para planificacion bajo incertidumbre y no solo para prediccion puntual.

Su relevancia actual radica en que compite en la categoría de modelos fundacionales de series temporales de menos de 2,5 millones de parametros: en la evaluacion GIFT-Eval completa (97 configuraciones, zero-shot) obtiene el mejor CRPS de su clase (0,511) y supera a TimeSSM-2.5M en ambas metricas, aunque queda por detras de IBM TTM-R3 en MASE. La licencia de los pesos es CC BY-NC 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con parches (estilo Timestral), 8 capas alternando atencion temporal y entre variables |
| Parametros totales | 2.407.680 (embed 107.392 / trunk 1.804.672 / head 495.616) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8.192 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | CC BY-NC 4.0 (pesos); Apache-2.0 (codigo `modular_ts/`) |
| Formato de pesos | safetensors (`export/model.safetensors`) + `export/config.json` |

Detalles adicionales de arquitectura: d_model 128, 2 cabezas de atencion, MLP de 320, tamano de parche 32. Salida de 21 cuantiles monotonos por paso mas la media.

## Arquitectura y entrenamiento

El modelo es un transformer de tipo decoder con tokenizacion por parches (patch 32) y atencion alternada entre el eje temporal y el eje de variables, lo que le permite modelar dependencias multivariantes sin un coste cuadratico sobre todas las dimensiones a la vez. La implementacion adapta componentes del paquete de inferencia `timestral` de Mistral AI (Apache-2.0), pero el autor declara explicitamente que no se cargaron, ajustaron ni destilaron pesos de Timestral: todos los pesos del repositorio se entrenaron desde inicializacion aleatoria.

El entrenamiento combina datos sinteticos (mayoria) y reales (aproximadamente el 40% en la etapa final). El generador sintetico, vectorizado en GPU, produce series con kernels de procesos gaussianos, procesos de Ornstein-Uhlenbeck con cambio de regimen, plantillas de formas de onda y curvas de carga, escalones, curvas de crecimiento, recuentos intermitentes, mezcla multivariante con desfase (lead-lag), covariables y valores faltantes, seguido de una cascada de aumentacion. La porcion real proviene de GiftEvalPretrain, muestreada por resolucion con TSMixup y filtrada para eliminar cualquier dataset que solape con los conjuntos de test de GIFT-Eval, evitando contaminacion.

## Capacidades

- Prediccion probabilistica zero-shot: devuelve 21 cuantiles monotonos mas la media por cada paso futuro, sin ajuste fino.
- Series univariantes y multivariantes con modelado de dependencias entre variables.
- Manejo de covariables y de valores faltantes en la entrada.
- Contextos largos de hasta 8.192 pasos.
- Evaluacion estandarizada mediante el harness oficial GIFT-Eval.
- Ejecucion en CPU y en dispositivos de clase movil por su reducido tamano.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo puramente numerico de series temporales.

## Casos de uso

- Prevision de demanda energetica: el modelo puede generar curvas de carga con intervalos cuantilicos para planificacion de capacidad, aprovechando su entrenamiento con plantillas de curvas de carga y procesos con cambio de regimen.
- Gestion de inventario y aprovisionamiento: prediccion probabilistica de demanda con cuantiles permite fijar niveles de stock por percentil de servicio sin reentrenamiento por producto.
- Monitorizacion de infraestructura y capacidad de servidores: series de alta frecuencia con contexto de hasta 8.192 pasos para anticipar saturaciones y generar alertas basadas en intervalos, no solo en umbrales puntuales.
- Prediccion meteorologica y ambiental a corto plazo: aunque el autor senala debilidad en algunas series de energia y meteorologia de horizonte largo y alta frecuencia, el modelo es adecuado para horizontes cortos con estructura estacional marcada.
- Analitica financiera y de series de negocio: prevision de metricas (ventas, trafico, conversion) con bandas de incertidumbre para reporting y planificacion presupuestaria.
- Despliegue en dispositivos de borde: al caber en CPU y en hardware de clase movil, puede ejecutarse localmente en pasarelas IoT o telefonos para prevision en tiempo real sin enviar datos a la nube.
- Prototipado rapido y evaluacion comparativa: su coste computacional minimo lo hace util como baseline zero-shot en pipelines de investigacion antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados en GIFT-Eval (97 configuraciones completas, zero-shot). Media geometrica relativa a Seasonal Naive; menor es mejor.

| Modelo | Parametros | MASE | CRPS |
|---|---|---|---|
| Modular-TS-2.4M | 2,41M | 0,745 | 0,511 |
| IBM TTM-R3 (PT) | ~1-5M | 0,724 | 0,520 |
| TimeSSM-2.5M | 2,5M | 0,754 | 0,513 |
| Seasonal Naive | - | 1,000 | 1,000 |

El autor declara que Modular-TS-2.4M obtiene el mejor CRPS entre los modelos abiertos de 2,5M de parametros o menos evaluados, supera a TimeSSM-2.5M en ambas metricas y a TTM-R3 en CRPS, pero queda por detras de TTM-R3 en MASE. Los resultados son estrictamente zero-shot; TTM-R3-PT emplea el split de entrenamiento de cada dataset para el ensamblado de backtest, lo que introduce una ventaja no comparable. Los resultados por configuracion estan en `results/all_results.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 por el tamano del modelo (2,41M de parametros, ~10 MB de pesos en fp32); no se publican cifras oficiales de VRAM.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluidas integradas) es suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU y dispositivos de clase movil.
- Opciones de despliegue: el autor proporciona el paquete `modular_ts` que envuelve el forecaster `timestral` (Apache-2.0) alrededor de los pesos. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MASE (GIFT-Eval) | CRPS (GIFT-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Modular-TS-2.4M | 2,41M | 8.192 pasos | 0,745 | 0,511 | CC BY-NC 4.0 (pesos) | Hugging Face |
| IBM TTM-R3 (PT) | ~1-5M | no disponible | 0,724 | 0,520 | no disponible | no disponible |
| TimeSSM-2.5M | 2,5M | no disponible | 0,754 | 0,513 | no disponible | no disponible |
| Seasonal Naive | - | - | 1,000 | 1,000 | - | baseline |

Modular-TS-2.4M se posiciona como la mejor opcion en precision probabilistica (CRPS) de su clase, a costa de una precision puntual (MASE) ligeramente inferior a TTM-R3. Frente a TimeSSM-2.5M gana en ambas metricas con un tamano comparable.

## Limitaciones y advertencias

- Peor precision puntual que TTM-R3 (MASE 0,745 frente a 0,724); mas debil en algunas series de energia y meteorologia de horizonte largo y alta frecuencia.
- Modelo pequeno: captura bien estacionalidad y tendencia comunes, pero puede perder cambios de regimen poco frecuentes.
- Licencia de pesos CC BY-NC 4.0: prohibido el uso comercial. La restriccion deriva de que la porcion real del entrenamiento mezcla datasets con varias licencias. Solo el codigo (`modular_ts/`) es Apache-2.0.
- Riesgo de alucinacion en el sentido de predicciones mal calibradas fuera de la distribucion de entrenamiento; el autor no documenta analisis de sesgo.
- No soporta idiomas ni texto: es un modelo numerico; la fila de idiomas no aplica.
- La evaluacion zero-shot no garantiza rendimiento en dominios muy alejados de los datos sinteticos y de GiftEvalPretrain.
- Dependencia del paquete `modular_ts` y de componentes adaptados de `timestral` para la carga de pesos; no hay integracion documentada con frameworks de servido estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modularcomputing/Modular-TS-2.4M
- Organizacion Modular Computing: https://huggingface.co/Modularcomputing
- Paquete de inferencia Timestral de Mistral AI (Apache-2.0): no disponible en la informacion proporcionada
- Harness GIFT-Eval: no disponible en la informacion proporcionada
- Resultados por configuracion: `results/all_results.csv` dentro del repositorio del modelo

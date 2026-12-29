# init-grupa/SeqFM-25M

## Resumen

SeqFM-25M es un modelo fundacional de series temporales desarrollado por INIT Grupa, orientado a prediccion probabilistica zero-shot. Recibe un historial de cualquier longitud (hasta 32.768 puntos) y devuelve 9 cuantiles para cualquier horizonte, ademas de leer caracteristicas de calendario si se le proporcionan la frecuencia y las marcas temporales, y covariables conocidas en el futuro.

El modelo tiene 24.816.160 parametros y emplea una arquitectura de transformer de parches de estilo decoder. Es relevante porque ofrece prediccion probabilistica sin reentrenamiento, con soporte de covariables y calibracion mediante reajuste en contexto, y se publica bajo licencia Apache-2.0 con codigo abierto asociado.

En los leaderboards publicos ocupa posiciones intermedias: puesto 24 de 101 en GIFT-Eval por CRPS, 30 de 68 en fev-bench por SQL skill y 25 de 51 en TIME por CRPS, segun datos del 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de parches de estilo decoder con atencion causal con compuertas y posiciones rotatorias |
| Parametros totales | 24.816.160 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 puntos de historial; una pasada predice 1.024 pasos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SeqFM-25M es un transformer de parches de estilo decoder: los tokens agrupan 32 puntos, cada uno en su propio marco causal, y la red consta de 12 bloques de atencion causal con compuertas y posiciones rotatorias (d_model 384, 6 cabezas, SwiGLU de 1.024). La salida es una cabeza de cuantiles monotona con 21 niveles, de los que se devuelven los 9 deciles. Una sola pasada predice 1.024 pasos y los horizontes mas largos continuan desde la mediana. Ademas de los valores, el modelo acepta caracteristicas de calendario, pronosticos candidatos en forma cerrada con sus backtests en contexto y covariables conocidas en el futuro, cada una con una ranura de entrada y una comprobacion en contexto de su utilidad.

Se entreno desde cero con series sinteticas y series reales publicas: el corpus de preentrenamiento de GIFT-Eval (sin los datasets de fev-bench), los datasets univariantes publicos de Simons-Pretrain (sin los share-alike), tablas estadisticas publicas y de datos abiertos recopiladas para SeqFM, y un pequeno dataset privado del editor. El corpus no contiene datasets de GIFT-Eval (incluido el split de entrenamiento), fev-bench ni TIME, y cada fuente real anadida se comprobo frente a todas las ventanas evaluadas de los tres benchmarks. Algunas fuentes del corpus de preentrenamiento de GIFT-Eval tienen terminos share-alike o no comerciales, listados en `docs/DATA.md`.

## Capacidades

- Prediccion probabilistica zero-shot de series temporales: devuelve 9 cuantiles (deciles 0,1 a 0,9) para cualquier horizonte.
- Lectura de historiales de hasta 32.768 puntos y generacion de 1.024 pasos por pasada, con extension de horizontes largos desde la mediana.
- Integracion de caracteristicas de calendario cuando se proporcionan frecuencia y marcas temporales.
- Soporte de covariables conocidas en el futuro mediante `predict_with_covariates`.
- Manejo de valores faltantes marcados como NaN.
- Pronosticos candidatos en forma cerrada con backtests en contexto.
- Promediado del pronostico con el pronostico espejo de la serie negada y suelo en cero para series no negativas, como ajustes por defecto del pipeline.
- Autocast en bfloat16 sobre CUDA.
- No es un modelo de texto: no hay generacion de lenguaje, codigo ni tool calling.

## Casos de uso

- Planificacion de demanda en retail: se alimenta el historial de ventas de una referencia con frecuencia horaria o diaria y el modelo devuelve cuantiles para las proximas 48-1.024 horas, permitiendo calcular existencias de seguridad a partir de los deciles altos.
- Gestion de energia y prevision de carga: con marcas temporales y frecuencia horaria, el modelo usa las caracteristicas de calendario para capturar patrones estacionales y devolver bandas de prediccion utiles para programar reservas.
- Monitorizacion de infraestructura: series de latencia o uso de CPU con valores faltantes (NaN) se pronostican de forma zero-shot; los cuantiles permiten fijar umbrales de alerta con niveles de confianza explicitos.
- Planificacion financiera operativa: prevision de flujos de caja o volumetria de transacciones con horizontes largos, aprovechando la extension desde la mediana para horizontes superiores a 1.024 pasos.
- Prevision con eventos conocidos: `predict_with_covariates` permite incorporar festivos, promociones o mantenimientos planificados como covariables futuras, algo clave en planificacion de capacidad.
- Evaluacion rapida de series nuevas: al no requerir entrenamiento, sirve para obtener una linea base probabilistica en backtests internos antes de invertir en modelos especificos.
- Relleno y analisis de series multivariantes: aunque pronostica variable a variable, puede usarse para caracterizar la incertidumbre marginal de cada serie en cuadros de datos de estadistica publica.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, a fecha de 24 de diciembre de 2026:

| Benchmark | Metrica | SeqFM-25M | Posicion |
|---|---|---|---|
| GIFT-Eval (97 configuraciones) | CRPS / MASE (frente a Seasonal Naive) | 0.4622 / 0.6806 | 24 de 101 (por CRPS) |
| fev-bench (100 tareas) | SQL skill / MASE skill | 0.4787 / 0.3623 | 30 de 68 (por SQL skill) |
| TIME (98 tareas) | CRPS / MASE (frente a Seasonal Naive) | 0.5478 / 0.6492 | 25 de 51 (por CRPS) |

El codigo que reproduce estas cifras esta en la carpeta `eval/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 24,8 millones de parametros, en bfloat16 los pesos ocupan aproximadamente 50 MB, por lo que el consumo dominado por activaciones con historiales de 32.768 puntos deberia caber holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU CUDA con soporte de bfloat16 (el pipeline usa autocast en bfloat16 sobre CUDA); no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de pesos, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: paquete Python `seqfm` instalable desde `git+https://github.com/INIT-hr/SeqFM.git`, con `SeqFMPipeline.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento o licencia) para construir una comparativa fiable. Los unicos datos comparativos son las posiciones en los leaderboards GIFT-Eval, fev-bench y TIME indicadas en la seccion de benchmarks, que sitúan al modelo en la zona media de los rankings respectivos.

## Limitaciones y advertencias

- Los pronosticos son cuantiles del futuro de cada serie por separado: una serie multivariante se pronostica variable a variable y solo se leen covariables conocidas en el futuro (las covariables pasadas y estaticas no se usan).
- Como todo modelo zero-shot, puede fallar en series distintas a las de su entrenamiento; el autor recomienda validarlo en backtests propios antes de depender de el.
- Algunas fuentes del corpus de preentrenamiento de GIFT-Eval tienen terminos share-alike o no comerciales, detallados en `docs/DATA.md`; conviene revisarlas antes de un uso comercial aunque la licencia del modelo sea Apache-2.0.
- No se publican datos de cuantizacion ni de idiomas, y el modelo no tiene capacidades de texto.
- El repositorio ocupa 0,1 GB y el modelo no registra descargas en el momento de la consulta, lo que indica madurez temprana del ecosistema y poca validacion externa.
- Riesgo de alucinacion y sesgos: no se han documentado sesgos especificos; el riesgo principal es la extrapolacion incorrecta en dominios no representados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/init-grupa/SeqFM-25M
- Codigo: https://github.com/INIT-hr/SeqFM
- Documentacion de datos de entrenamiento: https://github.com/INIT-hr/SeqFM/blob/main/docs/DATA.md

# 0xdeadf1sh/nhits-metabonet

## Resumen

N-HiTS - MetaboNet es un modelo de series temporales especializado en la prediccion de glucosa en sangre para pacientes con diabetes tipo 1. Lo desarrolla el autor independiente 0xdeadf1sh como parte del zoo de modelos T1DMAI, y esta empaquetado en formato ExecuTorch con backend XNNPACK para su ejecucion en dispositivos Android a traves de la aplicacion T1DMDROID. El modelo pronostica la glucosa cada 5 minutos para los 120 minutos siguientes, en mg/dL, devolviendo una mediana y una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) construida con desplazamientos fijos por paso.

La arquitectura es N-HiTS (Neural Hierarchical Interpolation for Time Series), una red basada en MLPs con interpolacion jerarquica multiescala, entrenada sobre el split de entrenamiento de MetaboNet y DiaData. El modelo consume una ventana de contexto de 72 pasos de 5 minutos (6 horas) y se distribuye en dos variantes: una que recibe las dosis de insulina y carbohidratos posteriores al origen del pronostico, y otra causal que solo ve las dosis anteriores al origen.

Es relevante porque aborda un problema clinico concreto (prediccion glucemica a corto plazo) con un modelo ligero desplegable en movil, sin dependencia de servidores, y porque publica una evaluacion detallada en el leaderboard de MetaboNet con metricas de error, Clarke, DTS, CG-EGA, deteccion de excursiones y calibracion de bandas. El autor advierte explicitamente que es de uso exclusivamente de investigacion y que no es un dispositivo medico ni esta validado clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | N-HiTS (Neural Hierarchical Interpolation for Time Series), MLP con interpolacion jerarquica multiescala |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 72 pasos de 5 minutos (6 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK, mas descriptor JSON (`t1dm-zoo-1`) |

## Arquitectura y entrenamiento

N-HiTS es una arquitectura de pronostico de series temporales que combina bloques MLP con mecanismos de muestreo e interpolacion multiescala, lo que permite capturar patrones a distintas resoluciones temporales con un coste computacional bajo comparado con transformers. En este caso el modelo opera sobre ventanas de 72 pasos de 5 minutos y produce 24 pasos de salida (120 minutos), emitiendo una mediana y una banda de cuantiles colocada mediante offsets fijos por paso en lugar de una cabeza de cuantiles aprendida.

El entrenamiento se realizo sobre el split de entrenamiento de MetaboNet y sobre DiaData. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicable en este dominio). Se publican dos variantes: `zoo-nhits`, que recibe las dosis de insulina y carbohidratos posteriores al origen del pronostico, y `zoo-nhits-causal`, que solo ve las dosis anteriores al origen. El empaquetado en ExecuTorch con XNNPACK esta pensado para inferencia en Android.

## Capacidades

- Pronostico de glucosa en sangre cada 5 minutos hasta 120 minutos vista, en mg/dL.
- Salida probabilistica: mediana mas banda de cuantiles en niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95.
- Dos modos de entrada de dosis: con dosis futuras conocidas (insulina y carbohidratos) o causal (solo dosis pasadas).
- Deteccion de excursiones hipoglucemicas (por debajo de 70 mg/dL) e hiperglucemicas (por encima de 180 mg/dL) a partir de los bordes de la banda.
- Ejecucion en dispositivo movil Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues; es un modelo numerico de series temporales.

## Casos de uso

- Prediccion glucemica en aplicacion movil: el modelo se ejecuta en Android via ExecuTorch y ofrece pronosticos de 30 a 120 minutos sin conexion, adecuado para prototipos de investigacion en pacientes con diabetes tipo 1.
- Deteccion temprana de hipoglucemia: usando el borde q25 de la banda como alarma, el modelo alcanza una sensibilidad de 0.78 y un MCC de 0.49 a 30 minutos con dosis conocidas, lo que permite estudiar sistemas de aviso.
- Analisis retrospectivo de control glucemico: integrado en pipelines de investigacion que comparan estrategias de dosificacion, el modelo permite simular escenarios con y sin dosis futuras.
- Investigacion en páncreas artificial: como componente de pronostico en lazos cerrados simulados, evaluando el impacto de la incertidumbre (banda de cuantiles) en algoritmos de control.
- Benchmarking de modelos de series temporales en salud: el leaderboard de MetaboNet permite comparar N-HiTS con otras arquitecturas sobre las mismas metricas (RMSE, MARD, Clarke, DTS, CG-EGA).
- Educacion y prototipado: el formato ExecuTorch y el descriptor `t1dm-zoo-1` facilitan experimentar con despliegue en movil de modelos de pronostico sin infraestructura de servidor.
- Estudio de calibracion de bandas: la cobertura publicada (57.9% en la banda 25-75 nominal del 50% con dosis conocidas, 93.7% en la 5-95 nominal del 90%) sirve para investigar metodos de calibracion de intervalos.

## Benchmarks y rendimiento

Resultados publicados en la model card (horizonte de 30 minutos, mg/dL y porcentajes):

| Pronostico | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 17.8 | 12.2 | 9.2 | 89.5 | 99.0 | 89.2 | 99.7 |
| Insulina + carbohidratos, banda 25-75 | 12.2 | 5.4 | 3.9 | 95.4 | 99.5 | 95.3 | 99.8 |
| Solo insulina, mediana | 18.7 | 12.8 | 9.6 | 88.2 | 98.9 | 87.9 | 99.6 |
| Solo insulina, banda 25-75 | 13.1 | 6.0 | 4.3 | 94.6 | 99.4 | 94.5 | 99.8 |
| Solo carbohidratos, mediana | 22.8 | 16.1 | 12.3 | 82.0 | 98.3 | 81.8 | 99.1 |
| Sin dosis, mediana | 21.3 | 14.7 | 11.2 | 84.8 | 98.6 | 84.6 | 99.2 |
| Solo dosis pasadas, mediana | 20.7 | 14.4 | 11.0 | 85.2 | 98.3 | 84.9 | 99.4 |

Deteccion de excursiones a 30 minutos (banda 25-75, dosis conocidas): sensibilidad hipo 0.78, PPV 0.33, MCC 0.49; sensibilidad hiper 0.92, PPV 0.78, MCC 0.80.

Cobertura de bandas con dosis conocidas: 57.9% en la banda 25-75 (nominal 50%) y 93.7% en la 5-95 (nominal 90%); pinball 3.94.

A 60 minutos con dosis conocidas, la mediana obtiene RMSE 27.9, MAE 19.5, MARD 14.6%, Clarke A 76.6 y DTS A 76.3. La model card incluye tablas completas por horizonte y figuras adicionales (Clarke, DTS, CG-EGA, horizonte, deteccion, fiabilidad) en `metrics.json`. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- El modelo se distribuye en fp32 para ExecuTorch con backend XNNPACK, pensado para ejecucion en Android; el tamano del repo es de 0.0 GB, lo que sugiere un modelo muy pequeno.
- VRAM estimada: no disponible con precision, pero por el formato y el destino (movil) es un modelo de pocos MB, apto para CPU y GPU integradas.
- GPU recomendadas: no aplica; el despliegue objetivo es movil (Android) y CPU. En servidor puede ejecutarse en cualquier CPU moderna.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles de gama media.
- Opciones de despliegue: ExecuTorch con XNNPACK (formato oficial), integracion en T1DMDROID; no se publican pesos en otros formatos (GGUF, safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| N-HiTS - MetaboNet | N-HiTS para glucosa T1D | 72 pasos (6 h) | ExecuTorch `.pte` | MIT | Hugging Face |
| Otros modelos del zoo T1DMAI | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de pronostico glucemico en MetaboNet | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparacion con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no es un dispositivo medico, no esta validado clinicamente y nunca debe usarse para decisiones de tratamiento o dosificacion de insulina.
- Las bandas de cuantiles se generan con offsets fijos por paso, no con una cabeza de cuantiles aprendida; la cobertura publicada se desvia del nominal en algunos escenarios (46.4% en la banda 25-75 con solo carbohidratos frente al 50% nominal).
- La sensibilidad hipoglucemica es moderada (0.78 en el mejor caso a 30 minutos) y el PPV bajo (0.33), lo que implica falsos positivos frecuentes en un uso como alarma.
- El rendimiento decae con el horizonte: a 60 minutos el MARD sube al 14.6% y Clarke A baja a 76.6 con dosis conocidas.
- Depende de la disponibilidad de datos de CGM y de dosis; la variante causal pierde precision frente a la que conoce dosis futuras.
- Solo se publica en fp32 para ExecuTorch; no hay pesos en safetensors, GGUF ni otras cuantizaciones.
- Sin datos sobre sesgos por subpoblacion (edad, etnia, tipo de diabetes), composicion del dataset ni numero de tokens de entrenamiento.
- El modelo no procesa texto ni lenguaje; no aplican capacidades multilingues ni de agente.

## Enlaces

- Hugging Face: https://huggingface.co/0xdeadf1sh/nhits-metabonet
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicacion T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificacion del formato `t1dm-zoo-1`: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
- MetaboNet: https://metabo-net.org/

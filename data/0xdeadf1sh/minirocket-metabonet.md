# 0xdeadf1sh/minirocket-metabonet

## Resumen

MiniRocket-MetaboNet es un modelo de predicción de glucosa sanguínea para diabetes tipo 1 (T1DM) desarrollado por el usuario 0xdeadf1sh. No es un transformer: se trata de un pipeline clásico de machine learning que combina características de MiniRocket (random convolutional kernels) sobre seis horas de datos de glucosa, insulina y carbohidratos con una regresión ridge por cada paso de predicción. El modelo genera un pronóstico cada 5 minutos para los próximos 120 minutos en mg/dL, con una mediana y una banda de cuantiles (0,05; 0,1; 0,25; 0,5; 0,75; 0,9; 0,95).

El modelo se distribuye en formato ExecuTorch con backend XNNPACK en fp32, pensado para ejecución en dispositivos Android dentro del ecosistema T1DMDROID. Forma parte del zoo T1DMAI y utiliza el formato de descriptor `t1dm-zoo-1`. Se entrenó sobre el split de entrenamiento de MetaboNet y DiaData.

Es relevante porque ofrece una alternativa ligera y desplegable en móvil para la previsión de glucosa en un contexto de investigación, con métricas publicadas en el leaderboard en vivo de MetaboNet. No es un dispositivo médico ni está validado clínicamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniRocket (random convolutional kernels) + regresión ridge por paso |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 72 pasos de 5 minutos (6 horas) |
| Tipos de cuantización | fp32 (único formato distribuido) |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK; descriptor JSON `t1dm-zoo-1` |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clásico de extracción de características y regresión. Sobre una ventana de contexto de 72 pasos de 5 minutos (6 horas) de glucosa, insulina y carbohidratos, MiniRocket genera características mediante kernels convolucionales aleatorios. A esas características se añaden la última lectura de glucosa y las dosis binned, y se alimenta una regresión ridge independiente por cada paso de predicción. La salida es una mediana y una banda de cuantiles construida mediante offsets fijos por paso alrededor de la mediana.

Se entrenó sobre el split de entrenamiento de MetaboNet y DiaData. El modelo se distribuye en dos variantes: `zoo-minirocket`, que recibe dosis de insulina y carbohidratos dadas tras el origen del pronóstico, y `zoo-minirocket-causal`, que solo ve dosis anteriores al origen (las posteriores se ponen a cero). La evaluación se realiza en el leaderboard en vivo de MetaboNet con configuraciones de dosis dadas, solo insulina, solo carbohidratos, sin dosis y solo dosis pasadas.

## Capacidades

- Predicción de glucosa sanguínea cada 5 minutos para un horizonte de 120 minutos en mg/dL.
- Salida probabilística: mediana más banda de cuantiles en niveles 0,05; 0,1; 0,25; 0,5; 0,75; 0,9; 0,95.
- Detección de excursiones hipoglucémicas (por debajo de 70 mg/dL) e hiperglucémicas (por encima de 180 mg/dL) a partir de los bordes de la banda.
- Dos variantes de entrada según disponibilidad de dosis: dosis dadas tras el origen o solo dosis pasadas (causal).
- Ejecución en dispositivo Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo numérico de series temporales.

## Casos de uso

- Investigación en previsión de glucosa: el modelo sirve como baseline clásico reproducible para comparar con modelos deep learning en el leaderboard de MetaboNet, gracias a sus métricas publicadas por horizonte.
- Aplicaciones móviles de investigación en T1DM: al ejecutarse en Android con ExecuTorch, permite llevar la previsión a un teléfono sin conexión ni backend, útil en estudios de campo.
- Detección temprana de hipoglucemia: la banda q25 por debajo de 70 mg/dL actúa como alarma con sensibilidad de 0,58 y PPV de 0,35 a 30 minutos en la configuración insulina + carbohidratos, adecuada para investigación de alertas.
- Detección de hiperglucemia: la banda q75 por encima de 180 mg/dL alcanza sensibilidad de 0,90 y PPV de 0,76 a 30 minutos, útil para sistemas de aviso en estudios observacionales.
- Análisis retrospectivo de datos de CGM: el modelo puede generar pronósticos sobre registros históricos para estudiar la relación entre dosis, carbohidratos y trayectorias de glucosa.
- Evaluación de estrategias de dosificación en simulación: la variante causal permite estimar el efecto de decisiones pasadas sin filtrar información futura, útil en análisis contrafactuales de investigación.

## Benchmarks y rendimiento

Resultados a 30 minutos publicados en la model card (extracto; el resto por horizonte está en `metrics.json`):

| Pronóstico | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 20,8 | 14,5 | 11,2 | 85,0 | 97,8 | 84,7 | 99,4 |
| Insulina + carbohidratos, banda 25-75 | 14,1 | 6,4 | 4,7 | 93,9 | 99,0 | 93,7 | 99,7 |
| Solo insulina, mediana | 21,4 | 15,1 | 11,7 | 83,5 | 97,7 | 83,3 | 99,3 |
| Solo insulina, banda 25-75 | 14,7 | 6,8 | 5,0 | 93,1 | 98,9 | 93,0 | 99,7 |
| Solo carbohidratos, mediana | 22,5 | 16,0 | 12,5 | 81,8 | 97,5 | 81,6 | 99,1 |
| Solo carbohidratos, banda 25-75 | 15,6 | 7,4 | 5,6 | 92,2 | 98,8 | 92,0 | 99,6 |
| Sin dosis, mediana | 22,2 | 15,7 | 12,3 | 82,2 | 97,3 | 82,0 | 99,2 |
| Sin dosis, banda 25-75 | 15,4 | 7,2 | 5,4 | 92,6 | 98,8 | 92,4 | 99,7 |
| Solo dosis pasadas, mediana | 21,8 | 15,3 | 11,8 | 83,3 | 97,5 | 83,1 | 99,3 |
| Solo dosis pasadas, banda 25-75 | 14,8 | 6,8 | 5,0 | 93,3 | 98,9 | 93,1 | 99,7 |

Detección de excursiones a 30 minutos (banda 25-75, configuración insulina + carbohidratos): sensibilidad hipo 0,58, PPV hipo 0,35, MCC hipo 0,43; sensibilidad hiper 0,90, PPV hiper 0,76, MCC hiper 0,78. Cobertura de bandas: 56,1 % para la nominal del 50 % y 92,7 % para la nominal del 90 %.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye en fp32 para ExecuTorch/XNNPACK y está pensado para ejecución en CPU móvil, no en GPU.
- GPU recomendadas: no aplica para el despliegue previsto; no se han publicado requisitos de GPU.
- Cabe en hardware de consumo: sí, está diseñado para ejecutarse en Android mediante ExecuTorch.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato `.pte`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El modelo se evalúa en el leaderboard en vivo de MetaboNet, donde puede compararse con otras entradas del mismo benchmark, pero no se proporcionan aquí datos de modelos alternativos concretos.

## Limitaciones y advertencias

- Uso exclusivo en investigación: no es un dispositivo médico, no está validado clínicamente y nunca debe usarse para decisiones de tratamiento o dosificación de insulina.
- La sensibilidad de detección de hipoglucemia es baja con la mediana (0,20) y moderada con la banda (0,58), con PPV de 0,35: riesgo alto de falsos positivos y falsos negativos en alarmas.
- La cobertura de la banda del 50 % es del 56,1 %, superior a la nominal, lo que indica bandas ligeramente conservadoras en ese nivel.
- El contexto está limitado a 72 pasos de 5 minutos (6 horas); no maneja secuencias más largas.
- El rendimiento depende de la calidad y disponibilidad de datos de insulina y carbohidratos; la variante causal pierde información de dosis futuras.
- Licencia MIT permite uso comercial, pero la advertencia de uso exclusivo en investigación prevalece para cualquier aplicación clínica.
- No se dispone de información sobre sesgos poblacionales, composición demográfica del dataset ni validación externa fuera de MetaboNet y DiaData.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/minirocket-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Repositorio T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato de descriptor: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md

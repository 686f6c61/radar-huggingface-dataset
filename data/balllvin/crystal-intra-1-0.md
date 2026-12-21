# balllvin/crystal-intra-1.0

## Resumen

Crystal Intra 1.0 es un modelo de series temporales financieras desarrollado por el usuario balllvin, diseñado para generar previsiones intradía de retornos y volatilidad sobre instrumentos cotizados (ETFs como SPY y otros). Deriva del modelo base mistralai/Timestral-5M, un transformer ligero de 5 millones de parámetros orientado a forecasting temporal, y se distribuye principalmente en formato ONNX para inferencia con onnxruntime. Con aproximadamente 9 millones de parámetros totales y un tamaño de repositorio de 0,1 GB, está pensado para ejecutarse en entornos de baja latencia y recursos limitados.

El modelo produce, cada cinco minutos de sesión bursátil, 77 previsiones a lo largo de una jornada completa: retorno acumulado del día, distribución del retorno de la próxima hora y cierre proyectado, junto con estimaciones de volatilidad realizada en cada horizonte. La versión 1.0 se presenta como lanzamiento de investigación, con métricas publicadas sobre 24 instrumentos nuevos y experimentos de comparación emparejada frente a líneas base.

Su relevancia actual radica en que demuestra un enfoque de forecasting intradía con actualizaciones incrementales y calibración de intervalos de confianza, aunque los propios resultados del autor muestran una precisión direccional cercana al azar (51,29 % a cinco minutos) y pérdidas netas en el experimento de entrada larga retardada. Es, por tanto, un modelo útil como base de investigación y para estudiar calibración probabilística, no como sistema de trading operativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de mistralai/Timestral-5M) |
| Parámetros totales | 9.010.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (distribución en ONNX y safetensors) |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | mistral-modified-mit (etiquetada como "other" en el Hub) |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Timestral-5M, un transformer de escala reducida especializado en forecasting de series temporales, y lo adapta al dominio financiero intradía. La arquitectura procesa secuencias de barras de cinco minutos junto con contexto de mercado (barras sincronizadas de SPY) y resúmenes explícitos de retornos previos (momentum), generando distribuciones predictivas para múltiples horizontes: 5, 15, 30 y 60 minutos, además del cierre de sesión. La salida incluye mediana y cuantiles que permiten construir intervalos de confianza, así como estimaciones de volatilidad realizada (RMS).

El entrenamiento se apoya en un panel de datos intradía con más de 200.000 orígenes de previsión por horizonte en el conjunto de evaluación de 24 instrumentos nuevos, y paneles adicionales de 16 y 65 instrumentos para comparaciones emparejadas. La función de pérdida empleada es pinball loss (pérdida de cuantiles), adecuada para modelos probabilísticos. El autor documenta experimentos de ablación de entradas (eliminación de momentum, de contexto de mercado y uso de una sola sesión de historial) con pesos congelados, mostrando que el historial largo reduce el error de volatilidad y mejora la distribución de retornos a una hora, aunque el efecto sobre la dirección a cinco minutos es pequeño. No se detalla en la información disponible el volumen exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo numérico de forecasting.

## Capacidades

- Generación de previsiones probabilísticas de retornos financieros intradía en múltiples horizontes (5, 15, 30 y 60 minutos, y cierre de sesión).
- Estimación de volatilidad realizada (RMS) por horizonte.
- Producción de intervalos de confianza calibrados (cobertura del 90 % reportada entre 88,63 % y 90,15 % según horizonte).
- Actualización incremental: cada barra de cinco minutos completada refresca las previsiones del día.
- Procesamiento de contexto de mercado mediante barras sincronizadas de SPY.
- Uso de resúmenes explícitos de momentum y retornos previos como entradas.
- Inferencia en ONNX Runtime, orientada a despliegue ligero y baja latencia.
- No dispone de soporte de tool calling, agentes, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje general.

## Casos de uso

- Investigación en calibración probabilística: el modelo permite estudiar la relación entre intervalos de confianza y resultados observados en datos intradía, gracias a sus métricas de cobertura del 90 % publicadas por horizonte.
- Evaluación de modelos de forecasting financiero: sirve como línea base reproducible (con panel de benchmarks público) para comparar nuevas arquitecturas de predicción intradía.
- Monitorización de riesgo intradía: las estimaciones de volatilidad realizada por horizonte pueden integrarse en paneles de control para detectar regímenes de alta volatilidad durante la sesión.
- Análisis de sensibilidad a entradas: los experimentos de ablación documentados (momentum, contexto de mercado, historial) permiten estudiar qué señales aportan valor predictivo en distintos instrumentos.
- Generación de escenarios para simulación: las distribuciones predictivas del retorno de la próxima hora y del cierre pueden alimentar simulaciones de cartera o pruebas de estrés.
- Despliegue en entornos de recursos limitados: con 9 millones de parámetros y formato ONNX, puede ejecutarse en CPU o GPUs modestas para prototipos y demos interactivas (el autor publica un replay HTML offline).
- Educación y divulgación: el replay interactivo de sesiones completas con previsiones actualizadas cada cinco minutos facilita explicar conceptos de forecasting probabilístico y calibración.

## Benchmarks y rendimiento

Precisión a corto plazo en los 24 instrumentos nuevos (errores en log basis points):

| Horizonte | Previsiones | MAE mediana | MAE sin cambio | Dirección | Siempre alcista | Cobertura 90 % |
|---|---:|---:|---:|---:|---:|---:|
| 5 min | 207.663 | 12,186 | 12,188 | 51,29 % | 49,92 % | 89,47 % |
| 15 min | 202.245 | 20,506 | 20,503 | 50,65 % | 49,94 % | 89,92 % |
| 30 min | 194.118 | 28,253 | 28,254 | 50,46 % | 49,72 % | 89,70 % |
| 60 min | 177.864 | 38,556 | 38,544 | 50,01 % | 49,43 % | 90,15 % |
| Hasta cierre | 207.652 | 63,267 | 63,142 | 49,48 % | 47,62 % | 88,63 % |

Comparaciones emparejadas frente a líneas base (pérdida y MAE de volatilidad):

| Panel | Par | Orígenes | Pérdida 1.0 | Pérdida par | Cambio, IC 95 % | Vol MAE 1.0 | Vol MAE par |
|---|---|---:|---:|---:|---:|---:|---:|
| Nuevos 24 | Alpha | 172.448 | 18,5743 | 18,6148 | [-0,0655, -0,0183] | 9,613 | 9,782 |
| Nuevos 24 | Beta | 172.448 | 18,5743 | 18,5973 | [-0,0471, +0,0019] | 9,613 | 9,815 |
| Adicionales 16 | Alpha | 38.694 | 18,2353 | 18,2608 | [-0,0492, -0,0014] | 9,563 | 9,699 |
| Adicionales 16 | Beta | 38.694 | 18,2353 | 18,2461 | [-0,0345, +0,0154] | 9,563 | 9,711 |
| Originales 65 | Alpha | 160.072 | 17,4737 | 17,4978 | [-0,0498, +0,0003] | 8,962 | 9,083 |
| Originales 65 | Beta | 160.072 | 17,4737 | 17,4924 | [-0,0405, +0,0048] | 8,962 | 9,144 |
| Originales 65 | Perf / Vol | 2.046 | 17,7849 | 18,5819 | [-1,0080, -0,5867] | 8,963 | 10,762 |

Mejora por actualización incremental (204.944 pares adyacentes): el MAE de la estimación previa del cierre fue de 63,899 bp frente a 62,456 bp de la actualización, con intervalo emparejado del 95 % de [-1,5503, -1,3359] bp; el 53,6 % de las actualizaciones individuales mejoraron.

Precisión direccional por tamaño de movimiento (exploratorio, resultados no nulos):

| Mediana absoluta / RMS | Resultados | Dirección correcta | IC 95 % |
|---|---:|---:|---:|
| Menos del 1 % | 80.088 | 50,30 % | 49,96 % a 50,61 % |
| 1 % a menos de 2 % | 47.297 | 51,16 % | 50,77 % a 51,57 % |
| 2 % a menos de 5 % | 73.006 | 52,45 % | 51,92 % a 53,01 % |
| 5 % o más | 834 | 52,40 % | 47,47 % a 56,02 % |

Ablación de entradas (33.752 ventanas de una hora emparejadas):

| Entrada | MAE 5 min | Dirección 5 min | Pérdida de retorno | MAE volatilidad |
|---|---:|---:|---:|---:|
| Completa | 12,3593 | 51,24 % | 19,1762 | 9,9582 |
| Sin momentum | 12,3594 | 51,03 % | 19,1768 | 9,9584 |
| Sin mercado | 12,3608 | 51,26 % | 19,1946 | 9,9825 |
| Una sesión | 12,3597 | 51,15 % | 19,1902 | 10,0655 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 9 millones de parámetros en FP32 el peso ocupa aproximadamente 36 MB, y en cuantizaciones de 8 o 4 bits sería aún menor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo es ejecutable en CPU dado su tamaño (0,1 GB de repositorio).
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en hardware integrado.
- Opciones de despliegue: ONNX Runtime (librería declarada en el Hub), safetensors para carga con frameworks compatibles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Intra 1.0 | 9,01 M | no disponible | Forecasting intradía probabilístico (ONNX) | mistral-modified-mit | Hugging Face (67 descargas) |
| mistralai/Timestral-5M | ~5 M | no disponible | Forecasting de series temporales (base) | no disponible en la información | Hugging Face |
| Líneas base Alpha y Beta (internas del autor) | no disponible | no disponible | Forecasting intradía | no disponible | No públicas como modelos |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos públicos de forecasting intradía (por ejemplo, arquitecturas tipo PatchTST, TimesNet o N-BEATS), por lo que la comparativa se limita al modelo base y a las líneas base internas reportadas por el autor.

## Limitaciones y advertencias

- Precisión direccional débil: 51,29 % a cinco minutos y 49,48 % hasta el cierre, muy cercana al azar; el propio autor indica que las llamadas de trading están desactivadas.
- El experimento de entrada larga retardada produjo -22,82 bp por operación simulada tras costes en 55 entradas; no se reclaman beneficios en vivo.
- Los errores de cinco minutos son prácticamente idénticos a la línea base "sin cambio" (12,186 frente a 12,188), lo que sugiere escaso valor predictivo a ese horizonte.
- Las previsiones se solapan temporalmente, por lo que las métricas agregadas no son independientes.
- Los resultados por tamaño de movimiento son exploratorios y se examinaron después de puntuar; no participaron en la selección del modelo.
- El replay publicado no simula latencia del proveedor de datos, por lo que los resultados en producción podrían degradarse.
- Licencia "mistral-modified-mit" con etiqueta "other": es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Modelo de investigación con 67 descargas y 0 likes; sin validación externa conocida.
- No se documentan sesgos, idiomas ni comportamiento fuera del dominio financiero intradía; no debe usarse como modelo de lenguaje general.
- Riesgo de sobreajuste a los instrumentos y al periodo de entrenamiento; la generalización a otros mercados no está demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-intra-1.0
- Dataset de benchmarks: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Vídeo de actualizaciones: https://huggingface.co/balllvin/crystal-intra-1.0/resolve/main/assets/updates.mp4
- Replay interactivo HTML: https://huggingface.co/balllvin/crystal-intra-1.0/resolve/main/assets/Crystal.html?download=true
- Modelo base: https://huggingface.co/mistralai/Timestral-5M

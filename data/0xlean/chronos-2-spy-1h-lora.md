# 0xlean/chronos-2-spy-1h-lora

## Resumen

Chronos-2 SPY 1h LoRA es un adaptador PEFT de tipo LoRA para el modelo fundacional de series temporales Amazon Chronos-2, ajustado por el autor independiente 0xlean sobre retornos logarítmicos horarios del ETF SPY (S&P 500). El adaptador se ha entrenado sobre 3.451 ventanas de datos comprendidas entre 2016 y 2023, con validación en 251 ventanas de 2024, y se ha evaluado sobre 3.374 orígenes retrospectivos de pronóstico entre el 2 de enero de 2025 y el 3 de diciembre de 2026. El objetivo del ajuste es mejorar la calibración de los intervalos de predicción probabilística en un horizonte corto de siete barras horarias.

El adaptador añade 1.206.912 parámetros entrenables (rango 8, alpha 16, dropout 0.05) sobre las proyecciones de query, key, value y output, además de la cabeza de patch de salida del transformer. Con un contexto de 256 barras y un horizonte de 7 barras, el ajuste incrementa la correlación de Spearman entre el ancho del intervalo (q90 − q10) y el retorno absoluto de la siguiente barra de 0.3467 a 0.3789. Sin embargo, la precisión direccional a una barra baja ligeramente (de 51.57% a 51.24%) y la referencia de retorno cero mantiene el menor error absoluto medio en ambos horizontes evaluados.

El modelo es relevante como caso de estudio metodológico: demuestra que un ajuste LoRA ligero (71,84 segundos de entrenamiento en Apple MPS) puede mejorar una propiedad concreta de calibración (ranking de anchos de intervalo) sin mejorar la precisión puntual ni la dirección. La model card es explícita sobre las limitaciones: los resultados son retrospectivos, sobre un único bloque histórico, con un solo adaptador ajustado y sin validación prospectiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer fundacional de series temporales (Amazon Chronos-2) con adaptador PEFT LoRA |
| Parámetros totales | No disponible (el adaptador LoRA contiene 1.206.912 parámetros entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 barras horarias de entrada; horizonte de predicción de 7 barras |
| Tipos de cuantización | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Amazon Chronos-2, un modelo fundacional para pronóstico probabilístico de series temporales. El ajuste LoRA (rango 8, alpha 16, dropout 0.05) se inserta en las proyecciones de query, key, value y output del mecanismo de atención, además de la cabeza de patch de salida. El entrenamiento se realizó sobre 3.451 ventanas de barras horarias de SPY entre 2016 y 2023, con validación sobre 251 ventanas de 2024; el paso 300 se seleccionó por pérdida de validación. La ejecución de referencia usó 300 pasos, batch de 32, optimizador AdamW con tasa de aprendizaje 3e-5, backend Apple MPS y 71,84 segundos de entrenamiento.

Las covariables históricas incluidas son volumen, rango, desviación respecto al VWAP, volatilidad trailing y slot de sesión. Solo el slot de sesión y los indicadores de barra de apertura se suministran como covariables futuras. La evaluación se realizó con `cross_learning=False` sobre 3.374 orígenes rodantes, con un split cronológico. La model card advierte que no se auditó de forma independiente el solapamiento entre el preentrenamiento del modelo base y las fechas de evaluación. El código de ajuste original usa covariables de reloj futuro rellenadas con ceros, mientras que el evaluador suministra los valores de calendario.

## Capacidades

- Pronóstico probabilístico de series temporales: genera cuantiles (por ejemplo, q10, q50, q90) para horizontes de hasta 7 barras horarias.
- Pronóstico multivariante con covariables: acepta covariables históricas (volumen, rango, VWAP, volatilidad, slot de sesión) y futuras (slot de sesión, indicador de apertura).
- Estimación de incertidumbre: produce intervalos de predicción cuyo ancho se correlaciona con la magnitud del movimiento futuro (Spearman 0.3789 tras el ajuste).
- Evaluación de reglas de riesgo: el repositorio incluye un script que simula reglas de exposición basadas en los cuantiles pronosticados.
- Ejecución en CPU y Apple Silicon: compatible con backends CPU y MPS mediante la librería `chronos`.
- No soporta generación de texto, código, visión, tool calling ni razonamiento multi-paso; es un modelo puramente numérico.

## Casos de uso

- Investigación sobre calibración de intervalos en finanzas: el adaptador sirve para estudiar si el ancho del intervalo pronosticado ordena correctamente la magnitud de los movimientos futuros, con métricas reproducibles (Spearman, cobertura, MAE) sobre un CSV de barras horarias.
- Evaluación de reglas de exposición basadas en cuantiles: el script incluido simula reglas de riesgo que ajustan la exposición según los cuantiles pronosticados, con costes de transacción de 1 y 10 puntos básicos por lado.
- Reproducción de experimentos de ajuste fino con LoRA en series temporales: el repositorio permite reentrenar el adaptador (`--device mps`) o reproducir la evaluación (`--adapter .`) con el mismo CSV y verificar la coincidencia de métricas.
- Docencia y formación en pronóstico probabilístico: el ejemplo mínimo de carga del pipeline devuelve tres cuantiles para siete pasos sintéticos, útil para ilustrar el flujo completo de inferencia con Chronos-2.
- Benchmark de infraestructura de inferencia en Apple Silicon: el adaptador y el script permiten medir latencia y reproducibilidad entre backends CPU y MPS sobre el mismo conjunto de datos.
- Auditoría de riesgos de sobreajuste en finanzas: la comparación explícita contra la referencia de retorno cero (MAE 22.78 bps frente a 22.82 bps con LoRA) permite estudiar cuándo un ajuste fino no aporta valor predictivo y documentarlo.

## Benchmarks y rendimiento

| Métrica de pronóstico | Chronos-2 zero-shot | Chronos-2 + LoRA | Retorno cero |
|---|---:|---:|---:|
| Precisión de signo a una barra | 51.57% | 51.24% | — |
| MAE de retorno a una barra | 22.85 bps | 22.82 bps | **22.78 bps** |
| MAE de retorno a siete barras | 71.54 bps | 71.38 bps | **70.76 bps** |
| Cobertura del intervalo central del 80% a una barra | 78.72% | 78.30% | — |
| Correlación de Spearman, ancho de intervalo vs. retorno absoluto a una barra | 0.3467 | **0.3789** | — |

En la simulación de trading con costes de 1 y 10 puntos básicos por lado, la regla de riesgo con LoRA obtuvo un retorno acumulado del 3,33% y −5,30% respectivamente, frente al 4,15% y −7,50% de la regla zero-shot. La estrategia de comprar y mantener rindió un 26,64% y un 26,55% en los mismos escenarios. El archivo `results/metrics.json` incluye además reglas direccionales, Sharpe, drawdown y recuentos de rotación.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el adaptador LoRA ocupa 1.206.912 parámetros y el modelo base Chronos-2 no publica requisitos de VRAM en la información disponible.
- GPU recomendadas: no disponible; la ejecución de referencia se realizó en Apple MPS (Apple Silicon) y existe un replay verificado en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del adaptador y la naturaleza del modelo base, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `chronos` (Python 3.12) con `Chronos2Pipeline.from_pretrained`; backends CPU, MPS y `--device auto` en el script de evaluación.
- Latencia y throughput: no disponible; el entrenamiento de referencia tardó 71,84 segundos en Apple MPS, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chronos-2 SPY 1h LoRA (este) | Adaptador de 1,2 M sobre base | 256 barras / horizonte 7 | LoRA sobre Chronos-2 para SPY horario | Apache 2.0 | Hugging Face |
| Amazon Chronos-2 (base) | No disponible | No disponible | Fundacional de series temporales, zero-shot | No disponible en la información | Hugging Face |
| Referencia de retorno cero | 0 | No aplica | Baseline trivial (predecir 0) | No aplica | No aplica |

No se dispone de datos de otros adaptadores LoRA comparables sobre Chronos-2 para SPY en la información proporcionada. La comparativa más relevante es contra el modelo base zero-shot y contra la referencia de retorno cero, incluida en la propia model card.

## Limitaciones y advertencias

- Resultados retrospectivos sobre un único bloque histórico (2025-01-02 a 2026-12-03), con un solo adaptador ajustado y sin validación prospectiva.
- La precisión direccional a una barra empeora ligeramente con el ajuste (51.57% → 51.24%), y la referencia de retorno cero mantiene el menor MAE en ambos horizontes.
- La cobertura del intervalo central del 80% se aleja del objetivo tras el ajuste (78.30% frente a 78.72%).
- No se auditó de forma independiente el solapamiento entre el preentrenamiento de Chronos-2 y las fechas de evaluación, lo que puede introducir fuga de información.
- Las sumas de cuantiles marginales en la regla de riesgo simulada son heurísticas para el cálculo de exposición, no estimaciones rigurosas de la distribución conjunta.
- El dataset de mercado bruto no se incluye en el repositorio; la reproducibilidad exacta depende del snapshot de entrada y del backend numérico.
- El código de ajuste original usa covariables de reloj futuro rellenadas con ceros, mientras que el evaluador suministra los valores de calendario, lo que puede generar discrepancias.
- La simulación de trading no constituye asesoramiento financiero ni evidencia de rentabilidad futura.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Chronos-2 debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xlean/chronos-2-spy-1h-lora
- Modelo base: https://huggingface.co/amazon/chronos-2
- Revisión del modelo base fijada: https://huggingface.co/amazon/chronos-2/tree/29ec3766d36d6f73f0696f85560a422f50e8498c
- Pesos del adaptador: https://huggingface.co/0xlean/chronos-2-spy-1h-lora/blob/main/adapter_model.safetensors
- Script de entrenamiento y evaluación: https://huggingface.co/0xlean/chronos-2-spy-1h-lora/blob/main/code/train_evaluate.py
- Resultados legibles por máquina: https://huggingface.co/0xlean/chronos-2-spy-1h-lora/blob/main/results/metrics.json
- Informe técnico en español (PDF): https://huggingface.co/0xlean/chronos-2-spy-1h-lora/blob/main/docs/chronos-2-spy-informe-tecnico.pdf
- Paper de referencia (arXiv:2510.15821): https://arxiv.org/abs/2510.15821

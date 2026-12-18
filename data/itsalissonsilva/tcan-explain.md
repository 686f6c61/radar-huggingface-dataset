# itsalissonsilva/TCAN-Explain

## Resumen

TCAN-Explain es un modelo de investigación para pronóstico probabilístico de series temporales desarrollado por el usuario de Hugging Face itsalissonsilva. Su propuesta consiste en aplicar atención sobre una red convolucional temporal causal (TCN) para, por un lado, mejorar las predicciones cuantílicas (0,1, 0,5 y 0,9) y, por otro, identificar qué partes del historial de entrada influyen en cada paso de pronóstico mediante pesos de atención inspeccionables. La arquitectura combina un TCN causal con una consulta aprendida por paso de predicción, un readout separado y sin embeddings posicionales explícitos.

El interés del proyecto es metodológico más que de rendimiento: se trata de un resultado negativo documentado con rigor. En el piloto sintético, con tres semillas (17, 29 y 43), la variante con atención obtuvo una pérdida pinball de validación de 0,27821, 0,27672 y 0,27926, frente a 0,25680, 0,25116 y 0,25249 del TCN simple; es decir, la atención empeoró el pronóstico en todas las semillas. En el seguimiento sobre ETTh1, el candidato con atención igualado en capacidad quedó por detrás de ModernTCN congelado y de las líneas base estacionales, y las pruebas de borrado guiadas por atención no mejoraron el control de explicación.

El repositorio incluye el checkpoint y el script de entrenamiento del piloto sintético en la raíz, y los checkpoints de ETTh1, el script de entrenamiento y los resultados por semilla en el subdirectorio `etth1_followup/`. El tamaño del repositorio figura como 0.0 GB y no se proporcionan parámetros totales ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN causal con atención (consulta aprendida por paso de pronóstico, readout separado, sin embeddings posicionales explícitos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional temporal causal (TCN) sobre la que se añade un mecanismo de atención: para cada paso de pronóstico se aprende una consulta que lee las representaciones del TCN, con un readout independiente y sin embeddings posicionales explícitos. La salida son los cuantiles 0,1, 0,5 y 0,9 de cada paso, siendo el cuantil 0,5 el pronóstico mediano. El objetivo de entrenamiento es la pérdida pinball, adecuada para regresión cuantílica.

El entrenamiento se documenta en dos fases. El piloto sintético se ejecutó con tres semillas (17, 29 y 43) y comparó la variante con atención frente a un TCN simple. El seguimiento sobre ETTh1 se congeló por separado, con tres semillas, particiones cronológicas, escalado ajustado solo con datos de entrenamiento, controles puntuales simples y ModernTCN congelado como referencia. No se indican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Pronóstico probabilístico de series temporales: devuelve los cuantiles 0,1, 0,5 y 0,9 para cada paso de predicción.
- Pronóstico puntual mediante el cuantil 0,5 (mediana).
- Inspección de pesos de atención por paso de pronóstico para analizar qué segmentos del historial influyen en la predicción.
- Evaluación de fidelidad de explicaciones mediante pruebas de borrado (deletion tests) en el seguimiento de ETTh1.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Investigación sobre explicabilidad en pronóstico de series temporales: el modelo sirve como banco de pruebas para estudiar si los pesos de atención sobre un TCN identifican el historial del que depende realmente el pronóstico, usando las pruebas de borrado incluidas en el seguimiento de ETTh1.
- Reproducción de resultados negativos: el repositorio permite replicar el piloto sintético con las semillas 17, 29 y 43 y verificar que la atención empeora la pérdida pinball frente al TCN simple, útil como referencia en revisiones metodológicas.
- Diseño de líneas base para nuevos mecanismos de atención en series temporales: los scripts de entrenamiento y los resultados por semilla permiten construir comparaciones controladas por capacidad contra ModernTCN congelado.
- Evaluación de métricas de fidelidad de explicaciones: el flujo de deletion tests sobre ETTh1 puede reutilizarse para medir si una explicación basada en atención supera a un control de explicación.
- Docencia y formación en pronóstico cuantílico: el modelo ilustra el uso de la pérdida pinball para obtener intervalos de predicción (cuantiles 0,1 y 0,9) con una arquitectura convolucional causal.
- Estudio de particiones cronológicas y escalado sin fuga de datos: el seguimiento de ETTh1 documenta un protocolo con escalado ajustado solo en entrenamiento, reutilizable como plantilla de evaluación rigurosa.

## Benchmarks y rendimiento

Resultados del piloto sintético (pérdida pinball de validación, menor es mejor):

| Semilla | TCN con atención | TCN simple |
|---|---|---|
| 17 | 0,27821 | 0,25680 |
| 29 | 0,27672 | 0,25116 |
| 43 | 0,27926 | 0,25249 |

Ambas variantes superaron las líneas base puntuales agregadas simples, pero el TCN simple obtuvo menor pérdida pinball en las tres semillas. En el seguimiento de ETTh1, el candidato con atención igualado en capacidad quedó por detrás de ModernTCN congelado y de las líneas base estacionales, y la eliminación guiada por atención no mejoró el control de explicación. No se publican números concretos de ETTh1 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indican parámetros totales ni tamaño de pesos; el tamaño del repositorio figura como 0.0 GB).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye scripts de entrenamiento en Python y checkpoints en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TCAN-Explain | TCN causal con atención | no disponible | no disponible | Pérdida pinball de validación 0,27672–0,27926 (piloto sintético); por detrás de ModernTCN en ETTh1 | Apache 2.0 | Hugging Face |
| TCN simple (línea base del propio autor) | TCN causal | no disponible | no disponible | Pérdida pinball de validación 0,25116–0,25680 (piloto sintético) | no disponible | Incluido en el mismo repositorio |
| ModernTCN (congelado, referencia del autor) | TCN moderno | no disponible | no disponible | Superior a TCAN-Explain en ETTh1 según el autor | no disponible | Referencia externa citada en la model card |

## Limitaciones y advertencias

- Resultado negativo: la atención no mejora el pronóstico frente al TCN simple en ninguna de las tres semillas del piloto sintético.
- En ETTh1, el candidato con atención igualado en capacidad queda por detrás de ModernTCN congelado y de las líneas base estacionales.
- Las explicaciones basadas en atención no superan el control de explicación en las pruebas de borrado; no deben interpretarse como explicaciones fiables del pronóstico.
- El autor indica que cualquier selección adicional de arquitectura requiere una nueva partición de test, ya que la partición inspeccionada ya se ha utilizado para comparar.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo no está validado para producción y su rendimiento es inferior a las líneas base.
- No se proporcionan parámetros totales, contexto, requisitos de hardware ni datos de benchmarks sobre ETTh1, lo que impide dimensionar su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/itsalissonsilva/TCAN-Explain
- Subdirectorio de seguimiento ETTh1: https://huggingface.co/itsalissonsilva/TCAN-Explain/tree/main/etth1_followup

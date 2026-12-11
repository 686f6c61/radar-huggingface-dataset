# ikimyaii/Mamba-1.3B-semi-structured-ELSA-30pct

## Resumen

Mamba-1.3B-semi-structured-ELSA-30pct es un modelo de lenguaje derivado de fla-hub/mamba-1.3B-100B al que se le ha aplicado una poda semi-estructurada del 30 % mediante ELSA, el código oficial asociado al paper arXiv:2510.01650. Lo publica el usuario ikimyaii como modelo de referencia (baseline) para su familia de modelos EHWS. No es un modelo entrenado desde cero, sino un checkpoint podado del modelo base, con los pesos originales conservados solo en las posiciones seleccionadas por el algoritmo ADMM de ELSA.

La arquitectura subyacente es Mamba, un modelo de espacio de estados (SSM) selectivo, no un transformer. El checkpoint tiene 1.334.740.992 parámetros reales según los safetensors, y el repositorio ocupa 5,3 GB. La poda afecta a las capas lineales internas de cada bloque (`in_proj`, `x_proj`, `out_proj`), mientras que `dt_proj`, `conv1d`, `A_log`, `D`, los embeddings y `lm_head` permanecen densos.

Su relevancia es metodológica: demuestra que se puede aplicar una poda semi-estructurada por filas (cada fila conserva exactamente el mismo número de pesos no nulos, el 70 % superior) sobre un SSM con un coste de cómputo de 6 horas en una única A100 de 40 GB, y publica la perplejidad resultante en WikiText-2 y C4 como referencia para comparar con los modelos EHWS del mismo autor. La sparsity medida sobre los pesos finales es de 0,2938.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo), basada en fla-hub/mamba-1.3B-100B |
| Parametros totales | 1.334.740.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Poda | Semi-estructurada, 30 % (sparsity medida 0,2938) |
| Modelo base | fla-hub/mamba-1.3B-100B |

## Arquitectura y entrenamiento

El modelo base es Mamba-1.3B-100B de fla-hub, un SSM selectivo de 1,3 mil millones de parámetros entrenado sobre 100.000 millones de tokens. Mamba sustituye la atención por una recurrencia selectiva con parámetros dependientes de la entrada, lo que da complejidad lineal en la longitud de secuencia. Sobre ese checkpoint se aplica ELSA: un procedimiento de poda basado en ADMM que alterna pasos de optimización de los pesos con proyecciones de sparsity.

La configuración de poda es la del run de referencia de ELSA sobre HGRN-1.3B al 80 %, sin cambios: 4096 pasos ADMM, paso z cada 32 pasos, batch 1 con 8 acumulaciones, learning rate 2e-4, lambda 0,01, precisión bf16 y 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizador del propio modelo, semilla 0. La proyección es por filas (`--admm_comparison_group=row`), de modo que cada fila de cada capa podada conserva el mismo número de pesos no nulos; el autor indica que esta opción no está reportada en el paper de ELSA y que añadió el código necesario. El run completo tardó 6,00 horas en una A100 de 40 GB. No hay indicios de RLHF, DPO ni fine-tuning posterior a la poda.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Mamba-1.3B-100B.
- Modelado de lenguaje y cálculo de perplejidad; es la métrica con la que se evalúa el checkpoint.
- Procesamiento de secuencias largas con coste lineal, gracias a la arquitectura SSM del modelo base (longitud de contexto concreta no disponible).
- Inferencia con `AutoModelForCausalLM.from_pretrained(...)` tras instalar `flash-linear-attention` (`import fla`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Referencia de investigación en poda de SSM: sirve como baseline para comparar la perplejidad de los modelos EHWS del mismo autor frente a una poda semi-estructurada estándar al 30 %.
- Estudio de sparsity semi-estructurada por filas: al tener todas las filas el mismo número de no nulos en las 192 capas podadas, permite medir el equilibrio de carga por fila en kernels dispersos.
- Evaluación de la degradación por poda: comparar la perplejidad densa (10,03 en WikiText-2, 14,12 en C4) con la podada (13,47 y 15,84) para cuantificar el coste de eliminar el 30 % de los pesos.
- Reproducibilidad de experimentos: el autor documenta todos los hiperparámetros y el tiempo de ejecución, lo que facilita replicar el pipeline ELSA sobre otros checkpoints Mamba.
- Inferencia de bajo coste en entornos con restricciones de memoria: al reducir el número de pesos no nulos en las capas lineales, el checkpoint puede interesar en despliegues donde el ahorro de memoria prima sobre la calidad.
- Base para experimentos de recuperación (fine-tuning tras poda): punto de partida para estudiar si un ajuste posterior recupera parte de la perplejidad perdida.

## Benchmarks y rendimiento

Perplejidad según el protocolo de evaluación de ELSA (conjuntos de test WikiText-2 y C4 propios, fp16), ejecución única:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Mamba-1.3B denso (base) | 10,03 | 14,12 |
| Este modelo (30 % semi-estructurado) | 13,47 | 15,84 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,3 GB en safetensors; en bf16/fp16 la inferencia requiere aproximadamente 2,7 GB solo para pesos, más memoria para activaciones y estados recurrentes. En cuantización de 8 bits bajaría a unos 1,4 GB y en 4 bits a unos 0,7 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el autor usó una A100 de 40 GB para el proceso de poda (6 horas). Para inferencia, el tamaño del modelo permite GPUs mucho menores.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, dado el tamaño de 1,3 B de parámetros.
- Opciones de despliegue: `AutoModelForCausalLM` de Transformers con `flash-linear-attention` instalado. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-1.3B, 30 % ELSA) | 1,33 B | no disponible | 13,47 | no disponible | Hugging Face |
| fla-hub/mamba-1.3B-100B (denso) | ~1,3 B | no disponible | 10,03 | no disponible | Hugging Face |
| HGRN-1.3B podado ELSA 80 % (referencia del paper) | ~1,3 B | no disponible | no disponible en esta ficha | no disponible | paper ELSA |

No se dispone de datos de perplejidad del HGRN-1.3B podado en la información proporcionada; el autor solo lo cita como configuración de referencia. No se han identificado otros modelos comparables con datos verificables en la información disponible.

## Limitaciones y advertencias

- La poda degrada la calidad: la perplejidad sube de 10,03 a 13,47 en WikiText-2 (+34 %) y de 14,12 a 15,84 en C4 (+12 %) respecto al modelo denso.
- Los resultados provienen de una única ejecución (semilla 0), sin intervalos de confianza ni repeticiones.
- La configuración de proyección por filas no está reportada en el paper de ELSA; el autor añadió código propio para habilitarla, por lo que la comparabilidad con los resultados publicados del paper es limitada.
- Licencia no disponible: no se puede confirmar si permite uso comercial. Verificar antes de cualquier despliegue en producción.
- Idiomas soportados no documentados; el modelo base se entrenó presumiblemente sobre todo C4 (inglés), pero no se confirma.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.
- Requiere `flash-linear-attention` para cargarse; no es un transformer estándar y puede no ser compatible con herramientas de inferencia convencionales.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-1.3B-semi-structured-ELSA-30pct
- Modelo base: https://huggingface.co/fla-hub/mamba-1.3B-100B
- Paper de ELSA: https://arxiv.org/abs/2510.01650

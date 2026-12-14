# lemoncmd/duo-scaling-tiny

## Resumen

`lemoncmd/duo-scaling-tiny` es un repositorio de investigación publicado por el usuario lemoncmd que contiene diez modelos de difusión discreta de lenguaje (arquitectura Duo, variante `duo_base`) entrenados con el mismo presupuesto de cómputo pero con fracciones crecientes del conjunto de datos OpenWebText: del 10 % al 100 % en pasos del 10 %. El objetivo no es ofrecer un modelo listo para producción, sino un banco de experimentos para estudiar leyes de escala respecto al tamaño del conjunto de entrenamiento.

Cada modelo emplea un backbone DiT (Diffusion Transformer) de configuración `tiny` con 33 789 010 parámetros en el backbone, contexto de 1 024 tokens y tokenizador GPT-2 (vocabulario de 50 258 entradas). Todos se entrenaron durante 1 000 000 de pasos con el algoritmo `duo_base`, que optimiza el NELBO exacto de una difusión discreta de estados uniformes con un schedule de ruido log-lineal.

Su relevancia es metodológica: el repositorio publica checkpoints completos en 35 hitos por modelo (incluidos pesos EMA, estado del optimizador y estado del sampler), métricas de entrenamiento y validación, normas de pesos y evaluaciones post-hoc de recuperación de tokens corruptos. El tamaño total del repositorio es de 189,7 GB, lo que refleja que su propósito es el análisis de trayectorias de entrenamiento, no la inferencia ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con difusión discreta de estados uniformes (Duo, `duo_base`) |
| Parametros totales | 33 789 010 (backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1 024 tokens |
| Tipos de cuantizacion | No disponible (checkpoints en precisión de entrenamiento, bf16 mixto) |
| Idiomas soportados | No disponible (entrenado sobre OpenWebText, principalmente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch Lightning (`.ckpt`) |

## Arquitectura y entrenamiento

El modelo sigue la familia Duo de difusión discreta: en lugar de generar tokens de forma autorregresiva, corrompe la secuencia con un proceso de difusión sobre un estado uniforme y aprende a invertirlo optimizando el NELBO exacto. El backbone es un Diffusion Transformer de configuración `tiny`, con embeddings de entrada y salida no compartidos (untied), schedule de ruido log-lineal y sin curriculum ni destilación. El contexto es de 1 024 tokens con tokenizador GPT-2.

El entrenamiento es idéntico en los diez modelos salvo por la fracción de datos: AdamW con learning rate 3e-4 constante tras 2 500 pasos de warm-up, weight decay 0, gradient clipping 1.0, EMA con decaimiento 0.9999, precisión mixta bf16, batch global de 512 secuencias de 1 024 tokens, semilla 1 y 1 000 000 de pasos. Los datos son bloques de 1 024 tokens de OpenWebText (revisión `79d93d7`), con 8 730 942 bloques de entrenamiento y 110 464 bloques de validación. Las fracciones usan los primeros `floor(f x N + 0.5)` bloques de una permutación fija (semilla 20250927), de modo que los subconjuntos son anidados. El código es una versión modificada de `s-sahoo/duo` (rama de scaling study, commit `7c9e7d04d4a4`).

## Capacidades

- Generación de texto no autorregresiva mediante muestreo ancestral sobre el proceso de difusión discreta.
- Recuperación de tokens corruptos a un tiempo de difusión dado (evaluada con `eval_recovery.py` sobre 512 bloques de test y 512 de sonda de entrenamiento).
- Evaluación de NELBO (negative evidence lower bound) por token como métrica de densidad.
- Análisis de trayectorias de entrenamiento: los checkpoints incluyen pesos crudos, EMA, estado del optimizador y estado del sampler.
- Extracción de normas de pesos por matriz (espectral, Frobenius, L1, (2,1) por filas y columnas) y complejidad espectral de Bartlett (`log_R`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de leyes de escala en datos: comparar la curva de pérdida de validación (NELBO) frente al número de épocas y a la fracción de datos usando los diez modelos con presupuesto de pasos fijo. Es el caso de uso principal declarado por el autor.
- Análisis de sesgo implícito y normas de pesos: los ficheros `norms/*.jsonl` permiten correlacionar la norma de pesos y la complejidad espectral de Bartlett con la pérdida de test a lo largo de 35 hitos por modelo, en la línea de D'Amico, Bocchi y Negri.
- Investigación sobre recuperación de tokens en difusión discreta: los datos de `eval/recovery_t<t>` permiten medir la entropía por token y la tasa de acierto al reconstruir bloques corrompidos a distintos tiempos de difusión.
- Reproducción exacta de experimentos: al incluir estado del optimizador y del sampler, los checkpoints permiten reanudar el entrenamiento desde cualquier hito publicado.
- Benchmarking de algoritmos de difusión discreta: la configuración fija (semilla, permutación, hiperparámetros) sirve como línea base para comparar variantes de schedule de ruido o de objetivo de entrenamiento.
- Docencia y divulgación sobre modelos de difusión para lenguaje: el tamaño `tiny` (33,8 M de parámetros) y la disponibilidad de métricas intermedias facilitan explicar el proceso de difusión paso a paso.
- Auditoría de metodología de scaling: la permutación anidada y el registro de `code_sha` y `segments.jsonl` permiten verificar que las comparaciones entre fracciones son estrictamente controladas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son el NELBO de validación (nats/token) con pesos EMA al paso 1 000 000, medido sobre el split de validación completo de OpenWebText (110 464 bloques) con ruido fijo, cada 5 000 pasos.

| Fraccion | Bloques de entrenamiento | Paso | Epocas | Val NELBO (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0.1 | 873 094 | 1 000 000 | 586 | 3.9718 | 153 |
| 0.2 | 1 746 188 | 1 000 000 | 293 | 3.9657 | 146 |
| 0.3 | 2 619 283 | 1 000 000 | 195 | 3.9998 | 151 |
| 0.4 | 3 492 377 | 1 000 000 | 147 | 3.9671 | 144 |
| 0.5 | 4 365 471 | 1 000 000 | 117 | 3.9682 | 150 |
| 0.6 | 5 238 565 | 1 000 000 | 98 | 3.9831 | 139 |
| 0.7 | 6 111 659 | 1 000 000 | 84 | 3.9633 | 148 |
| 0.8 | 6 984 754 | 1 000 000 | 73 | 3.9898 | 140 |
| 0.9 | 7 857 848 | 1 000 000 | 65 | 3.9842 | 145 |
| 1.0 | 8 730 942 | 1 000 000 | 59 | 3.9902 | 151 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 33,8 M de parámetros en el backbone, los pesos en bf16 ocupan aproximadamente 68 MB; el estado del sampler y los buffers intermedios para secuencias de 1 024 tokens son reducidos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican para inferencia. El entrenamiento se realizó en segmentos de H100 y H200 (registrados en `segments.jsonl`), con 139 a 153 horas por modelo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, dado el tamaño del backbone.
- Opciones de despliegue: los checkpoints son de PyTorch Lightning y se cargan con `torch.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.ckpt` con estado de entrenamiento no es directamente compatible con esos motores.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de difusión, la generación requiere múltiples pasos de muestreo ancestral, lo que incrementa el coste frente a un modelo autorregresivo del mismo tamaño.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia interna, los diez modelos del repositorio comparten arquitectura (33 789 010 parámetros, contexto de 1 024, licencia Apache 2.0) y difieren únicamente en la fracción de datos de entrenamiento, con NELBO de validación entre 3.9633 y 3.9998 nats/token.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo listo para producción: no hay pipeline declarado, ni idiomas documentados, ni evaluación en tareas downstream.
- El NELBO de validación apenas varía entre fracciones (rango de 3,9633 a 3,9998 nats/token), por lo que las diferencias observadas deben interpretarse con cautela y no como una ley de escala concluyente.
- El tiempo de pared (`train_hours`) mezcla segmentos en H100 y H200; para comparaciones temporales hay que normalizar por tipo de GPU o usar pasos.
- `trainer/loss` en las métricas corresponde a un micro-batch en una GPU y depende del reparto de GPUs; el autor recomienda comparar con `val/nll`.
- La fracción 0.80 presenta un aumento transitorio en la EMA (la model card se corta en ese punto, por lo que el detalle completo no está disponible).
- El repositorio ocupa 189,7 GB, lo que dificulta su descarga y almacenamiento en entornos convencionales.
- El entrenamiento se hizo sobre OpenWebText, principalmente en inglés; no hay garantías de comportamiento multilingüe.
- Al ser un modelo de difusión discreta, la generación requiere múltiples pasos de muestreo, con mayor latencia que un modelo autorregresivo equivalente.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de seguridad, sesgos o calidad de generación desaconseja su uso en aplicaciones de cara al usuario.

## Enlaces

- Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-tiny
- Repositorio de código base (rama de scaling study): https://github.com/s-sahoo/duo
- Conjunto de datos: https://huggingface.co/datasets/Skylion007/openwebtext
- Referencia citada en la model card: D'Amico, Bocchi y Negri, *Implicit bias produces neural scaling laws in learning curves* (sin enlace disponible en la información proporcionada)

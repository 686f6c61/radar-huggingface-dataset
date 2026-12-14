# lemoncmd/duo-scaling-small

## Resumen

Duo scaling small es una familia de diez modelos de difusion discreta para lenguaje, publicados por el autor independiente lemoncmd como material de un estudio de leyes de escala sobre la fraccion de datos de entrenamiento. Todos los modelos comparten exactamente la misma arquitectura y configuracion (backbone DiT de 169.627.218 parametros, contexto de 1.024 tokens, tokenizador GPT-2 con vocabulario de 50.258 simbolos y embeddings no atados), y solo difieren en el tamano del subconjunto de OpenWebText utilizado: desde el 10% hasta el 100% de los bloques de entrenamiento, en subconjuntos anidados.

El algoritmo es `duo_base`, una difusion discreta de estado uniforme entrenada sobre la NELBO exacta con un schedule de ruido log-lineal, sin curriculum ni destilacion. Cada uno de los diez modelos se entreno durante 1.000.000 de pasos con AdamW, learning rate 3e-4 constante tras 2.500 pasos de calentamiento, weight decay 0, clipping de gradiente 1.0, EMA 0.9999 y precision mixta bf16, con un batch global de 512 secuencias de 1.024 tokens.

La relevancia de esta publicacion no es el rendimiento absoluto del modelo, sino la trazabilidad del entrenamiento: se publican 35 checkpoints completos por fraccion (pesos crudos, pesos EMA, estado del optimizador y estado del sampler), metricas de entrenamiento y validacion, normas de pesos cada 500 pasos, evaluaciones post-hoc de NELBO y experimentos de recuperacion de tokens corruptos. Es, por tanto, un artefacto de investigacion para estudiar curvas de escalado, sesgo implicito y dinamica de entrenamiento, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT (Diffusion Transformer) para difusion discreta de estado uniforme |
| Parametros totales | 169.627.218 (backbone) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican checkpoints PyTorch en bf16/fp32) |
| Idiomas soportados | no disponible (entrenado sobre OpenWebText, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch Lightning checkpoints (`.ckpt`) con `state_dict`, EMA, optimizador y estado del sampler |

## Arquitectura y entrenamiento

El backbone es un DiT (Diffusion Transformer) con configuracion `small`, 169.627.218 parametros, contexto de 1.024 tokens, tokenizador GPT-2 (vocabulario 50.258) y embeddings de entrada y salida no atados. El modelo pertenece a la familia de difusion discreta de estado uniforme: en lugar de generar tokens de izquierda a derecha, aprende a invertir un proceso de corrupcion que sustituye tokens por simbolos de ruido uniformes, y se entrena optimizando la evidencia negativa variacional (NELBO) exacta con un schedule de ruido log-lineal, sin curriculum ni destilacion.

El entrenamiento es identico en los diez modelos salvo por el volumen de datos. Se usa AdamW con learning rate 3e-4 constante tras 2.500 pasos de calentamiento, weight decay 0, clipping de gradiente 1.0, EMA con decaimiento 0.9999, precision mixta bf16 y batch global de 512 secuencias de 1.024 tokens durante 1.000.000 de pasos con semilla 1. Los datos son OpenWebText (revision `79d93d7`), tokenizado con GPT-2 y empaquetado en 8.730.942 bloques de 1.024 tokens; los ultimos 100.000 documentos forman el split de validacion. La fraccion *f* usa los primeros `floor(f x N + 0.5)` bloques de una permutacion fija (semilla 20250927), de modo que los subconjuntos son estrictamente anidados. El codigo es una version modificada de `s-sahoo/duo` (rama scaling-study, commit `7c9e7d04d4a4`).

## Capacidades

- Generacion de texto no autoregresiva mediante muestreo ancestral sobre el proceso de difusion discreta.
- Modelado de lenguaje con contexto fijo de 1.024 tokens; no soporta ventanas mayores sin reentrenamiento.
- Relleno y reconstruccion de tokens corruptos: el sampler ancestral restaura bloques enmascarados o ruidosos, lo que habilita tareas de denoising textual.
- Evaluacion de verosimilitud mediante NELBO en nats por token, con pesos crudos y EMA.
- Reproduccion exacta del entrenamiento: los checkpoints incluyen estado del optimizador y del sampler, permitiendo reanudar la optimizacion paso a paso.
- Analisis de dinamica de entrenamiento: normas de pesos, complejidad espectral de Bartlett (`log_R`) y estadisticas por matriz en float64.
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision, audio ni capacidades de agente.
- Capacidad multilingue no documentada; el corpus de entrenamiento es mayoritariamente ingles.

## Casos de uso

- Estudio de leyes de escala con fraccion de datos: los diez modelos permiten ajustar curvas de perdida frente a tamano de dataset manteniendo fijos arquitectura, pasos y semilla, lo que aisla el efecto del volumen de datos.
- Analisis de sesgo implicito en curvas de aprendizaje: la publicacion de normas de pesos cada 500 pasos y de `log_R` permite replicar estudios como el de D'Amico, Bocchi y Negri sobre sesgo implicito y leyes de escala.
- Investigacion de difusion discreta: los checkpoints intermedios (35 por fraccion, desde el paso 0 hasta 1M) permiten estudiar la evolucion del sampler ancestral y de la NELBO a lo largo del entrenamiento.
- Experimentos de recuperacion de tokens: los ficheros `eval/recovery_t<t>/` incluyen bloques corruptos a distintos tiempos con mascaras empaquetadas en bits y entropias por token, utiles para evaluar la calidad de la reconstruccion en funcion del nivel de ruido.
- Reproduccion y extension del entrenamiento: al incluir estado del optimizador y del sampler, un investigador puede reanudar desde cualquier checkpoint y comparar trayectorias con cambios controlados.
- Docencia y divulgacion sobre modelos generativos no autoregresivos: el conjunto es un ejemplo completo y trazable de un pipeline de difusion discreta con metricas y artefactos auditables.
- Baseline para comparaciones de eficiencia: las horas de entrenamiento por fraccion (204-214 h en H100/H200) permiten estimar costes de escalado en funcion del volumen de datos.

## Benchmarks y rendimiento

Los unicos resultados publicados son la NELBO de validacion (nats por token) con pesos EMA en el paso 1.000.000, calculada sobre el split completo de validacion de OpenWebText (110.464 bloques) con ruido fijo. No se han publicado resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks estandar en la informacion disponible.

| Fraccion | Bloques de entrenamiento | Epocas | NELBO validacion (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|
| 0.1 | 873.094 | 586 | 3,2556 | 214 |
| 0.2 | 1.746.188 | 293 | 3,2413 | 208 |
| 0.3 | 2.619.283 | 195 | 3,2342 | 213 |
| 0.4 | 3.492.377 | 147 | 3,2471 | 207 |
| 0.5 | 4.365.471 | 117 | 3,2340 | 213 |
| 0.6 | 5.238.565 | 98 | 3,2282 | 206 |
| 0.7 | 6.111.659 | 84 | 3,2289 | 206 |
| 0.8 | 6.984.754 | 73 | 3,2367 | 207 |
| 0.9 | 7.857.848 | 65 | 3,2334 | 204 |
| 1.0 | 8.730.942 | 59 | 3,2283 | 210 |

La mejora de NELBO entre la fraccion 0.1 y la 1.0 es de aproximadamente 0,027 nats por token (de 3,2556 a 3,2283), lo que refleja un retorno decreciente del volumen de datos bajo un presupuesto fijo de 1.000.000 de pasos. Las horas de entrenamiento mezclan segmentos en H100 y H200, por lo que no son directamente comparables entre filas sin normalizar por tipo de GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone tiene 169,6 M de parametros; en bf16 son aproximadamente 0,34 GB de pesos, y en fp32 unos 0,68 GB. El checkpoint completo (con optimizador y EMA) ocupa bastante mas, pero para inferencia solo se necesita el `state_dict` del backbone.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre puede ejecutar el backbone en bf16 o fp32; una RTX 3060, RTX 4060 o superior es suficiente. Para reanudar el entrenamiento con estado del optimizador se recomienda al menos 24 GB (RTX 3090, RTX 4090, A5000) y, para reproducir el setup original, H100 o H200.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM para inferencia.
- Opciones de despliegue: el modelo se distribuye como checkpoints de PyTorch Lightning, por lo que la via natural es cargarlos con `torch.load` y ejecutar el sampler ancestral del codigo de `s-sahoo/duo`. No hay pesos GGUF ni soporte documentado en vLLM, llama.cpp, Ollama o TGI; la naturaleza no autoregresiva del sampler complica su integracion en esos motores sin trabajo adicional.
- Latencia y throughput: no disponibles. El muestreo ancestral requiere multiples pasos de denoising por bloque generado, por lo que la latencia por secuencia es mayor que la de un transformer autoregresivo del mismo tamano; no se publican mediciones.
- Almacenamiento: el repositorio completo ocupa 939,8 GB, dominado por los 35 checkpoints por fraccion con estado del optimizador y del sampler.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar que permitan una comparacion directa con modelos de lenguaje convencionales. La comparacion mas pertinente es con otros modelos de difusion discreta de tamano similar, para los que no se han publicado resultados en la informacion disponible.

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo scaling small (este) | 169,6 M | 1.024 | Difusion discreta de estado uniforme | Apache 2.0 | Checkpoints PyTorch en HF |
| Modelos de difusion discreta comparables | no disponible | no disponible | Difusion discreta | no disponible | no disponible |
| Transformers autoregresivos de ~170 M (p. ej. GPT-2 small) | ~124 M | 1.024 | Autoregresivo | variable | Amplia |

La comparacion con GPT-2 small es solo orientativa por tamano y contexto; no se dispone de resultados de benchmarks comunes que permitan afirmar superioridad o inferioridad en tareas downstream.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion, atencion al cliente ni generacion de codigo.
- Contexto muy limitado: 1.024 tokens fijos, sin soporte de ventanas mayores ni de extension de contexto.
- Idiomas: el entrenamiento se realizo sobre OpenWebText, mayoritariamente en ingles; el rendimiento en castellano no esta documentado y probablemente sea pobre.
- Riesgo de alucinacion: como cualquier modelo de lenguaje generativo, puede producir texto factualmente incorrecto; la NELBO de validacion (en torno a 3,23 nats/token) indica una perplejidad alta en terminos absolutos.
- Sesgos: OpenWebText es un corpus web sin filtrado especifico de sesgos; se esperan sesgos de genero, raza, religion y origen similares a los de GPT-2.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte.
- Advertencia sobre el tiempo de entrenamiento: las horas reportadas mezclan segmentos en H100 y H200, por lo que las comparaciones temporales entre fracciones deben hacerse por pasos o normalizando por tipo de GPU.
- Advertencia sobre la metrica `trainer/loss`: depende del layout de GPUs y del micro-batch, por lo que no es comparable entre ejecuciones; debe usarse `val/nll`.
- Tamano del repositorio: 939,8 GB dificultan la descarga completa; conviene descargar solo la fraccion y los checkpoints necesarios.
- Sin soporte de tool calling, agentes, vision ni audio: no es adecuado para pipelines que requieran esas capacidades.
- Naturaleza no autoregresiva: la integracion en stacks de inferencia convencionales (vLLM, TGI, Ollama) requiere adaptar el sampler ancestral.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-small
- Repositorio de codigo base: https://github.com/s-sahoo/duo
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Referencia citada en la model card: D'Amico, Bocchi y Negri, *Implicit bias produces neural scaling laws in learning curves* (no se proporciona URL en la informacion disponible).

# 1c99/brain2text-t15-p150

## Resumen

brain2text-t15-p150 es un port a hardware Tenstorrent del decodificador fonético GRU de línea base publicado por Card et al. (N Engl J Med, 2024) en el proyecto Brain-to-Text '25. El modelo original, de 44,3 millones de parámetros, convierte rasgos neuronales registrados de un único participante de investigación (T15) en una secuencia de fonemas en formato ARPAbet. El autor de este repositorio (1c99) lo ha portado para ejecutarse íntegramente en una sola tarjeta Tenstorrent Blackhole p150a con la pila tt-metal.

La relevancia de esta ficha no reside en un modelo nuevo, sino en la evidencia de fidelidad numérica y latencia del port. El repositorio no distribuye pesos, datos, contenedor ni servidor: solo código, scripts de evaluación y resultados. Los pesos y los datos neuronales originales están publicados por los autores en Dryad con licencia CC0 1.0 y deben descargarse aparte.

Es un artefacto de investigación con alcance muy acotado: una persona, una sesión preentrenada por sesión, decodificación offline de fonemas (no palabras) y sin ninguna validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red recurrente con compuertas), línea base Brain-to-Text '25 |
| Parametros totales | 44,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa ventanas de 14 bins x 512 y cubre 80 ms de señal por paso |
| Tipos de cuantizacion | bf16 (pesos) con activaciones y estados en fp32; perfil `accurate` |
| Idiomas soportados | no disponible (salida en fonemas ARPAbet, no en texto) |
| Licencia | Apache-2.0 para el código del repositorio; pesos y datos CC0 1.0 (publicados aparte en Dryad) |
| Formato de pesos | no disponible en el repositorio; los pesos originales se descargan como `t15_pretrained_rnn_baseline.zip` |

## Arquitectura y entrenamiento

El modelo es una GRU de 44,3 millones de parámetros, es decir, una red recurrente clásica y no un transformer. La entrada son rasgos neuronales agregados en bins de 512 dimensiones; el modelo consume 14 bins por paso y emite 41 clases de salida (fonemas ARPAbet más clases auxiliares). Cada paso cubre 80 ms de señal. La inferencia se ejecuta en batch 1, con un perfil fijo llamado `accurate` que mantiene los pesos en bf16 y las activaciones y los estados recurrentes en fp32.

El entrenamiento no forma parte de este repositorio: el checkpoint proviene del código de los autores de Card et al. y, según la model card, es su línea base en PyTorch, con cambios respecto al modelo del artículo. No es el modelo que produjo los resultados publicados. No se detalla en la información disponible el número de tokens ni la composición del dataset, ni si hubo RLHF o DPO. La capa de entrada es específica por sesión: el repositorio fija 45 sesiones como capa de entrada seleccionable por ensayo.

## Capacidades

- Decodificación de fonemas ARPAbet a partir de rasgos neuronales registrados (offline replay).
- Inferencia sobre ventanas de 14 bins de 512 dimensiones, con 41 clases de salida.
- Ejecución nativa en una sola tarjeta Tenstorrent Blackhole p150a mediante tt-metal en Python (`--backend tt`).
- Ejecución de referencia en CPU con bf16 o fp32 para comparación numérica.
- Selección de capa de entrada por sesión (45 sesiones soportadas).
- No produce palabras: las etapas de modelo de lenguaje del artículo no están portadas.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni visión, ni audio.
- No hay extracción de rasgos en tiempo real, ni bucle cerrado, ni señal en vivo.

## Casos de uso

- Investigación en neuroprótesis del habla: reproducción de resultados del decodificador base de Brain-to-Text '25 sobre rasgos neuronales ya registrados, sin necesidad de GPU.
- Validación de equivalencia numérica de portes: el repositorio aporta una metodología reproducible (NRMSE de logits, PCC por ensayo, coincidencia de clase top-1) que sirve para aceptar o rechazar un port a aceleradores.
- Benchmarking de aceleradores Tenstorrent: medición de latencia de un paso trazado (0,621 ms de mediana en test) para comparar frente a CPU y frente a futuras versiones de tt-metal.
- Estudio de reproducibilidad en pipelines científicos: verificación bit a bit de logits entre versiones de código y de firmware metal.
- Formación en arquitecturas neuronales: ejemplo de red recurrente de 44,3 M de parámetros con requisitos de memoria mínimos.
- Prototipado de sistemas de decodificación offline para uso estrictamente de investigación, con datos de un único participante.

## Benchmarks y rendimiento

**Fidelidad numérica frente a fp32 (split de test, 1450 ensayos; menor es mejor):**

| Distancia a fp32 | p150a | CPU bf16 | Límite fijado |
|---|---|---|---|
| NRMSE de logits, mediana por ensayo | 0,00111 | 0,00313 | 0,00670 |
| NRMSE de logits, percentil 95 | 0,00171 | 0,00549 | 0,01023 |
| 1 - PCC mínimo por ensayo | 6,95e-6 | 1,10e-4 | 1,75e-4 |
| Fracción de pasos con otra clase top-1 | 0,000228 | 0,000803 | 0,002204 |
| Fracción de ensayos con otra cadena de fonemas | 0,0083 | 0,0317 | 0,0486 |

Las cinco filas pasan el criterio: la p150a está como máximo a 1,5 veces la distancia a fp32 de la ejecución en CPU bf16, más un margen.

**Tasa de error de fonemas (split de validación):** fp32 10,19 %; CPU bf16 10,20 %; p150a 10,18 %. El README del repositorio original de Card et al. indica que su línea base obtiene un 10,1 % agregado en la partición de validación; esa cifra es del README, no de una ejecución propia. No son puntuaciones sobre conjunto retenido, ya que el autor original eligió el checkpoint por su error de validación.

**Latencia en una p150a (medición del 2026-12-24, host compartido, paso trazado completo):**

| Split | Pasos | Mediana | p99 | Máximo |
|---|---|---|---|---|
| test | 325.182 | 0,621 ms | 2,01 ms | 101,7 ms |
| val | 321.773 | 0,619 ms | 2,00 ms | 99,8 ms |

El máximo se atribuye a una pasada del recolector de basura de Python dentro de un paso. Con `gc.freeze()` tras la captura del trace se midió un máximo entre 0,87 y 4,27 ms frente a 49,8-54,5 ms en las ejecuciones sin el cambio; medianas y p99 permanecen iguales.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco hay medición en host silencioso ni se ha ejecutado el simulador ttsim.

## Requisitos de hardware

- GPU o acelerador objetivo: una Tenstorrent Blackhole p150a, con tt-metal en el commit `18b718f8` y entorno Python de tt-metal.
- Inferencia de referencia: CPU con bf16 o fp32; con 44,3 M de parámetros el modelo cabe en cualquier equipo moderno.
- VRAM estimada: no disponible de forma explícita; por tamaño (44,3 M de parámetros, bf16 para pesos y fp32 para estados y activaciones, batch 1) el requisito es del orden de cientos de MB.
- No hay soporte publicado para GPU NVIDIA o AMD en este repositorio; no se necesitan.
- Opciones de despliegue: el repositorio usa un backend propio (`--backend tt`) sobre tt-metal y un backend de referencia en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 0,621 ms por paso trazado (80 ms de señal) en el split de test; p99 de 2,01 ms; máximo de 0,87-4,27 ms con la corrección de garbage collection.
- Throughput: no disponible; no se mide ni se reclama mejora de velocidad frente a CPU.
- No se mide el tiempo de host smoothing, la decodificación CTC ni el intercambio de capa de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Salida | Contexto | Licencia | Acelerador | Disponibilidad |
|---|---|---|---|---|---|---|
| brain2text-t15-p150 | 44,3 M | Fonemas ARPAbet | Ventanas de 14 x 512 (80 ms) | Apache-2.0 (código); CC0 1.0 (pesos y datos) | Tenstorrent Blackhole p150a | Repositorio con código y evidencia; pesos en Dryad |
| Línea base Brain-to-Text '25 (Card et al.) | 44,3 M | Fonemas ARPAbet | Igual (ventanas de 14 x 512) | Código de entrenamiento sin archivo de licencia | PyTorch, GPU o CPU | Checkpoint y datos en Dryad; código en GitHub |
| Pipeline completo de Card et al. (modelo y LM) | No disponible | Palabras | No disponible | No disponible | No disponible | Artículo y repositorio |

El tercer elemento no es comparable de forma directa porque incluye etapas de modelo de lenguaje ausentes en este port.

## Limitaciones y advertencias

- Uso solo de investigación. No es un dispositivo médico y no debe usarse para diagnóstico ni tratamiento.
- Solo emite fonemas. Las etapas de modelo de lenguaje del artículo no están portadas, por lo que no hay palabras ni tasa de error de palabras; no se deben comparar estos números con la precisión en palabras del artículo.
- Funciona para una sola persona (T15). No generaliza a otro participante ni a una sesión nueva sin entrenamiento, y el repositorio no incluye código de entrenamiento.
- Decodificación offline únicamente: sin señal en vivo, sin extracción de rasgos y sin bucle cerrado.
- La concordancia con fp32 no equivale a calidad de decodificación: la cadena de fonemas en p150a difiere de fp32 en el 0,83 % de los ensayos de test.
- Las puntuaciones de validación no son sobre conjunto retenido, porque el checkpoint original se eligió por su error de validación.
- La mediana de tiempo por paso no es una garantía de tiempo real. El cambio de garbage collection no desactiva el recolector; un proceso de larga duración puede sufrir una pasada completa. Un llamador no debe usar `gc.freeze()` mientras un decodificador mantiene su trace.
- No se reclama mejora de velocidad frente a CPU.
- Resultados obtenidos en un solo host y una sola tarjeta con tt-metal `18b718f8`; el simulador ttsim no se ha ejecutado.
- El registro de criterios indica que se fijó antes de descargar el checkpoint, pero la cronología es inexacta en unos 4 minutos: se registró antes de la primera ejecución registrada con los pesos reales.
- El código original de entrenamiento no tiene archivo de licencia y no se incluye en este repositorio.
- El proyecto no está afiliado ni respaldado por los autores, UC Davis, BrainGate ni Tenstorrent.

## Enlaces

- Hugging Face: https://huggingface.co/1c99/brain2text-t15-p150
- Repositorio de código: https://github.com/1c99/brain2text-t15-p150
- README del repositorio original: https://github.com/Neuroprosthetics-Lab/nejm-brain-to-text/blob/980a5b7e96392210edf976d76bdb5d15d2e0e62b/model_training/README.md
- Artículo: N. S. Card et al., "An Accurate and Rapidly Calibrating Speech Neuroprosthesis", N Engl J Med, 2024: https://doi.org/10.1056/NEJMoa2314132
- Dataset y pesos en Dryad: https://doi.org/10.5061/dryad.dncjsxm85

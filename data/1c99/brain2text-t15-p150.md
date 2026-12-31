# 1c99/brain2text-t15-p150

## Resumen

`brain2text-t15-p150` es un decodificador de fonemas en formato ARPAbet (no de palabras) derivado del baseline GRU de Brain-to-Text '25, con 44,3 millones de parámetros. Lo publica el usuario `1c99` como port del baseline de PyTorch de Card et al. (N Engl J Med, 2024) para ejecutarse sobre una sola tarjeta Tenstorrent Blackhole p150a mediante tt-metal. El modelo procesa características neuronales grabadas de un único participante de investigación (T15) y produce secuencias de fonemas a partir de ventanas de 14 canales por 512 bins.

El problema que aborda es de neuroprótesis del habla: convertir la actividad neuronal registrada en fonemas decodificables sin depender de GPU convencionales. Su relevancia ahora es doble: por un lado, valida la viabilidad de ejecutar inferencia de decodificación neuronal en hardware alternativo (Tenstorrent Blackhole) con una fidelidad numérica frente a fp32 superior a la de CPU en bf16; por otro, publica un conjunto de evidencias y mediciones de error y latencia comparables contra un límite definido antes de la ejecución.

El repositorio distribuye exclusivamente código y evidencias: no incluye pesos, datos, contenedor ni servidor. Los pesos y los datos neuronales (CC0 1.0) deben descargarse del repositorio Dryad del dataset original y verificarse por hash SHA256. El modelo es de uso exclusivamente en investigación y no es un dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GRU (red recurrente), baseline Brain-to-Text '25; ejecución con trace único en metal, perfil `accurate` (pesos bf16, activaciones y estados fp32) |
| Parámetros totales | 44,3 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 14 bins × 512 de entrada; 41 clases de salida; número de pasos variable por ensayo (un paso cubre 80 ms de señal) |
| Tipos de cuantización | bf16 (pesos) con activaciones y estados en fp32; no se documentan cuantizaciones de menor precisión |
| Idiomas soportados | no disponible (salida limitada a fonemas ARPAbet; no genera palabras) |
| Licencia | Apache-2.0 para el código; pesos y datos neuronales en CC0 1.0 |
| Formato de pesos | checkpoint PyTorch del baseline de Brain-to-Text '25 (`t15_pretrained_rnn_baseline.zip`, publicado por los autores en Dryad); el repositorio no redistribuye pesos |

## Arquitectura y entrenamiento

El modelo es un decodificador GRU recurrente de 44,3 M de parámetros, correspondiente al baseline que los autores de Card et al. (N Engl J Med, 2024) publicaron junto con su dataset como referencia en PyTorch. Según la documentación del autor, se trata de una variante con cambios respecto al modelo del artículo, no del modelo que generó los resultados publicados. La entrada es una capa específica de cada sesión (45 sesiones distintas en el dataset) seguida de ventanas de 14 bins × 512 y una salida de 41 clases de fonemas ARPAbet; la ejecución de referencia se fija con perfil `accurate` (bf16 en pesos, fp32 en activaciones y estados), batch 1 y un único trace en metal.

No se documenta en la información disponible el volumen de tokens, la composición del dataset de entrenamiento, ni si se aplicó RLHF o DPO; el modelo es un decodificador sobre características neuronales, por lo que esas técnicas de alineación no aparecen en la descripción. La innovación técnica destacada del repositorio es el port a tt-metal (commit de tt-metal `18b718f8`) que permite ejecutar el trace completo en una p150a con coste mediano de 0,621 ms por paso (test, 325.182 pasos; p99 2,01 ms). Se documenta también una corrección de latencia de cola mediante `gc.freeze()` tras la captura del trace, que reduce el máximo de paso de 49,8-54,5 ms a 0,87-4,27 ms en la comparativa A/B, sin cambios en los logits.

## Capacidades

- Decodificación de fonemas ARPAbet a partir de características neuronales grabadas (offline replay).
- Generación de una secuencia de fonemas por ensayo, con número de pasos variable según la sesión.
- Consistencia numérica con fp32: 0,83 % de los ensayos de test difieren en la cadena de fonemas frente a la referencia fp32.
- Ejecución en hardware Tenstorrent Blackhole p150a a través de tt-metal (backend `tt`).
- Operación por lotes de un ensayo (batch 1 fijo), con una capa de entrada por sesión (45 sesiones del dataset).
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo de decodificación dedicado.
- No soporta multilingüismo: la salida se restringe a 41 clases de fonemas ARPAbet, sin etapa de lenguaje que produzca palabras.
- No hay modo thinking ni etiquetas think.

## Casos de uso

- Reproducibilidad de resultados de neuroprótesis del habla: usar el modelo con el dataset de T15 (Dryad) y el quickstart para verificar la consistencia del baseline GRU frente a la ejecución de referencia en CPU bf16 y fp32, comparando errores de fonemas sobre los splits de validación y test.
- Evaluación de hardware alternativo en IA médica de investigación: medir fidelidad numérica (logits NRMSE, PCC por ensayo, coincidencia de clase top) y latencia de paso de un decodificador real en una Tenstorrent p150a frente a CPU, para decidir si el hardware es apto para pipelines de inferencia de investigación.
- Desarrollo de pipelines offline de análisis de señal neural: integrar el decoder en scripts que leen `data_val.hdf5` y `data_test.hdf5` y producen cadenas de fonemas etiquetadas por ensayo para análisis posteriores (sin etapa de lenguaje).
- Base para investigaciones de decodificación fonémica: partir del baseline GRU para estudiar arquitecturas recurrentes en decodificación de habla a partir de actividad cortical, sirviendo como control comparativo frente a modelos temporales o transformers.
- Validación de operadores en tt-metal: emplear el modelo como carga de trabajo real de 44,3 M de parámetros para probar trazas, precisión mixta bf16/fp32 y gestión de memoria en Blackhole p150a.
- Docencia y divulgación en interfaces cerebro-computadora: ilustrar de extremo a extremo un pipeline de neuroprótesis del habla con datos y pesos públicos (CC0), desde la capa de entrada por sesión hasta la salida de fonemas.

## Benchmarks y rendimiento

Fidelidad numérica frente a fp32 (split test, 1450 ensayos; umbral definido antes de la ejecución medida):

| Métrica (distancia a fp32, menor es mejor) | p150a | CPU bf16 | Límite |
|---|---|---|---|
| NRMSE de logits, mediana por ensayo | 0,00111 | 0,00313 | 0,00670 |
| NRMSE de logits, percentil 95 | 0,00171 | 0,00549 | 0,01023 |
| 1 − PCC mínimo por ensayo | 6,95e-6 | 1,10e-4 | 1,75e-4 |
| Fracción de pasos con otra clase top | 0,000228 | 0,000803 | 0,002204 |
| Fracción de ensayos con otra cadena de fonemas | 0,0083 | 0,0317 | 0,0486 |

Las cinco filas resultan en PASS frente al límite predefinido (regla: p150a ≤ 1,5 × distancia de CPU bf16 más un margen). Tasa de error de fonemas en validación: fp32 10,19 %, CPU bf16 10,20 %, p150a 10,18 %. El README del repositorio original indica que su baseline «should achieve an aggregate phoneme error rate of 10.1% on the validation partition»; ese 10,1 % es la cifra del README upstream, no una medición del autor del port. No son puntuaciones held-out, ya que upstream eligió el checkpoint por su error de validación.

Latencia y rendimiento en p150a (mediciones del 2026-12-24, commit de port `eb13fce`, un paso trazado que cubre 80 ms de señal):

| Split (`accurate`) | Pasos | Mediana | p99 | Máximo |
|---|---|---|---|---|
| test | 325.182 | 0,621 ms | 2,01 ms | 101,7 ms |
| val | 321.773 | 0,619 ms | 2,00 ms | 99,8 ms |

El máximo se atribuye a una pasada de recolección de basura de Python dentro de un paso; con `gc.freeze()` tras la captura del trace (código final `9cbb8f1`), en 7 ejecuciones alternas sobre el split test completo el paso máximo bajó de 49,8-54,5 ms a 0,87-4,27 ms, con logits bit-idénticos. No se midió en un host en silencio y no se reclama aceleración frente a CPU. No hay tablas de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/HBM estimada: no se documenta cifra explícita; el modelo tiene 44,3 M de parámetros, por lo que el peso en bf16 es de aproximadamente 88,6 MB y el checkpoint completo debe caber ampliamente en la memoria HBM de la p150a. No se publica el uso de memoria del trace.
- GPU/acelerador recomendado: una sola Tenstorrent Blackhole p150a con tt-metal en el commit `18b718f8` para el backend `tt`; para referencia numérica, CPU con bf16 y fp32.
- ¿Cabe en GPU de consumo? El modelo es pequeño, pero este repositorio solo documenta el backend `tt` y una ruta CPU bf16 de comparación; no se documenta ejecución en GPU de consumo ni en GPU NVIDIA.
- Opciones de despliegue: tt-metal como backend principal (`--backend tt`); no se documentan vLLM, llama.cpp, Ollama ni TGI. El quickstart usa Python y el entorno tt-metal.
- Latencia/throughput: 0,621 ms de mediana y 2,01 ms de p99 por paso en test; el paso cubre 80 ms de señal, por lo que 1 paso equivale a 80 ms de audio neural. Máximos de cola reducidos a 0,87-4,27 ms con la corrección de GC. No se documenta throughput agregado ni simulador ttsim ejecutado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brain2text-t15-p150 (este) | 44,3 M | 14 bins × 512; 41 clases | PER val 10,18 % (p150a); mediana de paso 0,621 ms | Apache-2.0 (código), CC0 1.0 (pesos y datos) | Código en GitHub; pesos vía Dryad |
| Baseline GRU de Card et al. (N Engl J Med 2024) | 44,3 M | mismo diseño | PER val 10,1 % según README upstream | Sin archivo de licencia en el código upstream; pesos y datos CC0 1.0 | Repositorio de los autores (PyTorch) |
| Modelo completo del artículo (con etapas de lenguaje) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |
| Otros decodificadores de fonemas de neuroprótesis | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables adicionales en la misma categoría (decodificadores fonémicos para Brain-to-Text) en la información proporcionada; solo se conoce la referencia del propio baseline del que deriva.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y no debe emplearse para diagnóstico ni tratamiento ni en decisiones clínicas.
- Solo produce fonemas: no hay etapas de modelo de lenguaje portadas, por lo que no hay palabras ni tasa de error sobre palabras; no debe compararse con la precisión en palabras del artículo.
- Entrenado para una sola persona (T15): no funciona para otro participante ni para una sesión nueva sin reentrenamiento, y no se incluye código de entrenamiento.
- Solo replay offline: no hay señal en vivo, ni extracción de características, ni bucle cerrado.
- La concordancia con fp32 no equivale a calidad de decodificación: en el 0,83 % de los ensayos de test la cadena de fonemas de la p150a difiere de fp32.
- La mediana de tiempo por paso no garantiza tiempo real: un proceso de larga duración aún puede sufrir una pasada completa de GC, y un llamador no debe invocar `gc.freeze()` mientras un decodificador mantiene su trace.
- No se reclama aceleración frente a CPU; una sola placa, un solo host y un único commit de tt-metal (`18b718f8`); el simulador ttsim no se ejecutó.
- Licencia: código Apache-2.0; pesos y datos neuronales CC0 1.0; el código de entrenamiento upstream no tiene archivo de licencia y no se incluye. Puede haber consideraciones adicionales derivadas de la licencia del dataset de Dryad (no detalladas en la información disponible).
- Riesgo de alucinación: no aplica en sentido generativo; el riesgo relevante es el error de fonema (~10 % en validación) y la dependencia del checkpoint elegido por error de validación, lo que infla la bondad aparente de las métricas de validación.
- Idiomas: no disponible; la salida es un inventario limitado de fonemas ARPAbet.
- Sesgos conocidos: no se documentan; al ser un modelo para un único participante, el sesgo de persona es intrínseco al diseño.

## Enlaces

- Hugging Face: https://huggingface.co/1c99/brain2text-t15-p150
- Repositorio de código y evidencias: https://github.com/1c99/brain2text-t15-p150
- README original del baseline (Brain-to-Text): https://github.com/Neuroprosthetics-Lab/nejm-brain-to-text/blob/980a5b7e96392210edf976d76bdb5d15d2e0e62b/model_training/README.md
- Artículo de referencia: https://doi.org/10.1056/NEJMoa2314132 (Card et al., N Engl J Med, 2024)
- Dataset y pesos en Dryad: https://doi.org/10.5061/dryad.dncjsxm85
- tt-metal (dependencia Apache-2.0, commit `18b718f8`): no disponible enlace directo en la información proporcionada.

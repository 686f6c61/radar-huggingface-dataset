# ahrazzle/SiliInkling-2-Mini-FormA

## Resumen

SilInkling-2-Mini Form A es una version cuantizada y comprimida de Inkling-2-Mini, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Thinking Machines y empaquetado por Moissanite Labs / Foundation-0 bajo el toolkit Siliquant. El modelo original tiene 26,39 mil millones de parametros totales con 5,35 mil millones activos en cada paso (top-8 sobre 128 expertos por capa) y una arquitectura con nucleo recurrente: 24 capas fisicas donde las capas 6 a 17 se ejecutan tres veces, comportandose como 48 capas logicas con menor huella de almacenamiento.

La propuesta de esta variante es ejecutar un modelo de 26,39B en una GPU de consumo de 8 GiB (RTX 3080 Laptop, 80 W) con 31 GiB de RAM del sistema, mediante cuantizacion en reticula A_16 Block-H4 con codigo Extended Hamming [16, 11, 4] y una cache de expertos HYST_2 limitada por bytes. La torre de vision se omite, por lo que el modelo es exclusivamente de texto.

Es relevante ahora porque demuestra una via practica de inferencia de un MoE grande en hardware de consumo, aunque el propio autor marca la release como `KILL_FALSIFIED` con solo 1 de 4 suites de validacion superadas, lo que la convierte en un artefacto experimental mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recurrente (24 capas fisicas, capas 6..17 ejecutadas 3 veces = 48 capas logicas), 128 expertos enrutados por capa, top-8 |
| Parametros totales | 26,39B en el modelo base; 25.481.267.712 pesos cuantizados en esta release |
| Parametros activos | 5,35B (K=3) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Reticula A_16 Block-H4 con Extended Hamming [16, 11, 4] (SECDED); objetivo 3,0 bpw en expertos L0..19 y 4,5 bpw en L20..; 168 tensores del bucle en BF16 sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de thinkingmachines/Inkling-2-Mini) |
| Formato de pesos | safetensors (25 shards, 14.218.151.341 B / 13,24 GiB de payload serializado, con tablas CSR dispersas) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con un nucleo recurrente: 24 capas fisicas, de las cuales las capas 6 a 17 se aplican tres veces en bucle, lo que equivale funcionalmente a 48 capas logicas con un coste de almacenamiento menor. Cada capa contiene 128 expertos enrutados de los que solo se activan los 8 principales por token (5,35B de parametros activos frente a 26,39B totales). La release cuantizada anade varias tecnicas de compresion y despliegue: cuantizacion en reticula A_16 Block-H4 con codigo corrector Extended Hamming [16, 11, 4], una cache de expertos HYST_2 limitada por bytes y ponderada por frecuencia de uso, y "prefix hoisting" de las 6 primeras capas, que se calculan una vez y se reutilizan al no cambiar entre pasos.

El refinamiento se realiza con estrategia evolutiva sin retropropagacion ("zero-backprop refinement"): solo se ajustan 168 tensores pequenos del bucle en BF16, sin tocar los 24,46B de pesos de expertos enrutados (0 bytes de backpropagation). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. En cuanto a resultados de validacion, el autor reporta 0 errores SECDED en la retícula [16, 11, 4], una tasa de acierto de cache del 86,07%, 6,1063 GiB de VRAM asignada en pico (6,9629 GiB reservada) y 3,608 tok/s a K=3 con 11,668025 J/tok en la build previa al endurecimiento.

## Capacidades

- Generacion de texto en ingles con arquitectura MoE de gran escala comprimida.
- Razonamiento multi-paso mediante el nucleo recurrente de 3 pasadas (K=3) sobre las capas 6..17.
- Capacidad de computo tipo "thinking" por iteracion recurrente, con K configurable (se reportan resultados a K=3 y K=4).
- No soporta vision: la torre de vision del modelo base se ha omitido en esta release.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.
- Inferencia en GPU de consumo de 8 GiB con cache de expertos HYST_2 y prefix hoisting.

## Casos de uso

- Investigacion en cuantizacion de MoE: el modelo sirve como banco de pruebas reproducible para estudiar reticulas A_16 Block-H4 con correccion de errores Extended Hamming y su impacto en la perplejidad (NLL de Countdown de 1,262549 a 1,237713 y NLL de GSM8K con incremento de +0,008869 nats a K=3).
- Evaluacion de inferencia en hardware de consumo: permite medir el rendimiento real de un MoE de 26,39B en una RTX 3080 Laptop de 80 W con 31 GiB de RAM, con cifras de 6,1063 GiB de VRAM en pico y 3,608 tok/s.
- Experimentos de cache de expertos: la cache HYST_2 con limite de bytes y ponderacion por frecuencia permite estudiar politicas de desalojo de expertos y su efecto en la tasa de acierto (86,07% reportada).
- Refinamiento sin gradientes: los 168 tensores BF16 del bucle ajustados por estrategia evolutiva sirven para investigar optimizacion libre de retropropagacion en modelos grandes.
- Prototipado de generacion de texto en local: para desarrolladores que quieran ejecutar un modelo de 26,39B en un portatil con GPU de 8 GiB, aunque con la advertencia de que la release es experimental.
- Estudio de la brecha de calidad por cuantizacion: la comparacion entre el modelo base y esta variante permite analizar el coste de comprimir a 3,0-4,5 bpw en tareas de razonamiento (Countdown, GSM8K) y en la contraccion de K=4 (rho4 = 0,676245, cos34 = 0,267666).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| K=3 Countdown NLL | 1,237713 (frente a 1,262549 antes del refinamiento) |
| K=3 GSM8K NLL | +0,008869 nats (empeora) |
| K=4 contraccion rho4 | 0,676245 (umbral >= 0,618) |
| K=4 cos34 | 0,267666 (umbral < 0,75) |
| Errores SECDED [16, 11, 4] | 0 |
| Tasa de acierto de cache en serving | 86,07% |
| Reduccion de "chatter" en serving | 48,88% (objetivo 60%) |
| VRAM asignada en pico | 6,1063 GiB |
| VRAM reservada | 6,9629 GiB (limite 6,5 GiB) |
| Velocidad | 3,608 tok/s a K=3 |
| Energia | 11,668025 J/tok (build previa al endurecimiento) |
| Veredicto de validacion | KILL_FALSIFIED, 1/4 suites superadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K accuracy) en la informacion disponible; los datos anteriores son metricas internas de validacion del autor con muestras pequenas (n=4 / n=2 Pass@1).

## Requisitos de hardware

- VRAM estimada para inferencia: 6,1063 GiB asignada en pico, 6,9629 GiB reservada, sobre una GPU de 8 GiB.
- GPU recomendadas: NVIDIA RTX 3080 Laptop (80 W) como objetivo declarado; cualquier GPU consumer de 8 GiB o mas deberia poder alojar la carga, aunque no se han publicado pruebas en otras.
- Cabe en GPU consumer: si, en tarjetas de 8 GiB; requiere ademas 31 GiB de RAM del sistema.
- Opciones de despliegue: `transformers` con `from_pretrained` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 3,608 tok/s a K=3 en la RTX 3080 Laptop; consumo de 11,668025 J/tok en la build previa al endurecimiento.
- Almacenamiento: repositorio de 14,2 GB (25 shards safetensors, 14.218.151.341 B de payload).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilInkling-2-Mini Form A | 26,39B / 5,35B (K=3); 25,48B cuantizados | no disponible | 3,608 tok/s en RTX 3080 Laptop; KILL_FALSIFIED 1/4 gates | Apache 2.0 | Hugging Face, 1186 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B / 5,35B (K=3) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras variantes Siliquant de la coleccion | no disponible | no disponible | no disponible | no disponible | Coleccion en Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de las demas variantes de la coleccion Siliquant en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Release marcada como `KILL_FALSIFIED` con solo 1 de 4 suites de validacion superadas: no es apta para produccion sin validacion adicional.
- La VRAM reservada (6,9629 GiB) supera el limite pre-registrado de 6,5 GiB, lo que deja poco margen en GPUs de 8 GiB.
- La reduccion de "chatter" en serving fue del 48,88% frente al objetivo del 60%.
- El NLL de GSM8K a K=3 empeora en +0,008869 nats, lo que sugiere perdida de calidad en tareas matematicas tras la cuantizacion.
- La contraccion a K=4 no cumple los umbrales (rho4 = 0,676245, cos34 = 0,267666), indicando inestabilidad al aumentar las pasadas recurrentes.
- Las metricas de Pass@1 se obtuvieron con muestras muy pequenas (n=4 / n=2), por lo que su significancia estadistica es limitada.
- Solo soporta ingles; no hay datos de sesgos conocidos ni de riesgo de alucinacion especificos.
- Sin torre de vision: no admite entrada de imagenes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- Licencia Apache 2.0 heredada: permite uso comercial, pero el estado experimental de la release desaconseja su despliegue en produccion.
- No se documentan longitudes de contexto maximas ni soporte de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SilInkling-2-Mini-FormA
- Coleccion Siliquant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub del toolkit: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle

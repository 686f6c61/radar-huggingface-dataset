# BurnyCoder/ntrd-cups-text-17

## Resumen

ntrd-cups-text-17 es un checkpoint experimental publicado por BurnyCoder dentro de un estudio sobre razonamiento con tokens novedosos en modelos de difusion de lenguaje. No es un modelo entrenado desde cero, sino un conjunto de adaptadores —filas de tokens aprendidas de forma selectiva y adaptadores de atencion de rango ocho— montados sobre el modelo base dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusion de tipo masked diffusion language model (MDLM) derivada de Qwen3-0.6B.

El objetivo del experimento es medir si la inyeccion de filas de embedding y adaptadores de bajo rango mejora la resolucion de tareas de razonamiento simbolico (el problema de los cuatro vasos con bolas de colores y permutaciones) frente al modelo donante sin adaptar. Los resultados publicados muestran diferencias dentro del ruido estadistico en las tareas objetivo, con una mejora pequena pero con intervalo de confianza que excluye el cero en la tarea de transferencia a GSM.

Es relevante ahora como ejemplo metodologico: documenta de forma pre-registrada, con intervalos de confianza y predicciones en bruto, un intento de mejora sobre un modelo de difusion de 0,6 mil millones de parametros. No esta pensado como modelo de produccion, sino como artefacto reproducible de investigacion. El repositorio pesa 0,0 GB en el momento de la consulta y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre masked diffusion language model (MDLM) derivado de Qwen3-0.6B |
| Parametros totales | 0,6 mil millones (modelo base); adaptadores de rango 8 y filas de tokens selectivas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (adaptadores cargados con un loader propio del estudio) |

## Arquitectura y entrenamiento

El modelo base es una variante de difusion de Qwen3-0.6B, es decir, un transformer pequeno adaptado al paradigma de masked diffusion: en lugar de generar tokens de izquierda a derecha, el modelo aprende a reconstruir tokens enmascarados mediante un proceso iterativo de denoising. Sobre esa base, el checkpoint cups-text-17 anade dos componentes: filas de embedding de tokens aprendidas de forma selectiva y adaptadores de atencion de rango ocho. El autor indica que el fichero de adaptadores requiere un loader especifico, el "row-overlay loader" del estudio, y que debe ejecutarse desde el codigo de investigacion anclado a un commit concreto.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El pipeline declarado en Hugging Face es reinforcement-learning, aunque la model card no detalla el algoritmo de optimizacion ni la funcion de recompensa. La innovacion tecnica destacable es el propio metodo de overlay de filas y adaptadores de bajo rango sobre un modelo de difusion, evaluado con una metodologia pre-registrada que compara el modelo propio, el donante, un baseline aleatorio y un baseline directo sobre las mismas preguntas y muestras de respuesta.

## Capacidades

- Generacion de texto mediante decodificacion por difusion (denoising iterativo de tokens enmascarados).
- Razonamiento simbolico sobre permutaciones y sustituciones en un problema de cuatro vasos con bolas de colores.
- Transferencia limitada a problemas aritmeticos de tipo GSM, segun la evaluacion transfer-gsm.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre difusion de lenguaje: el checkpoint sirve como punto de partida reproducible para estudiar si los adaptadores de bajo rango y las filas de tokens mejoran el razonamiento en modelos MDLM, ejecutando el comando `uv run novel-tokens solve` documentado por el autor.
- Reproduccion de experimentos pre-registrados: el registro de resultados incluye predicciones en bruto, intervalos de confianza y decisiones de fallback, lo que permite auditar el analisis estadistico paso a paso.
- Estudio de tecnicas de adaptacion eficiente: los adaptadores de rango ocho y el overlay de filas son un caso concreto para comparar con LoRA, prefix tuning u otras tecnicas de bajo rango sobre modelos de difusion.
- Evaluacion de transferencia entre tareas: la tabla test-long y transfer-gsm permite analizar si una mejora en tareas de permutacion se traslada a razonamiento aritmetico, con intervalos de confianza explicitos.
- Docencia y formacion: el repositorio y el codigo anclado a un commit concreto facilitan explicar como se disena un experimento con grupo de control (donante), baseline aleatorio y baseline directo.
- Base para ablaciones: al ser un checkpoint pequeno (0,6 mil millones de parametros) sobre un modelo de difusion, permite iterar rapidamente en GPUs de consumo para probar variantes del loader o del entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de acierto sobre problemas de evaluacion, con diferencia en puntos porcentuales frente al modelo donante):

| Evaluacion | Problemas | Propio % | Donante % | Aleatorio % | Directo % | Diferencia pp | IC 95% pp |
|---|---:|---:|---:|---:|---:|---:|---|
| test-cups | 4096 | 23,97 | 24,44 | 24,85 | 24,78 | -0,46 | -1,37 a 0,42 |
| test-long | 1024 | 25,29 | 23,63 | 24,02 | 25,39 | 1,66 | -0,20 a 3,52 |
| transfer-gsm | 1319 | 3,79 | 1,97 | 4,70 | 6,90 | 1,82 | 0,53 a 3,11 |
| valid-00000 | 128 | 24,22 | 22,66 | — | — | 1,56 | -5,47 a 8,59 |
| valid-00512 | 128 | 29,69 | 29,69 | — | — | 0,00 | -4,69 a 4,69 |
| valid-00768 | 128 | 27,34 | 26,56 | — | — | 0,78 | -2,34 a 3,91 |
| valid-01024 | 128 | 25,78 | 24,22 | — | — | 1,56 | -4,69 a 7,81 |

Lectura: en la tarea principal (test-cups) el checkpoint no supera al donante y queda ligeramente por debajo del baseline aleatorio. En test-long la mejora es positiva pero el intervalo incluye el cero. Solo en transfer-gsm la mejora frente al donante es significativa al 95% (0,53 a 3,11 pp), aunque el rendimiento absoluto (3,79%) queda por debajo del baseline directo (6,90%). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (0,6 mil millones de parametros) se situa en el rango de 1,5 a 2,5 GB en precision de 16 bits y por debajo de 1 GB en cuantizacion de 4 bits, como estimacion orientativa.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU de consumo con 8 GB o mas deberia ser suficiente para el modelo base.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas, aunque no hay confirmacion oficial.
- Opciones de despliegue: el autor exige el codigo de investigacion anclado (`uv run novel-tokens solve`) con su propio row-overlay loader; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-text-17 | 0,6 mil millones (base) + adaptadores | no disponible | Difusion MDLM con adaptadores de rango 8 y filas de tokens | Apache 2.0 | Hugging Face, requiere loader propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 (donante) | 0,6 mil millones | no disponible | Difusion MDLM sobre Qwen3-0.6B | no disponible | Hugging Face |
| Qwen3-0.6B (base original) | 0,6 mil millones | 32 768 tokens (segun la familia Qwen3) | Transformer autoregresivo | Apache 2.0 | Hugging Face |

La comparativa se limita al linaje directo del checkpoint, ya que no se dispone de datos de benchmarks estandar para situarlo frente a otros modelos de razonamiento de tamano similar.

## Limitaciones y advertencias

- Rendimiento en la tarea objetivo practicamente identico al azar (23,97% frente a 24,85% aleatorio en test-cups): no debe usarse como resolutor fiable del problema de los vasos.
- Transferencia a GSM muy baja en terminos absolutos (3,79%), por debajo del baseline directo (6,90%).
- No hay informacion sobre sesgos, datos de entrenamiento ni composicion del corpus, lo que impide evaluar riesgos de sesgo.
- Riesgo de alucinacion no cuantificado; el modelo base es de difusion y de muy pequeno tamano.
- Requiere un loader especifico del estudio y un commit concreto del repositorio; no es un checkpoint plug-and-play en frameworks estandar.
- Repositorio de 0,0 GB y sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el autor no declara idoneidad para produccion; el checkpoint esta disenado como material de investigacion.
- Idiomas soportados no declarados; no debe asumirse soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-text-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Codigo de investigacion (commit anclado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/6a36147b886110a23a38cf7354c71759d35b5d54
- Registro del experimento (predicciones en bruto): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-text-17
- Analisis pre-registrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports

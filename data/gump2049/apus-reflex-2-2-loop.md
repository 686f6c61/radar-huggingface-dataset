# gump2049/APUS-Reflex-2.2-Loop

## Resumen

APUS Reflex 2.2 Loop es un checkpoint de decisión de opción múltiple derivado por ajuste fino de `apus-ailab/APUS_Reflex2.2`, publicado por el usuario `gump2049`. Su rasgo diferencial es un mecanismo de cálculo recurrente en espacio latente: el modelo ejecuta una primera pasada sobre el estado y las preguntas y, si el margen entre las dos opciones más probables es inferior a 0,15, activa hasta dos pasadas adicionales (tres en total) que pueden modificar la decisión si el margen mejora al menos 0,10. No genera borradores intermedios ni texto libre: devuelve opciones con sus probabilidades.

El repositorio ocupa 54,1 GB y la model card indica que el snapshot completo requiere unos 51 GiB de disco. El índice unificado cubre 851 tensores del backbone y 415 tensores recurrentes repartidos en cuatro shards, con ocho registros latentes que transportan el estado entre pasadas. El modelo declara soporte para inglés y chino, licencia Apache 2.0 y está etiquetado como `qwen3_5_text`, lo que sugiere una arquitectura de backbone de la familia Qwen 3.5, aunque no se detallan parámetros totales ni longitud de contexto.

La relevancia práctica es limitada pero específica: propone una alternativa a los métodos de decodificación especulativa o de *thinking* explícito, sustituyéndolos por pasadas recurrentes condicionales dentro del propio modelo. La documentación advierte de forma explícita de que no hay puntuaciones oficiales ni mediciones de latencia en GPU, y de que la verificación completa en GPU de esta distribución está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone de la familia `qwen3_5_text` y ruta recurrente latente condicional (hasta 3 pasadas) |
| Parametros totales | No disponible (el recuento de parámetros del Hub está sin verificar; no se debe inferir el tamaño a partir de él) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en `safetensors`; no se mencionan GGUF ni cuantizaciones de menor precisión) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (4 shards, índice unificado con 851 tensores de backbone y 415 tensores recurrentes) |

## Arquitectura y entrenamiento

El modelo parte de `apus-ailab/APUS_Reflex2.2` (revisión fijada `867cc8c050de230c6529c43bbe63f948db802040`) y añade una ruta recurrente entrenada sobre el backbone. El flujo de inferencia descrito en la model card es el siguiente: `state + questions -> primera pasada -> si margen >= 0,15, decisión inmediata`; en caso contrario se ejecutan las pasadas 2 y 3, y la decisión final solo se acepta si el margen mejora al menos 0,10 respecto a la primera pasada. Ocho registros latentes transportan el estado entre las capas repetidas.

La innovación técnica destacable es que la actualización condicional solo se aplica en las pasadas profundas: la primera pasada usa una proyección congelada y las pasadas 2 y 3 activan incrementos condicionales. La model card advierte de que plegar esos incrementos en todas las pasadas alteraría la primera decisión, y de que un cargador causal LM genérico puede ignorar la ruta recurrente. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. El conjunto de evaluación asociado es `gump2049/APUS-Reflex-2.2-Loop-Eval`, con 8 peticiones originales y 12 preguntas con respuestas independientes.

## Capacidades

- Tarea principal: decisión de opción múltiple con devolución de probabilidades por opción (`answers.pick1.choice` y probabilidades asociadas).
- Razonamiento iterativo en espacio latente mediante hasta tres pasadas recurrentes condicionadas por un umbral de margen (0,15) y un criterio de mejora (0,10).
- Modo de diagnóstico que fuerza tres pasadas y desactiva la puerta adaptativa (`--passes 3 --tau 0`).
- Trazado de ejecución (`--trace`) para inspeccionar el comportamiento de la ruta recurrente.
- Servicio HTTP local opcional con autenticación Bearer en `http://127.0.0.1:8000/v1/systemone`, previa definición de la variable `APUS_TOKEN`.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Evaluación de razonamiento matemático de opción múltiple: el ejemplo incluido en la model card plantea cuántas baldosas quedan tras retirar cinco de doce y devolver tres, con respuesta esperada `c` (10). El modelo devuelve opción y probabilidades, apto para bancos de preguntas tipo examen.
- Selección de respuesta en sistemas de clasificación cerrada: al no generar texto libre, encaja en pipelines donde la salida es una etiqueta entre un conjunto fijo de opciones y se necesita una probabilidad calibrada.
- Enrutamiento de consultas con presupuesto de cómputo adaptativo: la puerta de margen permite responder con una sola pasada en casos claros y gastar dos pasadas extra solo en casos ambiguos, útil en servicios con límite de latencia.
- Investigación sobre razonamiento recurrente en espacio latente: el modo `--trace` y el forzado de tres pasadas permiten comparar la primera decisión con la decisión tras pasadas adicionales, para estudiar si la recurrencia aporta mejora real.
- Reproducción de evaluaciones controladas: el repositorio de evaluación pareado con 8 peticiones y 12 preguntas sirve para verificar de forma reproducible el comportamiento del checkpoint antes de integrarlo.
- Despliegue de servicio interno de decisión: el servidor HTTP local con Bearer token permite exponer el modelo en una red privada para pruebas de integración con clientes propios.
- Análisis de calibración de probabilidades: al exponer las probabilidades por opción, se puede medir el margen y estudiar umbrales alternativos a 0,15 y 0,10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se hace ninguna afirmación de puntuación oficial ni de latencia, que la verificación completa en GPU de esta distribución está pendiente y que el ejemplo incluido no representa resultados formales.

## Requisitos de hardware

- Disco: unos 51 GiB para el snapshot completo; el repositorio del Hub ocupa 54,1 GB.
- VRAM estimada para inferencia: no disponible. La model card no publica cifras de VRAM; el hardware de referencia declarado es una RTX PRO 6000 con 96 GB, lo que sugiere que no está pensado para GPU de consumo.
- GPU recomendadas: RTX PRO 6000 (96 GB) como referencia; no se documentan otras.
- GPU de consumo: no disponible si cabe en RTX 4090, 3090 u otras; no se ofrecen cuantizaciones que reduzcan el requisito.
- Entorno: Linux x86-64, Python 3.12 en entorno virtual dedicado, Bash, CLI de Hugging Face, PyTorch 2.8.0 y GPU CUDA compatible; las versiones exactas están en `observed-versions.txt`.
- Opciones de despliegue: el runtime propio del repositorio (`run.sh verify`, `run.sh demo`, `run.sh serve`, `run.sh smoke`, `run.sh full`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la model card advierte de que un cargador causal LM genérico puede omitir la ruta recurrente.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (decisión de opción múltiple con pasadas recurrentes latentes), ni datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No hay puntuaciones oficiales ni mediciones de latencia; la verificación completa en GPU de esta distribución está pendiente y solo se comprobó la carga en CPU sin conexión y una única decisión de ejemplo.
- El recuento de parámetros del Hub está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- La tarea está restringida a decisión de opción múltiple; no es un modelo de generación de texto libre y no se documentan capacidades de tool calling, agentes, visión ni audio.
- Un cargador causal LM genérico puede ignorar los shards recurrentes y producir resultados distintos a los esperados; es obligatorio usar el runtime suministrado.
- Plegar las actualizaciones condicionales en todas las pasadas altera la primera decisión; cualquier modificación del flujo de inferencia invalida la comparabilidad.
- Cobertura lingüística limitada a inglés y chino; no se declara soporte de español.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse `LICENSE`, `THIRD_PARTY_NOTICES` y `merge_manifest.json` para atribución y detalles del checkpoint.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de clasificación cerrada, el riesgo se traslada a la selección incorrecta de opción, no a texto inventado.
- Sesgos conocidos: no disponibles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- La documentación está en inglés y chino; no hay versión en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex-2.2-Loop
- Dataset de evaluación: https://huggingface.co/datasets/gump2049/APUS-Reflex-2.2-Loop-Eval
- Modelo base: https://huggingface.co/apus-ailab/APUS_Reflex2.2
- Revisión fijada del modelo base: https://huggingface.co/apus-ailab/APUS_Reflex2.2/tree/867cc8c050de230c6529c43bbe63f948db802040

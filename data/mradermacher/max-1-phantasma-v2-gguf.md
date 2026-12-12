# mradermacher/Max-1-phantasma-v2-GGUF

## Resumen

Max-1-phantasma-v2-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF del modelo Max-1-phantasma-v2, desarrollado originalmente por MaximusAILabs y convertido a GGUF por el usuario mradermacher. El modelo base cuenta con aproximadamente 1.728 millones de parámetros (1,73 mil millones), lo que lo sitúa en la categoría de modelos pequeños, adecuados para inferencia en hardware de consumo. La información disponible no especifica la arquitectura interna, el contexto máximo ni los datos de entrenamiento del modelo original.

El repositorio ofrece un conjunto de cuantizaciones que abarca desde Q2_K hasta F16, pasando por Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 e IQ4_XS. Esta variedad permite desplegar el modelo en entornos con restricciones muy distintas de memoria, desde dispositivos con poca VRAM hasta servidores con GPU de gama alta. El pipeline declarado es conversacional y las etiquetas incluyen compatibilidad con endpoints.

La relevancia de esta ficha radica en que documenta una cuantización de un modelo del que apenas existe información pública verificable. El repositorio tiene cero descargas y un único like en el momento de la consulta, y la model card del autor original no está incluida en la información proporcionada. Por tanto, muchos campos de esta ficha se marcan como "no disponible" siguiendo la política de no inventar datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.728.801.600 (1,73 mil millones) |
| Parametros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo original se distribuye presumiblemente en safetensors, aunque no se confirma en la información disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Max-1-phantasma-v2 en los datos proporcionados. El recuento de parámetros (1,73 mil millones) es compatible con un transformer decoder-only de tamaño pequeño, pero no se confirma ni el tipo de atención, ni si emplea técnicas como atención lineal, decodificación especulativa o mezcla de expertos. Tampoco se conocen el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o ajuste supervisado.

La única información técnica verificable procede de los metadatos del repositorio de cuantización: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica que la conversión se realizó desde pesos en formato Hugging Face mediante el flujo habitual de llama.cpp. El repositorio ocupa 15,9 GB en total, coherente con la suma de todas las variantes de cuantización incluidas.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es "conversational" y la etiqueta `endpoints_compatible` sugiere uso previsto en APIs de chat.
- No se ha confirmado soporte de tool calling o function calling.
- No se ha confirmado soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se ha confirmado modo de razonamiento (etiquetas think), visión, audio ni otras capacidades especiales.
- El tamaño del modelo (1,73 mil millones de parámetros) limita razonablemente sus capacidades frente a modelos de mayor escala, aunque no se dispone de evaluaciones que lo confirmen.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: con 1,73 mil millones de parámetros y cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en una estación de trabajo sin GPU dedicada, lo que permite iterar sobre prompts y flujos de diálogo antes de migrar a un modelo mayor.
- Despliegue en el borde o en dispositivos con poca memoria: la variante Q2_K o Q3_K_S reduce el peso del modelo lo suficiente para entornos con 2-4 GB de RAM o VRAM, útil para demos locales o aplicaciones embebidas.
- Generación de texto de bajo coste en pipelines internos: al ser un modelo pequeño, el coste por token en GPU es reducido, lo que lo hace apto para tareas de resumen, clasificación o reescritura en volúmenes moderados.
- Experimentación con cuantizaciones: el repositorio incluye doce variantes, lo que permite comparar la degradación de calidad entre Q2_K y F16 en una misma tarea y elegir el compromiso adecuado.
- Servicio de chat con llama.cpp u Ollama: el formato GGUF es nativo para estas herramientas, de modo que se puede levantar un endpoint compatible con OpenAI en minutos.
- Evaluación comparativa de modelos pequeños: sirve como línea base para estudiar el comportamiento de modelos de 1,7 mil millones de parámetros en tareas conversacionales antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada según el tamaño de archivo de cada cuantización, no confirmada por el autor):
  - Q2_K: en torno a 1 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: en torno a 1,2-1,5 GB.
  - Q4_K_S / Q4_K_M / IQ4_XS: en torno a 1,5-1,8 GB.
  - Q5_K_S / Q5_K_M: en torno a 1,8-2,1 GB.
  - Q6_K: en torno a 2,1-2,4 GB.
  - Q8_0: en torno a 2,7-3 GB.
  - F16: en torno a 3,5-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para F16; una GTX 1650, RTX 3050 o superior es suficiente para las cuantizaciones Q4 y Q5. Para F16 se recomienda una RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluidas tarjetas de gama de entrada con 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Max-1-phantasma-v2-GGUF | 1,73 mil millones | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Qwen3-30B-A3B-abliterated-GGUF | 30 mil millones (MoE, ~3 mil millones activos) | no disponible en la información | no disponible | GGUF | Hugging Face (mradermacher) |
| Qwen3.8-9B-Distill-uncensored-heretic | ~9 mil millones | no disponible en la información | no disponible | GGUF | Hugging Face (mradermacher) |

La comparativa se limita a otros repositorios del mismo cuantizador mencionados en la búsqueda web, ya que no se dispone de datos de rendimiento ni de especificaciones completas de Max-1-phantasma-v2. No se han identificado modelos comparables de la misma categoría con información verificable en la documentación disponible.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas que cuantifiquen este riesgo para este modelo concreto.
- Limitaciones de contexto e idioma: se desconocen la ventana de contexto y los idiomas soportados, por lo que no se puede garantizar un comportamiento correcto fuera del inglés o del castellano sin validación previa.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo original en MaximusAILabs/Max-1-phantasma-v2 antes de cualquier despliegue en producción.
- El repositorio tiene cero descargas y un único like, lo que indica ausencia de validación comunitaria; conviene tratar el modelo como no probado en entornos reales.
- La model card del autor original no está incluida en la información disponible, por lo que no se pueden verificar afirmaciones sobre calidad, seguridad o datos de entrenamiento.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia en un modelo de solo 1,73 mil millones de parámetros; se recomienda validar la calidad antes de usarlas en producción.

## Enlaces

- Repositorio de cuantización: https://huggingface.co/mradermacher/Max-1-phantasma-v2-GGUF
- Modelo original: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v2
- Perfil del cuantizador en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del cuantizador: https://github.com/mradermacher
- Otro repositorio del mismo cuantizador (referencia): https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF

# mradermacher/toolguard-4b-GGUF

## Resumen

ToolGuard-4B es un modelo de lenguaje de 4.022 millones de parametros (aproximadamente 4B) especializado en el uso de herramientas (*tool use*), desarrollado originalmente por el usuario zereraz y publicado en Hugging Face bajo el identificador `zereraz/toolguard-4b`. La version aqui descrita es la cuantizacion GGUF realizada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo esta afinado mediante GRPO (*Group Relative Policy Optimization*), una tecnica de aprendizaje por refuerzo orientada a mejorar la precision en la seleccion y ejecucion de herramientas. Los tags de la model card incluyen `tool-use`, `grpo`, `white-circle` y `halo`, lo que sugiere un entrenamiento centrado en tareas de invocacion de funciones y agentes. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece una alternativa ligera (4B parametros) para pipelines de agentes y function calling que pueden ejecutarse en GPU de consumo. Sin embargo, la informacion publica disponible es muy limitada: no se detallan la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, por lo que muchos parametros tecnicos deben considerarse como "no disponibles".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base `zereraz/toolguard-4b`. Por el tamano (4B parametros) y la libreria declarada (`transformers`), se trata presumiblemente de un transformer decoder-only, pero no se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones. El tag `grpo` indica que el ajuste fino se realizo mediante *Group Relative Policy Optimization*, un algoritmo de RL que optimiza la politica del modelo comparando respuestas dentro de un grupo, lo que resulta adecuado para tareas con recompensas verificables como la correcta invocacion de herramientas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. Los tags `white-circle` y `halo` no tienen explicacion en la documentacion disponible y podrian referirse a componentes internos del pipeline de entrenamiento o a nombres de proyectos del autor. Tampoco se detalla la longitud de contexto nativa del modelo.

## Capacidades

- Generacion de texto conversacional en ingles (el modelo esta etiquetado como `conversational`).
- Uso de herramientas (*tool use*): el entrenamiento con GRPO esta orientado a la seleccion e invocacion correcta de funciones.
- Soporte de *function calling* y *tool calling*, segun los tags del modelo.
- Capacidad de agentes y razonamiento multi-paso, derivada de su especializacion en tool use.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- **Atencion al cliente automatizada con invocacion de APIs**: el modelo puede gestionar conversaciones multi-turno e invocar herramientas de consulta de pedidos o gestion de tickets, siempre que la longitud de contexto (no publicada) sea suficiente para el historial de la conversacion.
- **Agentes de automatizacion de tareas internas**: integrado en un orquestador de agentes, ToolGuard-4B puede decidir que herramienta invocar (busqueda, calculo, consulta a base de datos) en cada paso de un flujo multi-paso.
- **Generacion de codigo asistida por herramientas**: en pipelines de CI/CD, el modelo puede seleccionar y ejecutar funciones de linting, testing o despliegue mediante function calling.
- **Asistentes de consulta a bases de datos**: el modelo puede traducir preguntas en lenguaje natural a invocaciones de herramientas de consulta SQL, aprovechando su entrenamiento en tool use.
- **Prototipado rapido en GPU de consumo**: gracias a las cuantizaciones GGUF (desde 1,8 GB en Q2_K), es viable desplegarlo en portatiles o estaciones con GPU de gama media para pruebas de concepto de agentes.
- **Enrutamiento de intenciones en sistemas conversacionales**: el modelo puede clasificar la intencion del usuario y derivar a la herramienta o servicio adecuado en arquitecturas de microservicios.
- **Automatizacion de tareas de soporte tecnico**: invocacion de herramientas de diagnostico (ping, consulta de logs) en flujos de resolucion de incidencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (solo pesos, sin overhead de contexto):
  - Q2_K: aproximadamente 1,8 GB
  - Q4_K_M: aproximadamente 2,6 GB
  - Q8_0: aproximadamente 4,4 GB
  - f16: aproximadamente 8,2 GB
- **GPU recomendadas**: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para versiones de mayor precision.
- **Cabe en GPU de consumo**: si, en la mayoria de GPU consumer modernas (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) usando cuantizaciones Q4 o Q5.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, aunque no se confirma compatibilidad explicita.
- **Latencia y throughput**: no disponibles. Dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| toolguard-4b (este) | ~4B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en tool use via GRPO |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo generalista con soporte de tool calling |
| Llama-3.2-3B-Instruct | 3B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Generalista, requiere licencia especifica para uso comercial |
| Hermes-3-Llama-3.2-3B | 3B | 128K (segun documentacion publica de Nous) | Llama 3.2 Community License | safetensors, GGUF | Afinado para function calling y agentes |

Nota: los datos de contexto y licencia de los modelos comparativos provienen de su documentacion publica y no de la informacion proporcionada en esta ficha; se incluyen como referencia orientativa. No se dispone de benchmarks comparativos de toolguard-4b.

## Limitaciones y advertencias

- **Informacion tecnica escasa**: no se publican contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- **Idioma**: el modelo esta entrenado y etiquetado unicamente para ingles; su rendimiento en castellano no esta garantizado.
- **Riesgo de alucinacion**: como todo modelo de 4B, puede generar invocaciones de herramientas inexistentes o argumentos incorrectos, especialmente en flujos multi-paso complejos.
- **Sesgos**: no se documentan evaluaciones de sesgo; al ser un modelo pequeno y con datos no publicados, los sesgos pueden ser dificiles de predecir.
- **Licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero el modelo base `zereraz/toolguard-4b` debe verificarse por si tuviera condiciones adicionales (la model card indica Apache 2.0, pero conviene confirmar en el repositorio original).
- **Cuantizaciones de baja calidad**: las versiones Q2_K y Q3_K_M pueden degradar notablemente la precision en tool calling; se recomienda Q4_K_M o superior para produccion.
- **Fecha de creacion**: el repositorio figura creado en 2026-12-11, fecha futura respecto a la redaccion de esta ficha; conviene verificar la vigencia y posibles actualizaciones del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/toolguard-4b-GGUF
- Modelo base: https://huggingface.co/zereraz/toolguard-4b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#toolguard-4b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

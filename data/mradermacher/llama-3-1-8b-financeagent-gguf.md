# mradermacher/Llama-3.1-8B-FinanceAgent-GGUF

## Resumen

Llama-3.1-8B-FinanceAgent es un ajuste fino (fine-tuning) del modelo Llama 3.1 8B de Meta, especializado en analisis financiero y uso de herramientas (tool use). El modelo original fue desarrollado por el usuario Rumiii y entrenado sobre el dataset `snorkelai/agent-finance-reasoning`, orientado a tareas de razonamiento financiero con llamadas a funciones, consultas SQL y analisis de documentos regulatorios como los formularios 10-K de la SEC. Esta ficha corresponde concretamente a la version cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones (desde Q2_K de 3,3 GB hasta f16 de 16,2 GB), lo que permite ejecutarlo tanto en GPUs de consumo como en servidores. Al estar basado en Llama 3.1, hereda una ventana de contexto de 128.000 tokens, capacidad multilingue (aunque el ajuste fino se centra en ingles) y soporte nativo de tool calling, caracteristicas clave para agentes financieros que necesitan consultar datos estructurados y documentos extensos.

El modelo resuelve el problema de automatizar flujos de analisis financiero que requieren combinar razonamiento sobre texto no estructurado (informes anuales, notas de prensa) con consultas a bases de datos y APIs. Su tamano de 8.000 millones de parametros lo situa en un punto de equilibrio entre calidad y coste de inferencia, adecuado para despliegues en produccion con hardware moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de 128.000 entradas. El ajuste fino se realizo sobre el dataset `snorkelai/agent-finance-reasoning`, que segun la model card constituye la unica fuente de datos de entrenamiento declarada. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Los tags del modelo indican un enfasis en razonamiento con agentes, uso de herramientas, function calling, consultas SQL y analisis de formularios 10-K de la SEC.

La publicacion de mradermacher es una cuantizacion estatica del modelo original de Rumiii, generada con llama.cpp. No se han aplicado cuantizaciones ponderadas por imatrix (weighted/imatrix quants) segun indica el autor, aunque podrian solicitarse mediante discusion en la comunidad. La cuantizacion estatica preserva los pesos del ajuste fino original y reduce el tamano del modelo entre un 20 % y un 80 % segun el tipo elegido.

## Capacidades

- Generacion de texto y razonamiento financiero especializado sobre documentos regulatorios y datos de mercado.
- Uso de herramientas (tool calling / function calling) para invocar APIs externas y consultar datos estructurados.
- Generacion y ejecucion de consultas SQL para extraer informacion de bases de datos financieras.
- Analisis de formularios 10-K de la SEC y otros documentos regulatorios.
- Razonamiento multi-paso orientado a agentes (planificacion, ejecucion de herramientas, sintesis de resultados).
- Conversacion multi-turno con mantenimiento de contexto.
- Capacidades multilingues heredadas de Llama 3.1, aunque el ajuste fino esta orientado al ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Analisis automatizado de informes 10-K: el modelo puede ingerir secciones extensas de formularios anuales y extraer metricas clave (ingresos, margenes, riesgos) aprovechando la ventana de contexto de 128.000 tokens para procesar documentos completos sin fragmentacion excesiva.
- Agente de consultas SQL sobre bases de datos financieras: dado un esquema de base de datos, el modelo genera consultas SQL para responder preguntas de negocio, integrándose en pipelines de business intelligence mediante function calling.
- Asistente de investigacion de inversiones: combinacion de busqueda en APIs de datos de mercado (precios, ratios) con sintesis de noticias y estados financieros para producir resumenes razonados.
- Automatizacion de conciliacion y extraccion de datos: procesamiento de estados financieros y facturas para extraer campos estructurados y validarlos contra registros contables mediante llamadas a funciones.
- Chatbot de atencion al cliente en banca: gestion de conversaciones multi-turno con acceso a herramientas internas para consultar saldos, productos y condiciones, con respuestas fundamentadas en datos reales.
- Generacion de informes de cumplimiento normativo: redaccion de borradores de informes regulatorios a partir de datos extraidos de formularios SEC y bases de datos internas, con trazabilidad de las fuentes consultadas.
- Evaluacion de riesgo crediticio asistida: analisis de estados financieros de contrapartes y generacion de resumenes de riesgo con soporte de consultas SQL a sistemas internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye overhead de contexto, orientativo):
  - Q2_K (3,3 GB): ~4-5 GB de VRAM.
  - Q4_K_M (5,0 GB): ~6-7 GB de VRAM.
  - Q5_K_M (5,8 GB): ~7-8 GB de VRAM.
  - Q8_0 (8,6 GB): ~10-11 GB de VRAM.
  - f16 (16,2 GB): ~17-18 GB de VRAM.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4090 24 GB (permite Q8_0 o f16 con contexto amplio).
  - Profesional: A100 40/80 GB, H100, L40S para despliegues con contexto largo y concurrencia.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6 GB hasta f16 en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (requiere conversion a safetensors o uso de variantes compatibles), TGI (con soporte GGUF limitado). El formato GGUF esta optimizado para llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia general para un modelo de 8B en Q4_K_M sobre RTX 4090, se esperan decenas de tokens por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.1-8B-FinanceAgent (este) | 8,0 B | 128.000 | Finanzas, tool use, SQL, 10-K | llama3.1 | GGUF, safetensors (base) |
| Llama 3.1 8B Instruct | 8,0 B | 128.000 | Proposito general, instrucciones | llama3.1 | safetensors, GGUF |
| Qwen2.5 7B Instruct | 7,6 B | 128.000 | Proposito general, multilingue, codigo | Apache 2.0 | safetensors, GGUF |
| Mistral 7B Instruct | 7,2 B | 32.000 | Proposito general | Apache 2.0 | safetensors, GGUF |

La ventaja principal del modelo frente a las alternativas generalistas es su especializacion en flujos financieros con agentes y tool calling, entrenado sobre un dataset especifico de razonamiento financiero. Sin embargo, no se dispone de benchmarks comparativos que cuantifiquen esa ventaja. Frente a Qwen2.5 y Mistral, la licencia llama3.1 es mas restrictiva que Apache 2.0 para ciertos usos comerciales a gran escala.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Llama 3.1, hereda los sesgos del modelo base y del dataset de ajuste fino.
- Riesgo de alucinacion: presente como en cualquier LLM; en dominio financiero el riesgo es critico, ya que cifras o referencias regulatorias inventadas pueden tener consecuencias legales o economicas. Se recomienda validacion humana y verificacion contra fuentes primarias.
- Limitaciones de contexto o idioma: el ajuste fino esta orientado al ingles; el rendimiento en castellano u otros idiomas no esta garantizado. La ventana de 128.000 tokens es la de Llama 3.1, pero no se confirma que el ajuste fino haya sido entrenado con contextos largos.
- Restricciones de licencia: la licencia llama3.1 impone condiciones de uso comercial (politica de uso aceptable de Meta, obligaciones de atribucion y restricciones para empresas con mas de 700 millones de usuarios mensuales). Revisar antes de uso en produccion.
- Caveat de produccion: el modelo es una cuantizacion estatica sin imatrix; las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente el rendimiento en tareas de razonamiento financiero. Se recomienda Q4_K_M o superior para uso real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria; no hay evidencia publica de calidad mas alla de la model card del autor original.
- No se declaran evaluaciones de seguridad, red teaming ni alineacion especificas para el dominio financiero.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Llama-3.1-8B-FinanceAgent-GGUF
- Modelo base original: https://huggingface.co/Rumiii/Llama-3.1-8B-FinanceAgent
- Dataset de entrenamiento: https://huggingface.co/datasets/snorkelai/agent-finance-reasoning
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Llama-3.1-8B-FinanceAgent-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Empresa responsable de la cuantizacion: https://www.nethype.de/

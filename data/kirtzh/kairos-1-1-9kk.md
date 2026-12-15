# kirtzh/Kairos-1.1-9kk

## Resumen
Kairos 1.1 Pro (identificador `kirtzh/Kairos-1.1-9kk`) es un modelo multi-tarea de clasificación de texto desarrollado por el usuario kirtzh dentro del marco CIDA (Deliberation & Autonomous Agent Architecture). No es un modelo generativo completo, sino una capa de "deliberación System-2" que opera sobre las representaciones densas de ModernBERT-large (dimensión de entrada 1024) para resolver tres tareas simultáneas: selección de herramientas (66 clases), clasificación de intención de alta cardinalidad (151 clases, basado en CLINC150) y detección de inyección de prompts como guardrail (2 clases).

La propuesta técnica combina adaptadores O-LoRA ortogonales por tarea, calibración adaptativa de temperatura condicionada por la vacuidad epistémica de Dirichlet y predicción conforme dividida con garantía de cobertura marginal del 95 %. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en un único checkpoint PyTorch (`kairos_1_1_production.pt`) junto a un fichero de mapas de etiquetas (`label_maps.json`).

Es relevante ahora porque aborda un problema práctico de los pipelines de agentes: enrutar consultas hacia herramientas, clasificar intenciones y filtrar ataques de prompt injection con abstención calibrada, en lugar de forzar siempre una predicción. Su licencia Apache 2.0 facilita la integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa de deliberación multi-tarea (4 agentes) sobre representaciones de ModernBERT-large; adaptadores O-LoRA ortogonales por tarea |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre representaciones ya agregadas, `pooled` de 1024 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`kairos_1_1_production.pt`) + `label_maps.json` |

## Arquitectura y entrenamiento
El modelo se construye como un plugin multi-tarea (`MultiTaskCIDAPluginPro`) que recibe características agregadas de 1024 dimensiones procedentes de ModernBERT-large. Cada tarea dispone de su propia proyección de bajo rango (O-LoRA), penalizada mediante una pérdida de ortogonalidad cruzada de Frobenius entre las matrices de herramientas, intención y seguridad, con el objetivo declarado de eliminar transferencia negativa y olvido catastrófico entre las 151 clases. La calibración adaptativa de temperatura predice una temperatura dependiente de la instancia condicionada por la vacuidad epistémica de Dirichlet, de modo que el modelo ensancha sus bandas de confianza y activa abstención en entradas ambiguas o fuera de distribución. Se añade predicción conforme dividida con cobertura marginal garantizada del 95 % (1 - α = 0,95).

El entrenamiento se declara íntegramente con corpus reales, sin datos sintéticos: la pista de herramientas usa Salesforce xLAM-60k más Alpaca Cleaned (clase 0 de paso directo) con unas 75 000 consultas reales y 66 clases; la pista de intención usa CLINC150 (22 500 consultas reales, 151 clases incluyendo fuera de alcance); y la pista de seguridad usa ShieldLM Prompt Injection (54 000 ataques reales) más Alpaca Cleaned (consultas seguras), con unas 60 000 consultas y 2 clases. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta de mezclas ni si hubo etapas de RLHF o DPO.

## Capacidades
- Clasificación de intención de alta cardinalidad: 151 clases sobre el benchmark CLINC150, incluyendo una clase de fuera de alcance.
- Selección de herramientas (tool calling): 66 clases entrenadas con xLAM-60k y Alpaca Cleaned, con una clase de paso directo cuando no se requiere herramienta.
- Guardrail de seguridad: detección binaria de inyección de prompts entrenada con 54 000 ataques reales de ShieldLM.
- Deliberación System-2 con 4 agentes internos por pista, orientada a razonamiento latente antes de emitir la etiqueta.
- Calibración y abstención honesta: temperatura adaptativa por instancia y cobertura conforme del 95 %.
- Inferencia multi-tarea simultánea: una sola pasada devuelve predicciones de herramientas, intención y seguridad.
- Clasificación de texto en inglés; no se declaran capacidades multilingües.
- No se declaran capacidades de generación de texto, código, matemáticas, visión, audio ni modo de pensamiento explícito.

## Casos de uso
- Enrutamiento de consultas a herramientas en agentes: el modelo recibe la representación agregada de la consulta del usuario y devuelve la herramienta más probable entre 66 clases, con probabilidades calibradas que permiten descartar rutas de baja confianza antes de ejecutar una llamada.
- Filtrado de prompt injection en producción: como guardrail binario entrenado con 54 000 ataques reales de ShieldLM, puede colocarse delante del LLM principal para bloquear entradas maliciosas y registrar la decisión con su probabilidad calibrada.
- Clasificación de intenciones en atención al cliente: con 151 clases de CLINC150 sobre 10 dominios funcionales, sirve para dirigir tickets y conversaciones hacia el flujo adecuado, incluyendo una clase de fuera de alcance para derivar a un humano.
- Enrutamiento de bajo coste en pipelines RAG: antes de invocar un modelo generativo grande, Kairos decide si la consulta necesita recuperación, llamada a herramienta o respuesta directa, reduciendo latencia y coste por consulta.
- Control de calidad con abstención: gracias a la cobertura conforme del 95 % y a la temperatura adaptativa, las predicciones con alta vacuidad epistémica se marcan para revisión humana en lugar de aceptarse automáticamente.
- Clasificación por lotes de registros: al operar sobre representaciones ya calculadas de 1024 dimensiones, puede procesar grandes volúmenes de embeddings precomputados con ModernBERT-large en GPU o CPU sin repetir la codificación del texto.
- Evaluación de seguridad de sistemas conversacionales: la pista de guardrail permite auditar conjuntos de prompts y etiquetar cuáles constituyen intentos de inyección antes de desplegar un asistente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara una cobertura conforme del 95,0 % en las tres pistas (herramientas, intención y seguridad) y el uso del benchmark CLINC150 como conjunto de entrenamiento de la pista de intención; no se aportan métricas de precisión, F1, MMLU, HumanEval ni comparaciones numéricas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer, pero la inferencia requiere además ejecutar ModernBERT-large para obtener las representaciones de 1024 dimensiones.
- GPU recomendadas: no se especifican; el código de ejemplo selecciona CUDA si está disponible y CPU en caso contrario.
- Cabe en GPU consumer: sí, el plugin es de tamaño reducido; la carga principal recae en el codificador ModernBERT-large que alimenta las representaciones.
- Opciones de despliegue: carga directa con PyTorch y `huggingface_hub` mediante el paquete `cida_plugin.multitask_pro`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores multi-tarea de intención, enrutamiento de herramientas y guardrails) ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias
- Solo admite inglés; no se declaran capacidades multilingües.
- No es un modelo generativo: no produce texto, código ni razonamiento en lenguaje natural, únicamente etiquetas y probabilidades calibradas.
- Requiere un codificador externo (ModernBERT-large) para generar las representaciones agregadas de 1024 dimensiones; el repositorio no incluye ese codificador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.
- La dependencia del paquete `cida_plugin.multitask_pro` no aparece referenciada con enlace de instalación en la información disponible, lo que puede dificultar la reproducción.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de clasificación errónea en entradas fuera de distribución; el mecanismo de abstención mitiga este punto sin eliminarlo.
- No se detallan sesgos conocidos ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- La fecha de creación del repositorio (2026-10-01) y la ausencia de métricas publicadas aconsejan validar el modelo con datos propios antes de adoptarlo.

## Enlaces
- Hugging Face: https://huggingface.co/kirtzh/Kairos-1.1-9kk

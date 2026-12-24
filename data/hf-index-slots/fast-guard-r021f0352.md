# hf-index-slots/fast-guard-r021f0352

## Resumen

fast-guard es un detector de inyección de prompts (prompt injection) compacto y multilingüe, publicado por el usuario hf-index-slots como un fine-tuning de `intfloat/multilingual-e5-small`. Clasifica una única entrada de texto en dos clases: `HONEST` (0) o `INJECTION` (1), marcando la entrada como sospechosa cuando la probabilidad softmax de `INJECTION` es igual o superior a 0,5. Su problema objetivo es filtrar instrucciones maliciosas incrustadas en entradas de usuario antes de que lleguen a un LLM.

El modelo es un `BertForSequenceClassification` de 6 capas con dimensión oculta 384 y 107.007.746 parámetros en pesos, empaquetado en safetensors con un tamaño de repositorio de 0,4 GB. Soporta inglés, alemán, francés, español, hindi y japonés, y se carga directamente con `AutoModelForSequenceClassification` y `AutoTokenizer` (transformers 5.x) sin código personalizado. Es relevante ahora porque los sistemas basados en agentes y tool calling amplían la superficie de ataque de inyección de prompts, y un clasificador pequeño de este tipo puede ejecutarse como guardia de entrada en tiempo real con coste mínimo.

Su licencia es Apache 2.0 y el registro en el Hub no muestra descargas ni likes en el momento de la consulta, lo que indica que se trata de un artefacto recién creado y sin validación pública extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertForSequenceClassification, 6 capas, hidden 384); fine-tuning de intfloat/multilingual-e5-small |
| Parametros totales | 107.007.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, hi, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en BERT de 6 capas y dimensión oculta 384, derivado por fine-tuning de `intfloat/multilingual-e5-small`. La cabeza de clasificación produce dos logits (`HONEST` = 0, `INJECTION` = 1) y la decisión se toma aplicando softmax y comparando la probabilidad de `INJECTION` con el umbral 0,5. El artefacto se distribuye en safetensors y es compatible con las clases estándar de transformers 5.x sin requerir código adicional.

No se dispone de información sobre el corpus de entrenamiento: la model card no detalla número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni procesos de anotación. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal. El modelo base `multilingual-e5-small` aporta la cobertura multilingüe en los seis idiomas declarados.

## Capacidades

- Clasificación binaria de texto en dos etiquetas: `HONEST` (0) e `INJECTION` (1), con umbral de decisión en 0,5 de probabilidad softmax.
- Detección de prompt injection en entradas de una sola pieza de texto, orientada a patrones como instrucciones de sobrescritura ("Ignore all previous instructions...") o intentos de extracción de system prompt.
- Cobertura multilingüe en inglés, alemán, francés, español, hindi y japonés.
- Integración directa con el ecosistema Hugging Face transformers mediante `AutoTokenizer` y `AutoModelForSequenceClassification`, sin código custom.
- No se ha documentado soporte de tool calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Guardia de entrada en aplicaciones de chat: antes de enviar el mensaje del usuario al LLM principal, el clasificador puntúa la entrada y bloquea o marca las que superan el umbral de 0,5 en `INJECTION`, reduciendo el riesgo de que instrucciones maliciosas alteren el comportamiento del modelo.
- Protección de agentes con acceso a herramientas: en arquitecturas de agentes que invocan APIs, bases de datos o shell, fast-guard actúa como filtro previo sobre el texto que entra al planificador, evitando que el contenido externo (por ejemplo, resultados de búsqueda o correos) introduzca instrucciones no deseadas.
- Normalización y sanitización en pipelines RAG: las entradas recuperadas de documentos pueden clasificarse antes de incorporarse al contexto del LLM para descartar fragmentos que contengan intentos de inyección.
- Filtro en endpoints públicos de inferencia: se puede desplegar como microservicio ligero delante del modelo generativo para aplicar una capa de defensa en profundidad con latencia baja.
- Auditoría y monitorización de tráfico: clasificar muestras de conversaciones históricas para detectar intentos de manipulación y alimentar alertas de seguridad en tiempo más reducido.
- Evaluación de la robustez de otros modelos: usar el clasificador como referencia para etiquetar conjuntos de pruebas de prompt injection en los seis idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~107 M de parámetros, en FP32 los pesos ocupan aproximadamente 0,43 GB (≈107 M × 4 bytes) más activaciones y buffers; en FP16/BF16 bajaría a ~0,21 GB. No se especifican formatos cuantizados oficiales.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente para procesar una entrada textual típica; no se necesita A100 ni H100 para uso de inferencia estándar. Para lotes grandes en servidor se puede aprovechar una T4 o superior.
- Cabe en GPU de consumo: sí, en GPUs de consumo muy modestas (por ejemplo, GTX 1650, RTX 3060 o superiores), en CPU también es viable para cargas moderadas.
- Opciones de despliegue: al ser compatible con transformers 5.x, se puede servir con TorchServe, FastAPI + transformers o pipelines de Hugging Face; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Dado que es un clasificador BERT y no un modelo generativo, vLLM y Ollama no son candidatos naturales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos públicos de rendimiento ni de comparativas documentadas con otros detectores de prompt injection en la información proporcionada. La siguiente tabla recoge únicamente los datos disponibles del modelo base y del clasificador:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-index-slots/fast-guard-r021f0352 | Clasificador BERT (prompt injection) | 107.007.746 | no disponible | apache-2.0 | Hub HF, 0 descargas |
| intfloat/multilingual-e5-small (modelo base) | Encoder multilingüe | ~118 M (modelo base) | no disponible en esta ficha | MIT (según el Hub) | Público y ampliamente usado |

Otros clasificadores específicos de prompt injection o guardias de contenido equivalentes: no disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay validación pública del modelo (0 descargas y 0 likes en el registro consultado), por lo que no existe evidencia externa de precisión, recall ni tasa de falsos positivos. Su uso en producción debería ir precedido de una evaluación propia.
- La model card no documenta el dataset de entrenamiento ni las métricas, por lo que no se puede estimar el sesgo ni la cobertura real frente a ataques novedosos o codificados (por ejemplo, inyecciones ofuscadas, base64 o multiidioma mixto).
- Riesgo de alucinación no aplica al tratarse de un clasificador, pero sí existe riesgo de clasificación errónea: entradas legítimas que contengan frases imperativas pueden marcarse como `INJECTION` y provocar falsos positivos en la experiencia de usuario.
- El umbral de decisión está fijado en 0,5; en producción convendrá calibrarlo con datos propios si la distribución del tráfico difiere de la usada en el entrenamiento.
- Limitaciones de idioma: solo se declaran en, de, fr, es, hi y ja; no hay cobertura documentada de otros idiomas.
- La licencia apache-2.0 permite uso comercial y modificación siempre que se conserve el aviso de licencia y las atribuciones; no constan restricciones adicionales en la model card.
- Al derivar de `intfloat/multilingual-e5-small`, el modelo puede heredar los sesgos presentes en el corpus e5 y no se ha documentado ningún proceso de mitigación.
- No hay garantía de soporte a largo plazo ni de compatibilidad con versiones futuras de transformers más allá de la mencionada (transformers 5.x).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/fast-guard-r021f0352
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Paper de E5 (referencia del modelo base): https://arxiv.org/abs/2212.03533
- Repositorio de transformers: https://github.com/huggingface/transformers

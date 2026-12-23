# mradermacher/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-i1-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-i1-GGUF es una colección de cuantizaciones en formato GGUF, generadas con método imatrix, del modelo base 3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated, un modelo de lenguaje conversacional de 2.288.831.488 parámetros (aproximadamente 2,3 B). El trabajo de cuantización lo firma mradermacher, un publicador habitual de cuantizaciones GGUF en el ecosistema Hugging Face, y cubre un abanico muy amplio de niveles de precisión, desde IQ1_S hasta Q6_K.

El modelo base es una variante "abliterated" de Aion-1.0-Instruct: se ha aplicado una técnica de ablación de direcciones en los pesos para reducir los mecanismos de rechazo aprendidos durante el ajuste, de modo que el modelo responde con menos evasivas. Sus etiquetas declaran soporte para ocho idiomas (inglés, alemán, español, portugués, italiano, francés, chino y japonés) y una licencia MIT.

Su relevancia práctica es inmediata: al ser un modelo de 2,3 B parámetros cuantizado en GGUF con decenas de variantes, permite ejecutar un asistente conversacional multilingüe en hardware de consumo modesto, incluidos portátiles sin GPU dedicada, y sirve como objeto de estudio para quienes investigan el efecto de la ablación de pesos sobre el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla configuración en la información disponible) |
| Parametros totales | 2.288.831.488 (aproximadamente 2,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; además de cuantizaciones estáticas en el repositorio hermano (archivo imatrix incluido) |
| Idiomas soportados | Inglés (en), alemán (de), español (es), portugués (pt), italiano (it), francés (fr), chino (zh), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se publica en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, cabezas de atención, tipo de atención, función de activación ni tokenizador). Los metadatos del Hub indican que es un modelo de transformer de 2.288.831.488 parámetros, etiquetado como "text-only", "chat" y "conversational", lo que indica un ajuste orientado a instrucciones y diálogo.

El proceso documentado en esta ficha es el de cuantización: mradermacher ha empleado cuantizaciones ponderadas tipo imatrix (etiquetadas i1), una técnica que calcula una matriz de importancias a partir de datos de calibración para asignar más precisión a los tensores más sensibles. El archivo `.imatrix.gguf` (0,1 GB) se publica junto al resto para permitir que otros generen sus propias cuantizaciones. Se desconocen los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) y los detalles técnicos de la ablación aplicada para obtener la variante "Abliterated".

## Capacidades

- Generación de texto conversacional en modo instrucciones ("Instruct"), orientado a diálogo multi-turno.
- Capacidades multilingües declaradas para ocho idiomas: inglés, alemán, español, portugués, italiano, francés, chino y japonés.
- Comportamiento "abliterated": el autor declara que el modelo está "uncensured", es decir, que la ablación reduce las negativas de rechazo aprendidas en el ajuste. No hay evaluación pública del impacto de esa ablación sobre la calidad.
- Modelo solo texto ("text-only"): no hay visión, audio ni otras modalidades.
- Compatibilidad con `transformers`, `text-generation-inference` y el ecosistema GGUF (llama.cpp, Ollama y similares).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en portátiles: con cuantizaciones Q4_K_M (1,6 GB) o Q3_K_M (1,3 GB), el modelo cabe en RAM convencional y permite un chatbot multilingüe sin conexión ni coste de API.
- Generación de texto en español y otros idiomas europeos: las etiquetas declaran soporte para es, de, fr, it, pt, lo que lo hace adecuado para prototipos de redacción y respuesta en esos idiomas, sujeto a verificación experimental porque no hay benchmarks publicados.
- Clasificación y extracción de información en flujos batch: al ser un modelo pequeño de 2,3 B, se puede procesar grandes volúmenes de texto con coste bajo en CPU o en GPU modesta, usando Q4_K_S o Q4_K_M como compromiso calidad/tamaño.
- Investigación sobre ablación y alineación: la variante "Abliterated" sirve para estudiar cómo la eliminación de direcciones de rechazo afecta a seguridad, utilidad y sesgo, comparando las cuantizaciones i1 frente a las estáticas del repositorio hermano.
- Filtrado y moderación de contenido en pipelines propios: al responder con menos rechazos, es útil como generador de contraejemplos o como modelo de pruebas en conjuntos rojos, con la advertencia evidente de los riesgos asociados.
- Integración en herramientas de escritorio y asistentes sin conexión basados en llama.cpp u Ollama: el gran número de niveles de cuantización (de 0,8 GB a Q6_K) permite adaptar el modelo a distintos presupuestos de memoria y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni la model card del repositorio GGUF ni los metadatos del Hub incluyen puntuaciones de MMLU, HumanEval, GSM8K ni de otros conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 0,8 GB (IQ1_S/IQ1_M) y alrededor de 1,6 GB (Q4_K_M); las cuantizaciones de mayor precisión (Q5_K_M, Q6_K) se acercan a 2 GB o más. Hay que añadir la memoria de la caché KV, que depende del contexto configurado; no se dispone de la longitud de contexto nativa, por lo que el consumo real de la caché debe medirse.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, como GTX 1650, RTX 3050 o RTX 4060, ejecuta las cuantizaciones Q4_K_M y superiores con holgura. En A100, H100 u otras GPUs de datacenter el modelo queda infrautilizado, salvo que se busque throughput masivo con batching.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas discretas modernas, y también en CPU con RAM convencional (Q4_K_M de 1,6 GB) e incluso en Raspberry Pi con 8 GB de RAM en cuantizaciones de 3 bits o menos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otras herramientas GGUF. Los metadatos también incluyen `transformers` y `text-generation-inference`, pero la colección publicada está en GGUF; TGI y vLLM no consumen GGUF nativamente.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-i1-GGUF | 2,3 B | No disponible | MIT | GGUF (i1) | Variante abliterated multilingüe (8 idiomas) |
| Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated (base) | 2,3 B | No disponible | MIT (según metadatos) | safetensors | Modelo original sin cuantizar |
| Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-GGUF (estático) | 2,3 B | No disponible | MIT | GGUF estático | Cuantizaciones sin imatrix del mismo autor |
| Otras familias de ~2-3 B (p. ej. Qwen2.5-3B-Instruct, Llama-3.2-3B-Instruct) | 3 B | 32K / 128K | Apache 2.0 / Llama Community | safetensors, GGUF, AWQ | Alternativas de referencia del mismo rango de tamaño |

No hay benchmarks disponibles que permitan comparar el rendimiento efectivo de Aion-1.0-Instruct frente a esas alternativas; la comparativa se limita a parámetros, contexto declarado (no disponible en este caso), licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- Sesgos conocidos: no evaluados ni documentados en la información disponible. Al ser un modelo abliterated, la reducción de negativas puede correlacionarse con una menor tendencia a rechazar peticiones dañinas.
- Riesgo de alucinación: no cuantificado; en un modelo de 2,3 B parámetros sin benchmarks públicos, el riesgo de afirmaciones incorrectas en tareas factuales es significativo y debe verificarse en el caso de uso concreto.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada. Los ocho idiomas declarados proceden de etiquetas de la model card y no de evaluación publicada; el rendimiento en idiomas distintos del inglés puede degradarse.
- Restricciones de licencia: la licencia MIT del repositorio permite uso comercial, modificación y redistribución con atribución. Debe confirmarse que el modelo base 3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated hereda también MIT y que no existen restricciones adicionales de terceros no reflejadas en el Hub.
- Caveats para producción: las cuantizaciones por debajo de Q3_K_M son de baja calidad según las propias notas del autor ("very low quality" en Q2_K_S, "desperate" en IQ1_*). El repositorio ocupa 28,8 GB por la suma de todas las variantes; el tamaño no indica el tamaño del modelo. El etiquetado incluye la palabra "microsoft" en las etiquetas, lo que sugiere un posible origen o relación con modelos de Microsoft no documentada, y conviene verificar el linaje antes de un uso comercial.
- Al ser una cuantización imatrix de un modelo "abliterated", la calidad se ha medido únicamente de forma heurística por el autor; no hay validación independiente.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated-i1-GGUF
- Guía de uso de GGUF citada en la model card: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

# CeresGen/CeresM1.1-base

## Resumen

CeresM1.1-base es un modelo de lenguaje causal compacto desarrollado por CeresGen (GCai), especializado en texto en ruso y en tareas basicas de razonamiento con cadenas de pensamiento. Se trata de un transformer de aproximadamente 21,9 millones de parametros (8 capas, 8 cabezas de atencion, dimension de modelo de 384 y longitud maxima de secuencia de 192 tokens), entrenado desde cero sobre texto ruso, dialogos y tareas elementales de matematicas y razonamiento. Es un fine-tune del modelo AntResearcher/CeresM1-base.

Su relevancia no reside en competir con modelos de gran escala, sino en ofrecer un punto de partida muy ligero y de licencia MIT para experimentacion con razonamiento explicito mediante etiquetas think, asi como para investigacion sobre modelos pequenos en ruso. El formato de pesos es safetensors (PyTorch) y el repositorio ocupa aproximadamente 0,1 GB, lo que permite ejecutarlo en hardware muy modesto, incluso en CPU.

Conviene subrayar que la informacion publicada es muy limitada: no hay datos de benchmarks, no se detalla la composicion del dataset ni el proceso de alineacion, y el modelo parece estar en una fase temprana de publicacion (cero descargas y cero likes en el momento del registro). Esta ficha refleja exclusivamente lo disponible en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), 8 capas, 8 cabezas de atencion, d_model=384 |
| Parametros totales | 21.916.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (max_len) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo decoder-only entrenado desde cero, con 8 capas, 8 cabezas de atencion y una dimension de modelo de 384, lo que da lugar a aproximadamente 21,9 millones de parametros. La longitud maxima de secuencia es de 192 tokens, una ventana muy reducida que condiciona tanto el entrenamiento como el uso en produccion. Segun la model card, el entrenamiento se realizo sobre texto ruso, dialogos y tareas basicas de razonamiento y matematicas, con un formato de cadena de pensamiento delimitado por etiquetas think.

No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, mezcla de expertos, etc.). El modelo es un fine-tune de AntResearcher/CeresM1-base, aunque la model card no detalla que datos o hiperparametros se emplearon en ese ajuste.

## Capacidades

- Generacion de texto en ruso con un estilo conversacional y de dialogo.
- Razonamiento basico con cadenas de pensamiento explicitas mediante etiquetas think, tal como muestra el ejemplo de la model card para operaciones aritmeticas sencillas.
- Resolucion de operaciones matematicas elementales (por ejemplo, multiplicaciones simples) con explicacion paso a paso.
- Respuesta a preguntas factuales y de sentido comun dentro de los limites de un modelo de 22M de parametros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso complejo: no disponible; el razonamiento se limita a cadenas cortas dentro de la ventana de 192 tokens.
- Capacidades multilingues: unicamente ruso; no se declara soporte de otros idiomas.
- Capacidades especiales (vision, audio, thinking mode avanzado): no disponible.

## Casos de uso

- Experimentacion academica con razonamiento explicito: el modelo permite estudiar como un transformer pequeno aprende a emitir cadenas de pensamiento con etiquetas think en tareas aritmeticas, sirviendo como banco de pruebas de bajo coste para investigadores.
- Prototipado rapido de asistentes conversacionales en ruso: al caber en cualquier maquina, se puede desplegar como chatbot de demostracion para validar flujos de dialogo antes de invertir en modelos mayores.
- Educacion y ensenanza de matematicas basicas: el formato de respuesta paso a paso (por ejemplo, "15 * 4 = 60") lo hace util para generar explicaciones sencillas en entornos educativos controlados.
- Generacion de datos sinteticos de bajo coste: puede producir pares pregunta-respuesta en ruso para aumentar datasets de entrenamiento de modelos mayores, siempre con revision humana.
- Pruebas de integracion en pipelines de inferencia: sirve para validar herramientas de despliegue (llama.cpp, servidores compatibles con safetensors/PyTorch) en entornos con recursos limitados antes de migrar a modelos grandes.
- Investigacion sobre eficiencia y limites de escala: permite medir el techo de rendimiento de un modelo de 22M de parametros en ruso, como referencia para estudios de scaling laws.
- Fine-tuning ligero sobre dominios especificos: al ser pequeno y de licencia MIT, es viable reentrenarlo en una unica GPU consumer para tareas acotadas como clasificacion de intenciones o respuestas de FAQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (21,9M de parametros equivalen a unos 88 MB de pesos), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en todas las gamas actuales, y tambien en Raspberry Pi o entornos embebidos con suficiente memoria.
- Opciones de despliegue: PyTorch nativo (transformers) y llama.cpp/Ollama si se genera una conversion a GGUF (no se proporciona en el repositorio); vLLM y TGI son viables pero sobredimensionados para este tamano.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia por token sera del orden de milisegundos en GPU y de decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CeresM1.1-base | 21,9M | 192 | ruso | MIT | Hugging Face |
| AntResearcher/CeresM1-base | no disponible | no disponible | ruso | no disponible | Hugging Face |
| Modelos tipo TinyLlama / Qwen2.5-0.5B | 500M-1,1B | 2K-32K | multilingue | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad; los modelos de la familia TinyLlama o Qwen2.5 de menor tamano son ordenes de magnitud mayores y multilingues, por lo que no son equivalentes en escala.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (192 tokens), insuficiente para conversaciones largas, documentos o razonamientos multi-paso extensos.
- Modelo unicamente en ruso; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo elevado de alucinacion y de errores aritmeticos, dado el reducido numero de parametros y la ausencia de benchmarks publicados.
- Sesgos potenciales derivados del corpus de entrenamiento, no documentado; no se han publicado evaluaciones de sesgo.
- Ausencia de informacion sobre el proceso de alineacion (RLHF/DPO), lo que implica un control limitado sobre el estilo y la seguridad de las respuestas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base (AntResearcher/CeresM1-base), cuyo termino no se detalla en la informacion disponible.
- No apto para produccion en tareas criticas sin validacion exhaustiva y sin un modelo de mayor escala como respaldo.
- El repositorio presenta cero descargas y cero likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CeresGen/CeresM1.1-base
- Modelo base: https://huggingface.co/AntResearcher/CeresM1-base
- Repositorio del modelo base (variante it): https://huggingface.co/AntResearcher/CeresM1-it

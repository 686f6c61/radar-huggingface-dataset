# jsuheb/Qwen3-4B-Instruct-2507-claude-Distilled-heretic

## Resumen

`jsuheb/Qwen3-4B-Instruct-2507-claude-Distilled-heretic` es un ajuste fino (fine-tune) derivado de `thewallran/Qwen3-4B-Instruct-2507-heretic`, que a su vez parte de la familia Qwen3-4B-Instruct-2507 de Alibaba. El modelo tiene 4.022.468.096 parametros y se distribuye en formato safetensors bajo la libreria transformers, con pipeline de text-generation y compatibilidad con text-generation-inference y endpoints. Su nombre indica un proceso de destilacion sobre datos de tipo "claude" combinado con la variante "heretic" del modelo base, que en el ecosistema open source suele referirse a versiones con el filtrado de rechazo (refusal) reducido.

El problema que aborda es el de obtener un modelo de 4B parametros conversacional con menor tendencia a rechazar peticiones, destilado a partir de un dataset SFT (`luvette/DeepSeek-V4.1-Flash-SFT`) y afinado sobre una base ya modificada. Es relevante ahora porque los modelos pequenos de la serie Qwen3-2507 ofrecen ventanas de contexto amplias y buen rendimiento en codigo y razonamiento, y este tipo de derivados permite experimentar con comportamientos menos restrictivos en entornos controlados.

No obstante, la informacion disponible en el Hub es muy limitada: no se declaran licencia, idiomas ni resultados de benchmarks, el acceso esta restringido (gated) y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags `qwen3`) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 24,1 GB |
| Modelo base | thewallran/Qwen3-4B-Instruct-2507-heretic |
| Dataset de ajuste | luvette/DeepSeek-V4.1-Flash-SFT |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |
| Compatibilidad | transformers, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen3, con 4.022.468.096 parametros totales segun los metadatos del Hub. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, uso de atencion lineal o mecanismos de decodificacion especulativa en este derivado concreto. El tag `qwen3` y el nombre del modelo base confirman la pertenencia a la serie Qwen3-4B-Instruct-2507, pero las especificaciones finas de esa arquitectura no se reproducen en la ficha del Hub consultada.

El entrenamiento se estructura en dos etapas encadenadas: primero, el modelo base `thewallran/Qwen3-4B-Instruct-2507-heretic` (una variante "heretic" del Qwen3-4B-Instruct-2507, orientada a reducir rechazos); segundo, un ajuste supervisado (SFT) sobre el dataset `luvette/DeepSeek-V4.1-Flash-SFT`, que por su nombre sugiere datos destilados de un modelo tipo DeepSeek. El nombre del repositorio incluye "claude-Distilled", lo que apunta a una destilacion adicional con trazas de estilo Claude, aunque no se documenta el volumen de tokens, la composicion del dataset ni si hubo RLHF, DPO o preferencia. No se dispone de informacion sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` y el pipeline `text-generation`.
- Razonamiento y resolucion de problemas, heredados de la serie Qwen3-Instruct-2507 (no verificable con benchmarks en esta ficha).
- Generacion de codigo y matematicas, capacidades tipicas de Qwen3-Instruct, aunque no se aportan datos especificos de este derivado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Modo "thinking": no disponible en la informacion proporcionada; la model card no se ha facilitado y no se confirma si conserva las etiquetas think de Qwen3.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Prototipado de asistentes conversacionales con rechazo reducido: el modelo puede emplearse en entornos de investigacion donde se necesita evaluar el comportamiento de un LLM sin filtros de rechazo agresivos, gracias a su base "heretic" y a su ajuste SFT conversacional. Requiere aceptar las condiciones de acceso restringido.
- Generacion de codigo en pipelines de desarrollo: al ser un modelo de 4B con formato safetensors y compatibilidad con transformers y TGI, puede integrarse en flujos de autocompletado o generacion de fragmentos de codigo en local, siempre que se valide su calidad con pruebas propias ante la ausencia de benchmarks publicados.
- Destilacion y ajuste fino posterior: el repositorio sirve como punto de partida para experimentos de SFT o DPO sobre dominios especificos, ya que el modelo base y el dataset de ajuste estan identificados y el tamano (4B) permite iterar en una sola GPU de gama alta.
- Evaluacion comparativa de tecnicas de "abliteration" o reduccion de rechazos: investigadores pueden comparar este derivado con el Qwen3-4B-Instruct-2507 original para medir el efecto de la variante "heretic" y de la destilacion sobre tasas de rechazo, utilidad y alucinacion.
- Despliegue en entornos con recursos limitados: con ~4B parametros, el modelo cabe en GPUs de consumo (por ejemplo, RTX 4090) en cuantizaciones de 8 o 4 bits, lo que permite servir endpoints de generacion de texto para pruebas internas mediante TGI o transformers.
- Generacion de datos sinteticos para entrenamiento: el modelo puede usarse para producir respuestas de referencia en tareas de anotacion o aumento de datos, aprovechando su naturaleza conversacional y su ajuste sobre datos destilados, con revision humana posterior.
- Investigacion sobre seguridad y alineacion: al tratarse de un derivado con rechazo reducido, es util como caso de estudio para medir riesgos de uso indebido y disenar contramedidas, siempre dentro de marcos eticos y legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad o de tasa de rechazo, y no se han encontrado datos comparativos en la ficha del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8-9 GB para los 4,02 B parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits: en torno a 2,5-3,5 GB (estimaciones teoricas, no verificadas con el modelo).
- GPU recomendadas para produccion: A100 40/80 GB, H100 o L40S para servir con TGI y lotes concurrentes; tambien validas RTX A6000 o L4 para cargas moderadas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura en fp16 y en tarjetas de 12-16 GB con cuantizacion; en GPUs de 8 GB solo con cuantizacion agresiva (4 bits) y contextos cortos.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible, aunque serian viables si se generan pesos GGUF a partir de los safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.
- Nota: el tamano del repositorio es de 24,1 GB, muy superior al peso en fp16 de 4B parametros, lo que sugiere que puede contener multiples checkpoints o ficheros adicionales; conviene revisar el listado de ficheros antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jsuheb/Qwen3-4B-Instruct-2507-claude-Distilled-heretic | ~4,02 B | no disponible | sin benchmarks publicados | no disponible | gated en Hugging Face |
| thewallran/Qwen3-4B-Instruct-2507-heretic (modelo base) | ~4 B | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (original de Alibaba) | ~4 B | no disponible en esta ficha | benchmarks publicados por el autor original (no reproducidos aqui) | licencia de la familia Qwen3 (no verificada en esta consulta) | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas como Llama 3.2 3B Instruct o Gemma 3 4B, ya que no se han proporcionado resultados de benchmarks de este derivado.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni en tareas de seguridad, por lo que no se recomienda su uso en produccion sin evaluacion propia.
- Naturaleza "heretic": el nombre indica una reduccion deliberada de rechazos, lo que incrementa el riesgo de generar contenido inapropiado, danoso o no alineado con politicas de uso; requiere filtros y supervision adicionales.
- Riesgo de alucinacion: como todo modelo de 4B, la probabilidad de fabricar hechos es significativa, especialmente en contextos largos o dominios especializados; no se han publicado mediciones de fidelidad.
- Idioma: no se declaran idiomas soportados; el ajuste sobre un dataset SFT concreto puede degradar el rendimiento multilingue respecto al Qwen3 original.
- Licencia no disponible: no se especifica la licencia del derivado ni se confirma la del modelo base; el uso comercial queda en incertidumbre y debe consultarse con el autor antes de cualquier despliegue.
- Acceso restringido (gated): el uso requiere aceptar condiciones en Hugging Face, lo que anade una dependencia de aprobacion y limita la reproducibilidad automatica.
- Trazabilidad del entrenamiento incompleta: no se documentan volumen de tokens, composicion del dataset ni si hubo RLHF/DPO; la calidad y los sesgos del dataset `luvette/DeepSeek-V4.1-Flash-SFT` no estan verificados.
- Repositorio de 24,1 GB para un modelo de 4B: posible presencia de checkpoints intermedios o duplicados; revisar antes de descargar para evitar consumo innecesario de almacenamiento.
- Sin descargas ni likes registrados: el modelo no cuenta con validacion comunitaria, lo que aumenta el riesgo de defectos no detectados en los pesos o en la tokenizacion.

## Enlaces

- Hugging Face: https://huggingface.co/jsuheb/Qwen3-4B-Instruct-2507-claude-Distilled-heretic
- Modelo base: https://huggingface.co/thewallran/Qwen3-4B-Instruct-2507-heretic
- Dataset de ajuste: https://huggingface.co/datasets/luvette/DeepSeek-V4.1-Flash-SFT
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

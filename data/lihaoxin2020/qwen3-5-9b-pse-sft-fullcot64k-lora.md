# lihaoxin2020/qwen3.5-9b-pse-sft-fullcot64k-lora

## Resumen

qwen3.5-9b-pse-sft-fullcot64k-lora es un checkpoint de investigación publicado por el usuario lihaoxin2020 en Hugging Face. Se trata de un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-9B, orientado a tareas científicas derivadas de artículos y ejecutadas mediante trayectorias de agente con llamadas a herramientas de shell (mini-swe-agent). El modelo resultante es multimodal de entrada imagen-texto y conversacional, con unas 8.950 millones de parámetros efectivos según los pesos en safetensors.

El entrenamiento se realizó con LoRA de rango 16 y alpha 32 sobre los módulos de atención (q/k/v/o), las proyecciones del bloque GatedDeltaNet y las capas MLP, con un learning rate constante de 3e-5, tres épocas y filas truncadas a 65.536 tokens. La pérdida se calculó sobre el razonamiento y las llamadas a herramientas de cada turno del asistente, empleando la plantilla de chat TMax. El adaptador LoRA se fusionó en los pesos completos, de modo que el repositorio raíz contiene los pesos del merge de la época 3.

Su relevancia es acotada pero clara: es un artefacto de investigación que documenta una receta concreta de SFT con cadenas de razonamiento largas (hasta 64k tokens de contexto de fila) sobre trayectorias agénticas, servido con SGLang y con la plantilla de chat incluida. No es un modelo de producción pulido ni cuenta con descargas ni validación comunitaria en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con bloque GatedDeltaNet (arquitectura Qwen3.5); no se detalla la composición completa |
| Parametros totales | 8.953.803.264 (aprox. 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como ventana oficial; las filas de entrenamiento se truncaron a 65.536 tokens |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye chat_template.jinja y carpeta restart-state/ con adaptador LoRA y estado del optimizador |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de entrada imagen-texto que incorpora bloques GatedDeltaNet, según se deduce de los módulos a los que se aplicó el adaptador (in_proj_qkvz, in_proj_ba, out_proj). El ajuste se hizo con LoRA de rango 16 y alpha 32 sobre atención (q/k/v/o), GatedDeltaNet y MLP (wi_0, wi_1, wo), con un learning rate de 3e-5 constante tras dos pasos de calentamiento, 16 filas por paso y tres épocas. El adaptador se fusionó en los pesos completos mediante la operación W + (alpha/rank)·A@B, por lo que el directorio raíz contiene pesos densos ya fusionados.

Los datos de entrenamiento son trayectorias de agente para tareas científicas derivadas de artículos, ejecutadas con la herramienta bash de mini-swe-agent y formateadas con la plantilla de chat TMax. La pérdida se aplica al razonamiento y a las llamadas a herramientas de todos los turnos del asistente, no solo a la respuesta final. Las filas se truncaron a 65.536 tokens, lo que sugiere cadenas de razonamiento largas (fullcot). El proceso se ejecutó en un learner JAX sobre TPU. No se especifican el volumen total de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Razonamiento extendido: entrenado sobre cadenas de razonamiento largas (filas de hasta 65.536 tokens) con etiquetas think activadas por defecto en la plantilla de chat.
- Uso de herramientas: soporta llamadas a herramientas de shell (bash) en el estilo de mini-swe-agent, con pérdida supervisada sobre las llamadas de cada turno.
- Comportamiento agéntico multi-paso: las trayectorias de entrenamiento son secuencias de razonamiento, acción y observación, lo que favorece la resolución iterativa de tareas.
- Conversación multi-turno: plantilla de chat TMax incluida en el repositorio (chat_template.jinja).
- Tareas científicas: especializado en problemas derivados de artículos científicos mediante ejecución de comandos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas científicas reproducibles: el modelo puede recibir el enunciado de un experimento derivado de un artículo y ejecutar comandos bash para reproducir cálculos, gracias al entrenamiento específico sobre trayectorias de mini-swe-agent.
- Agente de línea de comandos para análisis de datos: integrado en un bucle de agente, interpreta instrucciones y emite llamadas a herramientas de shell para inspeccionar ficheros, ejecutar scripts y verificar resultados intermedios.
- Evaluación de recetas de SFT agéntico: como checkpoint de investigación, sirve para comparar el efecto de la pérdida sobre razonamiento y llamadas a herramientas frente al modelo base Qwen3.5-9B.
- Prototipado de asistentes con razonamiento largo: su entrenamiento con filas de hasta 65.536 tokens lo hace adecuado para experimentos donde la cadena de razonamiento ocupa decenas de miles de tokens antes de la acción.
- Investigación en flujos multi-paso con verificación: útil para estudiar cómo un modelo de ~9B alterna razonamiento y ejecución de comandos en tareas con observaciones del entorno.
- Docencia y experimentación sobre plantillas de chat: el repositorio incluye la plantilla jinja y la configuración de servido con SGLang, lo que facilita reproducir el entorno de inferencia en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,95 mil millones de parámetros, en fp16 se requieren aproximadamente 18 GB solo para pesos, más memoria para caché KV y activaciones; en cuantización de 8 bits bajaría a unos 9-10 GB y en 4 bits a unos 5-6 GB, aunque el repositorio no publica pesos cuantizados.
- GPU recomendadas: A100 40/80 GB o H100 para servido en precisión completa con contexto largo; una RTX 4090 (24 GB) podría alojar los pesos en fp16 pero con margen limitado para secuencias de decenas de miles de tokens.
- GPU de consumo: cabe en tarjetas de 24 GB en fp16 solo con contexto moderado; para contextos cercanos a 64k tokens se necesita cuantización o GPUs de mayor memoria.
- Opciones de despliegue: el autor indica servido con SGLang usando la plantilla de chat incluida; al ser un modelo de transformers con safetensors, también es compatible con vLLM y TGI, y potencialmente con llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen3.5-9b-pse-sft-fullcot64k-lora | ~8,95 B | no disponible (filas de entrenamiento a 65.536 tokens) | apache-2.0 | SFT agéntico sobre Qwen3.5-9B, multimodal imagen-texto |
| Qwen/Qwen3.5-9B (modelo base) | ~9 B | no disponible | no disponible en esta ficha | Modelo generalista sin el ajuste agéntico; referencia directa del checkpoint |
| Alternativas de ~9B con soporte agéntico | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo de producción: el autor lo etiqueta explícitamente como research checkpoint.
- Sin descargas ni likes en el momento de la ficha, por lo que no hay validación externa de su comportamiento.
- Riesgo de alucinación inherente a los modelos de ~9B y acentuado en tareas científicas donde el modelo puede inventar resultados de comandos o referencias.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas: no se especifican los idiomas soportados; la plantilla TMax y los datos de entrenamiento podrían estar sesgados hacia el inglés.
- Contexto: aunque las filas de entrenamiento llegan a 65.536 tokens, no se declara una ventana de contexto oficial; usarlo con secuencias muy largas puede degradar la calidad.
- Licencia apache-2.0 permite uso comercial, pero al derivar de Qwen/Qwen3.5-9B conviene verificar las condiciones del modelo base.
- El repositorio incluye la carpeta restart-state/ con adaptador LoRA y estado del optimizador; no debe confundirse con los pesos principales ya fusionados.
- Dependencia de la plantilla de chat incluida: usar otra plantilla puede alterar el comportamiento del razonamiento y de las llamadas a herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lihaoxin2020/qwen3.5-9b-pse-sft-fullcot64k-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este checkpoint.

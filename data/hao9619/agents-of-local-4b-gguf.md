# hao9619/Agents-of-Local-4B-GGUF

## Resumen

Agents of Local 4B v0.1.0 es un modelo derivado de Qwen3.5-4B, fine-tuneado y cuantizado en GGUF Q4_K_M por el desarrollador independiente hao9619 para funcionar como agente local de gestión de documentos en chino. El modelo no accede por sí mismo al sistema de ficheros: el programa anfitrión (el proyecto Agents of Local) ejecuta las herramientas de lectura, edición de Markdown, extracción de campos y planificación de movimientos de ficheros mediante tool calling.

Se distribuye ya adaptado al formato de Ollama con el layout de tensores de Qwen3.5, con un único fichero de 2.741.244.416 bytes (unos 2,74 GB) que corresponde a 4.205.751.296 parámetros totales. El ajuste consiste en un SFT LoRA en BF16 (1.479 muestras, 2 épocas) seguido de optimización de preferencias (77 pares, 1 época), fusionado y cuantizado a Q4_K_M con reajuste de los tensores de atención lineal.

Su relevancia es acotada: es un modelo pequeño (4B), orientado a un nicho concreto (procesado de documentos en chino), sin descargas ni likes registrados en el momento de la consulta y con una evaluación muy temprana (30 preguntas sobre un entorno concreto). Es interesante como ejemplo de pipeline completo de post-entrenamiento y despliegue local con Ollama sobre hardware de consumo, más que como alternativa generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B, con capas de atención lineal (tensor layout adaptado para Ollama) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (configuración por defecto del Modelfile); no se especifica el máximo del modelo base |
| Tipos de cuantizacion | GGUF Q4_K_M (único fichero publicado) |
| Idiomas soportados | Chino (zh); el resto de idiomas del base model no están documentados en la ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Agents-of-Local-4B-v0.1.0-Q4_K_M.gguf`), empaquetado con Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4B parámetros. La información disponible confirma que Qwen3.5 utiliza capas de atención lineal en al menos parte de su arquitectura, y que el autor ha modificado el layout de los tensores de esas capas para que el GGUF sea compatible con Ollama 0.40.14. El contexto configurado por defecto es 8192 tokens, con máximo de generación 4096 y temperatura 0.2. El fichero es un GGUF fusionado y completo, no un LoRA separado.

El proceso de post-entrenamiento ha sido: SFT con LoRA en BF16 sobre 1.479 muestras durante 2 épocas, seguido de optimización de preferencias sobre 77 pares durante 1 época; después se fusionó el adaptador, se cuantizó a Q4_K_M y se reordenaron los tensores. No se publican datasets, pares de preferencia ni adaptadores individuales. Tampoco hay datos sobre tokens de entrenamiento, composición del dataset ni método de RL (DPO u otro no especificado). El modelo no ejecuta acciones sobre el disco: emite llamadas a herramientas que el host interpreta.

## Capacidades

- Tool calling y function calling: orientado a invocar las herramientas del proyecto Agents of Local (lectura de ficheros, edición de Markdown, extracción de campos, planificación de movimientos).
- Gestión de documentos en chino: organización de documentación local, edición de Markdown y clasificación de ficheros.
- Razonamiento multi-paso limitado: el agente se apoya en el host para encadenar llamadas; el modelo planifica movimientos de ficheros.
- Conversación multi-turno: etiqueta `conversational` en el Hub; `ollama run` permite mantener diálogo.
- Capacidades heredadas de Qwen3.5-4B (generación de texto, código, matemáticas): no documentadas ni evaluadas en esta ficha.
- Reconocimiento de imágenes o documentos escaneados: no integrado; depende de un OCR externo (RapidOCR en el entorno de pruebas del autor).
- Idiomas: chino como idioma declarado; no hay confirmación de calidad multilingüe.

## Casos de uso

- Organización de una biblioteca documental local en chino: el modelo propone y planifica movimientos de ficheros a partir de metadatos extraídos, y el host ejecuta la operación. Adecuado porque el 4B Q4_K_M cabe en GPU de consumo y no envía datos a la nube.
- Edición asistida de Markdown: corrección de encabezados, metadatos y estructura de notas en un repositorio local, con previsualización manual antes de aplicar cambios. El autor advierte de fallos en algunas tareas de edición.
- Extracción de campos de documentos: identificación de títulos, fechas, autores y etiquetas en textos ya digitalizados; los escaneos requieren OCR previo (RapidOCR u otro).
- Clasificación y etiquetado por lotes: generación de propuestas de nombre y carpeta destino para cientos de ficheros, con modo `read_only` para revisar sin tocar el disco.
- Agente local en modo lectura: auditoría de una carpeta de documentación bajo `--mode read_only` para inventariar contenido y detectar duplicados sin riesgo de modificación.
- Prototipado de agentes tool-use en Ollama: entorno de pruebas para pipelines de tool calling con presupuesto de memoria de unos 3,2 GB de VRAM, útil para validar un flujo antes de escalar a modelos mayores.
- Asistente de escritura técnica en chino con contexto de 8192 tokens: redacción y resumen de secciones de documentación local en una GPU de 8 GB o superior.

## Benchmarks y rendimiento

El autor publica una única evaluación interna de 30 preguntas realizada en RTX 4060, Ollama 0.40.14, contexto 8192 y RapidOCR. Incluye la contribución del host y no es comparable con benchmarks estándar.

| Tarea / conjunto | Qwen3.5-4B (base) | Agents of Local 4B v0.1.0 |
|---|---|---|
| Suite interna de 30 preguntas | 24/30 | 26/30 |
| Subconjunto de edición Markdown | 9/10 | 8/10 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta aproximadamente 3,2 GB en su entorno de pruebas con contexto 8192 y Ollama. El fichero Q4_K_M ocupa 2,74 GB en disco; con el contexto, el proceso suele situarse en el rango de 3 a 4 GB.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o más; en el entorno del autor se usó una RTX 4060 (8 GB). También es viable en CPU mediante GGUF.
- GPU de consumo: sí, cabe en RTX 3060, RTX 4060, RTX 4070, Apple Silicon con 8 GB o superior, y es ajustado en GPUs de 4 GB.
- Opciones de despliegue: Ollama (vía `ollama create -f ./Modelfile`); GGUF compatible con llama.cpp. vLLM y TGI no están documentados para este paquete.
- Latencia y throughput: no disponibles. Solo se indica la temperatura por defecto (0,2) y el máximo de generación (4096).
- Verificación de integridad: SHA-256 del fichero `1684f49d381877acef7d4c3642d7c7c3d3494bde8bb9efcb07ab804eb38b8218`; el paquete incluye `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GGUF / Ollama | Licencia | Notas |
|---|---|---|---|---|---|
| Agents of Local 4B v0.1.0 | 4,2B | 8192 (config.) | Sí, Q4_K_M con Modelfile | Apache 2.0 | Especializado en documentos zh y tool-use del proyecto Agents of Local |
| Qwen/Qwen3.5-4B (base) | 4,2B | No disponible en ficha | No en este paquete | No especificada en esta ficha | Base del modelo; 24/30 en la suite del autor |
| Otros modelos Qwen de ~4B en GGUF (Qwen3-4B, Qwen2.5-4B) | ~4B | Variable | Sí | Apache 2.0 | No evaluados en esta ficha; no hay comparación directa publicada |

No hay datos comparativos de benchmarks, latencia ni calidad fuera de la suite interna de 30 preguntas del autor.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado exclusivamente para tareas de gestión de documentos en chino con el proyecto Agents of Local; su comportamiento fuera de ese flujo no está documentado.
- Alucinación: el autor recomienda verificar manualmente valores, citas y cambios reales en ficheros, especialmente en documentos importantes.
- Edición de Markdown: la puntuación empeoró respecto al base (8/10 frente a 9/10), por lo que es un punto débil conocido.
- Clasificación y edición por lotes: el autor reporta fallos en algunas tareas de edición y clasificación de ficheros.
- Idioma: solo se declara chino; el rendimiento en castellano no está verificado.
- Capacidades del modelo base no probadas: código, matemáticas e idiomas adicionales no se han evaluado en este paquete; conviene probarlas antes de usarlo en producción.
- OCR: no hay visión integrada; los documentos escaneados requieren una herramienta OCR externa.
- Licencia: Apache 2.0 permite uso comercial, pero el código del repositorio del proyecto tiene su propia licencia, que debe revisarse por separado.
- Empaquetado único: solo se publica Q4_K_M; no hay variantes F16, Q8 ni Q5 en la información disponible.
- Adopción mínima: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hao9619/Agents-of-Local-4B-GGUF
- Proyecto Agents of Local: https://github.com/hao9619/Agents_of_Local
- Licencia del código del proyecto: https://github.com/hao9619/Agents_of_Local/blob/main/LICENSE
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

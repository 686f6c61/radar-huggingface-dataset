# GhentCDH/GLM-BelHisFirm-OCR-Tabular

## Resumen

GLM-BelHisFirm-OCR-Tabular es un ajuste fino del modelo vision-lenguaje GLM-OCR (desarrollado por zai-org) especializado en el reconocimiento de tablas sobre escaneos de registros historicos de empresas belgas. Lo publica el Ghent Centre for Digital Humanities (GhentCDH) dentro del proyecto BelHisFirm, y resuelve un problema concreto de las humanidades digitales: convertir tablas impresas de balances, listas de accionistas y documentos contables en datos estructurados legibles por maquina.

El modelo parte de una arquitectura GLM-OCR de aproximadamente 1.107 millones de parametros y se ajusta mediante LoRA (rango 16, alpha 16) sobre las proyecciones de atencion y MLP del decodificador de lenguaje. El adaptador se distribuye fusionado en los pesos base, de modo que se carga directamente como un modelo transformers estandar con la clase GlmOcrForConditionalGeneration. El repositorio ocupa 2,3 GB en safetensors y la licencia es MIT.

Su relevancia actual es acotada pero clara: demuestra un flujo de trabajo de ajuste fino ligero (328 pasos de optimizacion, 8 epocas) sobre un dataset muy pequeno y curado a mano, orientado a una tarea de extraccion documental en frances y neerlandes. No es un modelo de proposito general, sino una herramienta de digitalizacion patrimonial con dos modos de salida: tabla HTML y transcripcion en texto plano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-OCR (vision-lenguaje, transformer multimodal) con adaptador LoRA fusionado |
| Parametros totales | 1.107.405.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, uso previsto en bfloat16) |
| Idiomas soportados | frances (fr), neerlandes (nl) |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo completo con LoRA fusionado); adaptador PEFT en `lora/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de zai-org/GLM-OCR, un sistema image-text-to-text que combina un codificador visual con un decodificador de lenguaje autorregresivo. Sobre esa base se aplica un ajuste LoRA de rango 16 y alpha 16, sin dropout, unicamente sobre las proyecciones de atencion y MLP del decodificador de lenguaje. El entrenamiento usa tasa de aprendizaje 2e-4 con schedule lineal, tamano de batch efectivo 8 (batch 1 con acumulacion de gradientes), 8 epocas y 328 pasos de optimizacion, con la perdida calculada solo sobre la respuesta.

Los datos de entrenamiento son deliberadamente pequenos y especificos: 82 recortes de tablas con tablas HTML corregidas a mano (prompt `Table Recognition:`), vistos dos veces por epoca, y 157 recortes con transcripciones en texto plano corregidas (prompt de transcripcion). Las tablas se rectangularizaron rellenando filas cortas con celdas vacias, sin alterar el texto. Se reservaron 15 tablas y 29 recortes de texto plano como conjunto de validacion nunca visto durante el entrenamiento. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares imagen-respuesta.

## Capacidades

- Reconocimiento de tablas: dado un recorte de tabla y el prompt `Table Recognition:`, devuelve una tabla HTML con un `<tr>` por fila impresa y un `<td>` por columna impresa.
- Transcripcion en texto plano: con el prompt de transcripcion, devuelve el texto con un salto de linea por fila impresa, conservando la calidad de lectura del modelo anterior GLM-BelHisFirm-OCR.
- Procesamiento multimodal imagen-texto mediante plantilla de chat conversacional (rol user con contenido de imagen y texto).
- Salida estructurada HTML apta para postprocesado y mapeo a filas y columnas.
- Soporte de inferencia via vLLM con API compatible con OpenAI.
- Capacidades multilingues limitadas a frances y neerlandes en el dominio entrenado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Digitalizacion de archivos historicos de empresas: el modelo convierte recortes de balances y listas de accionistas en tablas HTML que pueden cargarse en una base de datos relacional, aprovechando el modo `Table Recognition:` para preservar la estructura fila-columna.
- Pipeline BelHisFirm de registros: integrado en el repositorio BelHisFirm-BelHisHAAI en la ruta `model/glm-ocr`, el pipeline lee cada tabla en ambos modos, estructura el contenido a partir del texto plano y usa la tabla HTML para asignar cada valor a su fila y columna correctas.
- Extraccion de datos financieros historicos: a partir de balances escaneados en frances o neerlandes, el modelo genera HTML que un script posterior puede parsear para construir series temporales de cifras contables.
- Investigacion en humanidades digitales: permite a historiadores economicos procesar lotes de documentos sin transcripcion manual, reduciendo el coste de crear corpus estructurados a partir de fuentes primarias impresas.
- Enriquecimiento de catalogos archivisticos: la salida en texto plano por fila facilita la indexacion full-text de tablas escaneadas en repositorios digitales.
- Prototipado de OCR especializado: al ser un LoRA pequeno y con licencia MIT, sirve como plantilla para reproducir el flujo de ajuste sobre otros corpus documentales con pocas muestras anotadas.
- Servicio de inferencia ligero: con vLLM y la API compatible con OpenAI, puede desplegarse como endpoint interno para digitalizacion por lotes de colecciones documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo tiene 1.107 millones de parametros; en bfloat16 los pesos ocupan aproximadamente 2,2 GB, por lo que con cache de activaciones y procesador de imagen se recomienda un minimo de 6-8 GB de VRAM (estimacion, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con al menos 8 GB de memoria deberia poder cargarlo en bfloat16.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090), aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: transformers con `AutoProcessor` y `GlmOcrForConditionalGeneration`; vLLM mediante `vllm serve GhentCDH/GLM-BelHisFirm-OCR-Tabular` con API compatible con OpenAI. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-BelHisFirm-OCR-Tabular | 1.107 M | no disponible | OCR de tablas historicas (fr/nl) | MIT | Hugging Face |
| GLM-BelHisFirm-OCR | no disponible | no disponible | OCR de texto plano historico (fr/nl) | no disponible | Hugging Face (GhentCDH) |
| zai-org/GLM-OCR | no disponible | no disponible | OCR general image-text-to-text | no disponible | Hugging Face (zai-org) |

La comparacion con OCR genericos de proposito general (por ejemplo, sistemas tipo Tesseract o modelos documentales comerciales) no esta respaldada por datos de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo con recortes de tablas de una unica fuente (registros impresos de empresas belgas en frances y neerlandes: listas de accionistas, balances y similares). Otras maquetaciones y fuentes no han sido probadas.
- Texto plano menos exacto: la transcripcion en texto plano es ligeramente menos precisa que la del modelo anterior GLM-BelHisFirm-OCR; segun el autor, la mayor parte de la diferencia proviene de inconsistencias en las etiquetas de texto plano, no del entrenamiento de tablas.
- Repeticion en tablas largas: el modelo a veces repite la ultima fila hasta agotar los tokens, con cualquiera de los dos prompts; conviene verificar la presencia de una secuencia de lineas finales identicas.
- Dataset de entrenamiento muy pequeno (82 tablas y 157 recortes de texto), lo que limita la generalizacion y aumenta el riesgo de sobreajuste al estilo de la fuente.
- Riesgo de alucinacion en celdas ilegibles o ruidosas no cuantificado en la informacion disponible.
- Cobertura linguistica limitada a frances y neerlandes; no se documenta comportamiento en otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo base zai-org/GLM-OCR debe verificarse por separado en cuanto a sus propios terminos.
- No se documentan sesgos especificos; al operar sobre documentos historicos, puede reproducir sesgos presentes en las fuentes originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhentCDH/GLM-BelHisFirm-OCR-Tabular
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Modelo anterior de texto plano: https://huggingface.co/GhentCDH/GLM-BelHisFirm-OCR
- Pipeline del proyecto: https://github.com/GhentCDH/BelHisFirm-BelHisHAAI

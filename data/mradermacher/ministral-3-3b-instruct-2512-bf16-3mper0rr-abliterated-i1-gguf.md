# mradermacher/Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated-i1-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo Ministral 3B Instruct (version 2512) en su variante "abliterated", es decir, con el rechazo de contenido eliminado mediante la tecnica de abliteration. El modelo original pertenece a la familia Ministral de Mistral AI, orientada a dispositivos de borde (edge) y despliegue local con requisitos de hardware modestos. Esta version concreta ha sido cuantizada por mradermacher, un conocido distribuidor de cuantizaciones GGUF, y deriva del modelo publicado por el usuario 3MPER0RR.

El modelo cuenta con 3.429.006.336 parametros totales y esta construido sobre la arquitectura Mistral 3, con soporte para `mistral-common` y `text-generation-inference`. La variante aqui descrita tiene el codificador de vision eliminado (tag `vision-encoder-removed`), por lo que es exclusivamente de texto aunque el modelo base sea multimodal. La licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones significativas.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo de 3B de Mistral AI, una modificacion abliterated que elimina los mecanismos de rechazo, y una bateria completa de cuantizaciones GGUF con imatrix que permiten ejecutarlo desde 1 GB de RAM hasta formato casi sin perdida. Esta pensado para desarrolladores que necesitan un modelo pequeno, sin censura y ejecutable en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 3) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-IQ4_NL, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ3_M (imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo base es Ministral 3B Instruct 2512, un transformer decoder-only de la familia Mistral 3, disenado por Mistral AI para despliegue en el borde. La arquitectura emplea atencion por ventanas deslizantes (sliding window attention) y Grouped Query Attention (GQA), tecnicas habituales en la familia Mistral para reducir el coste computacional y de memoria en contextos largos. El modelo original es multimodal (vision + texto), pero esta version concreta ha eliminado el codificador de vision, quedando como modelo puramente de texto.

La variante "abliterated" aplica la tecnica de abliteration, que identifica la direccion en el espacio de activaciones responsable del rechazo de contenido y la proyecta fuera de los pesos, eliminando la tendencia del modelo a negarse a responder. El proceso de cuantizacion realizado por mradermacher emplea el metodo i1 (imatrix) con un fichero imatrix generado a partir del modelo original, lo que mejora la calidad de las cuantizaciones de baja precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles, con formato instruct.
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y asistencia en tareas de programacion.
- Matematicas de nivel basico y medio.
- Soporte de tool calling y function calling (heredado de la familia Mistral 3).
- Capacidad de razonamiento multi-paso y uso como agente.
- Modo instruct con etiquetas think para razonamiento explicito (segun la familia Ministral 3).
- Sin capacidades de vision en esta variante (codificador eliminado).
- Sin capacidades de audio.
- Multilingue limitado: la model card solo declara ingles.

## Casos de uso

- Asistente local en dispositivos de borde: el modelo cabe en 1-2 GB de RAM en cuantizaciones IQ2/IQ3, lo que permite ejecutarlo en Raspberry Pi, moviles de gama alta o portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Generacion de codigo en entornos con recursos limitados: con cuantizacion Q4_K_M (~2 GB) puede ejecutarse en una GPU de 4 GB y asistir en autocompletado o generacion de scripts en IDE.
- Chatbot sin filtros de rechazo: la variante abliterated elimina las negativas a responder, util para investigacion sobre seguridad, red teaming y estudios de alineacion.
- Clasificacion y extraccion de informacion: con contexto suficiente y cuantizacion Q5/Q6 puede procesar documentos y extraer entidades o resumenes en pipelines de bajo coste.
- Prototipado rapido de agentes: el soporte de tool calling permite construir agentes que invoquen APIs en entornos de desarrollo sin infraestructura cloud.
- Investigacion en cuantizacion: la disponibilidad de 25+ variantes GGUF con imatrix permite comparar calidad frente a tamano y estudiar el impacto de la cuantizacion en modelos de 3B.
- Fine-tuning ligero sobre la base abliterated: al ser Apache 2.0 y 3B, es viable ajustarlo en una sola GPU de 24 GB con LoRA/QLoRA para dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1 GB (i1-IQ1_S) hasta ~2,5 GB (i1-Q6_K) para los pesos; anadir overhead de contexto KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). Para cuantizaciones Q6_K se recomienda 6 GB o mas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas.
- Ejecucion en CPU: viable con llama.cpp en cuantizaciones IQ2/IQ3 con velocidades de decodificacion de pocos tokens por segundo en CPUs modernas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI), vLLM (con soporte GGUF limitado), transformers con `mistral-common`.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen en gran medida del hardware y la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 (este) | 3,43B | no disponible | Apache 2.0 | GGUF | Abliterated, sin vision, 25+ cuantizaciones |
| Ministral 3B Instruct original (Mistral AI) | ~3B | no disponible | Apache 2.0 | safetensors | Con vision, con rechazo, sin cuantizar |
| Llama 3.2 3B Instruct | 3,21B | 128K | Llama 3.2 Community | safetensors, GGUF | Multilingue, con vision en variante 11B |
| Qwen2.5 3B Instruct | 3,09B | 32K | Apache 2.0 | safetensors, GGUF | Multilingue fuerte, sin vision |

La comparativa se basa en caracteristicas generales de la categoria de modelos de ~3B; no se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo, lo que puede producir contenido danino, sesgado o inapropiado sin advertencia; no es apta para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de conocimiento factual y matematicas complejas.
- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificar la configuracion del modelo base antes de usarlo en tareas de contexto largo.
- La cuantizacion introduce perdida de calidad, especialmente en las variantes IQ1/IQ2; para produccion se recomienda Q4_K_M o superior.
- El modelo base es multimodal pero esta variante ha eliminado el codificador de vision; no procesa imagenes.
- Aunque la licencia es Apache 2.0, la cadena de derivacion (modelo original -> abliterated -> GGUF) conviene revisarla para cumplir con las condiciones de atribucion.
- No se dispone de informacion sobre sesgos especificos del modelo abliterated; se recomienda auditoria propia antes de desplegarlo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated-i1-GGUF
- Modelo base (3MPER0RR): https://huggingface.co/3MPER0RR/Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated-i1-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de mradermacher: https://huggingface.co/mradermacher

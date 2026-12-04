# Erichuang777777/ntucc-Formosa-Qwen3.8-27B

## Resumen

ntucc-Formosa-Qwen3.8-27B es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-27B, publicado por el usuario Erichuang777777 en Hugging Face. El nombre sugiere un entrenamiento orientado a un dominio concreto (NTUCC y "Formosa"), presumiblemente vinculado a la Universidad Nacional de Taiwán o a una institución del área de Formosa, aunque la model card no aporta detalles sobre la composición del dataset ni el objetivo exacto del ajuste. El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva capacidad multimodal de entrada (imagen y texto), heredada del modelo base.

El modelo cuenta con 27.356.728.560 parámetros reales según los pesos en safetensors, un repositorio de 54,7 GB y licencia Apache 2.0. La arquitectura declarada en los tags es qwen3_5, lo que apunta a la familia Qwen 3.5 de Alibaba, si bien no se dispone de documentación técnica específica del ajuste. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

La relevancia de esta ficha es limitada por la escasez de información publicada: la model card no incluye datos de entrenamiento, benchmarks ni idiomas soportados. Se trata, por tanto, de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, segun tags); detalles no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 54,7 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica detallada sobre la arquitectura interna del ajuste. Los tags indican la familia qwen3_5 y el pipeline image-text-to-text, lo que implica que el modelo procesa entradas conjuntas de imagen y texto y genera texto. Al ser un finetune de Qwen/Qwen3.8-27B, hereda la arquitectura del modelo base, pero la model card no especifica si se trata de un transformer denso o de una variante con mezcla de expertos, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

Tampoco se documentan los datos de entrenamiento: no hay informacion sobre el numero de tokens utilizados, la composicion del dataset, la posible aplicacion de RLHF o DPO, ni las tecnicas de alineacion empleadas. El nombre "ntucc-Formosa" sugiere un corpus o una tarea especifica de una institucion, pero no se aporta ninguna evidencia al respecto. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational".
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), con salida de texto.
- Capacidad multimodal heredada del modelo base Qwen/Qwen3.8-27B, aunque no se detalla el alcance (OCR, descripcion de imagenes, VQA, etc.).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia conversacional especializada en el dominio "Formosa/NTUCC": el modelo puede desplegarse como chatbot de un dominio concreto si el finetune se ha orientado a ese corpus, aunque la falta de documentacion obliga a validar su comportamiento antes de usarlo.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer o resumir informacion de capturas, formularios o figuras, siempre que se verifique la calidad del ajuste.
- Prototipado de pipelines multimodales con transformers: al publicarse en safetensors y con la libreria transformers, se integra directamente en flujos de Hugging Face para pruebas de concepto.
- Investigacion academica sobre finetuning: sirve como caso de estudio de un ajuste de Qwen3.8-27B, comparando su comportamiento con el modelo base.
- Generacion de respuestas en un entorno controlado: con acceso gated y licencia Apache 2.0, puede usarse en entornos internos donde se acepten las condiciones del repositorio.
- Evaluacion comparativa de modelos de 27B: util como referencia adicional en baterias de evaluacion, dado que su tamano encaja en el rango de modelos de 24-32B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 54-55 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB.
- Cuantizacion a 8 bits: en torno a 27-28 GB de VRAM; cuantizacion a 4 bits: en torno a 14-16 GB, aunque no se publican versiones GGUF ni AWQ/GPTQ en el repositorio.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para fp16; en consumer, una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva a 4 bits y sin garantia de soporte oficial.
- Opciones de despliegue: transformers es la libreria declarada; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este ajuste concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ntucc-Formosa-Qwen3.8-27B | 27,36 B | no disponible | Apache 2.0 | Gated en HF, 0 descargas |
| Qwen/Qwen3.8-27B (base) | no disponible en esta ficha | no disponible | segun modelo base | Publico en HF |
| Gemma 2 27B | 27 B | 8K | Gemma license | Publico en HF |
| Mistral Small 24B | 24 B | 32K-128K segun version | Apache 2.0 | Publico en HF |

La comparacion con alternativas se limita a datos generales de categoria, ya que no hay benchmarks publicados para este ajuste ni se dispone de las especificaciones completas del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: sin datos de entrenamiento, idiomas, contexto ni evaluacion, el comportamiento real del modelo es desconocido.
- Riesgo elevado de alucinacion y de deriva de dominio si el finetune se ha realizado sobre un corpus muy especifico y pequeno.
- Sesgos desconocidos: al no documentarse el dataset, no es posible evaluar sesgos de genero, idioma o dominio.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen/Qwen3.8-27B y los datos de entrenamiento no impongan restricciones adicionales.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Sin versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- No se confirma soporte para tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Erichuang777777/ntucc-Formosa-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
